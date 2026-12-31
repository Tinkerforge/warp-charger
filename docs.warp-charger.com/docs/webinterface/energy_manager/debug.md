---
sidebar_position: 5
---

# Debug

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wem1', 'wem2']} />


<Screenshot id="energy_manager/debug" alt="Debug-Seite des Energy Managers" />

Auf der Debug-Seite kann ein Energy Manager-Protokoll erstellt werden. Dies ist hilfreich, um etwaige Probleme
bei der Energieverteilung zu diagnostizieren. Um ein Protokoll zu erzeugen, muss einfach nur auf **Start** geklickt
werden. Der Energy Manager beginnt dann hochfrequent alle Zustände aufzuzeichnen. Mit **Stop + Download** kann
die Aufzeichnung gestoppt und das erstellte Protokoll heruntergeladen werden.

Unter **Interner Zustand** und **Hardwarezustände** werden
interne Zustände vom Energy Manager dargestellt, die zur Fehlerbehebung hilfreich sein können.
