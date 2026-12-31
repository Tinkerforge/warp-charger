---
sidebar_position: 4
---

# Charge Management

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />

With charge management, it is possible to distribute an available
total charging current among up to 64 WARP Chargers. In this case,
a WARP Charger or a WARP Energy Manager is configured as the charge manager, which controls the other up to
63 chargers in the cluster and assigns them charging currents.

Without an energy meter at the grid connection, a fixed total current can be distributed,
for example to avoid overloading the grid connection. This total current can be set via the
web interface and the API.

If a meter is present at the grid connection and can be read by the charge manager
(see [compatible devices](/compatible_devices/introduction.md)), dynamic load management can be used,
which ensures that the grid connection is never overloaded by the WARP Chargers, even when other consumers
are switched on or off. Additionally, PV excess charging can then be used.

## How It Works

Chargers controlled by charge management only charge when
charging current has been authorized by the charge manager. If no
charging current has been authorized for a certain time, or the charge manager cannot be reached,
the charger automatically stops the charging process.
The charge manager in turn stops
charging at all managed chargers if a charger no longer
responds or is reached. This ensures that the
available current is not exceeded.

The charge manager distributes the available current as fairly as possible between
chargers that are charging or ready to charge, ensures
that the supply line to the chargers and the grid connection are not overloaded,
uses any available PV excess if present (see [PV Excess Charging](/tutorials/pv_excess_charging.md))
and attempts to minimize switching operations.

## Step 1: Configuration of Externally Controlled Chargers

To use charge management, the charge management mode must first be configured
on all chargers that should be controlled under
`Energy Management` -> `Chargers` to "Externally controlled".
In this mode, a charger only charges when
the charging process is authorized by the charge manager.

<Screenshot id="energy_management/chargers_external_control" alt="Externally controlled charger" />

Nothing more needs to be configured for the externally controlled chargers.

Further information is available in the web interface documentation: [Chargers](/webinterface/energy_management/wallboxes.md)

## Step 2: Charge Manager Configuration

:::info

It is also possible to configure the WARP Energy Manager as a charge manager.
The configuration page can be found there under `Energy Management` -> `Charge Management`
and can be configured in the same way as described here.

:::

On the charger that should control the other chargers (the
charge manager), the charge management mode "Charge manager / PV excess charging" must first be
selected. Additionally, every charger that should be controlled must be
added here under "Managed chargers". When clicking on
"Add charger", all chargers that can be reached
by the charge manager will appear after a few seconds. By clicking on a
found charger, it will be added. Chargers that cannot be
added are grayed out.

