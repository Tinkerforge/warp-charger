from datetime import UTC, timedelta

import data
from model import NOW, Device, T, minutes

# The part after the + is the build time as Unix timestamp
WARP4_VERSION = '2.15.0+6a291cc8'
WEM2_VERSION = '1.9.1+6a2817ec'
UPTIME = 3 * 24 * 3600 * 1000

# States of all devices that would be different in each run
LIVE = {
    'ntp/state': {'synced': True, 'time': minutes(NOW)},
    'info/keep_alive': {'uptime': UPTIME},
    'rtc/time': {'year': NOW.year, 'month': NOW.month, 'day': NOW.day, 'hour': NOW.astimezone(UTC).hour, 'minute': NOW.minute, 'second': 0, 'weekday': NOW.isoweekday()},
    'ethernet/state': {'ip': '192.168.178.30', 'full_duplex': True, 'link_speed': 100},
}


def ago(**kwargs):
    return NOW - timedelta(**kwargs)


CHARGE_START = ago(hours=1, minutes=42)
CHARGE_POWER = 11040
CHARGE_ENERGY = CHARGE_POWER / 1000 * 1.7
ENERGY_IMPORT = 2417.3
CHARGE_HISTORY = data.charge_power(CHARGE_POWER, [(ago(days=1, hours=1, minutes=4), ago(days=1) + timedelta(minutes=39)), (CHARGE_START, NOW)])

WARP4_NAME = T(de='Wallbox Garage', en='Garage charger')

WARP4 = Device('warp4',
    config={
        'info/display_name': {'display_name': WARP4_NAME},
        'network/config': {'hostname': 'warp4-2aBc'},
        'evse/global_current': {'current': 16000},
        'meters/1/config': [9, {'display_name': T(de='Fahrzeug', en='Vehicle'), 'location': 8, 'excluded': False}],
        'charge_tracker/config': {'electricity_price': 3000},
        'nfc/config': {'authorized_tags': [{'user_id': 1, 'tag_type': 2, 'tag_id': '01:02:03:04:05:06:07'}]},
        'ev/config': {'evs': [
            {'name': 'Renault Zoe', 'mac': '02:42:13:A1:2C:DD', 'capacity': 52, 'charging_efficiency': 0.92, 'user_id': 2},
            {'name': 'Skoda Elroq', 'mac': '02:19:46:XX:XX:XX', 'capacity': 59, 'charging_efficiency': 0.92, 'user_id': 1},
            {'name': 'VW ID. Buzz', 'mac': '02:31:33:XX:XX:XX', 'capacity': 79, 'charging_efficiency': 0.92, 'user_id': 0},
        ]},
        'iso15118/config': {'autocharge': True, 'read_soc': True, 'charge_via_iso15118': True},
    },
    calls=[
        ('users/add', {'id': 1, 'roles': 0, 'current': 32000, 'display_name': 'Anna', 'username': 'anna', 'digest_hash': ''}),
        ('users/add', {'id': 2, 'roles': 0, 'current': 32000, 'display_name': 'Ben', 'username': 'ben', 'digest_hash': ''}),
    ],
    live={
        'info/version': {'firmware': WARP4_VERSION},
        'info/name': {'name': 'warp4-2aBc', 'uid': '2aBc'},
        'evse/state': {'iec61851_state': 2, 'charger_state': 3, 'contactor_state': 19, 'lock_state': 3},
        'evse/management_enabled': {'enabled': True},
        'evse/supported_charge_modes': [1, 2, 3, 0],
        'evse/charge_mode': {'mode': 0},
        'evse/low_level_state': {'uptime': UPTIME, 'time_since_state_change': 102 * 60 * 1000},
        'meter/values': {'power': CHARGE_POWER, 'energy_rel': ENERGY_IMPORT, 'energy_abs': ENERGY_IMPORT},
        'meters/0/values': data.meter_values(0, {
            data.POWER: CHARGE_POWER,
            data.ENERGY_IMPORT: ENERGY_IMPORT,
            data.FREQUENCY: 50.012,
            **dict(zip(data.VOLTAGE, [229.6, 230.3, 229.9])),
            **dict.fromkeys(data.CURRENT, CHARGE_POWER / 3 / 230),
            **dict.fromkeys(data.PHASE_POWER, CHARGE_POWER / 3),
        }),
        'charge_tracker/current_charge': {
            'user_id': 1,
            'meter_start': ENERGY_IMPORT - CHARGE_ENERGY,
            'evse_uptime_start': UPTIME - 102 * 60 * 1000,
            'timestamp_minutes': minutes(CHARGE_START),
            'charger_name': WARP4_NAME,
        },
        'charge_tracker/last_charges': [
            *data.charges([1, 2], WARP4_NAME, 20)[:-2],
            {'timestamp_minutes': minutes(ago(days=2, hours=1, minutes=37)), 'charge_duration': 12411, 'user_id': 1, 'energy_charged': 37.962, 'charger_name': WARP4_NAME},
            {'timestamp_minutes': minutes(ago(days=1, hours=1, minutes=4)), 'charge_duration': 6218, 'user_id': 2, 'energy_charged': 19.021, 'charger_name': WARP4_NAME},
        ],
        'charge_tracker/state': {'tracked_charges': 171, 'first_charge_timestamp': minutes(ago(days=207, hours=3, minutes=12))},
        'nfc/seen_tags_at': data.merge_first([{'tag_type': 2, 'tag_id': '01:02:03:04:05:06:07', 'seen_at': UPTIME - 24 * 1000}]),
    },
    http={
        'meters/history': {'offset': 0, 'samples': [
            CHARGE_HISTORY,
            None, None, None, None,
        ]},
    })

