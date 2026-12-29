# Einen Device Type wählen

Im Detailbereich eines neuen Geräts zeigt **Device type** den gewählten Typ oder *No device type chosen*. Klicken Sie auf **Choose...**, um die Auswahl zu öffnen.

![Ein neues Gerät ohne Device Type](../../images/review-new-device-type.png)

## Die Auswahl

![Die Auswahl der Device Types](../../images/type-picker.png)

Die Auswahl funktioniert wie der NetBox-Dialog *Select device type*:

- **Links**: die Filterkriterien. Haken Sie ein Kriterium an, um es rechts als Zeile hinzuzufügen; entfernen Sie den Haken, um es wegzunehmen. Zu Beginn sind Search, Manufacturer und Source angehakt.
- **Rechts oben**: eine Zeile je Kriterium. Manufacturer und Source haben einen Operator (*is* / *is not*), die anderen einen Wert. **Search** (oder die Eingabetaste in einem Textfeld) startet die Suche.
- **Ergebnisse**: das Modell in Fettschrift, darunter Hersteller, Teilenummer und Quelle. Typen, die zum UniFi-Modell passen, stehen zuerst und tragen den Zusatz *matches the UniFi model*.

| Kriterium | Filtert nach |
| --- | --- |
| Search | Modell, Teilenummer und Dateiname, auch in UniFi-Schreibweise (`USW Pro 24` findet `USW-Pro-24`) |
| Manufacturer, Source | genauer Hersteller; NetBox, Local oder Library |
| Part number | Text in der Teilenummer |
| Rack height, Full depth, Airflow, Weight | Eigenschaften der Definition (Gewicht: höchstens) |
| Has interfaces, PoE, SFP/SFP+, console, power ports, module bays | Komponenten der Definition |

Zu NetBox-Typen und zu noch nicht heruntergeladenen Dateien der Bibliothek liegen keine Angaben über Komponenten vor; solche Filter überspringen sie, und der Hinweis nennt ihre Zahl.

## Quellen

- **NetBox**: die Device Types, die NetBox schon hat; importiert wird nichts.
- **Local**: Definitionen in Ihrem [lokalen Typordner](03-folder-and-library.md).
- **Library**: die devicetype-library der netbox-community. **Refresh library** liest ihren Index von GitHub (auch unter Settings > Device types).

Wählen Sie einen Typ aus Local oder Library, wird er mit *imported on apply* gekennzeichnet; siehe [In NetBox importieren](04-import.md).

## Neue Definition

**New...** öffnet den [Editor](02-editor.md) mit einem Entwurf aus den UniFi-Daten des Geräts. Bei Ubiquiti-Modellen schlägt die Anwendung das Modell außerdem bei techspecs.ui.com nach. Speichern Sie den Entwurf, wird er zum Typ des Geräts.
