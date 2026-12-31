---
sidebar_position: 1
---

# Settings

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4']} />


Various settings of the charge controller can be modified on this page:

<Screenshot id="wallbox/settings" alt="Charger settings" />

## Manual Charge Release

When manual charge release is enabled, a charging process is never started automatically.
Each charging process must be started via the web interface, the API, or (depending on the button configuration)
the button. Manual charge release blocks in addition to any other active
charging current limits. This means that it does not need to be enabled if charging processes are controlled,
for example, with the charge release via NFC tag, or control via OCPP.


## Status LED Control

Allows control of the front LED with an external controller or via
the API, e.g. for external NFC authorization.

## Boost Mode

The charging electronics of some vehicles interpret a charging current prescribed by the WARP Charger too low.
Boost mode attempts to compensate for this effect by communicating a slightly higher charging current.


## Meter Monitoring

An energy meter is installed in the WARP Charger Pro. When this option is enabled, a charging process is interrupted
or not released if the energy meter or communication with it appears to be faulty. When
meter monitoring is enabled, it is thus ensured that the charged energy is recorded for every logged charging process.


## Time Limit

Sets a general time limit for charging processes. After the limit expires, a vehicle must be disconnected to enable another charging process. The time limit can be overridden for the
next or current charging process on the status page.

## Energy Limit

Sets a general energy limit for charging processes on the WARP Charger Pro. This function
is configured analogously to the time limit.

## Button Configuration

This configures the function of the button on the front of the WARP Charger. In semi-public spaces,
for example, it may be useful to prohibit stopping charging via button.

If the button configuration is set to "Request charge mode", the button can be used to switch the charge mode of the charger.
The colors and blink codes vary between charger versions and configured modes.


:::note

For a WARP3/WARP4 Charger with configured Eco mode without a configured PV mode, the "?" provides the following descriptive text:

On the first button press, the current charge mode is displayed. Further presses within 10 seconds switch the charge mode for the next or current charging process.
 * Red: Off
 * Green: Eco
 * Yellow: Eco + Min
 * Cyan: Fast

:::


## Shutdown Input

For example, a ripple control receiver can be connected to the shutdown input. Here you can set how to react to changes
at the shutdown input: "Not configured" (default), "Shut down on open" or "Shut down on close".

To limit the power to 4200 W according to §14a EnWG, the shutdown input is not configured here but on the
[§14a EnWG](/webinterface/energy_management/p14a_enwg.md) page (signal source "Charger shutdown input").
The setting here then stays at "Not configured". An older setting that limits to 4200 W is automatically moved to the
§14a EnWG page by a firmware update. See also
[Controllable Consumption Device according to §14a EnWG](/tutorials/verbrauchseinrichtung.md).


## Vehicle Wakeup

The charging electronics of some vehicles enter a power-saving mode if a
charging process is not started within a certain time. The vehicle wakeup attempts to automatically
wake such charging electronics if the vehicle does not respond within 30 seconds when
power is available. This is implemented by briefly disconnecting the control pilot or CP signal.


## Automatic Phase Switch

:::note

This function only affects charge management, as unused phases can be detected and released for other chargers
(phase-optimized charge management).

:::

This option is only available for the WARP3/WARP4 Charger Pro. If
the option is enabled, during an ongoing charging process the internal energy meter determines whether the
vehicle is only charging single-phase. If this is the case, the charger automatically switches to single-phase charging.


## Supply

Here you configure whether the charger is connected three-phase or
single-phase. If the charger is only connected single-phase and configured as such here,
the second contactor for phases L2 and L3 is never switched, and the charging power limitation
according to §14a EnWG is calculated accordingly.
