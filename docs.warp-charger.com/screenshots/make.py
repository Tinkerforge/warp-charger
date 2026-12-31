#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = ["playwright==1.57.0", "pillow==12.0.0"]
# ///
"""Makes the screenshots of the web interface for all languages and themes. See config.py for the list of screenshots."""

import argparse
import fnmatch
import io
import json
import math
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops

import config
from devices import LIVE
from model import NOW, T

DOCS_DIR = Path(__file__).resolve().parent.parent
IMAGE_DIR = DOCS_DIR / 'static' / 'img' / 'screenshots'
IMAGE_LIST = DOCS_DIR / 'src' / 'components' / 'Screenshot' / 'images.json'
LANGUAGES = {'de': 'de-DE', 'en': 'en-GB'}
THEMES = ['light', 'dark']
PORT = 18080
URL = f'http://127.0.0.1:{PORT}'
MIN_HEIGHT = 640
MARGIN = 12
FULL_HEIGHT = 4000
SHOTS_PER_EMULATOR = 10
WORKER_TIMEOUT = 600
WEB_SOCKET_ONLY = {'info/keep_alive'}
DOCS_BACKGROUND = {'light': '#ffffff', 'dark': '#1b1b1d'}


def localize(value, language):
    if isinstance(value, T):
        return value[language]
    if isinstance(value, dict):
        return {k: localize(v, language) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [localize(v, language) for v in value]
    return value


class Api:
    def get(self, path):
        try:
            with urllib.request.urlopen(f'{URL}/{path}', timeout=10) as f:
                return json.load(f)
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"{path}: {e.code} {e.read().decode()}") from None

    def put(self, path, payload):
        request = urllib.request.Request(f'{URL}/{path}', json.dumps(payload).encode(), {'Content-Type': 'application/json'}, method='PUT')
        try:
            urllib.request.urlopen(request, timeout=10).close()
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"{path}: {e.code} {e.read().decode()}") from None

    def merge(self, path, value):
        if path in WEB_SOCKET_ONLY:
            return value

        current = self.get(path)

        if callable(value):
            value = value(self, current)

        if isinstance(value, dict) and isinstance(current, dict):
            if unknown := value.keys() - current.keys():
                raise RuntimeError(f"{path} has no {', '.join(sorted(unknown))}")
            return current | value

        return value


def wait_until(description, check, timeout=60):
    deadline = time.monotonic() + timeout

    while True:
        try:
            if check():
                return
        except (OSError, RuntimeError):
            pass

        if time.monotonic() > deadline:
            raise RuntimeError(f"Timeout: {description}")

        time.sleep(0.5)


def is_ready(api):
    # Charging is blocked until the meter was checked.
    if api.get('info/modules').get('require_meter') and api.get('evse/slots')[13]['max_current'] == 0:
        return False

    return True


def setup_device(api, device, language):
    wait_until("web interface not reachable", lambda: api.get('info/version'))

    for path, payload in device.calls:
        api.put(path, localize(payload, language))

    for path, value in device.config.items():
        api.put(f'{path}_update', api.merge(path, localize(value, language)))

    boot_id = api.get('event_log/boot_id')
    api.put('reboot', '')
    wait_until("device did not reboot", lambda: api.get('event_log/boot_id') != boot_id)
    wait_until("device not ready", lambda: is_ready(api))


def patch_messages(message, live):
    lines = []

    for line in message.split('\n'):
        if line.strip():
            obj = json.loads(line)
            if obj.get('topic') in live:
                line = json.dumps({'topic': obj['topic'], 'payload': live[obj['topic']]})
        lines.append(line)

    return '\n'.join(lines)


class Page:
    """Used by the steps of a screenshot"""

    def __init__(self, page, language):
        self.page = page
        self.language = language
        self.ws = None

    def scope(self):
        """The topmost dialog or the page"""
        dialogs = self.page.locator('.modal.show .modal-content')
        return dialogs.last if dialogs.count() > 0 else self.page.locator('.tab-pane.active')

    def text(self, text):
        """Exact text as regular expression. Ignores the soft hyphens of the web interface"""
        return re.compile(r'^\s*' + '\u00ad?'.join(re.escape(c) for c in localize(text, self.language)) + r'\s*$')

    def field(self, label):
        label = self.page.locator('.form-label', has_text=self.text(label))
        return self.scope().locator('.form-group:visible').filter(has=label).first

    def push(self, topic, payload):
        self.ws.send(json.dumps({'topic': topic, 'payload': localize(payload, self.language)}) + '\n')


