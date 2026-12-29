# Mit NetBox abgleichen

Der Editor liest beim Öffnen (und mit **Reload from NetBox**) alle Device Types aus NetBox und vergleicht jede lokale Definition mit ihrem Typ in NetBox: über den Slug, sonst über Hersteller und Modell oder Teilenummer.

![Unterschiede zu NetBox im Editor](../../images/type-editor-diff.png)

## Unterschiede sehen

- Der Baum färbt jede Datei: **grün** gleich wie in NetBox, **gelb** abweichend, **rot** nicht in NetBox. NetBox-Typen ohne lokale Datei werden nicht aufgelistet; mit **New > From NetBox...** holen Sie sich einen.
- Über den Attributen fasst eine Zeile die Unterschiede zusammen.
- Ein abweichendes Feld oder eine abweichende Zelle einer Vorlage ist **gelb**; der Tooltip zeigt den NetBox-Wert. Wählen Sie nach einem Rechtsklick **Use NetBox value**, um ihn zu übernehmen (bei einer Vorlagenzeile auch **Use NetBox values for this row**). Bei Tags, Custom Fields und Bildern geht das genauso.
- Vorlagenzeilen, die es nur in NetBox gibt, stehen **ausgegraut** unter den Zeilen der Definition (mit *NetBox* gekennzeichnet); ein Rechtsklick und **Add to the definition** übernimmt eine davon. Zeilen, die es nur in der Datei gibt, haben einen **roten** Namen.
- Register mit Unterschieden tragen einen Punkt.

## Einen Typ abgleichen

**Sync with NetBox** speichert zuerst die Definition (nach Rückfrage) und öffnet die Unterschiede, eine Zeile für jeden, mit einer Wahl:

- **Local**: NetBox erhält den Wert der Datei. Eine Vorlage, die es nur in der Datei gibt, wird in NetBox angelegt.
- **NetBox**: Die Datei erhält den Wert aus NetBox. Eine Vorlage, die es nur in NetBox gibt, wird in die Datei aufgenommen; eine, die es nur in der Datei gibt, wird daraus entfernt.
- **Skip**: Nichts ändert sich.
- **Delete in NetBox** (nur bei einer Vorlage, die es nur in NetBox gibt): Die Vorlage wird in NetBox gelöscht. Das ist nie vorausgewählt, auch nicht durch **Overwrite NetBox**. Vorhandene Geräte behalten die Komponenten, die daraus entstanden sind. Ein Inventory Item lässt sich nur zusammen mit seinen untergeordneten Items löschen (NetBox würde sie mitlöschen).

![Mit NetBox abgleichen](../../images/type-sync.png)

**Overwrite NetBox** wählt überall Local, wo es möglich ist, **Take all from NetBox** umgekehrt NetBox. Ein Wert, der in der Datei fehlt, löscht nie den Wert in NetBox. Eine Definition, die noch nicht in NetBox ist, wird stattdessen importiert.

**Apply** prüft zuerst NetBox (nur lesend):

- **Hindernisse** halten den Abgleich an und stehen in Rot: eine neue Rack-Höhe, bei der ein eingebautes Gerät ein anderes überlappen oder aus seinem Rack ragen würde, eine Höhe von 0 HE bei eingebauten Geräten, eine geänderte Tiefe, durch die sich Geräte überlappen, eine geänderte Subdevice-Rolle, während Geräte als Child eingebaut sind, in Geräteschächten sitzen oder in ihren Schächten Geräte enthalten, und ein Modell, das ein anderer NetBox-Typ schon hat.
- **Warnungen** stehen in der Bestätigung: Feldänderungen, die sofort für alle Geräte des Typs gelten (mit deren Zahl), und Änderungen an Vorlagen.

Die Bestätigung listet jeden Schritt. Ist **Dry run** angehakt, führt die Anwendung alle Lesevorgänge und Prüfungen aus und schreibt nichts. Andernfalls liest sie den Typ neu und bricht ab, wenn sich NetBox seit dem Vergleich geändert hat, sucht Owner, Plattform, Tags, Rollen und Hersteller nach Namen (fehlt etwas, bricht der Abgleich ab), schreibt die Schritte, sieht nach unterbrochenem Anlegen nach, statt es zu wiederholen, und liest NetBox zurück (*verified*, wenn jeder gewählte Wert angekommen ist). Für die Datei gewählte NetBox-Werte werden in ihr gespeichert. Jeder Lauf steht im Schreibverlauf.

## Alle abgleichen

**Sync all...** listet jede gelbe und rote Definition mit einem Kontrollkästchen: Gelbe überschreiben NetBox mit den lokalen Werten, rote werden importiert. Die Anwendung prüft zuerst alle und fragt dann einmal, mit Schritten und Warnungen je Typ; blockierte Typen werden übersprungen. Um je Wert zu entscheiden, verwenden Sie **Sync with NetBox** beim einzelnen Typ.

## Geräte, die den Typ schon verwenden

- Feldänderungen (Modell, Teilenummer, Höhe, Luftstrom, Gewicht, Owner, Tags, ...) gelten sofort für jedes Gerät des Typs.
- Änderungen an Vorlagen, auch gelöschte Vorlagen, gelten nur für später angelegte Geräte. NetBox fügt vorhandenen Geräten keine Komponenten hinzu und entfernt keine, und die Anwendung tut das auch nicht.
- NetBox lehnt Änderungen ab, die nicht zu eingebauten Geräten passen; die Prüfungen der Anwendung fangen die üblichen Fälle ab, bevor etwas geschrieben wird.
- Ein Device Type, den Geräte verwenden, lässt sich nicht löschen, und die Anwendung löscht nie Device Types.
