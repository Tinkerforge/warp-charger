---
sidebar_position: 4
---

# Systemzeit

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


<Screenshot id="system/time" alt="Systemzeit und Zeitsynchronisierung" />

Um für die Aufzeichnung der Energiebilanz und das Ereignis-Log die aktuelle Uhrzeit zur Verfügung zu haben, kann der [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) diese per NTP
über eine Netzwerkverbindung synchronisieren. Auf dieser Unterseite kann NTP aktiviert oder deaktiviert und die Zeitzone, in der sich das Gerät befindet, konfiguriert werden.
Außerdem ist es möglich, zusätzlich zum konfigurierten Zeitserver einen Zeitserver zu verwenden, der von dem Router per DHCP gesetzt wird. Dies funktioniert allerdings nur, wenn in der Netzwerkkonfiguration keine statische IP-Konfiguration verwendet wurde.
