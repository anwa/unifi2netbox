# Wiederherstellen

**⋯ More > Restore NetBox...** schreibt eine Sicherung in ein NetBox.

![NetBox wiederherstellen, nach der Prüfung](../../images/restore-dialog.png)

## Schritte

1. Wählen Sie die Sicherungsdatei mit **Choose...** oder tippen Sie den Pfad ein und klicken Sie auf **Load**. Die Zeile darunter zeigt, woher die Sicherung stammt, ihre NetBox-Version, das Datum und die Zahl der Objekte.
2. **Target NetBox URL**, **API token**, **Verify TLS certificate**: das NetBox, in das geschrieben wird. Vorbelegt sind die Werte aus Settings; sie gelten nur für diese Wiederherstellung und werden nie gespeichert. Tragen Sie hier eine Testinstanz ein, um dorthin wiederherzustellen, ohne Ihre Einstellungen zu ändern. Das Token braucht Schreibrechte für die wiederhergestellten Objektarten.
3. Wählen Sie den **Modus** (siehe unten).
4. Entfernen Sie den Haken bei Bereichen oder Endpunkten, die Sie nicht wiederherstellen möchten.
5. **Check (dry run)** liest das Ziel und zeigt je Endpunkt, was gelöscht, angelegt oder geändert würde, was schon gleich ist und was sich nicht zuordnen lässt. Geschrieben wird nichts.
6. **Restore** fragt nach und startet. Ändern Sie nach der Prüfung Ziel, Modus oder Auswahl, ist eine neue Prüfung nötig.

## Modi

- **Create missing objects**: Objekte, die das Ziel nicht hat, werden angelegt; vorhandene bleiben, wie sie sind.
- **Create missing and update differing objects**: Ändert zusätzlich vorhandene Objekte auf die Werte der Sicherung, auch auf leere Werte (eine Wiederherstellung stellt den alten Stand her). Die Prüfung listet jedes Objekt, das sich ändern würde, mit seinen Feldern; entfernen Sie den Haken bei denen, die ihre aktuellen Werte behalten sollen.
- **Empty NetBox first, then restore**: Löscht die Objekte der gewählten Endpunkte im Ziel und stellt dann wieder her. Vor dem Löschen speichert die Anwendung eine Sicherung des Ziels neben Ihrer Sicherungsdatei (`netbox-backup-<host>-before-restore-<time>.json`), und Sie müssen zur Bestätigung den Hostnamen des Ziels eintippen. Benutzer, Tokens und Berechtigungen werden nie gelöscht.

## Wie Objekte zugeordnet werden

Objekte werden im Ziel über das gefunden, was sie in NetBox kennzeichnet, nicht über ihre ID: den Slug, Name und Standort eines Geräts, Gerät und Name einer Komponente, eine IP-Adresse oder ein Präfix mit seiner VRF, die verbundenen Interfaces eines Kabels und so weiter. Interfaces und andere Komponenten, die NetBox beim Anlegen eines Geräts aus dem Device Type erzeugt, werden deshalb auf die Werte der Sicherung geändert und nicht doppelt angelegt; Komponenten, die die Sicherung nicht hat (weil sie in der Quelle vom Gerät entfernt wurden), werden wieder gelöscht. Das betrifft immer nur Geräte, die dieselbe Wiederherstellung angelegt hat. Ein Objekt ohne kennzeichnende Angabe (zum Beispiel ein Gerät ohne Namen) wird nur angelegt, wenn der Endpunkt im Ziel leer ist; andernfalls wird es als nicht zuordenbar gemeldet.

## Reihenfolge und Absicherung

- Objekte werden in der Reihenfolge ihrer Abhängigkeiten angelegt: Hersteller vor Device Types, Device Types vor Geräten, Geräte vor Interfaces, Interfaces vor IP-Adressen und Kabeln. Verweise, die im Kreis führen würden (die primäre IP eines Geräts zeigt auf eine IP-Adresse an einem Interface dieses Geräts), werden gesetzt, sobald die Objekte vorhanden sind.
- Unmittelbar vor dem Schreiben vergleicht die Anwendung das Ziel mit der Prüfung und bricht ab, wenn es sich inzwischen geändert hat.
- Objekte werden in Stapeln angelegt. Wird ein Stapel unterbrochen, sieht die Anwendung nach, was NetBox angelegt hat, statt ihn noch einmal zu senden.
- **Cancel** hält nach dem aktuellen Schritt an; was schon geschrieben ist, bleibt.
- Am Ende zählt die Anwendung die Objekte je Endpunkt (Zurücklesen) und speichert den Lauf im [Schreibverlauf](../05-applying/03-write-history.md).
