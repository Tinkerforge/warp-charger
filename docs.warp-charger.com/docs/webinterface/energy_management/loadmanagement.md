---
sidebar_position: 6
---

# Lastmanagement

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


:::note

Die Konfiguration eines Lastmanagements ist auch im Tutorial [Lastmanagement](/docs/tutorials/chargemanagement) beschrieben.

:::

Mit dem Lastmanagement ist es möglich, einen verfügbaren Gesamt-Ladestrom zwischen bis zu 64 WARP Chargern aufzuteilen. Hierbei wird ein [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) als
Lastmanager konfiguriert, der die weiteren bis zu 63 Wallboxen (WARP Energy Manager: 64 Wallboxen) im Verbund steuert und ihnen Ladeströme zuweist.

<Screenshot id="energy_management/load_management" alt="Einstellungen des Lastmanagements" />

Auf der Seite des Lastmanagements kann ein ***Automatischer minimaler Ladestrom*** aktiviert werden: Der Typ-2-Ladestandard definiert als minimalen Ladestrom 6A. Aber nicht alle Fahrzeuge unterstützen diesen Ladestrom je nach Lademodus (einphasig/dreiphasig).
Zum Teil muss ein etwas höherer minimaler Ladestrom gewählt werden.

## Dynamisches Lastmanagement

Damit das dynamische Lastmanagement verwendet werden kann, muss zunächst ein [Stromzähler](/docs/webinterface/energy_management/energy_meters) hinzugefügt
werden, der die Phasenströme am Hausanschluss messen kann. Dieser kann, sofern gewünscht, auch für ein [PV-Überschussladen](/tutorials/pv_excess_charging.md) verwendet werden, das dynamische Lastmanagement
kann aber auch ohne PV-Anlage verwendet werden. Dieser Stromzähler muss vorher angelegt werden.

Für das dynamische Lastmanagement sind dann folgende Einstellungen notwendig:

* **Stromzähler**: Stromzähler auf dem das dynamische Lastmanagement regelt.
* **Maximaler Strom am Netzanschluss**: Maximal zulässiger Phasenstrom am Netzanschluss. Dieser ist typischerweise der Nennwert der Absicherung. Das dynamische Lastmanagement stellt sicher, dass dieser Wert nicht überschritten wird.
* **Strombedarf des größten Einzelverbrauchers**: Zu erwartender Stromverbrauch des größten Verbrauchers. Dieser kann beispielsweise ein Durchlauferhitzer oder eine Wärmepumpe sein, mindestens aber 16 Ampere aus einer Schuko-Dose. Der Wert gibt den größten zu erwartenden
plötzlichen Sprung des Strombezugs am Zähler an, den das dynamische Lastmanagement kurzfristig (in unter 30 Sekunden) kompensieren können muss.
* **Zusätzliche Sicherheitsmarge**: Zusätzliche prozentuale Sicherheitsmarge, die vom dynamischen Lastmanagement einkalkuliert wird.

## Anforderungen an die Stromzählerdaten

Damit das dynamische Lastmanagement korrekt funktionieren kann, muss die Wallbox laufend neue Daten von dem ausgewählten Stromzähler empfangen. Der Zähler sollte mindestens alle zwei Sekunden, besser noch jede Sekunde, aktuelle Werte liefern.
Wenn der Zähler ca. eine Minute lang keine Werte liefert, werden alle aktiven Ladungen beendet.