DAY_AHEAD_LIVE = {
    'day_ahead_prices/prices': data.day_ahead_prices(),
    'day_ahead_prices/state': {'last_sync': minutes(NOW) - 25, 'last_check': minutes(NOW) - 25, 'next_check': minutes(NOW) + 35, 'current_price': data.current_price()},
}

SOLAR_CONFIG = {
    'solar_forecast/config': {'enable': True},
    'solar_forecast/planes/0/config': {'enable': True, 'name': T(de='Dach', en='Roof'), 'lat': 518848, 'long': 86253, 'dec': 15, 'az': 0, 'wp': 8000},
    'solar_forecast/planes/1/config': {'enable': True, 'name': 'Garage', 'lat': 518847, 'long': 86225, 'dec': 10, 'az': 20, 'wp': 3200},
}
SOLAR_LIVE = {
    **data.forecast_planes([8000, 3200]),
    'solar_forecast/state': data.solar_forecast_state() | {'rate_limit': 12, 'rate_remaining': 5, 'next_api_call': minutes(NOW) + 53},
}

# Load manager for three chargers
MANAGER = Device('warp4',
    config=WARP4.config | {
        'day_ahead_prices/config': {'enable': True, 'grid_costs_and_taxes': 15500, 'supplier_markup': 2500},
        'eco/config': {'enable': True, 'park_time': True, 'park_time_duration': 16},
        'eco/charge_plan': {'enable': True, 'departure': 2, 'time': 480, 'amount': 5},
        'power_manager/config': {'default_mode': 6},
        **SOLAR_CONFIG,
        'charge_manager/config': {'enable_charge_manager': True, 'maximum_available_current': 35000, 'default_available_current': 35000, 'chargers': [
            {'host': '127.0.0.1', 'name': WARP4_NAME, 'rot': 1, 'uid': 1},
            {'host': 'warp4-2aBd.local', 'name': T(de='Wallbox links', en='Left charger'), 'rot': 2, 'uid': 2},
            {'host': 'warp4-2aBe.local', 'name': T(de='Wallbox rechts', en='Right charger'), 'rot': 3, 'uid': 3},
        ]},
    },
    calls=WARP4.calls,
    live=WARP4.live | DAY_AHEAD_LIVE | SOLAR_LIVE | {
        'power_manager/charge_mode': {'mode': 6},
        'charge_manager/charge_modes': [6, 6, 6],
        'charge_manager/supported_charge_modes': [1, 6, 8, 0],
        'charge_manager/state': data.merge_items('chargers', [
            {'s': 4, 'e': 0, 'ac': 16000, 'ap': 3, 'sc': 32000, 'sp': 3, 'lu': UPTIME},
            {'s': 0, 'e': 0, 'ac': 0, 'ap': 0, 'sc': 32000, 'sp': 3, 'lu': UPTIME},
            {'s': 2, 'e': 0, 'ac': 0, 'ap': 0, 'sc': 32000, 'sp': 3, 'lu': UPTIME},
        ], state=1),
        'eco/state': {'last_save': 0, 'chargers': [
            data.charge_plan_state(CHARGE_START, 102, 5, 32),
            {'start': 0, 'amount': 0, 'chart': ''},
            data.charge_plan_state(ago(minutes=35), 0, 5, 32),
        ]},
    },
    http=WARP4.http | {'eco/chart': data.eco_chart})

