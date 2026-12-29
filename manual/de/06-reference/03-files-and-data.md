# Dateien und Daten

Alle Dateien liegen je Benutzer in einem Ordner außerhalb des Programmordners:

- Windows: `%LOCALAPPDATA%\unifi2netbox`
- Linux: `~/.config/unifi2netbox`

| Datei | Inhalt |
| --- | --- |
| `config.toml` | Einstellungen aller Verbindungen, **einschließlich Tokens im Klartext** |
| `snapshots.sqlite3` | das aktuelle und das vorherige Inventar jeder Quelle |
| `write-journal.sqlite3` | der Schreibverlauf |
| `devicetype-library/` | Ihre lokalen Definitionen für Device Types (Standardort) |
| `devicetype-library-cache/` | der Index der Bibliothek und heruntergeladene Dateien daraus |

`python -m unifi2netbox --config PATH` (oder das installierte Programm mit `--config PATH`) verwendet eine andere Konfigurationsdatei; die beiden Datenbanken liegen dann neben ihr.

## Empfehlungen

- Beschränken Sie den Zugriff auf den Ordner; er enthält Ihre Tokens.
- Committen Sie diese Dateien nie in ein Repository und hängen Sie sie nie an ein Ticket.
- Aktualisieren und Deinstallieren lassen den Ordner bestehen. Um alles zu entfernen, deinstallieren Sie die Anwendung und löschen Sie den Ordner.
- Eine defekte `config.toml` wird gemeldet und nie überschrieben. Verschieben Sie sie in eine private Sicherung, starten Sie neu und geben Sie die Einstellungen erneut ein.

## Sicherungen

NetBox-Sicherungen (**⋯ More > Backup NetBox...**) werden dort gespeichert, wo Sie es wählen, standardmäßig in Ihrem Dokumentenordner; sie gehören nicht zu diesem Ordner. Sie enthalten Ihre Netzwerkdaten, aber keine Tokens oder Geheimnisse. Siehe [Sichern und wiederherstellen](../07-backup-restore/index.md).

## Exporte

**Export UniFi API dump** und **Export UniFi data** (Detailbereich) schreiben die rohen UniFi-Antworten in eine Datei Ihrer Wahl. Diese Dateien sind nicht bereinigt: Sie enthalten Namen, MACs, Seriennummern und IPs Ihres Netzwerks. Sehen Sie sie durch, bevor Sie sie weitergeben. Siehe [Diagnose und Export](05-diagnostics.md).
