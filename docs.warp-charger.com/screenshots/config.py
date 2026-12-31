"""All screenshots of the web interface that are used in the documentation"""

import data
from devices import CHARGE_HISTORY, MANAGER, NOW, UPTIME, WARP4, WARP4_VERSION, WEM2, ago
from model import Screenshot, T, minutes
from steps import ADD_BUTTON, click, click_add, click_add_in, edit_row, fill, mark, push, select, wait

SETTINGS = T(de='Einstellungen', en='Settings')
DISPLAY_NAME = T(de='Anzeigename', en='Display name')
GRID_METER_NAME = T(de='Hausanschluss', en='Grid connection')


def rule(desc, action, **conditions):
    """Rule of the battery control. Conditions: soc, price (ct), forecast (kWh) as (condition, threshold), schedule, time as (start, end) in hours, fast"""
    result = {'enabled': True, 'desc': desc, 'action': action, 'schedule_cond': conditions.get('schedule', 0), 'fast_chg_cond': conditions.get('fast', 0)}
    for name, factor in [('soc', 1), ('price', 10), ('forecast', 1)]:
        cond, threshold = conditions.get(name, (0, 0))
        result |= {f'{name}_cond': cond, f'{name}_th': round(threshold * factor)}
    start, end = conditions.get('time', (0, 0))
    return result | {'time_cond': ABOVE if 'time' in conditions else 0, 'time_start': start * 60, 'time_end': end * 60}


BELOW, ABOVE = 1, 2
CHEAP, NOT_EXPENSIVE = 1, 4
BLOCK, FORCE = 1, 2

CHEAP_NIGHT = rule(T(de='Supergünstig Nachts', en='Very cheap at night'), FORCE, time=(0, 6), price=(BELOW, 2), forecast=(BELOW, 16), schedule=CHEAP)
KEEP_RESERVE = T(de='Reserve halten', en='Keep reserve')
NO_SUN = T(de='Keine Sonne + günstig', en='No sun + cheap')
NO_SUN_2 = T(de='Keine Sonne + günstig 2', en='No sun + cheap 2')

CHARGE_RULES = [
    CHEAP_NIGHT,
    rule(NO_SUN, FORCE, soc=(BELOW, 80), price=(BELOW, 9), forecast=(BELOW, 20), schedule=CHEAP),
    rule(NO_SUN_2, FORCE, soc=(BELOW, 60), price=(BELOW, 12), forecast=(BELOW, 20), schedule=CHEAP),
    rule(KEEP_RESERVE, FORCE, soc=(BELOW, 30), schedule=NOT_EXPENSIVE),
    rule('HTW Berlin', BLOCK, time=(0, 12), soc=(ABOVE, 70), price=(ABOVE, 0), forecast=(ABOVE, 32)),
]

DISCHARGE_RULES = [
    rule(NO_SUN, BLOCK, soc=(BELOW, 81), price=(BELOW, 9), forecast=(BELOW, 20), schedule=CHEAP),
    rule(NO_SUN_2, BLOCK, soc=(BELOW, 61), price=(BELOW, 12), forecast=(BELOW, 20), schedule=CHEAP),
    rule(KEEP_RESERVE, BLOCK, soc=(BELOW, 31), schedule=NOT_EXPENSIVE),
    rule(T(de='Zu günstig zum Entladen', en='Too cheap to discharge'), BLOCK, price=(BELOW, 1.5), forecast=(BELOW, 25)),
    rule(T(de='Minimum SoC', en='Minimum SoC'), BLOCK, soc=(BELOW, 5)),
    rule(T(de='Schnelladen', en='Fast charging'), BLOCK, fast=ABOVE),
]


def automation(*tasks):
    return {'automation/config': {'tasks': [{'trigger': t, 'action': a, 'delay': 0} for t, a in tasks]}, 'automation/state': lambda api, state: state | {'enabled_triggers': [*state['enabled_triggers'], 3], 'last_run': [0] * len(tasks)}}


def cron(hour, minute, wday=-1):
    return [1, {'mday': -1, 'wday': wday, 'hour': hour, 'minute': minute}]


WORKDAYS = 8

