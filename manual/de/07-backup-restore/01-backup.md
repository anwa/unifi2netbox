# Sichern

**⋯ More > Backup NetBox...** liest das NetBox aus den [Einstellungen](../02-settings/01-netbox.md). Es wird nur gelesen.

![NetBox sichern](../../images/backup-dialog.png)

1. Wählen Sie die Datei. Vorgeschlagen wird `netbox-backup-<host>-<date>.json` in Ihrem Dokumentenordner. Ein Name mit der Endung `.yaml` schreibt YAML statt JSON.
2. Lassen Sie **Include images** angehakt, um Bilder von Device Types und Bildanhänge mitzusichern (die Datei wird größer).
3. Klicken Sie auf **Back up**. Der Balken zeigt den Fortschritt; **Cancel** hält nach dem aktuellen Endpunkt an und schreibt keine Datei.

Die Zusammenfassung nennt die gesicherten Objekte, Endpunkte und Bilder und die ausgelassenen geheimen Felder. Ließ sich ein Endpunkt nicht lesen, wird die Datei trotzdem geschrieben, aber als **unvollständig** gekennzeichnet, und die Zusammenfassung nennt den Endpunkt.

Die Datei wird in einem Schritt geschrieben: Eine unterbrochene Sicherung hinterlässt nie eine halb geschriebene Datei.
