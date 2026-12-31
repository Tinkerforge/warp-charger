---
sidebar_position: 1
---


# Erste Schritte

import DeviceCompatibility from '@site/src/components/DeviceCompatibility';

<DeviceCompatibility supported={['wc1', 'wc2', 'wc3', 'wc4', 'wem1', 'wem2']} />

Das folgende Video zeigt die ersten Schritte mit einem WARP Charger: Einrichtung mit der WARP App,
Einbindung ins Heimnetz und Firmware-Aktualisierung.

<video
  controls
  preload="none"
  poster="https://warp-charger.com/static/images/first-steps-poster.de.webp?v=1"
  playsInline
  style={{width: '100%', maxWidth: '360px', height: 'auto', borderRadius: '8px', display: 'block', margin: '0 auto var(--ifm-leading)'}}>
  <source src="https://warp-charger.com/static/videos/first-steps.de.mp4?v=1" type="video/mp4" />
</video>

:::note

Die Erstinbetriebnahme für WARP Charger und WARP Energy Manager ist im Wesentlichen
identisch. Beide Geräte können per WLAN oder LAN in ein Netzwerk eingebunden werden.

:::


Damit das Gerät (WARP Charger oder WARP Energy Manager) konfiguriert werden kann,
muss zuerst eine Verbindung zum Gerät hergestellt werden, damit dieses über das
Webinterface mittels Webbrowser oder WARP App konfiguriert werden kann.

## Schritt 1: Verbindung zum WARP Charger / WARP Energy Manager herstellen

Mit der kostenlosen WARP App für Android und iPhone geht die Ersteinrichtung per WLAN
direkt auf dem Smartphone, ganz ohne Konto.

<p>
  <a href="https://play.google.com/store/apps/details?id=com.tinkerforge.warp" target="_blank" rel="noopener"><img src="/de/img/apps/badge-googleplay.de.png" alt="Google Play" style={{height: '48px', marginRight: '16px'}} /></a>
  <a href="https://apps.apple.com/us/app/warp-by-tinkerforge/id6736695801" target="_blank" rel="noopener"><img src="/de/img/apps/badge-appstore.png" alt="App Store" style={{height: '48px'}} /></a>
</p>

In der App auf „Per QR-Code hinzufügen“ tippen und den QR-Code auf dem
WLAN-Zugangsdaten-Aufkleber auf der Rückseite der Betriebsanleitung scannen.
Die App verbindet sich mit dem WLAN-Access-Point des Geräts (die Anfrage des
Smartphones mit „Verbinden“ bestätigen) und öffnet das Webinterface. Die
Schritte 2 bis 4 werden dann direkt in der App ausgeführt, wie im Video oben
gezeigt. Nötig ist Android 10 oder neuer bzw. iOS 16 oder neuer.

Ohne App kann die Verbindung wie folgt hergestellt werden:

### Option 1: WLAN

:::note

Da der WARP Energy Manager typischerweise
in einer Verteilung eingebaut wird, empfehlen wir für diesen die
Nutzung von LAN.

:::

Im Werkszustand öffnet das Gerät einen WLAN-Access-Point. Über diesen
kann die Konfiguration des Geräts vorgenommen werden, indem auf das
Webinterface des Geräts zugegriffen wird. Der Name des WLANs (SSID) und
das Passwort ist für jedes Gerät individuell.
Die SSID besitzt die Struktur ***warp3-ABCD*** oder  ***wem2-ABCD***.

Die Zugangsdaten des Access-Points finden sich auf dem
WLAN-Zugangsdaten-Aufkleber auf der Rückseite der Betriebsanleitung. Es kann
entweder der QR-Code des Aufklebers, der das WLAN automatisch
konfiguriert, oder die SSID und Passphrase verwendet werden. Die meisten
Kamera-Apps von Smartphones unterstützen das Auslesen des QR-Codes und
das automatische Verbinden mit dem WLAN. Viele Smartphones erkennen,
dass über den Access-Point des Geräts kein Zugriff auf das Internet
möglich ist. Deshalb muss gegebenenfalls die mobile Datenverbindung
(z.B. LTE) deaktiviert werden, oder eine Nachfrage, ob die Verbindung
zum Access-Point des Geräts getrennt werden soll, verneint werden.

