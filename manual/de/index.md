# Übersicht

unifi2netbox vergleicht, was Ihre UniFi-Konsolen melden, mit dem, was NetBox dokumentiert, zeigt jeden Unterschied in einem Prüffenster und schreibt nur die von Ihnen ausgewählten Änderungen nach NetBox. UniFi wird immer nur gelesen.

Die Oberfläche der Anwendung ist englisch. Namen von Knöpfen, Menüs und Feldern stehen in diesem Handbuch deshalb so, wie sie im Programm erscheinen.

![Das Prüffenster nach einer Aktualisierung](../images/review-overview.png)

## Der Ablauf in vier Schritten

1. **Verbinden.** Geben Sie in **Settings** URL und API-Token von NetBox sowie URL und API-Schlüssel der UniFi-Network-Konsole ein. Optional: UniFi Protect, UniFi Access und UniFi Drive. Siehe [Erste Schritte](01-getting-started/index.md).
2. **Aktualisieren.** **Refresh** (F5) liest beide Inventare und vergleicht sie. Geschrieben wird dabei nichts. Siehe [Die erste Aktualisierung](01-getting-started/03-first-refresh.md).
3. **Prüfen.** Sehen Sie neue und geänderte Geräte, Netzwerke, Interfaces, Kabel, Adressen, WLANs und Module durch. Jede Änderung hat ein Kontrollkästchen. Siehe [Das Prüffenster](03-review/index.md).
4. **Schreiben.** **Apply N changes** fragt einmal nach und schreibt die ausgewählten Änderungen; **Dry run** probiert sie vorher aus. Siehe [Änderungen schreiben](05-applying/index.md).

## Was die Anwendung nach NetBox bringt

| UniFi | NetBox |
| --- | --- |
| Gateways, Switches, Access Points (dazu Hardware von Protect, Access und UNAS) | Geräte mit Name, Seriennummer, Standort, Device Type, Rolle und Status |
| Modelle, die NetBox nicht kennt | Device Types aus Ihrem lokalen Ordner oder der devicetype-library, oder im Editor geschrieben |
| Firmware-Version | Custom Field `firmware` am Gerät |
| Management-IP | Primäre IPv4-Adresse auf einem Interface `Management` |
| Netzwerke (VLANs und Subnetze) | VLAN-Gruppe `UniFi <site>`, VLANs und Präfixe |
| Portkonfiguration | Modus des Interface, VLANs, Beschreibung, feste Geschwindigkeit und Duplex, PoE |
| Uplinks und LLDP-Nachbarn | Kabel zwischen Interfaces |
| SFP-Module, UNAS-Laufwerke | Inventory Items |
| WLANs | Wireless LANs (nie die Passphrase) |
| DHCP-Pools und feste Client-IPs | IP-Bereiche und reservierte IP-Adressen |

[Was geschrieben wird](06-reference/01-what-is-written.md) führt jedes Feld auf.

## Sicherheitsregeln, an die sich die Anwendung immer hält

- **UniFi wird nie geschrieben.** Alle UniFi-Anfragen lesen nur.
- **Nichts wird gelöscht.** Geräte, die es nur in NetBox gibt, werden Ihnen zur Prüfung angezeigt; bei Bedarf löschen Sie sie selbst. Es gibt zwei Ausnahmen, die Sie jeweils selbst wählen und bestätigen: **Delete in NetBox** für eine Komponentenvorlage beim [Abgleich eines Device Type](04-device-types/06-netbox-sync.md) und eine [Wiederherstellung](07-backup-restore/02-restore.md).
- **Nur angehakte Änderungen werden geschrieben,** und zwar nach einer Bestätigung.
- **Vor dem Schreiben** werden UniFi und NetBox noch einmal gelesen; was sich seit der Vorschau geändert hat, wird übersprungen statt überschrieben.
- **Nach dem Schreiben** wird jede Änderung aus NetBox zurückgelesen und mit *Verified*, *Mismatch* oder *Not verified* gekennzeichnet. Jeder Lauf wird im [Schreibverlauf](05-applying/03-write-history.md) gespeichert.
- **Fehlende UniFi-Werte löschen nie Werte in NetBox,** und vorhandene NetBox-Daten, die an einer heiklen Stelle abweichen (eine andere primäre IP, ein anderes VLAN an einem Präfix), werden als Konflikt gemeldet statt überschrieben.
- **Nur ein Custom Field:** Die Anwendung legt allein das Custom Field `firmware` an, und nur als sichtbaren, abwählbaren Schritt. Device Types entstehen nur aus einer von Ihnen gewählten Definition, ebenfalls als sichtbarer Schritt; Hersteller, Owner, Tags, Plattformen und Rollen für Inventory Items nur aus einem bestätigten Dialog **New...**; Standorte und Rollen nur bei einer Wiederherstellung.

## Wie es weitergeht

- Neu hier: [Installation](01-getting-started/01-installation.md), danach [Der erste Start](01-getting-started/02-first-start.md).
- Einstellungen je Dienst: [Einstellungen](02-settings/index.md).
- Ein Rundgang durch das Fenster: [Das Prüffenster](03-review/index.md).
- Ein Modell fehlt in NetBox: [Device Types](04-device-types/index.md).
- Ein ganzes NetBox sichern oder wiederherstellen: [Sichern und wiederherstellen](07-backup-restore/index.md).
- Etwas funktioniert nicht: [Fehlerbehebung](06-reference/04-troubleshooting.md).

Dieses Handbuch öffnen Sie jederzeit mit **Manual** in der Kopfzeile oder mit **F1**. Der Baum links zeigt alle Kapitel und Seiten; Links zwischen den Seiten, **Back**, **Forward** und **Overview** funktionieren wie in einem Browser. Das Handbuch öffnet sich auf Deutsch; der Knopf **English** daneben zeigt dieselbe Seite auf Englisch, und **Deutsch** führt zurück. Die Wahl wird für das nächste Mal gespeichert.

Zum Suchen tippen Sie in das Feld oben rechts (**Ctrl+F**, auf deutschen Tastaturen Strg+F). Die Seiten, die alle Ihre Wörter enthalten, ersetzen den Baum, die besten Treffer zuerst, jede mit ihrem Kapitel und einem kurzen Auszug. Klicken Sie auf einen Treffer (oder drücken Sie **Enter** für den ersten): Die Wörter werden auf der Seite markiert, und die Seite springt zum ersten; **F3** und **Shift+F3** (Umschalt+F3) gehen zum nächsten und vorherigen. **Escape** oder ein geleertes Feld bringt den Baum zurück.

![Dieses Handbuch in der Anwendung](../images/manual-window.png)