The phase rotation of a charger can also be configured here,
if known. The charge manager can make better decisions
when the phase rotation of (some of) the managed chargers is known.
[See here for details](#phase_rotation)

<Screenshot id="energy_management/chargers_add" alt="Adding a charger with the list of found chargers" />

After assigning the chargers, the "Maximum total current" must be configured.
This is typically the load capacity of the common
supply line to the chargers.

<Screenshot id="energy_management/chargers" alt="Settings of the managed chargers" />

:::info
Here the central management can be activated:
Charges of managed chargers are then tracked in the charge manager's charge tracker
and users/NFC tags are validated by the charge manager.
:::

Further information is available in the web interface documentation: [Charge Management](/webinterface/energy_management/loadmanagement.md)

## Step 3: Dynamic Load Management Configuration

To use dynamic load management, an energy meter must first be added
that can measure the phase currents at the grid connection.
This can also be used for PV excess charging if desired,
but dynamic load management can also be used without a PV system.
The section [Energy Meter Configuration](/tutorials/pv_excess_charging.md#add_meter) describes
how to add a meter.

After a meter has been added, dynamic load management can be activated and configured
on the `Energy Management` -> `Charge Management` page.

<Screenshot id="energy_management/load_management_dynamic" alt="Settings of the dynamic load management" />

First, the just configured energy meter must be selected.

Then the **Grid current limit** must be configured.
This is typically the rated value of the circuit breaker.
Dynamic load management ensures that this value is not exceeded.

Finally, the expected **Largest consumer current** must be configured.
This could be, for example, an instantaneous water heater or a heat pump, but at minimum
16 amperes from a Schuko socket. This value represents the largest expected sudden jump in power consumption at the meter that the dynamic load management must be able to compensate for in the short term (in under 30 seconds).

:::info

The chargers controlled by charge management do not need to be taken into account!

:::

## Advanced Charge Management Configurations

Additional settings can be found on the `Energy Management`
-> `Charge Management` page.

Depending on the use case (e.g. PV excess charging on multiple chargers),
the following settings can be helpful. These are *not* needed for simple
charge distribution, e.g. 16 A across two chargers.
The options can be found under "Advanced settings".

<Screenshot id="energy_management/load_management_expert" alt="Advanced settings of the charge management" />

### Current Distribution Log Enabled

When the current distribution log is active, the charge manager adds
detailed outputs to the event log whenever current is redistributed.
This can be used to investigate unexpected behavior of the charge management.

### Watchdog Enabled

The watchdog allows the controlling charger to respond to failures of an
external controller. If the available current is not set via the charger API
at least every 30 seconds and the watchdog is active, the available
current is reset back to the **Default available current**. If the external
controller runs again later, the watchdog is reset.

The watchdog should only be enabled when a custom-programmed
controller should dynamically change the available current for the charger cluster
via the API. For normal charge management operation, the watchdog
is not necessary.

### Maximum Total Current

The maximum available current is the maximum that can be set as available
current via the web interface or the API. Higher currents are
not accepted. If an external controller is used, we recommend
limiting the maximum available current based on the capacity of the
supply lines and the grid connection so that the external controller
can never set currents that are too high.

### Default Available Current

The default available current is the current that the charge management
is allowed to distribute after the controlling charger has been restarted.
The available current can be reset via the API, but after a charger restart,
the default current is initially used. For example, if an external
controller should set the available PV excess current, the default current
can be configured to 0, so that charging only starts when the external
controller has set the available current at least once.

:::info

The default available current cannot be configured if PV excess
charging or dynamic load management are being used.

:::

### Start-up Phase Length and Phase Current Margin

WARP Charger Pro can measure the actual power consumption of the vehicle per phase.
With this information, charge management can distribute current more efficiently:
If, for example, a vehicle's power consumption drops because the battery
is almost full, or a vehicle that can only charge at 16 A is connected to a
22 kW charger, the remaining current can be distributed to other chargers
in the charge management cluster.

To allow a vehicle to request more current, charge management must not limit
a charger exactly to the actual power consumption (the maximum phase current),
but must allow a certain margin so that the vehicle and charge manager can readjust.

For WARP Charger Smart, these settings are not relevant; the charge manager
always assumes for chargers without an energy meter that the allocated
current is completely used by the vehicle.

The **Start-up phase length** indicates how long the actual power consumption
of a vehicle is ignored, i.e. the maximum available current is assigned
to a charger. The start-up phase length should therefore be longer than the
start delay of a connected vehicle, so that it can immediately draw
the preferred current when charging begins.

The **Phase current margin** indicates how much more current than the vehicle's
actual power consumption should be allocated to a charger once the start-up phase
has ended. This margin is necessary so that the vehicle can request more current.

Many vehicles do not charge exactly at the specified charging current, but only
support increments of, for example, 0.5 A. Such a vehicle would therefore only
charge at 6 A with a current specification of 6.23 A and would need to be allocated
more than 6.5 A for it to jump from level 6 A to level 6.5 A. For this vehicle
to be able to request more current, the margin would therefore have to be more than 0.5 A.

### Minimum Charge Current

The minimum charge current is the current that must be available for a charger
in order for it to charge. This current must be at least 6 A.
Certain vehicles, however, only charge efficiently at higher currents. With
a WARP Charger Pro, the power factor can be determined.

We recommend the automatic setting of the minimum charge current, which
depends on the selected vehicle model.

The minimum charge current can also be used to control how many
vehicles can charge simultaneously. The maximum number of simultaneous
charging processes is the available current divided by the minimum charge current.
For example, if the goal is not to charge as many vehicles as possible
slowly but simultaneously, but rather to charge multiple vehicles as quickly
as possible one after another, the minimum charge current can be set to 32 A.

### Phase Rotation {#phase_rotation}

Each managed charger can be assigned a phase rotation.
This indicates how the charger is connected in relation to the grid connection or PV excess meter or to the other chargers. Typically, only positive sequence rotations are used.

A charger that loads grid connection phase L2 when charging single-phase is, for example, connected with phase rotation L231.

If the phase rotation of all or even just some of the managed chargers is known, more vehicles can be charged in parallel and PV and grid connection limits can be better utilized: A charger with unknown phase rotation is treated by charge management, when charging single-phase, as if it were loading all three phases.

### Charge Management Details

[Details on how charge management works can be found here.](/tutorials/charge_management_details.md)
