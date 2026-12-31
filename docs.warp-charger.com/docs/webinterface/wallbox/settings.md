---
sidebar_position: 1
---

# Einstellungen

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4']} />


Auf dieser Seite können verschiedene Einstellungen
des Ladecontrollers verändert werden:

<Screenshot id="wallbox/settings" alt="Einstellungen der Wallbox" />

## Manuelle Ladefreigabe

Wenn die manuelle Ladefreigabe aktiviert wird, wird ein Ladevorgang niemals automatisch begonnen.
Jeder Ladevorgang muss über das Webinterface, die API oder (je nach Tastereinstellung)
den Taster gestartet werden. Die manuelle Ladefreigabe blockiert zusätzlich zu eventuell anderen aktiven
Ladestromgrenzen. Das heißt, dass sie nicht aktiviert werden muss, wenn Ladevorgänge beispielsweise mit
der Benutzerfreigabe per NFC-Tag, oder der Steuerung
per OCPP kontrolliert werden.


## Status-LED-Steuerung

Ermöglicht die Steuerung der Front-LED mit einer externen Steuerung oder über
die API, z.B. für eine externe NFC-Freigabe.

## Boost-Modus

Die Ladeelektronik mancher Fahrzeuge interpretiert einen vom WARP Charger vorgeschriebenen Ladestrom zu niedrig.
Der Boost-Modus versucht, diesen Effekt auszugleichen, indem ein leicht höherer Ladestrom kommuniziert wird.


## Zähleruberwachung

Im WARP Charger Pro ist ein Stromzähler verbaut. Wenn diese Option aktiviert ist, wird ein Ladevorgang unterbrochen
bzw. nicht freigegeben, falls der Stromzähler bzw. die Kommunikation mit diesem gestört zu sein scheint. Wenn die
Zählerüberwachung aktiviert ist, wird somit sichergestellt, dass die geladene Energie zu jedem aufgezeichneten Ladevorgang erfasst wird.


## Zeitlimit

Setzt ein generelles Zeitlimit fur Ladevorgänge. Nach Ablauf des Limits muss ein Fahrzeug abgezogen werden, um einen erneuten Ladevorgang zu ermöglichen. Das Zeitlimit kann fur den
nächsten oder laufenden Ladevorgang auf der Statusseite überschrieben werden.

## Energielimit

Setzt beim WARP Charger Pro ein generelles Energielimit für Ladevorgänge. Diese Funktion
wird analog zum Zeitlimit eingerichtet.

## Tastereinstellung

Hiermit wird konfiguriert, welche Funktion der Taster an der Front des WARP Chargers haben soll. Im halböffentlichen Raum kann es
beispielsweise sinnvoll sein, den Ladestop per Taster zu verbieten.

Wird die Tastereinstellung auf "Lademodus anfordern" gestellt, so kann mit dem Taster der Lademodus der Wallbox umgestellt werden.
Die Farben und Blinkcodes variieren zwischen den Wallbox-Versionen und den konfigurierten Modi.


:::note

Für einen WARP3/WARP4 Charger mit konfigurierten Eco Modus ohne einen konfigurierten PV Modus gibt das "?" folgenden beschreibenden Text dazu:

Beim ersten Taster-Druck wird der aktuelle Lademodus angezeigt. Weiteres Drücken innerhalb von 10 Sekunden wechselt den Lademodus für den nächsten oder laufenden Lade­vorgang.
 * Rot: Aus
 * Grün: Eco
 * Gelb: Eco + Min
 * Cyan: Schnell

:::


## Abschalteingang

Am Abschalteingang kann zum Beispiel ein Rundsteuerempfänger angeschlossen werden. Hier kann eingestellt werden, wie auf Änderungen
am Abschalteingang reagiert werden soll: "Nicht konfiguriert" (Standard), "Abschalten, wenn geöffnet" oder "Abschalten, wenn geschlossen".

Um die Leistung nach §14a EnWG auf 4200 W zu begrenzen, wird der Abschalteingang nicht hier, sondern auf der Seite
[§14a EnWG](/docs/webinterface/energy_management/p14a_enwg.md) konfiguriert (Signalquelle "Abschalteingang der Wallbox").
Die Einstellung hier bleibt dann auf "Nicht konfiguriert". Eine ältere Einstellung mit Begrenzung auf 4200 W wird bei einem
Firmware-Update automatisch auf die Seite §14a EnWG übernommen. Siehe auch
[Steuerbare Verbrauchseinrichtung nach §14a EnWG](/docs/tutorials/verbrauchseinrichtung).


## Fahrzeug-Weckruf

Die Ladeelektronik mancher Fahrzeuge wechselt in einen Energiesparmodus, falls ein
Ladevorgang nicht innerhalb einer gewissen Zeit gestartet wird. Der Fahrzeug-Weckruf versucht, solche
Ladeelektroniken automatisch zu wecken, falls das Fahrzeug nicht innerhalb von 30 Sekunden reagiert, wenn
Strom zur Verfugung steht. Umgesetzt wird dies durch eine kurzzeitige Trennung des Control-Pilot- bzw. CP-Signals.


## Automatischer Phasenwechsel

:::note

Diese Funktion beeinflusst nur das Lastmanagement, da nicht genutzte Phasen erkannt und für andere Wallboxen freigegeben werden können
(Phasenoptimiertes Lastmanagement).

:::

Diese Option steht nur für den WARP3/WARP4 Charger Pro zur Verfügung. Ist
die Option aktiviert, wird bei einem laufenden Ladevorgang mit dem internen Stromzähler ermittelt, ob das
Fahrzeug nur einphasig lädt. Ist dies der Fall, schaltet die Wallbox automatisch auf einphasiges Laden um.


## Zuleitung

Hier wird konfiguriert, ob die Wallbox dreiphasig oder
einphasig angeschlossen ist. Ist die Wallbox nur einphasig angeschlossen und hier auch so konfiguriert, wird
das zweite Schütz für die Phasen L2 und L3 nie geschaltet, außerdem wird die Begrenzung der Ladeleistung
nach §14 EnWG entsprechend berechnet.