def respond_with(value, language):
    def handler(route):
        response = value(route.request.post_data_json) if callable(value) else value
        if isinstance(response, bytes):
            route.fulfill(body=response)
        else:
            route.fulfill(json=localize(response, language))

    return handler


def open_page(context, api, shot, language, errors):
    page = context.new_page()
    page.on('pageerror', lambda e: errors.append(f"{shot.id}: {e}"))
    page.clock.set_fixed_time(NOW)
    p = Page(page, language)

    live = {k: api.merge(k, localize(v, language)) for k, v in (LIVE | shot.device.live | shot.live).items()}

    def on_ws(ws):
        server = ws.connect_to_server()
        server.on_message(lambda m: ws.send(patch_messages(m, live) if isinstance(m, str) else m))
        p.ws = ws

    page.route_web_socket('**/ws', on_ws)

    for path, value in (shot.device.http | shot.http).items():
        page.route(f'{URL}/{path}', respond_with(value, language))

    page.goto(f'{URL}/#{shot.page}')
    page.locator('.tab-pane.active').first.wait_for()
    return p


def fit_height(page, shot):
    """Shows the whole content or, if it is too high, everything up to the last row that fits"""
    sidebar, rows = page.evaluate('''() => {
        const sidebar = document.querySelector('#sidebar-menu > div');
        const items = [...sidebar.children].filter(e => !e.classList.contains('flex-grow-1'));
        const rows = [...document.querySelectorAll('.tab-pane.active .row, .modal-content')].map(e => {
            const r = e.getBoundingClientRect();
            return [r.top + window.scrollY, r.bottom + window.scrollY, e.classList.contains('border-bottom')];
        });
        return [sidebar.getBoundingClientRect().top + items.reduce((sum, e) => sum + e.offsetHeight, 0), rows.filter(([top, bottom]) => bottom > top)];
    }''')
    ends = []

    for _, end, is_heading in rows:
        # Rows are nested. The row around the whole page doesn't count.
        if is_heading or any(top < end - 1 and bottom > end + 1 for top, bottom, _ in rows if bottom - top < shot.max_height / 2):
            continue

        next_top = min((top for top, _, _ in rows if top >= end - 1), default=end + 2 * MARGIN)
        ends.append(end + min(MARGIN, (next_top - end) / 2))

    content = max(e for e in ends if e <= shot.max_height)
    return min(max(MIN_HEIGHT, int(sidebar) + 4 * MARGIN, int(content)), shot.max_height)


def find_section(page, heading, count):
    """Area from the heading to the next one"""
    area = page.evaluate('''([heading, count, margin]) => {
        const text = e => e.textContent.replaceAll('\\u00ad', '').trim();
        const visible = e => e.getClientRects().length > 0;
        const headings = [...document.querySelectorAll('.tab-pane.active :is(h1, h2, h3)')].filter(visible);
        const first = headings.findIndex(e => text(e) == heading);
        if (first < 0)
            return headings.map(text);
        const row = e => e.closest('.mb-3').getBoundingClientRect();
        const next = headings[first + count];
        const end = next ? row(next).top : Infinity;
        const {x, width} = row(headings[first]);
        const y = headings[first].getBoundingClientRect().top;
        // Without the row around the whole page
        const bottoms = [...document.querySelectorAll('.tab-pane.active :is(.row, table)')].filter(visible).map(e => e.getBoundingClientRect()).filter(r => r.top >= y - margin && r.top < end - 1).map(r => r.bottom);
        if (bottoms.length == 0)
            return null;
        const top = y - margin;
        return {x, y: top, width, height: Math.min(Math.max(...bottoms) + margin, end) - top};
    }''', [heading, count, MARGIN])

    if area is None:
        raise RuntimeError(f"The section {heading} is empty")

    if isinstance(area, list):
        raise RuntimeError(f"There is no section {heading}, only {', '.join(area)}")

    return area


