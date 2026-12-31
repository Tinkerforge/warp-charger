"""Generates matching data for charts and values, instead of real recordings."""

import base64
import math
import random
from datetime import timedelta
from functools import cache

from model import NOW, minutes

MIDNIGHT = NOW.replace(hour=0, minute=0)
SLOTS_PER_DAY = 24 * 12
NOW_SLOT = (NOW.hour * 60 + NOW.minute) // 5

# From meter_value_id.csv in the firmware
VOLTAGE = [1, 2, 3]
CURRENT = [13, 17, 21] # Import + export
CURRENT_DIFF = [14, 18, 22] # Import - export
POWER_FACTOR = [353, 354, 355]
PHASE_POWER = [39, 48, 57]
POWER = 74
FREQUENCY = 364
ENERGY_IMPORT = 209
ENERGY_EXPORT = 211
ENERGY_IMPORT_RESETTABLE = 210
ENERGY_EXPORT_RESETTABLE = 212
SOC = 387


def meter_values(slot, values):
    """Replaces single values of a meter: {value ID: value}"""
    def replace(api, current):
        ids = api.get(f'meters/{slot}/value_ids')
        return [values.get(i, v) for i, v in zip(ids, current, strict=True)]
    return replace


def merge_items(key, items, **values):
    """Replaces values of the dicts in a list. values: Values next to the list"""
    def replace(api, current):
        return values | {key: [old | new for old, new in zip(current[key], items, strict=True)]}
    return replace


def merge_first(items):
    """Replaces the first items of a list"""
    def replace(api, current):
        return items + current[len(items):]
    return replace


def merge_slots(slots):
    """Replaces values of charging current limits: {EVSE slot: {...}}"""
    def replace(api, current):
        return [slot | slots.get(i, {}) for i, slot in enumerate(current)]
    return replace


def noise(i, seed):
    return math.sin(i * 1.7 + seed) * 0.5 + math.sin(i * 0.61 + seed * 3) * 0.3 + math.sin(i * 4.3 + seed * 7) * 0.2


def charge_power(power, charges, count=720, interval=4):
    """Power history of the last 48 hours of a wallbox. charges: [(start, end)]"""
    result = []
    for i in range(count):
        t = NOW.timestamp() - (count - 1 - i) * interval * 60
        active = any(start.timestamp() <= t < end.timestamp() for start, end in charges)
        result.append(round(power * (1 + 0.004 * noise(i, 1))) if active else 0)
    return result


def prices(day, level=29, swing=1):
    """Price in ct/kWh for each quarter-hour of a day, cheap at night and noon"""
    return [round(level + swing * (5 * math.exp(-((h - 7.5) / 1.6) ** 2) + 9 * math.exp(-((h - 19.5) / 2) ** 2) - 8 * math.exp(-((h - 13.5) / 2.6) ** 2))
                  + 0.8 * noise(day * 96 + q, 5), 3)
            for q in range(96) for h in [q / 4]]


class Home:
    """A day with PV, battery and two wallboxes in 5 minute slots"""

    WALLBOX_POWER = [11000, 4200]
    WALLBOX_SLOTS = [(11 * 12 + 4, 14 * 12 + 2), (15 * 12 + 1, 24 * 12)]

    def __init__(self, day, weather=1, wallbox_slots=WALLBOX_SLOTS):
        self.pv, self.battery, self.grid, self.wallboxes, self.soc = [], [], [], [[], []], []
        clouds = 0.12 + 0.25 * (noise(day, 2) + 1) / 2
        soc = 22

        for i in range(SLOTS_PER_DAY):
            h = i / 12
            sun = max(0, math.sin((h - 5.2) / 16.2 * math.pi)) ** 1.4 if 5.2 < h < 21.4 else 0
            pv = 9900 * weather * sun * (1 - clouds * abs(noise(i, day)))
            house = 380 + 90 * noise(i, day + 3) + 900 * math.exp(-((h - 7) / 0.7) ** 2) + 1600 * math.exp(-((h - 12.2) / 0.4) ** 2) + 1300 * math.exp(-((h - 19) / 1.2) ** 2)
            wallboxes = [p * (1 + 0.004 * noise(i, 9)) if start <= i < end else 0 for p, (start, end) in zip(self.WALLBOX_POWER, wallbox_slots)]
            surplus = pv - house - sum(wallboxes)

            battery = min(surplus, 5000) if surplus > 0 and soc < 100 else max(surplus, -3000) if surplus < 0 and soc > 10 else 0
            soc = min(100, max(10, soc + battery / 12 / 10000 * 100))

            self.pv.append(round(-pv))
            self.battery.append(round(battery))
            self.grid.append(round(battery - surplus))
            self.soc.append(round(soc))
            for wallbox, power in zip(self.wallboxes, wallboxes):
                wallbox.append(round(power))

    def meters(self):
        return [self.grid, self.pv, self.battery]


