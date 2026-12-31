---
sidebar_position: 2
---

# Charge Status

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4']} />


<Screenshot id="wallbox/charge_status" alt="Charge status" />

The charge status subpage provides information about the state of the
charge controller (EVSE) and its hardware configuration.
Problems with charging can be diagnosed using the
information on this page.

If the internally installed DC residual current protection has triggered,
it can be reset here.


## Charging Current Limits

This section displays the current charging current limits. All limits that
are currently active are included in the decision of whether a charging process is allowed and in the calculation of the maximum
charging current: A charging process is only allowed if all active charging current limits do not block.
The allowed charging current is then the minimum of all active
limits.

The following limits can be part of the calculation:

 * **Supply cable**: Maximum current of the supply line to the WARP3 Charger. This is configured via the switches on the charge controller.

 * **Type 2 charging cable**: Maximum current of the Type 2 charging cable.

 * **Shutdown input**: Blocks or releases the charging process, depending on the configuration of the shutdown input.

 * **Configurable input**: Analogous to the shutdown input, can block, limit, or release depending on configuration.

 * **Manual charge release**: Can block or release through autostart setting or pressing the button.

 * **Configuration**: Set through the **Configured charging current** input field on the status page. Setting the maximum value completely removes the charging current limit.

 * **User/NFC**: Blocks until a user releases the charging process with an NFC tag, if the charge release is enabled. Afterwards, the charging current limit assigned to this user is entered.

 * **Charge manager**: Controlled by the charge manager or PV excess charging, if enabled.

 * **External control**: Controlled by an external controller via the API, for example EVCC.

 * **Modbus TCP current**: Restriction of charging current when Modbus TCP interface is enabled.

 * **Modbus TCP clearance**: Release/blocking of charging process when Modbus TCP interface is enabled.

<Screenshot id="wallbox/charge_status_limits" alt="Charging current limits and hardware configuration" />

 * **OCPP**: Release/blocking of charging process when OCPP interface is enabled.

 * **Energy/Time limit**: Limitation by configured energy or time limits.

 * **Meter monitoring**: Blocked when meter monitoring is enabled and no communication with the energy meter is possible.

 * **Automation**: Limitation by a rule configured on the automation subpage.

 * **EEBUS**: Limitation of the charging current via EEBUS.

 * **§14a EnWG**: Limitation of the charging power according to §14a EnWG.

 * **OVE R 37**: Blocks or delays the charging process according to the grid support functions as per [OVE R 37](/webinterface/energy_management/ove_r37.md) (Austria), for example on undervoltage.


The color marking next to a limit has the following meaning:

 * **Gray**: This charging current limit is not active. It cannot block the charging process and is not included in the calculation of the allowed charging current.
 * **Green**: This charging current limit is active, but does not currently restrict the allowed charging current.
 * **Blue**: This charging current limit is active and specifies a charging current limit. However, other active limits restrict the charging current more.
 * **Yellow**: This charging current limit is active, does not block the charging process, but specifies the currently strongest limitation of the charging current.
 * **Red**: This charging current limit is active and blocks the charging process.


## Hardware Configuration

Under the heading Hardware Configuration, information about the installed hardware is listed.

## EVSE Protocol

In case of charging aborts, an EVSE protocol can help determine the cause of an error. An
EVSE protocol can be recorded as follows:
 1. Start the EVSE protocol in the browser (***Start***), keep browser window open.
 2. Connect vehicle to charger and start charging process.
 3. After the error occurs, click ***Stop + Download***. A text file should be downloaded.
 4. Send the text file with a problem description to info@tinkerforge.com.



