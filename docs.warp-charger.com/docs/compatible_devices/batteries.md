---
sidebar_position: 4
---

# Batteriespeicher

:::note

In der [Geräteübersicht](/docs/compatible_devices/devices) steht **Speicher** für das Auslesen der Messwerte und **BS** für die Batteriesteuerung. Die beiden Funktionen können unterschiedliche Schnittstellen verwenden.

:::


## Was heißt Steuerung eines Batteriespeichers?

Viele Hersteller unterstützen die externe Steuerung von Batteriespeichern mittels [Modbus/TCP](/docs/compatible_devices/interfaces#modbustcp) Schnittstelle.
Meist wird der Batteriespeicher über den angeschlossenen Wechselrichter gesteuert und nicht die Batterie direkt. Die zur Verfügung gestellten Register zur Steuerung 
unterscheiden sich je nach Hersteller und Gerät. Die Umsetzung der jeweiligen Funktion unterscheidet sich ebenfalls stark,
so dass sich die Einstellungen zwischen verschiedenen Geräten nicht zwingend vergleichen lassen.

Der Speicher wird von uns NICHT geregelt. Er übt seine vom Hersteller definierte Funktion aus. Das heißt im Normalfall wird ein PV-Überschuss zur Ladung des Speichers genutzt und der Speicher versucht die Leistungsaufnahme eines Verbrauchers
zu kompensieren. Mittels nutzerdefinierbarer Regeln in der Batteriesteuerung können aber Parameter so gesetzt werden, dass zum Beispiel das Laden gesperrt ist und ein Überschuss nicht in den Speicher fliest.

## Anlegen eines Batteriespeichers

Beim Anlegen des Speichers unter [Batteriesteuerung](/docs/webinterface/energy_management/battery_control) wird die passende Klasse ausgewählt:

 * **[SunSpec](/docs/compatible_devices/interfaces#sunspec)**: Der Wechselrichter muss Schreibzugriffe auf das Modell 124 erlauben. Bei [Fronius](/docs/compatible_devices/devices#fronius) wird zum Beispiel der Speicher über ein Modbus/TCP-Profil ausgelesen und über SunSpec gesteuert.
 * **[Modbus/TCP](/docs/compatible_devices/interfaces#modbustcp)**: Hier wird die Registertabelle für den Wechselrichter oder Speicher ausgewählt. Welche Modi das Gerät umsetzen kann, hängt vom Profil ab. Beim [SAX Power Home](/docs/compatible_devices/devices#sax-power) im Basic Mode lässt sich beispielsweise das Laden blockieren, aber nicht erzwingen.

Für Regeln, die vom Ladestand (SoC) abhängen, muss unter [Stromzähler](/docs/webinterface/energy_management/energy_meters) zusätzlich ein Zähler am Messort „Speicher“ angelegt werden, der den Ladestand liefert. Eine reine Leistungsmessung reicht dafür nicht aus.

Ist keine Modbus/TCP-Voreinstellung für einen Speicher hinterlegt, so können die jeweiligen Register händisch angelegt werden. Dazu müssen die Registersets für die nachfolgend genannten sechs verschiedenen Modi
implementiert werden. Es können einzelne Register, aber auch mehrere Register in einem Befehl geschrieben werden. Es wird empfohlen Register, die aufeinanderfolgend sind, als ein Block in einem Befehl zu schreiben.
Siehe dazu den nachfolgenden Abschnitt [Benutzerdefinierte Batteriespeicher - Speichermodi](/docs/compatible_devices/batteries#benutzerdefinierte-batteriespeicher---speichermodi).
Wichtig ist unbedingt den "Speichermodus: Normal Laden, normal Entladen" zu implementieren und in diesem die Standardparameter des Speichers zu setzen.


## Benutzerdefinierte Batteriespeicher - Speichermodi

Die Batteriesteuerung befindet sich immer in einem von den sechs nachfolgend genannten Modi. Über Regeln kann definiert werden unter welchen Bedingungen in welchen Modi gewechselt wird.
Existiert keine Voreinstellung für einen Speicher, so können die Registersets händisch (benutzerdefiniert) angelegt werden. In diesem Fall muss jeweils ein Registerset für jeden Modi hinterlegt werden, so dass
die Batteriesteuerung zwischen den jeweiligen Modi wechseln kann.

**Speichermodus: Normal Laden, normal Entladen**

Dies ist der Standardmodus eines Speichers. Der Speicher versucht den Netzanschluss auszuregeln. Ein PV-Überschuss wird zum Laden des Speichers verwendet, wohingegen eine Last durch Entladen des
Speichers ausgeregelt wird. In diesem Modus greift die Batteriesteuerung nicht in die Parameter des Speichers ein, sondern setzt die Standardparameter des Speichers. Dies kann zum Beispiel der volle
Lade- und Entladestrom sein.

**Speichermodus: Normal Laden, Entladen blo­ckie­ren**

In diesem Modi wird dem Speicher verboten zu entladen. Typische Möglichkeiten diesen Modus zu implementieren sind:

 * Setzen des "Maximalen Entladestroms" auf 0A.
 * Setzen des "Minimum SoC" auf 100%. Dies funktioniert nur, wenn das System dann NICHT Strom aus dem Netz zum Laden bezieht sonder nur das Entladen deaktiviert.

**Speichermodus: Laden blo­ckie­ren, normal Entladen**

Dieser Modi verbietet dem Speicher das Laden. Folgende Möglichkeiten sind uns bekannt diesen Modus zu implementieren:

 * Setzen des "Maximalen Ladestroms" auf 0A.
 * Setzen der "Maximalen Ladeleistung" auf 0W.
 
**Speichermodus: Laden blo­ckie­ren, Entladen blo­ckie­ren**

In diesem Modi wird der Speicher passiv. Er lädt nicht und entlädt auch nicht. Möglichkeiten dies zu implementieren sind:

 * Setzen des "Maximalen Ladestroms" auf 0A und des "Maximalen Entladestroms" auf 0A.
 * Setzen der "Maximalen Ladeleistung" auf 0W und der "Maximalen Entladeleistung" auf 0W.

**Speichermodus: Laden blo­ckie­ren, Entladen erzwingen**

Um Leistung in das Netz abzugeben ist dieser Modus gedacht. Der Speicher lädt nicht, aber entlädt mit der definierten Leistung ins Netz. Möglichkeiten dies zu implementieren sind:

 * Setzen des "EMS Modus" auf "Force Discharge" und setzen der "Maximalen Ladeleistung" auf 0W .
 * Setzen des "Netzbezugs" auf -xW. Hierdurch wird der Speicher mit -(xW + Hauslast) entladen.

**Speichermodus: Laden erzwingen, Entladen blo­ckie­ren**

Um aktiv aus dem Netz zu laden wird dieser Modus verwendet. Der Speicher entlädt nicht, aber lädt mit einer definierten Leistung. Typische Möglichkeiten diesen Modus zu implementieren sind:

 * Setzen des "EMS Modus" auf "Force Charge" und setzen der "Maximalen Entladeleistung" auf 0W .
 * Setzen des "Netzbezugs" auf xW. Hierdurch wird der Speicher mit xW - Hauslast geladen.

## Herstellerspezifische Implementierung

Die herstellerspezifischen Registertabellen sind in den Python-Dateien des Firmwaremoduls [batteries_modbus_tcp](https://github.com/Tinkerforge/esp32-firmware/tree/master/software/src/modules/batteries_modbus_tcp) definiert. Die Steuerung über SunSpec-Modell 124 ist im Modul [batteries_sun_spec](https://github.com/Tinkerforge/esp32-firmware/tree/master/software/src/modules/batteries_sun_spec) implementiert.