def add_margin(area):
    return area | {'y': area['y'] - MARGIN, 'height': area['height'] + 2 * MARGIN}


def capture_stable(target, shot, clip):
    options = {'clip': clip} if clip else {}
    last = None

    for _ in range(20):
        time.sleep(0.5)
        image = target.screenshot(animations='disabled', **options)
        if image == last:
            return Image.open(io.BytesIO(image)).convert('RGB')
        last = image

    raise RuntimeError(f"{shot.id}: the page does not stop changing")


def save(image, path):
    if path.exists():
        old = Image.open(path).convert('RGB')
        if old.size == image.size and ImageChops.difference(old, image).getbbox() is None:
            return 'unchanged'

    state = 'changed' if path.exists() else 'new'
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, lossless=True, quality=100, method=6)
    return state


def take_screenshot(context, api, shot, language, theme, errors):
    p = open_page(context, api, shot, language, errors)
    p.page.set_viewport_size({'width': shot.width, 'height': shot.height or shot.max_height})
    p.page.wait_for_timeout(1500)

    for step in shot.steps:
        step(p)

    target = p.scope() if shot.dialog else p.page
    clip = None

    p.page.mouse.move(0, 0)
    p.page.evaluate('document.activeElement?.blur()')

    if shot.dialog:
        p.page.set_viewport_size({'width': shot.width, 'height': max(MIN_HEIGHT, math.ceil(target.bounding_box()['height']) + 100)})
        p.page.add_style_tag(content=f'.modal-backdrop {{ background-color: {DOCS_BACKGROUND[theme]}; --bs-backdrop-opacity: 1; opacity: 1 !important; }}')

    if shot.section or shot.label:
        p.page.set_viewport_size({'width': shot.width, 'height': FULL_HEIGHT})
        p.page.wait_for_timeout(500)
        clip = find_section(p.page, localize(shot.section, language), shot.sections) if shot.section else add_margin(p.field(shot.label).bounding_box())
    elif shot.height is None and not shot.dialog:
        p.page.wait_for_timeout(500)
        p.page.set_viewport_size({'width': shot.width, 'height': fit_height(p.page, shot)})

    state = save(capture_stable(target, shot, clip), IMAGE_DIR / f'{shot.id}.{language}.{theme}.webp')
    print(f"{shot.id}.{language}.{theme}: {state}", flush=True)
    p.page.goto('about:blank') # Closes the WebSocket before the page
    p.page.close()


def take_screenshots(api, shots, language, themes, errors):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        # The language of inputs is only affected by the command line and environment. The headless shell does not have the translations.
        browser = p.chromium.launch(channel='chromium', args=[f'--lang={LANGUAGES[language]}'], env=dict(os.environ) | {'LANGUAGE': LANGUAGES[language].replace('-', '_')})

        for theme in themes:
            context = browser.new_context(locale=LANGUAGES[language], timezone_id=NOW.tzinfo.key, color_scheme=theme, device_scale_factor=2, reduced_motion='reduce')
            context.set_default_timeout(10000)

            for shot in shots:
                try:
                    take_screenshot(context, api, shot, language, theme, errors)
                except Exception as e:
                    errors.append(f"{shot.id}: {type(e).__name__}: {str(e).splitlines()[0]}")

            context.close()

        browser.close()


