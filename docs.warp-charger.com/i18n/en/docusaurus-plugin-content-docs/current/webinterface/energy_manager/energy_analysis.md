---
sidebar_position: 2
---

# Energy Analysis

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wem1', 'wem2']} />
The [WARP Energy Manager 2.0](/wem2/introduction.md) records
the data of the configured energy meters internally. The recorded values can be
viewed on this page.

At the top right, you can switch from a **daily view** to a **monthly view**.


### Daily View

<Screenshot id="energy_manager/energy_analysis_day" alt="Daily view of the energy analysis" />

In the daily view, the power values of the configured energy meters are displayed for the selected
day. If dynamic tariffs are configured, they are also shown.
The screenshot was recorded around 17:00, so the electricity prices for the day are shown,
but not the future meter values.

Below the graph, an energy analysis of the meter values for the selected day is displayed.

### Monthly View

<Screenshot id="energy_manager/energy_analysis_month" alt="Monthly view of the energy balance" />

In the monthly view, the daily summaries are displayed, as well as the minimum/mean and maximum
of the electricity price, if configured. The screenshot was recorded on 06/17,
so for 06/17 the values for the day so far are displayed. The remaining days of the month are
in the future, so the dynamic tariffs are not yet determined and no energy meter readings are available.

Below the graph, an energy analysis of the meter values for the selected month is displayed.
