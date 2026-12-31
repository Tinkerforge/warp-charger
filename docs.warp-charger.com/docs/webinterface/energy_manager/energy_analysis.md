---
sidebar_position: 2
---

# Energiebilanz

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wem1', 'wem2']} />
Der [WARP Energy Manager 2.0](/docs/wem2/introduction) zeichnet
die Daten zu den konfigurierten Stromzählern intern auf. Die aufgezeichneten Werte können
auf dieser Seite betrachtet werden.

Oben rechts kann von einer **Tagesansicht** auf eine **Monatsansicht** umgestellt werden.


### Tagesansicht

<Screenshot id="energy_manager/energy_analysis_day" alt="Tagesansicht der Energiebilanz" />

In der Tagesansicht werden die Leistungswerte der konfigurierten Stromzähler für den ausgewählten
Tag dargestellt. Sind dynamische Strompreise konfiguriert, so werden diese ebenfalls eingezeichnet.
Der Screenshot wurde gegen 17:00 Uhr aufgezeichnet, so dass zwar die Strompreise des Tages eingezeichnet sind,
aber noch nicht die zukünftigen Zählerwerte.

Unterhalb des Graphen wird eine Energiebilanz der Zählerwerte für den ausgewählten Tag dargestellt.

### Monatsansicht

<Screenshot id="energy_manager/energy_analysis_month" alt="Monatsansicht der Energiebilanz" />

In der Monatsansicht werden die Tageszusammenfassungen, sowie das Minimum/Mittelwert und Maximum
des Strompreises angezeigt, sofern diese konfiguriert wurden. Der Screenshot wurde am 17.06. aufgezeichnet,
so dass für den 17.06. die bisherigen Tageswerte dargestellt werden. Die restlichen Tage des Monats liegen
in der Zukunft, so dass die dynamischen Strompreise noch nicht feststehen und auch keine Stromzählermesswerte vorliegen.

Unterhalb des Graphen wird eine Energiebilanz der Zählerwerte für den ausgewählten Monat dargestellt.