def run_worker(args):
    shots = [s for s in config.SCREENSHOTS if s.id in args.ids]
    language, = args.language
    device = shots[0].device

    with tempfile.TemporaryFile() as log:
        emulator = subprocess.Popen(['uv', 'run', '--no-sync', 'python', 'test_runner/emulator.py', '--type', device.type, '--http-port', str(PORT)],
                                    cwd=args.firmware_repo, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        errors = []

        try:
            api = Api()
            setup_device(api, device, language)
            take_screenshots(api, shots, language, args.theme or THEMES, errors)
        except Exception as e:
            if emulator.poll() is not None:
                log.seek(0)
                print(log.read().decode(errors='replace')[-2000:])
            errors.append(f"{type(e).__name__}: {e}")
        finally:
            if emulator.poll() is None:
                os.killpg(emulator.pid, signal.SIGKILL)

    for error in errors:
        print(f"{device.type} {language}: {error}", flush=True)

    return 1 if errors else 0


def start_worker(args, shots, language):
    # Each emulator needs its own network namespace, because the control port is fixed. This also keeps data from the internet out of the screenshots.
    # The PID namespace makes sure that the emulator and the browser are stopped together with the worker.
    command = ['unshare', '--map-root-user', '--net', '--pid', '--fork', '--kill-child', '--mount-proc', 'sh', '-c', 'ip link set lo up && exec "$@"', 'sh',
               sys.executable, __file__, '--worker', '--firmware-repo', args.firmware_repo, '--language', language, *(x for t in args.theme or THEMES for x in ('--theme', t)), *(s.id for s in shots)]

    try:
        return subprocess.run(command, timeout=WORKER_TIMEOUT).returncode
    except subprocess.TimeoutExpired:
        print(f"{shots[0].device.type} {language}: Timeout while making {', '.join(s.id for s in shots)}", flush=True)
        return 1


def write_image_list():
    images = {}

    for path in sorted(IMAGE_DIR.rglob('*.light.webp')):
        name, language, _, _ = path.relative_to(IMAGE_DIR).as_posix().rsplit('.', 3)
        with Image.open(path) as image:
            images.setdefault(name, {})[language] = [x // 2 for x in image.size]

    IMAGE_LIST.write_text(json.dumps(images, indent=2) + '\n')
    return images


def check(images):
    problems = []
    used = {}

    for directory in ['docs', 'i18n']:
        for path in (DOCS_DIR / directory).rglob('*.md*'):
            for name in re.findall(r'<Screenshot\s[^>]*?id="([^"]+)"', path.read_text()):
                used.setdefault(name, path.relative_to(DOCS_DIR))

    configured = {s.id for s in config.SCREENSHOTS}
    problems += [f"{used[x]} uses {x}, but it is not in config.py" for x in sorted(used.keys() - configured)]
    problems += [f"{x} is not used in the documentation" for x in sorted(configured - used.keys())]
    problems += [f"{x} has images, but is not in config.py" for x in sorted(images.keys() - configured)]
    problems += [f"No image for {s}.{l}.{t}" for s in sorted(configured) for l in LANGUAGES for t in THEMES if not (IMAGE_DIR / f'{s}.{l}.{t}.webp').exists()]
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='*', default=['*'], help="Only make these screenshots, for example 'status/*'")
    parser.add_argument('--language', choices=LANGUAGES, action='append', help="Default: all")
    parser.add_argument('--theme', choices=THEMES, action='append', help="Default: all")
    parser.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 2) // 2), help="Number of emulators running at once. Default: %(default)s")
    parser.add_argument('--firmware-repo', default=str(DOCS_DIR.parent.parent / 'esp32-firmware' / 'software'), help="Default: %(default)s")
    parser.add_argument('--check', action='store_true', help="Only check that the documentation, config.py and the images match")
    parser.add_argument('--worker', action='store_true', help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.worker:
        return run_worker(args)

    failed = False

    if not args.check:
        shots = [s for s in config.SCREENSHOTS if any(fnmatch.fnmatch(s.id, x) for x in args.ids)]
        if len(shots) == 0:
            sys.exit("No screenshot matches")

        subprocess.check_call([sys.executable, '-m', 'playwright', 'install', '--no-shell', 'chromium'], stdout=subprocess.DEVNULL)

        groups = {}
        for shot in shots:
            groups.setdefault(id(shot.device), []).append(shot)

        with ThreadPoolExecutor(args.jobs) as pool:
            results = []
            for group in groups.values():
                count = math.ceil(len(group) / SHOTS_PER_EMULATOR)
                results += [pool.submit(start_worker, args, group[i::count], l) for i in range(count) for l in args.language or LANGUAGES]
        failed = any(r.result() != 0 for r in results)

    problems = check(write_image_list())
    for problem in problems:
        print(problem)

    return 1 if failed or problems else 0


if __name__ == '__main__':
    sys.exit(main())