WARP_AUTOMATION = automation(
    (cron(7, 0, WORKDAYS), [3, {'current': 0}]),
    (cron(16, 0, WORKDAYS), [3, {'current': 32000}]),
    ([4, None], [3, {'current': 32000}]),
)

WEM_AUTOMATION = automation(
    (cron(6, 43), [12, {'mode': 2}]),
    ([3, {'topic_filter': '/Control/Test', 'payload': 'Current', 'retain': False, 'use_prefix': False}], [14, {'current': 16000}]),
    ([17, {'drawing_power': False}], [13, {'index': 0, 'closed': True}]),
)

ACTIVE_VEHICLE = {'ev/state': {'active_ev_index': 1, 'name': 'Skoda Elroq', 'mac': '02:19:46:04:09:18', 'soc': 48.6, 'capacity': 59, 'charging_efficiency': 0.92}}
SEEN_VEHICLES = {'ev/seen_macs': [{'mac': '02:19:46:04:09:18', 'seen_at': UPTIME - 102 * 60 * 1000}]}

ISO15118_STATE = {
    'iso15118/state_slac': {
        'state': 16, 'modem_found': True, 'modem_initialization_tries': 1, 'atten_char_indication_tries': 1, 'received_sounds': 10, 'received_aag_lists': 10,
        'attenuation_profile': [round(18 + 4 * data.noise(i, 8) + max(0, i - 40) / 4) for i in range(58)],
        'evse_mac': [2, 66, 35, 0, 0, 24], 'evse_mac_modem': [2, 66, 35, 0, 0, 25], 'pev_mac': [2, 25, 70, 4, 9, 24], 'pev_mac_modem': [2, 25, 70, 4, 9, 25],
    },
    'iso15118/state_iso2': {'state': 6, 'soc': 48},
    'iso15118/state_common': {'state': 1, 'protocol': 'ISO 15118-2:2013', 'supported_protocols': ['ISO 15118-2:2013', 'DIN 70121:2012']},
    'key_store/state': {'device': {'key': True, 'certificate': True}, 'pe': {'key': True, 'certificate': True}},
    'key_store/pe_request_state': {'state': 0, 'not_after': minutes(NOW.replace(year=2046))},
    **SEEN_VEHICLES,
}


def grid_meter(config, power):
    """Additional meter of a charger"""
    values = {
        data.POWER: power, data.ENERGY_IMPORT: 12303.596, data.ENERGY_EXPORT: 831.2, 1: 229.3, 2: 230.4, 3: 229.7,
        **dict.fromkeys(data.PHASE_POWER, power / 3),
        **dict.fromkeys(data.CURRENT, abs(power) / 3 / 230),
        **dict.fromkeys(data.CURRENT_DIFF, power / 3 / 230),
    }
    return {'meters/2/config': config, 'meters/2/value_ids': list(values), 'meters/2/values': list(values.values())}


SUN_SPEC_METER = [5, {
    'display_name': 'KOSTAL Smart Energy Meter', 'location': 4, 'excluded': False, 'host': '192.168.178.243', 'port': 502, 'device_address': 1, 'manufacturer_name': 'KOSTAL',
    'model_name': 'KOSTAL Smart Energy Meter', 'serial_number': '77529340', 'model_id': 203, 'model_instance': 0, 'dc_port_type': 65535,
}]
API_METER = [4, {'display_name': GRID_METER_NAME, 'location': 4, 'excluded': False, 'value_ids': [data.POWER]}]
PV_EXCESS = {**grid_meter(API_METER, -3200), 'power_manager/config': {'excess_charging_enable': True, 'default_mode': 2, 'meter_slot_grid_power': 2}}
DYNAMIC_LOAD = {**grid_meter(SUN_SPEC_METER, 13680), 'power_manager/dynamic_load_config': {'enabled': True, 'meter_slot_grid_currents': 2, 'current_limit': 63000, 'largest_consumer_current': 25000}}

