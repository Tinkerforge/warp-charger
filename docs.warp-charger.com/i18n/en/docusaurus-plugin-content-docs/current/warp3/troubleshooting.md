---
sidebar_position: 5
---

# Troubleshooting

Error states are indicated by the charger through the LED in the front button in red. For the WARP3 Charger Smart and WARP3 Charger Pro variants, the web interface or the [Charge Status page](/webinterface/wallbox/charge_status.md) provides more information.

## Error Diagnosis

### LED is off

There are various possible causes for this error state:

 * The LED turns off after about 15 minutes of inactivity. Pressing the button or connecting an electric vehicle wakes the charger again and the LED should light up permanently in blue again.
 * The charger is not powered. Possible causes: power outage, fuse or residual current device has tripped.
 * The internal charge controller is without power. The charger has an internal fine fuse, which may be defective.
 * The internal connection cable to the cover was not plugged in correctly (e.g., rotated 180° at the button).

### LED flashes very quickly in magenta

After switching on the power supply, the charger calibrates the DC fault current detection. After three seconds, the calibration should be complete and the LED should light up permanently in blue (ready for operation).

### LED flashes twice red at intervals, web interface shows switch error

The charger was not installed correctly. The switch setting of the charge controller is still at factory state.

### LED flashes three times red at intervals, web interface shows DC error

A DC fault current was detected. The error can be reset either via the charger's website or by briefly disconnecting the charger's power supply.

### LED flashes four times red at intervals, web interface shows contactor error or PE error

There are two different error states for this blink code with different possible causes:

Contactor error:

 * One of the contactors does not switch on correctly
 * One of the contactors does not switch off correctly,
 * "The contactor is stuck"

The charger's web interface provides more information about which contactor is affected.

PE error:

 * Phase L1 without voltage (possibly L1/N reversed)
 * Grounding fault of the charger (possibly PE not correctly connected)

### LED flashes five times red at intervals, web interface shows communication error

There is a communication error with the electric vehicle. If this occurs for the first time, disconnect the charging cable from the vehicle, wait 10 seconds and reconnect the charging cable to the vehicle (restart charging process).
If the problem persists, there may be various reasons:

 * There is a fault with the charging cable (short circuit, dirty / moist contacts, etc.). The charger must then be taken out of operation immediately and repaired.
 * There is a technical defect in the vehicle.
 * There is a technical defect in the charger (charge controller defective, etc.).
 * The vehicle requests IEC 61851-1 status "D - Charging with ventilation". This mode is not supported by the charger.
 * The vehicle transmits IEC 61851-1 status E or F. In both cases, this is an error detected by the vehicle.

### The charger is not reachable via LAN / WiFi, but the LED is blue

In this case, check whether the charger has possibly gone into access point fallback. As in factory state, the charger then opens its own WiFi.
If the access data has not been changed, it corresponds to the factory settings and can be found on the sticker on the back of the manual.

## Recovery Mode

If the charger neither opens its access point nor can the web interface be accessed via a configured network, the recovery mode can be used to reset all network configuration and disable the web interface login. The recovery mode is started as follows:

 1. Power off the charger
 2. Hold down the button in the cover
 3. Restore power to the charger (possibly with a second person).
 4. Hold the button for approximately 20 seconds (at least 10, but maximum 30).

The charger's LED then shows the start of the recovery mode by blinking yellow thrice and red once.
It should then be possible to access the charger again via the access point.

If the charger is still not reachable, repeating this process will remove all configuration, but keep tracked charges. Repeating the process a second time will trigger a factory reset.

The charger must be powered off again within 40 seconds after the button was last released. The charger's LED blinks yellow thrice and red twice on the second start of the recovery mode. The LED blinks yellow thrice and red thrice on the third start of the recovery mode.

## Factory Reset

If the web interface does not function correctly or the configuration is defective, all settings can be reset to factory state on the Firmware Update page.

**Note** Factory reset will lose all configurations, created users, learned NFC tags and recorded charging processes.
After reset, the web interface restarts and opens the access point with the SSID and passphrase noted on the sticker. The charger can now be configured again.

To prevent recorded charging processes from being lost, alternatively only the configuration can be reset. Created users (but not the user history of the charge tracker) and NFC tags are still deleted.
If a network connection can be established but the web interface itself no longer works, an attempt can be made to open the recovery page. If a connection exists via the charger's access point, the recovery page can be
accessed at http://10.0.0.1/recovery. With an existing connection to a network, the page can be reached at http://configured_hostname/recovery, e.g., http://warp3-ABC/recovery. On the recovery page, the charger can be
restarted or reset to factory state (Factory Reset), and firmware updates can be installed, debug reports downloaded, and the HTTP API used.

