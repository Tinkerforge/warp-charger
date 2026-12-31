---
sidebar_position: 1
---

# Status

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />


Die Statusseite unterscheidet sich zwischen einem [WARP Charger](@current-charger/introduction) und
einem [WARP Energy Manager](@current-wem/introduction). Sie stellt generelle Informationen zu dem
Zustand des Geräts bereit. Zum Teil bietet sie auch
Einstellungsmöglichkeiten, so zum Beispiel das Umschalten des Lademodus
von Wallboxen.

## Status (WARP Charger)

<Screenshot id="status/charger" alt="Statusseite eines WARP Chargers während eines Ladevorgangs" />

:::note

Die auf der Status-Seite dargestellten Elemente hängen davon ab, welche
Module im Webinterface der Wallbox aktiviert wurden.

:::

Auf dieser Statusseite kann der **Lademodus** der Wallbox eingestellt werden.
Welche Lademodi angeboten werden, hängt davon ab ob die Wallbox für ein
PV-Überschussladen konfiguriert wurde und ob der Eco-Modus aktiviert wurde.

Der **Ladestatus** gibt Informationen dazu ob ein Fahrzeug an der Wallbox angeschlossen ist,
ob der Ladevorgang freigegeben wurde und ob das Fahrzeug lädt.

Mit der **Ladesteuerung** und dem **Konfigurierten Ladestrom** kann manuell der Ladevorgang
gesteuert werden. So kann mit dem Ladestrom ein zusätzliches Stromlimit gesetzt werden.

Über das **Zeitlimit** oder **Energielimit** (nur WARP Charger Pro) kann ein Ladevorgang
zeitlich begrenzt oder eine maximale Energiemenge (kWh) vorgegeben werden.

Der **Ladeverlauf** stellt die Ladeleistung zeitbezogen dar und ist nur bei WARP Charger Pro
Wallboxen verfügbar.

Werden Benutzer eingerichtet so werden die **Letzten Ladevorgänge** dargestellt. In diesen finden sich
Informationen zum Benutzer der geladen hat, die Ladedauer und für WARP Charger Pro Wallboxen die geladene
Energiemenge.

Die Statusseite stellt, sofern aktiviert, auch Informationen zum Lastmanagement dar.
Zusätzlich werden Informationen zu den Schnittstellen gegeben. Darunter IP-Adressen, die Stärke der WLAN-Verbindung etc.

### Weitere Beispiele
Beispiel mit Eco-Lademodus und aktiviertem Ladeplan in einem Lastmanagement mit mehreren Wallboxen.
<Screenshot id="status/load_manager" alt="Statusseite eines Lastmanagers mit Lademodus, Eco-Ladeplan und kontrollierten Wallboxen" />
Über den Abschnitt **Lademodus** und die entsprechenden Buttons kann der
Lademodus dauerhaft für alle kontrollierten Wallboxen gesetzt werden.
Welche Lademodi angeboten werden, hängt davon ab ob der WARP Charger für ein
PV-Überschussladen konfiguriert wurde und ob der Eco-Modus aktiviert wurde.

Unter **Kontrollierte Wallboxen** werden die vom WARP Charger gesteuerten Wallboxen
und deren Zustand dargestellt. Der Lademodus jeder Wallbox kann auch individuell an der
Wallbox (Fronttaster) oder über die Drop-Down-Box eingestellt werden. Diese Einstellung
gilt dann aber nur temporär für den aktuellen Ladevorgang.

## Status (WARP Energy Manager)

<Screenshot id="status/energy_manager" alt="Statusseite eines WARP Energy Managers" />

:::note

Die auf der Status-Seite dargestellten Elemente hängen davon ab, welche
Module im Webinterface des Energy Managers aktiviert wurden.

:::

Auf der Status-Seite des Energy Managers werden Informationen zu den
aktuellen **Leistungen** von Stromzählern dargestellt. Wurden die Stromzähler
konfiguriert, so wird hier ein Überblick über den Leistungsverlauf bezogen auf
die PV-Erzeugung, den Netzbezug oder die Netzeinspeisung, den Hausakku und den Verbrauch angezeigt.

Der Zustand der **SG-Ready**-Schnittstelle (Heizung) und Informationen zum aktuellen
Strompreis (**Aktueller Börsenpreis** und **Durchschnittspreis**) werden ebenfalls dargestellt.

Dieser WARP Energy Manager wurde als Lastmanager für Wallboxen konfiguriert.
Über den Abschnitt **Lademodus** und die entsprechenden Buttons kann der
Lademodus dauerhaft für alle kontrollierten Wallboxen gesetzt werden.
Welche Lademodi angeboten werden, hängt davon ab ob der Energy Manager für ein
PV-Überschussladen konfiguriert wurde und ob der Eco-Modus aktiviert wurde.

Zusätzlich wird der **Eco-Ladeplan** angezeigt, bei dem eine tägliche Abfahrtszeit von 08:00 Uhr
mit einer Ladedauer von 4 Stunden konfiguriert wurde.
