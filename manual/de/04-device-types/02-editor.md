# Der Editor für Device Types

Öffnen Sie ihn mit **Device types** in der Kopfzeile, mit **⋯ More > Device types...** oder mit **New...** in der Auswahl.

![Der Editor in der Tabellenansicht](../../images/type-editor-table.png)

- **Links**: Ihr lokaler Typordner als Baum, ein Ordner je Hersteller. Ein Klick auf eine Datei öffnet sie. Ihre Farbe zeigt das Verhältnis zu NetBox: grün (gleich), gelb (abweichend) oder rot (nicht in NetBox); der Tooltip nennt die Unterschiede. Dateien, die Sie von Hand in den Ordner kopieren, erscheinen sofort. Siehe [Mit NetBox abgleichen](06-netbox-sync.md).
- **Rechts**: die gewählte Definition. **Table** und **YAML** wechseln die Ansicht; beide bearbeiten dieselbe Definition.
- **Werkzeugleiste**:
  - **New**: aus NetBox, aus der devicetype-library oder von Hand (siehe unten).
  - **Save**, **Revert**, **Delete** (fragt vorher; nur lokale Dateien und ihre Bilder), **Validate**.
  - **Refresh** liest den Ordner neu; **Copy YAML** kopiert die Definition in die Zwischenablage; **Open folder** öffnet den Ordner.
  - **Reload from NetBox** liest die Auswahllisten und die Device Types aus NetBox neu (daneben zeigt der Editor, wie viele es sind).
  - **Sync with NetBox** und **Sync all...** (siehe [Mit NetBox abgleichen](06-netbox-sync.md)).

Ein Klick auf den Titel eines Abschnitts (Attributes, Comments, NetBox, Components, Validation) klappt ihn zu oder wieder auf; zugeklappte Abschnitte geben ihren Platz an die offenen ab, was auf kleinen Bildschirmen hilft. Ziehen Sie die Linien zwischen den Abschnitten, um ihre Höhe zu ändern, und die Linie neben dem Baum für seine Breite. Der Editor merkt sich zugeklappte Abschnitte, diese Größen sowie Größe und Position des Fensters für das nächste Mal.

## Neue Definitionen

**New** fragt, womit Sie beginnen möchten:

- **From NetBox...**: eine Auswahl der Device Types in NetBox. Der gewählte Typ öffnet sich als ungespeicherte Definition mit allen Feldern und Vorlagen; speichern Sie ihn, um ihn im lokalen Ordner zu behalten.
- **From the devicetype-library...**: eine Auswahl aus der Bibliothek (aktualisieren Sie dort bei Bedarf den Index); die Datei wird heruntergeladen und öffnet sich ungespeichert.
- **Manual**: eine leere Definition.

## Tabellenansicht

- **Attributes**: eine Zeile je Feld mit einer Erklärung. Pflichtfelder sind mit `*` gekennzeichnet. Felder mit festen Werten (Luftstrom, Kühlverfahren, Gewichtseinheit, ja/nein) bieten eine Liste. **Manufacturer**, **Owner** und **Default platform** (Hersteller, Owner und Standardplattform) sind Auswahllisten der Objekte in NetBox; Sie können auch einen Namen eintippen. **New...** legt das Objekt in NetBox an (siehe [NetBox-Felder](05-netbox-fields.md)). End of Life ist ein Datum: Tippen Sie es ein (`YYYY-MM-DD`), wählen Sie es über den Kalenderknopf oder entfernen Sie es mit **×**. Custom Fields mit Datum funktionieren genauso.
- **Comments**: freier Text, zum Beispiel der Link zu techspecs.
- **NetBox**: Tags, Bild der Vorder- und Rückseite und Custom Fields (siehe [NetBox-Felder](05-netbox-fields.md)).
- **Components**: ein Register je Vorlagenart (Konsolenports, Stromanschlüsse und Steckdosen, Interfaces, Front- und Rear-Ports, Portzuordnungen, Modul- und Geräteschächte, Inventory Items, Kühlungseinlässe und -auslässe). **Add row** fügt eine Zeile hinzu; **Remove selected** entfernt die gewählten Zeilen oder die Zeile, die Sie gerade bearbeiten; ein Rechtsklick auf eine Zeile bietet **Remove this row**. Fahren Sie mit der Maus über eine Spaltenüberschrift, um ihre Bedeutung zu sehen. Anschluss-, PoE- und Kühlungsarten stehen als Listen bereit. Spalten, die eine andere Komponente nennen (der Stromanschluss einer Steckdose, Parent oder Bridge eines Interface, Front- und Rear-Port einer Portzuordnung, der Einlass eines Kühlungsauslasses, Parent und Komponente eines Inventory Items), sind Auswahllisten der Komponenten dieser Definition; Rollen und Hersteller von Inventory Items kommen aus NetBox.

Werte, die Sie nicht ändern, behalten ihre ursprüngliche Schreibweise; eine Datei aus der Bibliothek wird also unverändert zurückgespeichert.

## YAML-Ansicht

![Der Editor in der YAML-Ansicht](../../images/type-editor-yaml.png)

Die Datei als Text. Ungültiges YAML wird gemeldet, und Sie bleiben in dieser Ansicht, bis es berichtigt ist.

## Prüfung

Die Liste unten zeigt Probleme nach dem Öffnen, nach dem Speichern und nach **Validate**:

- **Fehler**: das Schema (Pflichtfelder, erlaubte Werte, unbekannte Felder) und die Beitragsregeln der Bibliothek: Der Dateiname ist das Modell oder die Teilenummer, der Ordner ist der Hersteller, der Slug beginnt mit dem Hersteller und endet mit Modell oder Teilenummer (jeweils in Slug-Schreibweise), keine leeren Werte, keine doppelten Komponentennamen, ein Gewicht braucht eine Einheit. Ein Verweis auf eine Komponente muss eine Komponente dieser Definition nennen (zum Beispiel den Stromanschluss einer Steckdose), und eine Komponente kann nicht ihr eigener Parent sein.
- **Warnungen**: Die Bibliothek empfiehlt Gewicht, Gewichtseinheit und Luftstrom. Ein Hersteller, Owner, eine Plattform, ein Tag, eine Rolle für Inventory Items oder ein Custom Field, das NetBox nicht hat, ist eine Warnung; der Import hält an, bis es vorhanden ist.

Beim Speichern mit Fehlern wird vorher gefragt. Die Datei wird als `device-types/<Manufacturer>/<part number or model>.yaml` gespeichert; ändern Sie Modell oder Teilenummer, wird sie umbenannt.

## techspecs.ui.com (UniFi-Modelle)

Bei Definitionen von Ubiquiti bietet eine Zeile **Look up specs**. Die Anwendung findet die Produktseite über Teilenummer oder Modell oder verwendet die URL der Seite, die Sie einfügen (zum Beispiel `https://techspecs.ui.com/unifi/door-access/ua-intercom?s=eu`). Die Abfrage füllt nur Lücken: Teilenummer, Rack-Höhe, Gewicht, den Link zu techspecs und, falls die Definition keine hat, Interfaces aus der Anordnung der Ports. Von Ihnen eingetragene Werte bleiben erhalten. Definitionen anderer Hersteller füllen Sie von Hand aus.