Wenn die Verbindung mit dem Access-Point des Geräts hergestellt ist,
kann das [Webinterface](/webinterface/status.md) unter [http://10.0.0.1](http://10.0.0.1) über einen beliebigen
Browser erreicht werden. Alternativ kann dazu der nachfolgende QR-Code
gescannt werden.

![image](/img/tutorials/first_steps/qr-code-10_0_0_1.jpeg)

:::note

Sind die Zugangsdaten zum WLAN-Access-Point nicht mehr bekannt und ist
die Betriebsanleitung nicht mehr auffindbar, so können die werkseitig
eingestellten Zugangsdaten wie folgt gefunden werden:

***WARP Charger***: In der Wallbox ist der Zugangsdatenaufkleber auf eines der
Schütze geklebt.

***WARP Energy Manager***: Der Zugangsdatenaufkleber klebt auf der Unterseite
der Platine. Um diesen zu sehen muss der Gehäuseboden entfernt werden.

:::

### Option 2: LAN

Wenn ein LAN-Kabel eingesteckt wird verbindet sich der WARP Charger / WARP Energy Manager
automatisch mit einem kabelgebundenen Netzwerk (IP-Adress-Bezug per
DHCP). Das Gerät kann dann entweder über die zugewiesene IP-Adresse
http://[IP-des-Geräts], z.B.
http://192.168.0.42 oder den Hostnamen des Geräts
http://[hostname], z.B. http://warp3-ABC oder http://wem2-ABC erreicht werden.

Der Hostname des Geräts ist identisch zur SSID des WLAN-Access-Points.
Der Hostname findet sich auf dem WLAN-Zugangsdaten-Aufkleber auf der
Rückseite dieser Anleitung.

Kann die per DHCP an der Wallbox/Energiemanager vergebene IP nicht ermittelt werden, so
kann der zuvor genannte Zugriff auf das Webinterface über den
WLAN-Access-Point genutzt werden, um die IP-Adresse der
LAN-Schnittstelle zu ermitteln.

## Schritt 2: Integration in das eigene Netzwerk

Der WARP Charger / WARP Energy Manager kann per WLAN oder LAN in ein Netzwerk eingebunden werden.
Im Menüpunkt Netzwerk finden sich alle Einstellungsmöglichkeiten:

<Screenshot id="network/settings" alt="Netzwerkeinstellungen" />


Unter [Einstellungen](/webinterface/network/settings.md) kann der Hostname des WARP Chargers /
WARP Energy Manager in allen verbundenen
Netzwerken konfiguriert werden. Außerdem kann mDNS aktiviert oder
deaktiviert werden. Über mDNS können andere Geräte im Netzwerk das Gerät
finden. Damit wird zum Beispiel das Einrichten eines
Lastmanagementverbunds vereinfacht. Zusätzlich kann der Port, auf dem
das Webinterface erreichbar ist, geändert werden (Standard ist Port 80).

Weitere Informationen hierzu gibt es in der Webinterface-Dokumentation: [Einstellungen](/webinterface/network/settings.md)

### WLAN-Verbindung

Eine Möglichkeit, um den WARP Charger / WARP Energy Manager in ein Netzwerk zu integrieren, ist
mittels WLAN. Durch Drücken des "Netzwerksuche"-Buttons öffnet sich ein
Menü, in dem das gewünschte WLAN ausgewählt werden kann.

<Screenshot id="network/wifi_search" alt="Netzwerksuche mit den gefundenen WLANs" />

Es werden dann
automatisch Netzwerkname (SSID) und BSSID eingetragen, sowie die
Verbindung beim Neustart aktiviert. Gegebenenfalls muss jetzt noch die
Passphrase des gewählten Netzes eingetragen werden.

<Screenshot id="network/wifi" alt="Einstellungen der WLAN-Verbindung" />

Die Konfiguration kann jetzt mit dem Speichern-Button abgespeichert
werden. Der WARP Charger / WARP Energy Manager verbindet sich dann ohne Neustart mit dem
konfigurierten WLAN. Die Statusseite zeigt an, ob die Verbindung
erfolgreich war. Der Access-Point bleibt weiterhin geöffnet, sodass
Konfigurationsfehler behoben werden können. Da der Access-Point den
gleichen Kanal wie ein eventuell verbundenes Netz verwendet, kann es
sein, dass die Verbindung zum Access-Point neu aufgebaut werden muss.

Bei einer erfolgreichen Verbindung sollte das Gerät jetzt im
konfigurierten Netzwerk unter
http://[konfigurierter_hostname], z.B. http://warp3-ABC oder http://wem2-ABC
erreichbar sein.

Weitere Informationen hierzu gibt es in der Webinterface-Dokumentation: [WLAN-Verbindung](/webinterface/network/wifi-connection.md)

### WLAN-Access-Point

Der Access-Point kann in einem von zwei Modi betrieben werden: Entweder
kann er immer aktiv sein oder nur dann, wenn die Verbindung zu einem
anderen WLAN bzw. zu einem LAN nicht konfiguriert oder fehlgeschlagen
ist. Außerdem kann der Access-Point komplett deaktiviert werden.

<Screenshot id="network/wifi_access_point" alt="Einstellungen des WLAN-Access-Points" />

Wir empfehlen, den Access-Point nie komplett zu deaktivieren, da sonst
bei einer fehlgeschlagenen Verbindung zu einem anderen Netzwerk das
Webinterface nicht mehr erreicht werden kann. Der Energiemanager kann dann nur
über den Wiederherstellungsmodus oder ein
Zurücksetzen auf Werkszustand erreicht werden.

Der Modus des Access-Points, Netzwerkname, Passphrase usw. können hier
festgelegt werden.

Weitere Informationen hierzu gibt es in der Webinterface-Dokumentation: [WLAN-Access-Point](/webinterface/network/wifi-accesspoint.md)

### LAN-Verbindung

Alternativ zur WLAN-Verbindung kann der WARP Charger / WARP Energy Manager auch per LAN
kabelgebunden ins Netzwerk integriert werden. In den meisten Fällen wird
eine LAN-Verbindung automatisch hergestellt, falls ein Kabel eingesteckt
ist (IP-Adresse wird per DHCP bezogen). Es ist aber auch möglich, eine
statische IP-Konfiguration einzutragen, oder, falls gewünscht, die
LAN-Verbindung komplett zu deaktivieren.

<Screenshot id="network/lan" alt="Einstellungen der LAN-Verbindung" />

Bei einer erfolgreichen Verbindung sollte das Gerät jetzt im LAN unter
http://[konfigurierter_hostname], z.B. http://warp3-ABC oder http://wem2-ABC erreichbar sein.

Die LAN- und WLAN-Verbindung sollten nicht gleichzeitig zum selben
Netzwerk bzw. IP-Bereich verbunden sein, da es sonst zu
Verbindungsproblemen kommen kann.

Weitere Informationen hierzu gibt es in der Webinterface-Dokumentation: [LAN-Verbindung](/webinterface/network/lan-connection.md)

## Schritt 3: Firmware-Aktualisierung

Generell empfehlen wir, nach der Installation ein Update der
Geräte-Firmware durchzuführen, um die neusten Funktionen und ggf.
Bugfixes zu erhalten. Besitzt das Netzwerk einen Internetzugriff, so kann
einfach mittels Knopfdruck nach einer neuen Firmware gesucht und diese
installiert werden.

Ist kein Internetzugriff über das Netzwerk möglich, so kann die Firmware
auch extern heruntergeladen und manuell installiert werden.

Weitere Informationen gibt es in der Webinterface-Dokumentation:
[Firmware-Aktualisierung](/docs/webinterface/system/firmware_update.md)

## Schritt 4: Konfiguration

Nachdem der WARP Charger oder WARP Energy Manager nun in ein Netzwerk eingebunden
wurde und über die neuste Firmware verfügt kann mit der Konfiguration begonnen werden.

Die Konfiguration richtet sich nach den individuellen Gegebenheiten.
Ein WARP Charger ist von Werk aus so konfiguriert, dass Ladevorgänge direkt
nach dem Anschließen eines Fahrzeugs beginnen. Die Ladefreigabe per NFC-Tag, Lastmanagement,
das Einrichten anderer Geräte (Stromzähler) oder ein PV-Überschussladen können nun konfiguriert werden.
