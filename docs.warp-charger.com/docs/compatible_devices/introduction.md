---
sidebar_position: 1
---

# Einführung

[WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) können direkt auf die Daten von
anderen Fremdgeräten zugreifen.

Dazu zählen die Daten von Stromzählern (zum Beispiel am Netzanschluss),
Daten von PV-Wechselrichtern zur aktuellen Erzeugung
aber auch Daten zur Leistung von Batteriespeichern oder Leistungsdaten von Verbrauchern (Last). Die ausgelesenen Daten
können von einem WARP Charger oder WARP Energy Manager
zur Regelung von Wallboxen (PV-Überschussladen), zur PV-Überschussnutzung einer Wärmepumpe oder aber für ein
dynamisches Lastmanagement verwendet werden.

Der WARP Energy Manager zeichnet zusätzlich der ermittelten Daten lokal auf seiner SD-Karte auf. Über das Webinterface können in der [Energiebilanz](/docs/webinterface/energy_manager/energy_analysis)
die aufgezeichneten Daten analysiert werden.

Um auf die Daten zugreifen zu können, sind wir auf die von dem jeweiligen Geräte-Hersteller bereitgestellte [Schnittstellen](/compatible_devices/interfaces.md) angewiesen.
Abhängig vom Gerät und Hersteller muss dazu die passende [Schnittstelle](/compatible_devices/interfaces.md) im Webinterface unter [Stromzähler](/webinterface/energy_management/energy_meters.md)
auf dem [WARP Charger](@current-charger/introduction) oder [WARP Energy Manager](@current-wem/introduction) konfiguriert werden.

Zusätzlich ist es möglich das Lade- und Entladeverhalten von Stromspeichern zu steuern: [Batteriespeicher](/docs/compatible_devices/batteries)

:::note

Die Liste der kompatiblen Geräte befindet sich hier: [Liste kompatibler Geräte](/docs/compatible_devices/devices)

:::



## Messort von Gerätedaten

Die [Geräteübersicht](/docs/compatible_devices/devices) zeigt die vier Messorte Netzanschluss, PV, Speicher und Last.
Teilweise unterstützen Geräte mehrere Messorte parallel. So gibt es zum Beispiel Hybrid-Wechselrichter die Daten
zu allen vier Messorten liefern.

Die Messorte werden genutzt um die einzelnen Datenquellen zuordnen und zusammenfassen zu können und
daraus eine Energie-Übersicht erstellen zu können.

Stromzählern ohne feste Rolle können einem Messort händisch zugeordnet werden. Somit kann ein Stromzähler installiert werden
um zum Beispiel die Last zu erfassen. Ebenso ist es möglich einen Stromzähler am Netzanschluss zu installieren
und ihm den Messorte "Netzanschluss" zuzuordnen, sollte kein auswertbarer Stromzähler vorhanden sein.

### Netzanschluss

Wenn eine PV-Anlage bereits installiert ist, ist meist auch ein Zähler ("Smartmeter") am Netzanschluss installiert.
Dieser ist dann am PV-Wechselrichter angebunden und kann oftmals über den Wechselrichter ausgelesen werden.
Wir unterstützen verschiedene Möglichkeiten um auf diese Zähler zuzugreifen.

### PV

PV-Wechselrichter (auch Hybrid-Wechselrichter) stellen oftmals Daten zu ihrer aktuellen PV-Erzeugung zur Verfügung.
Der virtuelle Zähler „Wechselrichter“ misst dagegen die Leistung auf der Wechselstromseite. Bei einem Hybrid-Wechselrichter kann diese durch das Laden oder Entladen des Speichers von der PV-Erzeugung abweichen.

### Batteriespeicher

Ein Hybrid-Wechselrichter ist eine Kombination aus Photovoltaik-Wechselrichter und Batterie-Wechselrichter.
Diese Wechselrichter stellen oftmals neben den Daten zur PV-Erzeugung auch Daten zur aktuellen Leistung der Batterie (Laden/Entladen) bereit.
Es gibt auch reine Batteriewechselrichter auf die zugegriffen werden kann.

Ob ein auslesbarer Speicher auch gesteuert werden kann, zeigt das Feature [Batteriesteuerung (BS)](#batteriesteuerung-bs).

### Last

Um erfassen zu können wohin die erzeugte Leistung fliest gibt es den Messort "Last". Manche Wechselrichter verfügen auch über einen auslesbaren Lastausgang.

## Features
### PV-Überschussladen (PVÜ)

Für das [PV-Überschussladen](/tutorials/pv_excess_charging.md) muss
der WARP Charger oder der WARP Energy Manager Zugriff auf einen
Stromzähler am **Netzanschluss (Netz)** haben, da nur dort der eigentliche
PV-Überschuss ermittelt werden kann.

:::note

Für PVÜ benötigt WARP die **Wirkleistung (Bezug minus Einspeisung) am Netzanschluss in Watt**. Ein positiver Wert bedeutet Netzbezug, ein negativer Wert Einspeisung.
WARP kann die Gesamtleistung direkt auslesen oder aus den Wirkleistungen von L1, L2 und L3 summieren.

:::

Ist zusätzlich ein Batteriespeicher vorhanden und ist dieser ebenfalls auslesbar,
macht es Sinn diesen ebenfalls anzulegen, so dass das PV-Überschussladen diesen
berücksichtigen kann.

*Das PV-Überschussladen regelt die Summe der Wirkleistung so, dass überschüssige Leistung
in ein Fahrzeug geladen anstatt in das Stromnetz zurückgespeist wird.*

### Dynamisches Lastmanagement (dLM)

Für das [dynamische Lastmanagement](/tutorials/chargemanagement.md) benötigt WARP die Ströme am **Netzanschluss (Netz)**. Die Ströme am Ausgang eines Wechselrichters erfassen nicht alle Verbraucher am Netzanschluss.

:::note

Für jede zu regelnde Phase (bei einem dreiphasigen Anschluss L1, L2 und L3) braucht WARP den **Strom mit Richtung** in Ampere. Dafür gibt es zwei Möglichkeiten:

 * Der Zähler liefert direkt „Strom (Bezug minus Einspeisung)“.
 * Der Zähler liefert „Strom (Bezug plus Einspeisung)“ und zusätzlich für dieselbe Phase den richtungsabhängigen Leistungsfaktor oder die Wirkleistung (Bezug minus Einspeisung). Daraus ermittelt WARP das Vorzeichen des Stroms.

Die Gesamtwirkleistung am Netzanschluss allein reicht für dLM nicht aus.

:::

*Das dynamische Lastmanagement regelt Ladevorgänge so, dass auf keiner Phase (L1, L2, L3) der maximal eingestellte Phasenstrom überschritten wird.*

### Batteriesteuerung (BS)

Gewisse Batteriespeicher können von der Batteriesteuerung gesteuert werden. Abhängig vom aktuellen State-of-Charge (SoC), dem aktuellen dynamischen Strompreis, der PV-Prognose und weiteren Bedingungen
kann der Speicher seinen Normalbetrieb verlassen (Überschuss lädt Speicher, Speicher gleicht Lasten aus) aus dem Netz laden, das Entladen blockieren oder in das Netz einspeisen.

WARP unterstützt die Steuerung über herstellerspezifische Modbus/TCP-Register oder über das SunSpec-Modell 124. Der Wechselrichter muss die entsprechenden Schreibzugriffe erlauben.
Hierzu gibt es zwei Seiten:

 * [Webinterface - Batteriesteuerung (Konfiguration)](/docs/webinterface/energy_management/battery_control.md)
 * [Technische Beschreibung zu Batteriespeichern](compatible_devices/batteries.md)
