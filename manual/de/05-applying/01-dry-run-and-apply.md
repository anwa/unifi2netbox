# Probelauf und Schreiben

## Die Leiste zum Schreiben

Die Leiste am unteren Rand des Fensters fasst die Auswahl zusammen und hat drei Bedienelemente:

- **Select all** / **Select none**: für die gerade angezeigte Liste.
- **Dry run (no changes)**: Ist der Haken gesetzt, heißt der Knopf **Dry run N changes**, und nichts wird geschrieben.
- **Apply N changes**: öffnet die Bestätigung.

## Bestätigung

![Die Bestätigung vor dem Schreiben](../../images/confirm-apply.png)

Der Dialog zählt, was geschrieben wird (Custom Field, neue und geänderte Geräte, VLANs, Präfixe, VLAN-Gruppe, Interfaces, Kabel, Management-IPs, WLANs, IP-Bereiche, reservierte IPs, Items für Laufwerke und SFP-Module) und nennt die ersten Gerätenamen. Was den Lauf blockiert (zum Beispiel ein neues Gerät ohne Rolle), steht in Rot und verhindert ihn; Warnungen stehen in Gelb.

Klicken Sie auf **Apply N changes**, um zu schreiben, oder auf **Cancel**.

## Probelauf

Ein Probelauf führt jede Prüfung eines echten Laufs aus (UniFi und NetBox werden neu gelesen, Dubletten gesucht, zwischenzeitliche Änderungen erkannt) und meldet für jede Änderung, was geschehen würde, schreibt aber nichts. Seine Ergebnisse erscheinen in der Tabelle und im [Schreibverlauf](03-write-history.md).

## Nach einem Lauf

- Der Hinweisbalken fasst den Lauf zusammen: Erfolge, Fehler, übersprungene Änderungen und das Ergebnis des Zurücklesens.
- Jede Zeile zeigt **Verified**, **Written**, **Skipped** oder **Failed**; der Detailbereich zeigt die Meldung.
- Klicken Sie im Hinweisbalken auf **Refresh now**: Geschriebene Zeilen zeigen danach *In sync*, und Zeilen, die davon abhängen (zum Beispiel VLANs an Interfaces nach neuen VLANs), werden geplant.

## Ein einzelnes Gerät schreiben

**Apply this device** im Detailbereich eines Geräts schreibt nur dieses Gerät (mit Firmware und Management-IP). Netzwerke, Interfaces, Kabel, WLANs, IP-Bereiche, Reservierungen und Module werden nur mit **Apply N changes** geschrieben.
