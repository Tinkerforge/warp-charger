---
sidebar_position: 8
---

# Solar Forecast

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />

If a PV system is available, a solar forecast can be used to improve the [heater control](/webinterface/energy_management/heater.md) (Energy Manager) and the [charging schedule of Eco Mode](/webinterface/energy_management/eco_mode.md).

<Screenshot id="energy_management/solar_forecast" alt="Settings of the solar forecast" />

The source can be set to either **Automatic via forecast service** or **Push via API**. In the automatic variant, the forecast is obtained from [forecast.solar](https://forecast.solar/). In push mode, the forecast data is provided via the API endpoint [solar_forecast/planes/X/forecast_update](/docs/interfaces/mqtt_http/api_reference/solar_forecast).

Up to six PV surfaces with different positions and orientations can be added.

<Screenshot id="energy_management/solar_forecast_plane" alt="Settings of a PV plane" />

For each surface, the following data must be known for a successful solar forecast:

* Latitude,
* Longitude,
* Tilt,
* Azimuth and
* Peak power of the PV surface in kWp.

Additionally, a display name can be assigned to the surface.

## Status

After the solar forecast has been configured and activated, there is an overview of the forecast further down on the page. The forecast is updated approximately every 2 hours and should continuously improve.

<Screenshot id="energy_management/solar_forecast_status" alt="Solar forecast for today and tomorrow" />