ADD_API_METER = [click_add, select(T(de='Klasse', en='Class'), '4'), fill(DISPLAY_NAME, GRID_METER_NAME)]
ADD_API_METER_VALUE = [click_add] + [lambda p, i=i, value=value: p.scope().locator('select:visible').nth(i).select_option(value) for i, value in enumerate(['power', 'active', 'l_sum', 'im_ex_diff', 'now'])]


def scan_wifi(p):
    p.page.locator('.tab-pane.active .input-group button:visible').first.click()
    p.push('wifi/scan_results', [
        {'ssid': T(de='Heimnetz', en='Home network'), 'bssid': '02:EC:DA:AA:37:8B', 'rssi': -48, 'channel': 6, 'encryption': 3},
        {'ssid': T(de='Gastnetz', en='Guest network'), 'bssid': '02:EC:DA:AA:37:8C', 'rssi': -51, 'channel': 6, 'encryption': 0},
        {'ssid': T(de='Nachbar', en='Neighbour'), 'bssid': '02:E3:27:49:D0:D4', 'rssi': -74, 'channel': 1, 'encryption': 3},
        {'ssid': 'WLAN-KA8D', 'bssid': '02:90:0A:AA:DA:1E', 'rssi': -86, 'channel': 11, 'encryption': 4},
    ])


def scan_sun_spec(p):
    click_add(p)
    select(T(de='Klasse', en='Class'), '5')(p)
    fill(T(de='Hostname oder IP-Adresse', en='Hostname or IP address'), '192.168.178.243')(p)
    with p.page.expect_request('**/sun_spec/scan_start') as request:
        p.scope().locator('button', has_text=p.text(T(de='Suche starten', en='Start search'))).click()
    cookie = {'cookie': request.value.post_data_json['cookie']}
    p.push('sun_spec/scan_log', cookie | {'message': '\n'.join([
        'Using device address 1', 'Reading SunSpec ID (address: 40000)', 'SunSpec ID found', 'Reading Common Model header (address: 40002)', 'Common Model found (block-length: 66)',
        'Reading Common Model block (address: 40002)', '  Manufacturer: KOSTAL', '  Model Name: KOSTAL Smart Energy Meter', '  Version: 2.8.0', '  Serial Number: 77529340',
        'Reading Model header (address: 40070)', 'Meter Wye Three Phase Integer Model found (model-id/instance: 203/0, block-length: 105)', 'Reading Model header (address: 40177)',
        'End Model found (block-length: 0)', 'Scan finished', '',
    ])})
    p.push('sun_spec/scan_result', cookie | {'manufacturer_name': 'KOSTAL', 'model_name': 'KOSTAL Smart Energy Meter', 'serial_number': '77529340', 'device_address': 1, 'model_id': 203, 'model_instance': 0})
    p.push('sun_spec/scan_progress', cookie | {'progress': 100})
    p.push('sun_spec/scan_done', cookie)
    p.page.wait_for_timeout(1000)


FOUND_CHARGERS = [
    {'hostname': f'warp4-{uid}', 'ip': f'192.168.178.{ip}', 'display_name': name, 'error': error}
    for uid, ip, name, error in [('2aBd', 80, T(de='Wallbox links', en='Left charger'), 0), ('2aBe', 81, T(de='Wallbox rechts', en='Right charger'), 0), ('2aBf', 82, T(de='Wallbox Carport', en='Carport charger'), 2)]
]

EEBUS_PEERS = [
    {'ip': 'ksem-77529340.local', 'port': 16369, 'trusted': True, 'dns_name': 'ksem-77529340.local', 'id': 'KSEM', 'wss_path': '/ship/', 'ski': 'db2ef0ee46ee4ab757fd216904c69f3040f4aee9', 'autoregister': False,
     'model_brand': 'KOSTAL Solar Electric GmbH', 'model_model': 'KSEM-G2', 'model_type': 'EnergyManagementSystem', 'state': 3, 'persistent': True},
    {'ip': '192.168.178.90', 'port': 4815, 'trusted': False, 'dns_name': 'steuerbox.local', 'id': 'CLS', 'wss_path': '/ship/', 'ski': '5c18896d022e001ab5a5e5eaaf1a6c73105e0a4f', 'autoregister': False,
     'model_brand': 'DemoBrand', 'model_model': T(de='Steuerbox', en='Control box'), 'model_type': 'GridGuard', 'state': 1, 'persistent': False},
]
EEBUS = {
    'eebus/config': {'enable': True, 'peers': [{k: v for k, v in EEBUS_PEERS[0].items() if k not in ('state', 'persistent')}]},
    'eebus/state': {'ski': '02f8de68ec748425590fae7da579e6917cc9afc9', 'discovery_state': 2, 'peers': EEBUS_PEERS},
}

