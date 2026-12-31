from dataclasses import dataclass, field
from datetime import datetime
from zoneinfo import ZoneInfo

# The browser clock is fixed to this time.
NOW = datetime(2026, 6, 17, 17, 0, tzinfo=ZoneInfo('Europe/Berlin'))


class T(dict):
    """Text per language: T(de='Dach', en='Roof')"""


@dataclass
class Device:
    type: str # --type of emulator.py
    config: dict = field(default_factory=dict) # {'network/config': {...}} is merged into the current config and saved. Can use T
    calls: list = field(default_factory=list) # [('users/add', {...})]
    live: dict = field(default_factory=dict) # API states replaced in the browser. Dicts are merged. Functions get the API and the current state
    http: dict = field(default_factory=dict) # Other HTTP responses replaced in the browser. Functions get the request payload. bytes are sent as they are, everything else as JSON


@dataclass
class Screenshot:
    id: str # static/img/screenshots/<id>.<language>.<theme>.webp
    device: Device
    page: str # Part after the # in the URL
    steps: list = field(default_factory=list) # Called with the Page before the screenshot is taken
    dialog: bool = False # Only shows the topmost dialog
    section: str | T | None = None # Heading. Only shows this section of the page
    sections: int = 1 # Number of sections to show, starting with the one above
    label: str | T | None = None # Only shows the field with this label
    width: int = 1200
    height: int | None = None # Default: fit to the content
    max_height: int = 1100
    live: dict = field(default_factory=dict) # In addition to the device
    http: dict = field(default_factory=dict)


def minutes(t):
    return int(t.timestamp()) // 60
