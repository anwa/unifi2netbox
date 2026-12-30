## Stimmt die Dokumentation noch mit dem Netzwerk überein?

Ein neuer Access Point, ein umgesteckter Switch, ein geändertes VLAN: In UniFi ist das schnell erledigt, in NetBox bleibt es oft liegen. unifi2netbox liest das Inventar aus UniFi, vergleicht es mit NetBox und zeigt dir jeden Unterschied. Du entscheidest, was übernommen wird. UniFi wird nur gelesen, und NetBox ändert sich erst nach deiner Bestätigung.

## Was das Programm kann

**Geräte abgleichen**

- **Zuordnung:** Findet zu jedem UniFi-Gerät das passende in NetBox, erst nach Name, dann nach Seriennummer, dann nach MAC-Adresse. Mehrdeutige Treffer meldet es als Konflikt, statt zu raten.
- **Neue Geräte:** Legt sie mit Gerätetyp, Rolle, Standort und Status an. Ein eindeutig passender Gerätetyp ist schon vorgeschlagen.
- **Geänderte Geräte:** Zeigt die Werte aus UniFi und NetBox nebeneinander. Name, Seriennummer, Standort und Firmware wählst du einzeln aus.
- **Firmware und Management-IP:** Trägt die Firmware in das Custom Field `firmware` ein und die Management-Adresse als primäre IPv4.
- **Nur in NetBox:** Listet Geräte, die UniFi nicht mehr meldet. Entscheiden und löschen musst du selbst.

**Netzwerke, Ports und Kabel**

- **Networks:** VLANs in einer eigenen VLAN-Gruppe für den Standort, dazu die passenden Präfixe.
- **Interfaces:** Modus, VLANs, Beschreibung, feste Geschwindigkeit und PoE der Switch-Ports auf den zugehörigen NetBox-Interfaces.
- **Cables:** Schlägt Kabel aus Uplink- und LLDP-Daten vor. Was zweimal belegt ist, ist schon angehakt.
- **Addresses:** DHCP-Bereiche als IP-Bereiche und feste Client-Adressen als reservierte IP-Adressen.
- **Wireless:** WLANs mit Status, Anmeldeart und VLAN, ohne das Kennwort zu lesen.
- **Modules:** Gesteckte SFP-Module als Inventar des Geräts.

**Mehr als UniFi Network**

- **UniFi Protect:** Rekorder und Kameras.
- **UniFi Access:** Hubs, Leser und Türsprechstellen.
- **UniFi Drive:** Ein UNAS mit seinen Laufwerken.

**Gerätetypen**

- **Suchen:** In NetBox, in deinem lokalen Ordner und in der Devicetype-Library der NetBox-Community.
- **Editor:** Gerätetypen als Tabelle oder YAML bearbeiten und prüfen, auf Wunsch mit Daten von techspecs.ui.com.
- **Importieren:** Fehlt der gewählte Typ in NetBox, wird er als eigener, sichtbarer Schritt angelegt.
- **Mit NetBox abgleichen:** Vergleicht deine Definitionen mit NetBox und überträgt Werte in beide Richtungen, einzeln oder alle auf einmal.

**Sicher schreiben**

- **Probelauf:** Prüft alles und schreibt nichts.
- **Vor dem Schreiben** liest das Programm UniFi und NetBox noch einmal. Was sich seit der Vorschau geändert hat, wird übersprungen.
- **Nach dem Schreiben** liest es jeden Wert zurück und markiert ihn als bestätigt oder abweichend.
- **Schreibverlauf:** Bewahrt jeden Lauf mit seinen Ergebnissen auf.

**NetBox sichern und wiederherstellen**

- **Sichern:** Speichert die Daten von NetBox in einer JSON- oder YAML-Datei, auf Wunsch mit Bildern.
- **Wiederherstellen:** Schreibt eine Sicherung in dieselbe oder eine andere NetBox, nach einer Prüfung mit Probelauf. Du kannst nur Fehlendes anlegen, Abweichendes angleichen oder NetBox vorher leeren. Vor dem Leeren sichert das Programm das Ziel und verlangt den Namen des Servers.

