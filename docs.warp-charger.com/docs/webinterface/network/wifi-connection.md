---
sidebar_position: 2
---

# WLAN-Verbindung

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


:::note

Es gibt ein Tutorial, welches auch das Einbinden von einem [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) in ein Netzwerk behandelt: [Erste Schritte](/docs/tutorials/first_steps)

:::

<Screenshot id="network/wifi" alt="Einstellungen der WLAN-Verbindung" />

Durch Drücken des *Netzwerksuche*-Buttons öffnet sich ein Menü, in dem das gewünschte WLAN ausgewählt werden kann.
Es werden dann automatisch Netzwerkname (SSID) und BSSID eingetragen, sowie die Verbindung beim Neustart aktiviert. Gegebenenfalls muss jetzt noch die Passphrase des
gewählten Netzes eingetragen werden. Zusätzlich kann die IP-Konfiguration (DHCP, statisch) gesetzt werden und eine Empfangsoptimierung aktiviert werden. Die Empfangsoptimierung
verwendet dann den alten 802.11b-Modus.

:::note

Die LAN- und WLAN-Verbindung sollten nicht gleichzeitig zum selben Netzwerk bzw. IP-Bereich verbunden sein, da es sonst zu Verbindungsproblemen kommen kann.

:::
