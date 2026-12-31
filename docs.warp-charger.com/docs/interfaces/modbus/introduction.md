---
sidebar_position: 1
---

# Einführung

Das Modbus-Protokoll ist ein Kommunikationsprotokoll welches es in
verschiedenen Varianten gibt.

Die WARP Charger unterstützen [Modbus/TCP](https://de.wikipedia.org/wiki/Modbus)
und agieren dabei als Modbus-Server. Im Auslieferungszustand ist Modbus deaktiviert.
Unter dem Menüpunkt `Schnittstellen` -> `Modbus/TCP` kann Modbus aktiviert und
konfiguriert werden.

<Screenshot id="interfaces/modbus_tcp" alt="Modbus/TCP-Einstellungen" />

Folgende Zugriffsarten stehen zur Auswahl:

 * `Deaktiviert`
 * `Nur Lesezugriff (Fehler bei Schreibzugriff)`
 * `Nur Lesezugriff (Schreibzugriffe ignorieren)`
 * `Lese-/Schreibzugriff`

Zusätzlich kann der Modbus/TCP-Port eingestellt werden und eine Registertabelle
ausgewählt werden:

 * `WARP Charger`
 * `Open Modbus Charge Control Interface (OMCCI); Kompatibel zu Bender CC613`
 * `Kompatibel zu Keba P30 C-Series`
 * `SunSpec (Stromzähler der Wallbox als Modell 213)`

Aktuell wird die [WARP Charger Registertabelle](/interfaces/modbus/registertable.mdx) sowie
die Registertabellen von `Bender CC613` und der `Keba C-Series` unterstützt.

Wählt man eine der Fremd-Registertabellen simuliert der WARP Charger die
entsprechenden Register-Zuordnungen von Bender und Keba. So kann ein WARP
Charger in eine Heimautomatisierung oder einen Energiemanager o.ä. eingebunden
wenn diese Unterstützung für eine der beiden Fremd-Registertabellen haben.
