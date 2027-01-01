# Dateien und Daten

Alle Dateien liegen je Benutzer in einem Ordner außerhalb des Programmordners:

- Windows: `%LOCALAPPDATA%\unifi2netbox`
- Linux: `~/.config/unifi2netbox`

| Datei | Inhalt |
| --- | --- |
| `config.toml` | Einstellungen aller Verbindungen, **einschließlich Tokens im Klartext** |
| `snapshots.sqlite3` | das aktuelle und das vorherige Inventar jeder Quelle |
| `write-journal.sqlite3` | der Schreibverlauf |
| `devicetype-library/` | deine lokalen Definitionen für Device Types (Standardort) |
| `devicetype-library-cache/` | der Index der Bibliothek und heruntergeladene Dateien daraus |

`python -m unifi2netbox --config PATH` (oder das installierte Programm mit `--config PATH`) verwendet eine andere Konfigurationsdatei; die beiden Datenbanken liegen dann neben ihr.

## Empfehlungen

- Beschränke den Zugriff auf den Ordner; er enthält deine Tokens.
- Committe diese Dateien nie in ein Repository und hänge sie nie an ein Ticket.
- Aktualisieren und Deinstallieren lassen den Ordner bestehen. Um alles zu entfernen, deinstalliere die Anwendung und lösche den Ordner.
- Eine defekte `config.toml` wird gemeldet und nie überschrieben. Verschiebe sie in eine private Sicherung, starte neu und gib die Einstellungen erneut ein.

## Sicherungen

NetBox-Sicherungen (**⋯ More > Backup NetBox...**) werden dort gespeichert, wo du es wählst, standardmäßig in deinem Dokumentenordner; sie gehören nicht zu diesem Ordner. Sie enthalten deine Netzwerkdaten, aber keine Tokens oder Geheimnisse. Siehe [Sichern und wiederherstellen](../07-backup-restore/index.md).

## Exporte

**Export UniFi API dump** und **Export UniFi data** (Detailbereich) schreiben die rohen UniFi-Antworten in eine Datei deiner Wahl. Diese Dateien sind nicht bereinigt: Sie enthalten Namen, MACs, Seriennummern und IPs deines Netzwerks. Sieh sie durch, bevor du sie weitergibst. Siehe [Diagnose und Export](05-diagnostics.md).
