---
sidebar_position: 5
---

# PV-Überschussladen

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


:::note

Die Konfiguration eines PV-Überschussladens ist auch im Tutorial [Photovoltaik-Überschussladen](/docs/tutorials/pv_excess_charging) beschrieben.

:::

Beim Photovoltaik-Überschussladen ist das Ziel, die nicht selbst genutzte Leistung einer Photovoltaikanlage in ein Elektrofahrzeug zu laden, anstatt sie in das Stromnetz
einzuspeisen. Die Maximierung der Eigenstromnutzung steht hier im Vordergrund. Diese Funktion kann von einem [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) ausgeführt werden.

<Screenshot id="energy_management/pv_excess_charging" alt="Einstellungen des PV-Überschussladens" />

Folgende Einstellungen können auf der Seite vorgenommen werden:
 * **Überschussladen aktiviert**: Schaltet den PV-Überschussregler ein oder aus.
 * **Standardlademodus**: Der Lademodus, der bei einem Neustart des WARP3 Chargers verwendet wird.
 * **Stromzähler**: Der Stromzähler, mit dem der PV-Überschuss gemessen wird. Dieser Stromzähler muss unter [Stromzähler](/docs/webinterface/energy_management/energy_meters) angelegt werden.
 * **Min+PV: Mindestladeleistung**: Legt fest, welche Leistung im *Min+PV*-Lademodus aus dem Netz bezogen werden darf.
 * **Regelverhalten**: Legt fest, auf welchen Netzbezug geregelt werden soll, damit beispielsweise ein Batteriespeicher höher oder niedriger priorisiert wird als das Laden von Fahrzeugen.
 * **Wolkenfilter**: Stellt die Trägheit der Regelung ein. Bei wechselnd bewölktem Wetter ist es sinnvoll, dass die Regelung träge reagiert, damit kurze Schwankungen der PV-Leistung geglättet werden.

Ist ein Batteriespeicher vorhanden regelt dieser gegen die PV-Überschussregelung an. Wenn der Batteriespeicher über einen [Stromzähler](/docs/webinterface/energy_management/energy_meters) ausgelesen werden kann, kann der Speicher direkt von der Regelung beachtet werden.
Dazu müssen folgende Einstellungen vorgenommen werden:
 * **Stromzähler**: Der Stromzähler, der dem Batteriespeicher zugeordnet ist
 * **Speicherpriorität**: Hier kann konfiguriert werden ob Wallboxen oder der Speicher höher priorisiert werden.
 * **Bezugs- und Einspeisetoleranz**: Der Regelwert auf dem geregelt wird.

## Anforderungen an den Stromzähler

Damit das PV-Überschussladen korrekt funktionieren kann, muss die Wallbox laufend neue Daten von dem ausgewählten Stromzähler erhalten. Der Zähler sollte mindestens alle zwei Sekunden, besser noch jede Sekunde, aktuelle Werte liefern. 
Wenn der Zähler ca. zwei Minuten lang keine Werte liefert, wird die Ladeleistung auf das Minimum reduziert. Nach weiteren vier Minuten werden aktive PV-Ladungen beendet.

