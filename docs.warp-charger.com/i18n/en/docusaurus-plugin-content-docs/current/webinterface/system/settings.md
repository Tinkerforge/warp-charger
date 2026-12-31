---
sidebar_position: 1
---

# Settings

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


<Screenshot id="system/settings" alt="System settings" />

This page allows configuring the system language. Alternatively, the [WARP Charger](@current-charger/introduction) or [WARP Energy Manager](@current-wem/introduction) can
determine the system language based on the browser language.

The **Country** setting selects the country the device is installed in. This enables country-specific features and regulations. If **Austria** is selected, the [OVE R 37](/webinterface/energy_management/ove_r37.md) page appears under `Energy Management` on the WARP4 Charger.

The **Color scheme** setting allows customizing the appearance of the web interface. A light and a dark color scheme are available, as well as the option to follow the browser's color scheme.

:::note

Resetting to factory defaults will erase all configurations.

:::

After resetting, the web interface will start again and open the access point with the SSID and passphrase
noted on the sticker. The device can now be configured again as in the tutorial [First Steps](/tutorials/first_steps.md).
