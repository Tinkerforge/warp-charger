---
sidebar_position: 5
---

# Debug

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wem1', 'wem2']} />


<Screenshot id="energy_manager/debug" alt="Debug page of the Energy Manager" />

An Energy Manager protocol can be created on the debug page. This is helpful for diagnosing any problems
with energy distribution. To create a protocol, simply click **Start**.
The Energy Manager then begins to record all states at high frequency. With **Stop + Download**,
the recording can be stopped and the created protocol downloaded.

Under **Internal state** and **Hardware state**,
internal states of the Energy Manager are displayed, which can be helpful for troubleshooting.