AUTHORIZATION = {'evse/user_enabled': {'enabled': True}, 'evse/slots': data.merge_slots({6: {'active': True, 'max_current': 32000}})}
WIFI_CONNECTED = {'connection_state': 3, 'connection_start': 5000, 'sta_ip': '192.168.178.31', 'sta_subnet': '255.255.255.0', 'sta_rssi': -48, 'sta_bssid': '02:EC:DA:AA:37:8B'}

SCREENSHOTS = [
    Screenshot('status/charger', WARP4, 'status', max_height=1560),
    Screenshot('status/load_manager', MANAGER, 'status', section=T(de='Lastmanager', en='Charge Manager')),
    Screenshot('status/charge_plan', MANAGER, 'status', label=T(de='Eco-Ladeplan', en='Eco charge plan')),
    Screenshot('status/managed_chargers', MANAGER, 'status', label=T(de='Kontrollierte Wallboxen', en='Managed chargers')),
    Screenshot('status/energy_manager', WEM2, 'status', max_height=1700),

    Screenshot('wallbox/settings', WARP4, 'evse_settings'),
    Screenshot('wallbox/charge_status', WARP4, 'evse'),
    Screenshot('wallbox/charge_status_limits', WARP4, 'evse', section=T(de='Ladestromgrenzen', en='Charging current limits'), sections=3),
    Screenshot('wallbox/charge_tracker', WARP4, 'charge_tracker', max_height=1400),
    Screenshot('wallbox/charge_tracker_download', WARP4, 'charge_tracker', section=T(de='Ladelog herunterladen', en='Download charge-log'),
               steps=[fill(T(de='PDF-Briefkopf', en='PDF letterhead'), 'Tinkerforge GmbH\nHelleforthstraße 22-28\n33758 Schloß Holte-Stukenbrock\nDeutschland\n\nFahrzeug GT-TF-62')]),
    Screenshot('wallbox/charge_tracker_records', WARP4, 'charge_tracker', live={'charge_tracker/last_charges': WARP4.live['charge_tracker/last_charges'][-6:]},
               section=T(de='Aufgezeichnete Ladevorgänge', en='Tracked charges')),
    Screenshot('wallbox/automation', WARP4, 'automation', live=WARP_AUTOMATION),
    Screenshot('wallbox/automation_rule', WARP4, 'automation', live=WARP_AUTOMATION, steps=[edit_row(2)], dialog=True),
    Screenshot('wallbox/iso15118', WARP4, 'iso15118', live=ISO15118_STATE, max_height=1300),
    Screenshot('wallbox/iso15118_status', WARP4, 'iso15118', live=ISO15118_STATE, section='ISO 15118'),
    Screenshot('wallbox/iso15118_details', WARP4, 'iso15118', live=ISO15118_STATE, section='Signal Level Attenuation Characterisation (SLAC)', steps=[click('button:text-matches("^(Anzeigen|Show)$")')]),
    Screenshot('wallbox/iso15118_settings', WARP4, 'iso15118', live=ISO15118_STATE, section=SETTINGS),

    Screenshot('energy_manager/display', WEM2, 'front_panel', max_height=1300, live={'front_panel/config': {'enable': True, 'tiles': [[5, 0], [4, 0], [7, None], [3, 0], [3, 1], [3, 2]]}}),
    Screenshot('energy_manager/energy_analysis_day', WEM2, 'em_energy_analysis'),
    Screenshot('energy_manager/energy_analysis_month', WEM2, 'em_energy_analysis', steps=[lambda p: p.scope().locator('select:visible').first.select_option('daily'), wait(1500)]),
    Screenshot('energy_manager/automation', WEM2, 'automation', live=WEM_AUTOMATION),
    Screenshot('energy_manager/automation_rule', WEM2, 'automation', live=WEM_AUTOMATION, steps=[edit_row(0)], dialog=True),
    Screenshot('energy_manager/sd_card', WEM2, 'em_sdcard', live={'energy_manager/sdcard_state': {'manufacturer_id': 3, 'product_name': 'SA08G', 'product_rev': 128, 'sector_count': 15523840}}),
    Screenshot('energy_manager/debug', WEM2, 'em_debug', max_height=1300, live={'energy_manager/low_level_state': {'input_voltage': 12008}}),

    Screenshot('energy_management/meters', WEM2, 'meters'),
    Screenshot('energy_management/meters_add', WARP4, 'meters', steps=[mark(lambda p: p.page.locator('.tab-pane.active').locator(ADD_BUTTON).last)]),
    Screenshot('energy_management/meters_add_api', WARP4, 'meters', steps=[*ADD_API_METER, mark(lambda p: p.scope().locator(ADD_BUTTON).last)], dialog=True),
    Screenshot('energy_management/meters_add_api_value', WARP4, 'meters', steps=[*ADD_API_METER, *ADD_API_METER_VALUE], dialog=True),
    Screenshot('energy_management/meters_add_sun_spec', WARP4, 'meters', steps=[scan_sun_spec], http={'sun_spec/scan_start': b''}, dialog=True),
    Screenshot('energy_management/meters_sun_spec', WARP4, 'meters', live=grid_meter(SUN_SPEC_METER, 13680),
               steps=[click('button:has(.unrotated-chevron) >> nth=2')], http={'meters/history': {'offset': 0, 'samples': [CHARGE_HISTORY, None, data.grid_history(CHARGE_HISTORY), None, None]}}),
    Screenshot('energy_management/battery_control', WEM2, 'batteries'),
    Screenshot('energy_management/battery_control_charge_rule', WEM2, 'batteries', live={'battery_control/rules_charge': [CHEAP_NIGHT]}, section=T(de='Laderegeln', en='Rules for charging')),
    Screenshot('energy_management/battery_control_discharge_rule', WEM2, 'batteries', live={'battery_control/rules_discharge': [rule(KEEP_RESERVE, BLOCK, soc=(BELOW, 31), schedule=NOT_EXPENSIVE)]}, section=T(de='Entladeregeln', en='Rules for discharging')),
    Screenshot('energy_management/battery_control_example', WEM2, 'batteries', live={'battery_control/rules_charge': CHARGE_RULES, 'battery_control/rules_discharge': DISCHARGE_RULES, 'battery_control/state': {'active_charge_rule': 3}},
               section=T(de='Laderegeln', en='Rules for charging'), sections=2),
    Screenshot('energy_management/heating', WEM2, 'heating', section=SETTINGS),
    Screenshot('energy_management/heating_extended', WEM2, 'heating', section=T(de='Erweiterter Betrieb', en='Extended operation')),
    Screenshot('energy_management/heating_blocking', WEM2, 'heating', section=T(de='Blockierender Betrieb', en='Blocking operation')),
    Screenshot('energy_management/heating_curve', WEM2, 'heating', live={'heating/config': {'enable_heating_curve': True}}, section=T(de='Temperatur-Heizkurve', en='Temperature heating curve')),
    Screenshot('energy_management/heating_status', WEM2, 'heating', section=T(de='Heizung', en='Heating')),
    Screenshot('energy_management/chargers', MANAGER, 'charge_manager_chargers'),
    Screenshot('energy_management/chargers_add', MANAGER, 'charge_manager_chargers', steps=[click_add, push('charge_manager/scan_result', FOUND_CHARGERS), wait(500)], http={'charge_manager/scan': b''}, dialog=True),
    Screenshot('energy_management/chargers_external_control', WARP4, 'charge_manager_chargers', live={'charge_manager/config': {'enable_charge_manager': False}}, section=T(de='Wallboxen', en='Chargers')),
    Screenshot('energy_management/pv_excess_charging', MANAGER, 'pv_excess_settings', live=PV_EXCESS),
    Screenshot('energy_management/pv_excess_charging_meter', MANAGER, 'pv_excess_settings', live=PV_EXCESS,
               steps=[mark(lambda p: p.field(T(de='Stromzähler', en='Power meter')).locator('select'))]),
    Screenshot('energy_management/load_management', MANAGER, 'charge_manager_settings', live=DYNAMIC_LOAD),
    Screenshot('energy_management/load_management_dynamic', MANAGER, 'charge_manager_settings', live=DYNAMIC_LOAD,
               section=T(de='Dynamisches Lastmanagement', en='Dynamic load management')),
    Screenshot('energy_management/load_management_expert', MANAGER, 'charge_manager_settings', steps=[click('button:text-matches("^(Anzeigen|Show)$")')], max_height=1300),
    Screenshot('energy_management/day_ahead_prices', WEM2, 'day_ahead_prices', live={'day_ahead_prices/config': {'enable_calendar': True}, 'day_ahead_prices/calendar': {'prices': [p * 100 for p in data.price_calendar()]}}, section=SETTINGS, sections=2),
    Screenshot('energy_management/day_ahead_prices_chart', WEM2, 'day_ahead_prices', live={
        'day_ahead_prices/config': {'enable_calendar': True, 'grid_costs_and_taxes': 8500}, 'day_ahead_prices/calendar': {'prices': [p * 100 for p in data.price_calendar()]},
        'day_ahead_prices/prices': data.day_ahead_prices(data.price_calendar()), 'day_ahead_prices/state': {'current_price': data.current_price(data.price_calendar())},
    }, section=T(de='Dynamischer Strompreis', en='Dynamic Tariff')),
    Screenshot('energy_management/solar_forecast', WEM2, 'solar_forecast', section=SETTINGS, sections=2),
    Screenshot('energy_management/solar_forecast_plane', WEM2, 'solar_forecast', steps=[edit_row(1)], dialog=True),
    Screenshot('energy_management/solar_forecast_status', WEM2, 'solar_forecast', section=T(de='PV-Ertragsprognose', en='Solar Forecast')),
    Screenshot('energy_management/temperatures', WEM2, 'temperatures'),
    Screenshot('energy_management/eco_mode', MANAGER, 'eco', live={
        'eco/config': {'enable': True, 'park_time': True, 'park_time_duration': 8, 'charge_below': True, 'charge_below_threshold': 0, 'block_above': True, 'block_above_threshold': 50, 'yield_forecast': True, 'yield_forecast_threshold': 20},
    }),
    Screenshot('energy_management/p14a_enwg', WARP4, 'p14a_enwg', live={'p14a_enwg/config': {'enable': True}}),
    Screenshot('energy_management/p9_eeg', WEM2, 'p9_eeg', live={'p9_eeg/config': {'enable': True, 'inverter_power_w': 10000, 'relays': [30, 0]}, 'eebus/config': {'enable': True}}),
    Screenshot('energy_management/ove_r37', WARP4, 'ove_r37', live={'system/country_config': {'country': 2}, 'ove_r37/config': {'enabled': True}, 'ove_r37/state': {'state': 1, 'flags': 31}}),

    Screenshot('network/settings', WARP4, 'network'),
    Screenshot('network/wifi', WARP4, 'wifi_sta', live={'wifi/sta_config': {'enable_sta': True, 'ssid': T(de='Heimnetz', en='Home network'), 'bssid': [2, 236, 218, 170, 55, 139], 'passphrase': None}, 'wifi/state': WIFI_CONNECTED}),
    Screenshot('network/wifi_search', WARP4, 'wifi_sta', steps=[scan_wifi], http={'wifi/scan': ''}, max_height=800),
    Screenshot('network/wifi_access_point', WARP4, 'wifi_ap', live={'wifi/ap_config': {'ap_fallback_only': True, 'ssid': 'warp4-2aBc'}, 'wifi/state': {'ap_state': 2}}),
    Screenshot('network/lan', WARP4, 'ethernet'),
    Screenshot('network/lan_static', WARP4, 'ethernet', live={'ethernet/config': {'ip': '192.168.178.30', 'gateway': '192.168.178.1', 'subnet': '255.255.255.0', 'dns': '192.168.178.1'}}),
    Screenshot('network/wireguard', WARP4, 'wireguard', max_height=1400),

    Screenshot('interfaces/mqtt', WARP4, 'mqtt', live={'mqtt/config': {'enable_mqtt': True, 'broker_host': '192.168.178.142', 'global_topic_prefix': 'warp4/2aBc', 'client_name': 'warp4-2aBc'}, 'mqtt/state': {'connection_state': 2, 'connection_start': 5000}}),
    Screenshot('interfaces/modbus_tcp', WARP4, 'modbus_tcp', live={'modbus_tcp/config': {'enable': True}, 'evse/slots': data.merge_slots({9: {'active': True, 'max_current': 32000}, 10: {'active': True, 'max_current': 32000}})}),
    Screenshot('interfaces/ocpp', WARP4, 'ocpp', live={'ocpp/config': {'enable': True, 'url': 'wss://ocpp.example.com/', 'identity': 'warp4-2aBc', 'enable_auth': True, 'pass': None}, 'ocpp/state': {'charge_point_state': 2, 'connected': True}}),
    Screenshot('interfaces/eebus', WARP4, 'eebus', live=EEBUS),
    Screenshot('interfaces/eebus_add', WARP4, 'eebus', live=EEBUS, steps=[click_add], dialog=True),

    Screenshot('users/overview', WARP4, 'users', live=AUTHORIZATION),
    Screenshot('users/add', WARP4, 'users', live=AUTHORIZATION, dialog=True,
               steps=[click_add, fill(T(de='Benutzername', en='Username'), 'clara'), fill(DISPLAY_NAME, 'Clara'), fill(T(de='Maximaler Ladestrom', en='Maximum charge current'), '16')]),
    Screenshot('users/edit', WARP4, 'users', live=AUTHORIZATION, steps=[edit_row(0)], dialog=True),
    Screenshot('users/add_tag', WARP4, 'users', live=AUTHORIZATION | {'nfc/seen_tags_at': data.merge_first([{'tag_type': 2, 'tag_id': '04:5A:C1:7E:2B:60:80', 'seen_at': UPTIME - 24 * 1000}])}, steps=[edit_row(0), click_add_in(T(de='NFC-Tags', en='NFC tags'))], dialog=True),
    Screenshot('users/add_vehicle', WARP4, 'users', live=AUTHORIZATION, steps=[edit_row(0), click_add_in(T(de='Fahrzeuge', en='Vehicles'))], dialog=True),
    Screenshot('users/vehicles', WARP4, 'ev', live=ACTIVE_VEHICLE | SEEN_VEHICLES),
    Screenshot('users/vehicles_add', WARP4, 'ev', live={'ev/seen_macs': [{'mac': '02:7D:FA:0B:5C:2E', 'seen_at': UPTIME - 2 * 60 * 1000}]}, steps=[click_add], dialog=True),

    Screenshot('system/settings', WARP4, 'system'),
    Screenshot('system/certificates', WARP4, 'certs', steps=[click_add], dialog=True),
    Screenshot('system/remote_access', WARP4, 'remote_access', live={'remote_access/config': {'enable': True, 'users': [{'id': 1, 'email': 'anna@example.com', 'uuid': '3f0e7c4c-0d5e-4c1b-9d0a-5a2f6f0c8b11', 'public_key': ''}]}, 'remote_access/state': data.merge_first([{'state': 2, 'user': 0, 'connection': 0, 'last_state_change': 0}])}),
    Screenshot('system/time', WARP4, 'time'),
    Screenshot('system/event_log', WARP4, 'event_log', http={'event_log': data.event_log(WARP4_VERSION, ago(days=3))}),
    Screenshot('system/firmware_update', WARP4, 'firmware_update', live={
        'info/features': lambda api, features: features + ['firmware_update'],
        'firmware_update/state': {'publisher': 'Tinkerforge GmbH', 'check_timestamp': int(ago(hours=5).timestamp()), 'check_state': 0, 'update_version': '', 'app0_version': WARP4_VERSION},
    }),
]