## Solving Charging Problems

If charging interruptions occur, this can have various causes. Possible causes can be faulty installation of the charger or a technical defect of the charger or vehicle. The following points should be checked:

 * **Type 2 plug seating:** A Type 2 plug that is not fully inserted can cause a vehicle not to charge or only to charge in an emergency charging mode with minimal power. An indication of this can be that the vehicle does not correctly lock the Type 2 plug.
 * **Inspection of all components:** All components should be checked for damage and moisture.
 * **Charger web interface:** Only available for Smart and Pro variants. The status page indicates the charge status, the allowed charging current and the reason for any limitations from the charger's perspective. More detailed information is provided on the Charge Status page. An EVSE protocol can also be generated here,
which records all values of the charging process.
 * **Measurement by a qualified electrician:** Electrical problems can be diagnosed by a qualified electrician. They can check whether all conductors are correctly connected.

## Charge Management Errors

When using charge management, two types of errors can occur: charger errors that only affect a specific charger, and management errors where charging is stopped at all managed chargers.
Charger errors must be resolved at the corresponding charger. The [Charge Status](/webinterface/wallbox/charge_status.md) of the respective charger provides help here.

The following explains the diagnosis of management errors:

 * **Communication error / Charger unreachable**: A charger cannot be reliably reached. There may be a connection problem. In this case, check the network connection or network cable and the IP configuration of the charger.
 * **Firmware incompatible:** Charge management requires compatible firmware on all participating chargers. The current firmware versions should be compatible with each other, even when WARP Chargers of different generations are used in a charge management network.
 * **Charge management disabled:** The charge management mode is set to "Disabled" on one of the chargers to be controlled. This means no control by the charge manager is possible. The charge management mode can be changed on the Chargers page.
 * **Charge controller unreachable:** The charge controller of a charger cannot be reached, but the charger itself can. In this case, the event log of the affected charger should be checked.
 * **Charge controller does not react:** The charge controller of a charger does not respond to current allocations. In this case, the event log of the affected charger should be checked.

## Spare Parts

Spare parts for the WARP3 Charger [are available in our shop](https://shop.warp-charger.com/en/spare-parts/warp3-spare-parts.html):

| Article number | Component |
|-|-|
| WARP-CON-2P-63A | Contactor 2-pole, DIN rail, 63 A (2x) |
| WARP3-METER-3PH-MID | Eltako DSZ15DZMOD-3x80A bidirectional three-phase meter, 3 phases, RS485, MID-certified |
| WARP-T2-5M-16A | Type 2 plug with 5 m cable, 11 kW / 16 A |
| WARP-T2-5M-32A | Type 2 plug with 5 m cable, 22 kW / 32 A |
| WARP-T2-75M-16A | Type 2 plug with 7.5 m cable, 11 kW / 16 A |
| WARP-T2-75M-32A | Type 2 plug with 7.5 m cable, 22 kW / 32 A |
| WARP3-FUSE-2A | Fine fuse 5×20 mm, slow-blow 2 A |
| WARP-NFC-STICKER | NFC sticker |
| WARP3-DC-PROTECT | WARP3 DC residual current protection module (6 mA) |
| WARP3-CASE | WARP3 case with stainless steel front panel |
| WARP3-CASE-PC | WARP3 case with stainless steel front panel DB703, powder-coated |
| WARP3-CABLE-HARNESS | WARP3 cable harness (Basic, Smart, Pro) |
| WARP-DSZ15-CABLE | Connection cable for DSZ15 |
| WARP3-TERMINAL-BLOCKS | WARP3 terminal block assembly |
| WARP2-NFC-CARD | 3× WARP2/3 NFC cards |
| WARP3-PB-LED | Front button with RGB LED, connection cable, mounting material |
| WARP-RES-220 | Resistor 220 Ω (22 kW) |
| WARP-RES-680 | Resistor 680 Ω (11 kW) |
| 117 | WARP ESP32 Ethernet Brick |
| 2177 | EVSE Bricklet 3.5 |
| 286 | NFC Bricklet |
| 6150 | Bricklet cable 15 cm (7p-7p) |
| 6149 | Bricklet cable 6 cm (7p-7p) (2x) |

## Fuse Replacement

The charger is internally protected by a 5×20 mm fine fuse (slow-blow (T), 2 A). Tinkerforge uses fuses of type "ESKA 522.520". The fuse is located on the right in the charger on the charge controller (EVSE) in a green fuse housing.
