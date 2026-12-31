---
sidebar_position: 3
---

# WLAN-Access-Point

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


:::note

Es gibt ein Tutorial, welches auch das Einbinden von einem [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) in ein Netzwerk behandelt: [Erste Schritte](/docs/tutorials/first_steps)

:::

<Screenshot id="network/wifi_access_point" alt="Einstellungen des WLAN-Access-Points" />


Der Access-Point kann in einem von zwei Modi betrieben werden: Entweder kann er immer aktiv sein oder nur
dann, wenn die Verbindung zu einem anderen WLAN bzw. zu einem LAN nicht konfiguriert oder fehlgeschlagen
ist. Außerdem kann der Access-Point komplett deaktiviert werden.


:::note

Wir empfehlen, den Access-Point nie komplett zu deaktivieren, da sonst bei einer fehlgeschlagenen Verbindung
zu einem anderen Netzwerk das Webinterface nicht mehr erreicht werden kann.

:::


Der Modus des Access-Points, Netzwerkname, Passphrase usw. sollten selbsterklärend sein und können hier festgelegt werden

:::note

Ein Routing zwischen dem Access-Point und dem anderen Netzwerk (LAN, WLAN) wird nicht unterstützt. Der Access-Point kann also nicht genutzt werden um einen WLAN-Access-Point der zu einem LAN verbindet zu ersetzen.

:::