WEM2 = Device('wem2',
    config={
        'info/display_name': {'display_name': T(de='Energy Manager Zuhause', en='Home energy manager')},
        'network/config': {'hostname': 'wem2-2aBc'},
        'meters/0/config': [3, {'display_name': T(de='Netz', en='Grid'), 'location': 4, 'excluded': False}],
        'meters/1/config': [4, {'display_name': 'PV', 'location': 7, 'excluded': False, 'value_ids': [data.POWER, data.ENERGY_IMPORT, data.ENERGY_EXPORT]}],
        'meters/2/config': [4, {'display_name': T(de='Speicher', en='Battery'), 'location': 5, 'excluded': False, 'value_ids': [data.POWER, data.ENERGY_IMPORT, data.ENERGY_EXPORT, data.SOC]}],
        **SOLAR_CONFIG,
        'day_ahead_prices/config': {'enable': True, 'grid_costs_and_taxes': 15500, 'supplier_markup': 2500},
        'temperatures/config': {'enable': True, 'lat': 518846, 'long': 86251},
        'heating/config': {'meter_slot_grid_power': 0, 'extended': True, 'extended_hours': 4, 'blocking': True, 'blocking_hours': 4, 'pv_excess_control': True, 'pv_excess_control_threshold': 1500,
                           'yield_forecast': True, 'yield_forecast_threshold': 60, 'sgr_blocking_type': 0, 'sgr_extended_type': 0},
        'eco/config': {'enable': True},
        'power_manager/config': {'excess_charging_enable': True, 'default_mode': 7, 'meter_slot_grid_power': 0, 'meter_slot_battery_power': 2},
        'batteries/config': {'enabled': True},
        'batteries/0/config': [1, {'display_name': T(de='Speicher', en='Battery'), 'host': '192.168.178.60', 'port': 502, 'table': [2, {
            'device_address': 100, 'grid_draw_setpoint_normal': 0, 'grid_draw_setpoint_force_charge': 5000, 'grid_draw_setpoint_force_discharge': -5000,
        }]}],
        'battery_control/config': {'cheap_tariff_quarters': 16, 'expensive_tariff_quarters': 32},
        'charge_manager/config': {'enable_charge_manager': True, 'maximum_available_current': 32000, 'default_available_current': 32000, 'chargers': [
            {'host': 'warp4-2aBd', 'name': T(de='Wallbox links', en='Left charger'), 'rot': 0, 'uid': 1},
            {'host': 'warp4-2aBe', 'name': T(de='Wallbox rechts', en='Right charger'), 'rot': 0, 'uid': 2},
        ]},
    },
    live={
        'info/version': {'firmware': WEM2_VERSION},
        'info/name': {'name': 'wem2-2aBc', 'uid': '2aBc'},
        'energy_manager/state': {'error_flags': 0},
        **DAY_AHEAD_LIVE,
        **data.home_values(),
        **SOLAR_LIVE,
        'temperatures/state': data.temperatures_state(),
        'temperatures/temperatures': {'first_date': minutes(data.MIDNIGHT), 'temperatures': data.temperatures()},
        'heating/state': {'sgr_blocking': False, 'sgr_extended': True, 'enabled': True, 'next_update': minutes(NOW) + 9},
        'heating/plan': data.heating_plan(4, 4),
        'power_manager/low_level_state': {'power_at_meter': data.TODAY.grid[data.NOW_SLOT - 1], 'power_at_battery': 0, 'battery_soc': 100, 'power_available': 5356, 'i_meter': [-1675] * 3},
        'battery_control/state': {'mode': 1, 'active_charge_rule': 255, 'active_discharge_rule': 255},
        'power_manager/charge_mode': {'mode': 7},
        'charge_manager/charge_modes': [7, 7],
        'charge_manager/supported_charge_modes': [1, 2, 7, 0],
        'eco/state': {'last_save': 0, 'chargers': [data.charge_plan_state(ago(minutes=35), 0, 4, 32)] * 2},
        'charge_manager/state': data.merge_items('chargers', [
            {'uid': 1, 's': 0, 'e': 0, 'ac': 0, 'ap': 0, 'sc': 16000, 'sp': 3, 'lu': UPTIME},
            {'uid': 2, 's': 4, 'e': 0, 'ac': 6000, 'ap': 3, 'sc': 16000, 'sp': 3, 'lu': UPTIME},
        ], state=1),
    },
    http={
        'meters/history': data.home_history(7),
        'eco/chart': data.eco_chart,
        'energy_manager/history_energy_manager_5min': data.energy_manager_5min,
        'energy_manager/history_energy_manager_daily': data.energy_manager_daily,
        'energy_manager/history_wallbox_5min': data.wallbox_5min,
        'energy_manager/history_wallbox_daily': data.wallbox_daily,
    })
