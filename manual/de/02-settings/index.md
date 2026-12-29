# Einstellungen

Öffnen Sie **Settings** mit dem Einstellungsknopf in der Kopfzeile, rechts von **Manual**. Der Dialog hat eine Seite je Dienst und dazu die Vorgaben für den Abgleich:

- [NetBox](01-netbox.md): erforderlich.
- [UniFi Network](02-unifi-network.md): erforderlich.
- [UniFi Protect](03-unifi-protect.md), [UniFi Access](04-unifi-access.md) und [UniFi Drive](05-unifi-drive.md): optional.
- [Vorgaben für den Abgleich](06-sync-defaults.md): NetBox-Standort, Standardrolle und Umfang der Geräte, die es nur in NetBox gibt.
- [Device Types](07-device-types.md): lokaler Typordner, devicetype-library und Abfragen bei techspecs.

## Knöpfe

- **Check connections** prüft die Werte, die gerade auf allen Seiten eingetragen sind, ohne zu speichern.
- **Save** prüft die Verbindungen und schreibt alle Seiten gemeinsam. Schlägt eine Prüfung oder das Schreiben fehl, wird nichts gespeichert.
- **Cancel** verwirft alle Änderungen.

## Gemeinsame Felder

Jede Verbindungsseite hat dieselben Grundfelder:

| Feld | Bedeutung |
| --- | --- |
| Base URL | `https://host` oder `https://host:port`, bei Bedarf mit dem Pfad eines Reverse-Proxys; ohne `/api`, Benutzer, Abfrage oder Fragment |
| Token / API key | das Geheimnis dieses Dienstes; verdeckt, solange **Show** nicht angehakt ist |
| Verify TLS certificate | standardmäßig eingeschaltet; nur zum Testen ausschalten (die Anzeige wird gelb) |
| CA bundle | eine eigene CA-Datei, um einem selbst signierten Zertifikat zu vertrauen, statt die Prüfung auszuschalten |
| Request timeout | 1 bis 60 Sekunden je Anfrage |

Verwenden Sie nach Möglichkeit `https://`: Mit `http://` werden Tokens unverschlüsselt übertragen.

## Wo die Einstellungen liegen

- Windows: `%LOCALAPPDATA%\unifi2netbox\config.toml`
- Linux: `~/.config/unifi2netbox/config.toml`

Tokens stehen dort im Klartext. Schützen Sie die Datei und geben Sie sie nie weiter. Siehe [Dateien und Daten](../06-reference/03-files-and-data.md).
