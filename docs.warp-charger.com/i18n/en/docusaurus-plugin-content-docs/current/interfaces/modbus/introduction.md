---
sidebar_position: 1
---

# Introduction

The Modbus protocol is a communication protocol that exists in
various variants.

The WARP Charger supports [Modbus/TCP](https://de.wikipedia.org/wiki/Modbus)
and acts as a Modbus server. Modbus is disabled by default.
Under the menu item `Interfaces` -> `Modbus/TCP`, Modbus can be activated and
configured.

<Screenshot id="interfaces/modbus_tcp" alt="Modbus/TCP settings" />

The following access modes are available:

 * `Disabled`
 * `Read access only (error on writes)`
 * `Read access only (ignore writes)`
 * `Read/write access`

Additionally, the Modbus/TCP port can be set and a register table
can be selected:

 * `WARP Charger`
 * `Open Modbus Charge Control Interface (OMCCI); Bender CC613 compatible`
 * `Keba P30 C-series compatible`
 * `SunSpec (charger's energy meter as model 213)`

Currently, the [WARP Charger register table](/interfaces/modbus/registertable.mdx) as well as
the register tables of `Bender CC613` and the `Keba C-Series` are supported.

If one of the third-party register tables is selected, the WARP Charger simulates the
corresponding register assignments of Bender and Keba. This allows a WARP
Charger to be integrated into a home automation system or energy manager, etc.
if they have support for one of the two third-party register tables.
