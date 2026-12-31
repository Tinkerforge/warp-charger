---
sidebar_position: 1
---

# Einstellungen

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


<Screenshot id="system/settings" alt="Systemeinstellungen" />

Auf dieser Seite kann die Systemsprache konfiguriert werden. Alternativ ist es möglich, dass der [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) die
Systemsprache mittels der Browsersprache festlegt.

Unter **Land** wird das Land ausgewählt, in dem das Gerät installiert ist. Dadurch werden länderspezifische Funktionen und Vorschriften aktiviert. Ist **Österreich** ausgewählt, erscheint beim WARP4 Charger unter `Energiemanagement` die Seite [OVE R 37](/docs/webinterface/energy_management/ove_r37.md).

Über die Einstellung **Farbschema** lässt sich das Erscheinungsbild des Webinterfaces anpassen. Zur Auswahl stehen ein helles und ein dunkles Farbschema sowie die Option, das Farbschema des Browsers zu übernehmen.

:::note

Durch das Zurücksetzen auf Werkszustand gehen alle Konfigurationen verloren.

:::

Nach dem Zurücksetzen startet das Webinterface wieder und öffnet den Access-Point mit der SSID und Passphrase,
die auf dem Aufkleber vermerkt sind. Das Gerät kann anschließend wieder wie im Tutorial [Erste Schritte](/docs/tutorials/first_steps) konfiguriert werden.