**Außerdem**

- **Verbindungen im Blick:** Die Kopfzeile zeigt, ob jeder Dienst erreichbar ist.
- **Handbuch im Programm** mit F1, auf Deutsch und Englisch, mit Volltextsuche. Helles und dunkles Design.
- **Export:** Die Rohdaten aus UniFi lassen sich zur Fehlersuche speichern.

## Erste Schritte

Du brauchst **NetBox 4.7** mit einem API-Token und **UniFi Network** mit einem lokalen API-Schlüssel. Portkonfiguration, SFP-Module, WLANs und DHCP-Daten gibt es ab UniFi Network 11.0. Zum Ansehen genügen Leserechte in NetBox.

**Windows 11**

1. Lade das Setup herunter und starte es. Administratorrechte sind nicht nötig, Python ist enthalten.
2. Das Setup ist nicht signiert, deshalb kann Windows vor einem unbekannten Herausgeber warnen. Vergleiche die Prüfsumme mit `SHA256SUMS.txt` auf GitHub, dann wähle **Weitere Informationen** und **Trotzdem ausführen**.

**Ubuntu (x64)**

1. Lade das `.deb`-Paket herunter und installiere es mit `sudo apt install ./unifi2netbox_<Version>_amd64.deb`.
2. Starte das Programm aus dem Anwendungsmenü oder mit `unifi2netbox`.

Für andere Linux-Systeme gibt es ein Archiv: `unifi2netbox-<Version>-linux-x86_64.tar.gz` entpacken und darin `unifi2netbox/unifi2netbox` starten.

**Danach**

1. Trage unter **Settings** die Adressen und Schlüssel ein und wähle den NetBox-Standort und die Standardrolle.
2. Klicke auf **Refresh**. Dabei wird nur gelesen.
3. Sieh dir die Unterschiede an, wähle aus, und mach mit **Dry run** einen Probelauf, bevor du mit **Apply** schreibst.

Eine neuere Version installierst du einfach darüber. Deine Einstellungen bleiben erhalten.

## Daten und Netzwerk

- Einstellungen, die letzten gelesenen Bestände und der Schreibverlauf liegen auf deinem Computer: unter Windows in `%LOCALAPPDATA%\unifi2netbox`, unter Linux in `~/.config/unifi2netbox`. Beim Deinstallieren bleibt der Ordner erhalten.
- API-Schlüssel und Tokens stehen dort **im Klartext**. Schütze den Ordner und verwende Schlüssel mit möglichst wenig Rechten.
- Das Programm spricht mit deinem NetBox und deinen UniFi-Konsolen. Zertifikate werden geprüft, eine eigene Zertifizierungsstelle kannst du angeben.
- Ins Internet geht es nur auf deinen Klick: zu GitHub für die Devicetype-Library und zu techspecs.ui.com für Produktdaten. Übertragen wird dabei höchstens ein Modell- oder Dateiname. Beides lässt sich abschalten.
- Sicherungen liegen dort, wo du sie speicherst. Sie enthalten die Daten deines Netzwerks, aber keine Benutzer, Tokens, Rechte oder Geheimnisse.

## Grenzen

- Die Oberfläche gibt es nur auf Englisch, das Handbuch auf Deutsch und Englisch.
- Der Abgleich geht nur in eine Richtung: von UniFi nach NetBox. In UniFi ändert das Programm nichts.
- Der Abgleich ist für eine UniFi-Installation und einen Standort gemacht.
- Beim Abgleich löscht das Programm nichts. Gelöscht wird nur, wenn du es ausdrücklich wählst: eine einzelne Vorlage beim Abgleich eines Gerätetyps oder Objekte beim Wiederherstellen.
- Standorte und Rollen legt es nicht an, außer beim Wiederherstellen. Port-Bündel (LAG) zeigt es nur an.
- Die Linux-Pakete werden automatisch gebaut und ohne Bildschirm getestet. Auf einem echten Linux-Desktop sind sie noch nicht geprüft.
