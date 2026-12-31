---
sidebar_position: 4
---

# LAN-Verbindung

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


:::note

Es gibt ein Tutorial, welches auch das Einbinden von einem [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) in ein Netzwerk behandelt: [Erste Schritte](/docs/tutorials/first_steps)

:::

<Screenshot id="network/lan_static" alt="LAN-Verbindung mit statischer IP-Konfiguration" />

In den meisten Fällen wird eine LAN-Verbindung automatisch
hergestellt, falls ein Kabel eingesteckt ist (IP-Adresse wird
per DHCP bezogen). Es ist aber auch möglich, eine statische IP-Konfiguration einzutragen, oder, falls gewünscht, die LAN-Verbindung komplett zu deaktivieren.
Bei einer erfolgreichen Verbindung sollte die Wallbox jetzt im LAN unter http://[konfigurierter_hostname], z.B. http://warp3-ABC erreichbar sein.

:::note

Die LAN- und WLAN-Verbindung sollten nicht gleichzeitig zum selben Netzwerk bzw. IP-Bereich verbunden sein, da es sonst zu Verbindungsproblemen kommen kann.

:::
