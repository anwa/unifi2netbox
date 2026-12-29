# In NetBox importieren

Ein neues Gerät, dessen gewählter Typ eine lokale Definition oder eine Definition der Bibliothek ist, zeigt den Typ als *imported on apply*, mit einem Kontrollkästchen **Import this device type into NetBox**.

![Ein gewählter lokaler Typ, der beim Schreiben importiert wird](../../images/review-device-type-import.png)

## Was beim Schreiben geschieht

Der Import läuft direkt nach dem Custom Field und bevor ein Gerät geschrieben wird:

1. NetBox wird neu gelesen. Gibt es inzwischen einen Typ mit demselben Slug, wird dieser verwendet und nichts angelegt.
2. Owner, Standardplattform, Tags, Rollen für Inventory Items und Hersteller, die die Definition nennt, werden in NetBox gesucht. Fehlt etwas davon, wird für diesen Typ nichts geschrieben (siehe unten).
3. Der Device Type wird mit allen Feldern angelegt: Modell, Slug, Teilenummer, Höhe, Tiefe, Ausschluss aus der Auslastung, Luftstrom, Kühlverfahren, Gewicht, End of Life, Owner, Standardplattform, Tags, Custom Fields, Beschreibung und Kommentare.
4. Seine Komponentenvorlagen werden in einer Reihenfolge angelegt, in der alle Verweise gültig sind: Konsolenports und Konsolenserver-Ports, Stromanschlüsse und Steckdosen, Interfaces (Parents und Bridges werden gesetzt, sobald alle vorhanden sind), Rear-Ports, Front-Ports mit ihren Portzuordnungen, Modulschächte, Geräteschächte, Kühlungseinlässe und -auslässe und Inventory Items (Parents zuerst, mit Rollen, Herstellern und Komponenten).
5. Lokale Bilder von Vorder- und Rückseite werden hochgeladen.
6. Der Typ wird zurückgelesen: Felder, Anzahl der Vorlagen und Bilder (*Verified* oder *Mismatch*).
7. Die neuen Geräte werden mit dem neuen Typ angelegt.

Die Leiste zum Schreiben und die Bestätigung zählen die Device Types mit. Ein Probelauf prüft alles und legt nichts an.

## Wann die Anwendung nicht importiert

| Situation | Was Sie sehen |
| --- | --- |
| NetBox hat denselben Hersteller mit demselben Modell oder derselben Teilenummer schon | Der vorhandene Typ wird verwendet; importiert wird nichts. |
| Der Hersteller fehlt in NetBox | Blockiert: Legen Sie ihn mit **New...** im Editor (oder in NetBox) an und aktualisieren Sie. |
| Owner, Plattform, Tag, Rolle für Inventory Items oder Hersteller eines Items fehlt | Der Import wird übersprungen, bevor etwas geschrieben wird (auch im Probelauf); wählen oder legen Sie das Fehlende im Editor an. |
| Die Definition hat `front_image` oder `rear_image`, aber keine lokale Datei | Import ohne dieses Bild; ein Hinweis nennt das. |
| Die Definition hat Typen von Modulschächten | Import ohne diese; tragen Sie sie in NetBox ein. |
| Die Definition ist ungültig | Blockiert: Berichtigen Sie sie im Editor. |
| Der Import ist nicht angehakt | Die Geräte, die den Typ brauchen, werden nicht geschrieben. |

Schlägt das Hochladen eines Bildes fehl, wird das gemeldet, der Typ bleibt aber bestehen. Schlägt der Import fehl, werden die davon abhängigen Geräte mit Angabe des Grundes übersprungen; so entsteht kein Gerät mit falschem Typ. Nach einem unterbrochenen Anlegen wird in NetBox nachgesehen, nie blind wiederholt.
