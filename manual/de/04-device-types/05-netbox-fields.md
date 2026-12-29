# NetBox-Felder

Über das Format der Bibliothek hinaus darf eine Definition jedes Feld verwenden, das NetBox für Device Types hat. Der Editor liest die nötigen Listen beim Öffnen aus NetBox (nur lesend): Hersteller, Owner, Owner-Gruppen, Plattformen, Tags, Rollen für Inventory Items und die Custom Fields, die für Device Types definiert sind. **Reload from NetBox** liest sie neu.

![Tags, Bilder und Custom Fields](../../images/type-editor-netbox.png)

## Auswahllisten und New...

Hersteller, Owner, Standardplattform sowie Rolle und Hersteller von Inventory Items sind Auswahllisten der NetBox-Objekte. **New...** öffnet einen kleinen Dialog mit den Feldern, die NetBox braucht:

| Objekt | Felder |
| --- | --- |
| Hersteller | Name, Slug, Beschreibung |
| Plattform | Name, Slug, Hersteller, Beschreibung |
| Owner | Name, Owner-Gruppe, Beschreibung |
| Owner-Gruppe | Name, Beschreibung |
| Tag | Name, Slug, Farbe, Beschreibung |
| Rolle für Inventory Items | Name, Slug, Farbe, Beschreibung |

![Ein neuer Owner](../../images/type-new-owner.png)

Der Slug folgt dem Namen, bis Sie ihn ändern. Ein Owner braucht eine Owner-Gruppe; die Liste der Gruppen hat ein eigenes **New...**.

**Create** schreibt das Objekt sofort nach NetBox; der Klick ist die Freigabe. Hat NetBox schon ein Objekt mit diesem Namen oder Slug, wird es ausgewählt, statt ein zweites anzulegen. Nach einem unterbrochenen Anlegen wird nachgesehen, nie wiederholt. Das Objekt wird zurückgelesen, im Schreibverlauf gespeichert und in dem Feld ausgewählt, aus dem der Dialog geöffnet wurde.

## Tags

Tags werden mit ihrem Slug gespeichert. Wählen Sie einen aus der Liste (oder tippen Sie seinen Slug ein) und klicken Sie auf **Add**; ein Klick auf ein Tag entfernt es. **New tag...** legt ein Tag in NetBox an und fügt es hinzu.

## Bilder

**Choose...** wählt ein Bild der Vorder- oder Rückseite (PNG, JPEG, GIF, WebP oder SVG); **Remove** entfernt es. Wirksam wird die Wahl beim Speichern: Die Datei wird nach `elevation-images/<Manufacturer>/<slug>.front.<ext>` (oder `.rear.`) im lokalen Typordner kopiert, wie in der Bibliothek, und die Definition erhält `front_image: true`. Ändern sich Hersteller oder Slug, ziehen die Bilder mit der Definition um. Nach NetBox hochgeladen werden sie, wenn der Typ [importiert](04-import.md) wird.

## Custom Fields

Eine Zeile je Custom Field, das NetBox für Device Types definiert, mit Bezeichnung, Typ und Beschreibung. Auswahlfelder und Ja/Nein-Felder bieten eine Liste; Zahlen werden als Zahlen gespeichert; mehrere Werte werden durch Kommas getrennt. Ein Custom Field in der Datei, das NetBox nicht definiert, bleibt erhalten und wird gekennzeichnet.