def energy(power, end=SLOTS_PER_DAY):
    """Import and export in kWh"""
    return sum(max(0, x) for x in power[:end]) / 12000, sum(max(0, -x) for x in power[:end]) / 12000


TODAY = Home(NOW.day)


def is_today(request):
    return (request['year'], request['month'], request.get('day', NOW.day)) == (NOW.year, NOW.month, NOW.day)


def energy_manager_5min(request):
    home = TODAY if is_today(request) else Home(request['day'])
    price = prices(request['day'])
    result = []

    for i in range(SLOTS_PER_DAY):
        if is_today(request) and i >= NOW_SLOT:
            result += [None] * 9
            continue
        sg_ready_2 = 11 * 12 <= i < 15 * 12
        result += [0b100000 if sg_ready_2 else 0, *(m[i] for m in home.meters()), None, None, None, None, price[i // 3]]

    return result


def wallbox_5min(request):
    home = TODAY if is_today(request) else Home(request['day'])
    result = []

    for i in range(SLOTS_PER_DAY):
        if is_today(request) and i >= NOW_SLOT:
            result += [None] * 2
            continue
        power = home.wallboxes[request['uid'] - 1][i]
        result += [3 | 3 << 3 if power > 0 else 0, power]

    return result


def days(request):
    """Days since a fixed date for all days of the month that are not in the future"""
    first = NOW.replace(year=request['year'], month=request['month'], day=1)
    result = []
    while first.month == request['month'] and first <= NOW:
        result.append(first.toordinal() - NOW.toordinal() + 400)
        first = first.fromordinal(first.toordinal() + 1).replace(hour=0, tzinfo=NOW.tzinfo)
    return result


@cache
def past_days():
    """Meter readings in kWh at the end of each day and the prices of the day. The last day is today"""
    readings = [1000] * 8
    result = []

    for day in range(401):
        r = random.Random(day)
        weather = r.triangular(0.15, 1.1, 0.9)
        slots = []
        for chance, shortest, longest in [(0.6, 1, 4), (0.5, 3, 9)]:
            start = r.uniform(8, 17) * 12
            slots.append((start, start + r.uniform(shortest, longest) * 12 if r.random() < chance else start))

        home = TODAY if day == 400 else Home(day, weather, slots)
        price = prices(NOW.day) if day == 400 else prices(day, r.gauss(31 - 3 * weather, 2), 0.4 + 0.8 * weather)
        imports, exports = zip(*(energy(m, NOW_SLOT if day == 400 else SLOTS_PER_DAY) for m in [*home.meters(), *home.wallboxes]))
        readings = [a + b for a, b in zip(readings, [*imports, *exports[:3]], strict=True)]
        result.append(([round(x, 2) for x in readings], price))

    return result


def energy_manager_daily(request):
    result = []

    for day in days(request):
        readings, p = past_days()[day]
        result += [*readings[:3], *[None] * 4, *readings[5:], *[None] * 4]
        result += [math.floor(min(p)), round(sum(p) / len(p)), math.ceil(max(p))]

    return result


def wallbox_daily(request):
    return [past_days()[day][0][2 + request['uid']] for day in days(request)]


def tomorrow():
    return Home(NOW.day + 1)


GRID_COSTS = 18 # ct/kWh, included in prices()
SPOT_PRICES = [round((p - GRID_COSTS) * 1000) for day in (NOW.day, NOW.day + 1) for p in prices(day)]


def day_ahead_prices(calendar=None):
    """Prices of today and tomorrow. calendar: Price in ct/kWh for each quarter-hour of the week"""
    offset = NOW.weekday() * 96
    extra = [round(p * 1000) for p in calendar[offset:offset + 192]] if calendar else [0] * 192
    return {'first_date': minutes(MIDNIGHT), 'resolution': 0, 'prices': [a + b for a, b in zip(SPOT_PRICES, extra, strict=True)]}


def current_price(calendar=None):
    return day_ahead_prices(calendar)['prices'][NOW_SLOT // 3]


def price_calendar():
    """Time variable grid fee"""
    day = [18 if 17 <= h < 20 else 4 if h < 6 else 10 for h in range(24) for _ in range(4)]
    weekend = [4 if h < 6 else 10 for h in range(24) for _ in range(4)]
    return day * 5 + weekend * 2


def cheapest(first, last, count, reverse=False):
    """The cheapest or most expensive quarter-hours since midnight in first <= slot < last"""
    return set(sorted(range(first, last), key=lambda i: SPOT_PRICES[i], reverse=reverse)[:count])


def charge_plan_chart(hours, until):
    """Charge plan with the cheapest hours from now to the given hour since midnight as bit field"""
    now = NOW_SLOT // 3
    until = round(until * 4)
    active = cheapest(now, until, hours * 4)
    slots = [now + i in active for i in range((until - now + 7) // 8 * 8)]
    return bytes(sum(slots[i + bit] << bit for bit in range(8)) for i in range(0, len(slots), 8))


def eco_chart(request):
    return charge_plan_chart(request['amount'], request['time'] / 60 + 24)


def charge_plan_state(start, amount, hours, until):
    return {'start': minutes(start), 'amount': amount, 'chart': base64.b64encode(charge_plan_chart(hours, until)).decode()}


def heating_plan(cheap_hours, expensive_hours):
    cheap = cheapest(0, 96, cheap_hours * 4) | cheapest(96, 192, cheap_hours * 4)
    expensive = cheapest(0, 96, expensive_hours * 4, True) | cheapest(96, 192, expensive_hours * 4, True)
    return {'cheap': [i in cheap for i in range(192)], 'expensive': [i in expensive for i in range(192)]}


def forecast_planes(sizes):
    """Forecast in W for each hour of today and tomorrow, distributed to the planes by their size"""
    power = [-p for home in (TODAY, tomorrow()) for p in home.pv]
    hours = [sum(power[i:i + 12]) / 12 for i in range(0, len(power), 12)]
    return {f'solar_forecast/planes/{i}/forecast': {'first_date': minutes(MIDNIGHT), 'resolution': 1, 'forecast': [round(p * size / sum(sizes)) for p in hours]}
            for i, size in enumerate(sizes)}


def temperatures():
    """Temperature in 0.1 degree for each hour of today and tomorrow"""
    return [round(10 * (18 - 7 * math.cos((h - 4) / 12 * math.pi) + 1.5 * (h // 24) + 0.6 * noise(h, 4))) for h in range(48)]


def temperatures_state():
    t = temperatures()
    today, tomorrow = t[:24], t[24:]
    return {
        'last_sync': minutes(NOW) - 25, 'last_check': minutes(NOW) - 25, 'next_check': minutes(NOW) + 335, 'current': t[NOW.hour],
        'today_min': min(today), 'today_max': max(today), 'today_avg': round(sum(today) / 24),
        'tomorrow_min': min(tomorrow), 'tomorrow_max': max(tomorrow), 'tomorrow_avg': round(sum(tomorrow) / 24),
    }


def home_history(meter_count, count=720, interval=4):
    """Power history of the last 48 hours of the grid, PV and battery meter"""
    meters = [sum(m, []) for m in zip(*(Home(d).meters() for d in (NOW.day - 2, NOW.day - 1, NOW.day)), strict=True)]
    end = 2 * SLOTS_PER_DAY * 5 + NOW_SLOT * 5
    slots = [(end - (count - i) * interval) // 5 for i in range(count)]
    return {'offset': 0, 'samples': [[m[i] for i in slots] for m in meters] + [None] * (meter_count - len(meters))}


def grid_history(charge, count=720):
    """Power history of a grid meter for the given power history of a wallbox"""
    return [round(p + 520 + 260 * noise(i, 3)) for i, p in enumerate(charge[-count:])]


def home_values():
    """Current values of the grid, PV and battery meter"""
    values = {}
    for slot, power in enumerate(TODAY.meters()):
        energy_import, energy_export = energy(power, NOW_SLOT)
        values[f'meters/{slot}/values'] = meter_values(slot, {
            POWER: power[NOW_SLOT - 1],
            **dict.fromkeys((ENERGY_IMPORT, ENERGY_IMPORT_RESETTABLE), 399 * energy(power)[0] + energy_import),
            **dict.fromkeys((ENERGY_EXPORT, ENERGY_EXPORT_RESETTABLE), 399 * energy(power)[1] + energy_export),
            SOC: TODAY.soc[NOW_SLOT - 1],
            **dict.fromkeys(PHASE_POWER, power[NOW_SLOT - 1] / 3),
            **dict.fromkeys(CURRENT, abs(power[NOW_SLOT - 1]) / 3 / 230),
        })
    return values


def charges(users, charger_name, count):
    """The last charges, oldest first"""
    result = []
    for i in reversed(range(count)):
        start = NOW - timedelta(days=1 + i * 1.6, hours=1, minutes=4 + 37 * i % 180)
        kwh = 21 + 17 * noise(i, 6)
        result.append({'timestamp_minutes': minutes(start), 'charge_duration': round(kwh / 11 * 3600), 'user_id': users[i * 5 % 3 % len(users)], 'energy_charged': round(kwh, 3), 'charger_name': charger_name})
    return result


def solar_forecast_state():
    return {
        'wh_today': round(energy(TODAY.pv)[1] * 1000),
        'wh_today_remaining': round((energy(TODAY.pv)[1] - energy(TODAY.pv, NOW_SLOT)[1]) * 1000),
        'wh_tomorrow': round(energy(tomorrow().pv)[1] * 1000),
    }


def event_log(version, boot):
    """Event log of a real start. boot: Time of the start"""
    lines = [
        (0.002, '', f'     **** TINKERFORGE WARP4 CHARGER V{version.upper()} ****'),
        (0.002, '', 'Last reset reason was: Software reset via esp_restart (3)'),
        (0.328, 'fs', 'Mounted data partition: 122880 of 3538944 bytes (3.5 %) used'),
        (0.403, 'api', 'WARP4 Charger config version: 2.14.1 (warp)'),
        (0.414, 'factory_data', 'Using factory SKU: WARP4-CP-SS-1150-W'),
        (0.414, 'esp32_eth_brick', 'WARP ESP32 Ethernet Brick V2 UID: 2aBc'),
        (0.915, 'rtc', 'System time set from RTC at 0,914'),
        (0.921, 'ntp', 'Set timezone to Europe/Berlin'),
        (0.994, 'firmware_update', 'Running firmware is signed by Tinkerforge GmbH'),
        (0.994, 'firmware_update', f'Partitions: app0 (valid, running, {version}), app1 (invalid, erased)'),
        (1.015, 'meters', 'Meter 0: Meter declared 48 (45) values'),
        (1.024, 'meters', 'Meter 1: Meter declared 3 values'),
        (1.067, 'charge_tracker', 'Checking charge records'),
        (1.334, 'network', 'mDNS responder started'),
        (1.350, 'web_server', 'Starting multi-port server with 3 ports'),
        (1.353, 'main', 'Initialization done'),
        (1.355, 'device_name', 'This is warp4-2aBc, a WARP4 Charger Pro 22kW'),
        (1.457, 'ethernet', 'Started after 532ms'),
        (3.497, 'ethernet', 'Connected: 100 Mbps, Full Duplex'),
        (3.996, 'ethernet', 'Got IP address: 192.168.178.30/24, GW 192.168.178.1'),
        (4.368, 'network', 'Network connected (Ethernet)'),
        (4.612, 'ntp', 'NTP synchronized at 4,611'),
        (5.470, 'wifi', 'Selecting channel 6 for soft AP'),
        (5.613, 'wifi', 'Soft AP started'),
    ]
    result = []
    for t, module, message in lines:
        time = f'{t:.3f}'.replace('.', ',') if t < 0.9 else (boot + timedelta(seconds=t)).strftime('%Y-%m-%d %H:%M:%S,') + f'{round(t * 1000) % 1000:03}'
        result.append(f'{time:>23} | {module:<16} | {message}\n')
    return ''.join(result).encode()
