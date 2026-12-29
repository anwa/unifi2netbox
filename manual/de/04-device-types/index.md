# Device Types

Ein neues Gerät lässt sich in NetBox nur mit einem **Device Type** anlegen (zum Beispiel *Ubiquiti U6 Pro*). Neue UniFi-Modelle fehlen in NetBox oft. Die Anwendung hilft auf mehreren Wegen:

1. [Einen Device Type wählen](01-choosing.md): Eine Auswahl durchsucht NetBox, Ihren lokalen Typordner und die [devicetype-library der netbox-community](https://github.com/netbox-community/devicetype-library).
2. [Der Editor für Device Types](02-editor.md): Schreiben oder vervollständigen Sie eine Definition, bei UniFi-Modellen mit Daten aus UniFi und von techspecs.ui.com, dazu die [NetBox-Felder](05-netbox-fields.md) (Owner, Plattform, Tags, Custom Fields, Bilder) mit Auswahllisten aus NetBox.
3. [In NetBox importieren](04-import.md): Eine gewählte Definition, die NetBox noch nicht hat, wird beim Schreiben angelegt, als Schritt, den Sie sehen und abwählen können.
4. [Mit NetBox abgleichen](06-netbox-sync.md): Der Editor zeigt, worin sich jede lokale Definition von ihrem Device Type in NetBox unterscheidet, und gleicht sie ab, je Wert oder indem NetBox überschrieben wird, nach Prüfungen, die eingebaute Geräte schützen.

[Der lokale Typordner und die Bibliothek](03-folder-and-library.md) erklärt, wo Definitionen liegen und wie Sie sie zur Bibliothek beitragen.

## Regeln

- Definitionen behalten die Form der devicetype-library (YAML-Aufbau, Dateinamen, Slugs) und werden gegen deren Schema und Beitragsregeln geprüft, erweitert um jedes Feld, das NetBox 4.7 für Device Types hat: Owner, Standardplattform, Tags, Custom Fields, Kühlung, End of Life, Bilder und alle Vorlagenarten. Die Bibliothek selbst wird nur gelesen.
- Die Anwendung legt einen Device Type in NetBox nur an, wenn Sie ihn für ein neues Gerät gewählt haben und der Importschritt angehakt ist, oder wenn Sie eine Definition abgleichen, die NetBox nicht hat. Einen vorhandenen Device Type ändert sie nur durch einen bestätigten Abgleich; sie löscht nie Device Types, löscht eine Vorlage nur, wenn Sie im Abgleich **Delete in NetBox** dafür wählen, und ändert nie vorhandene Geräte.
- Hersteller, Owner, Owner-Gruppen, Tags, Plattformen und Rollen für Inventory Items werden nur aus einem Dialog **New...** im Editor angelegt, nachdem Sie dort auf **Create** geklickt haben. Standorte oder Geräterollen legt die Anwendung hier nie an.
- techspecs.ui.com und GitHub werden nur gelesen, und nur auf Ihre Anforderung; die Anwendung übermittelt einen Modell- oder Dateinamen und nichts über Ihr Netzwerk.
