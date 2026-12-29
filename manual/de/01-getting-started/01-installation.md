# Installation

Laden Sie die aktuelle Version von den [GitHub-Releases](https://github.com/anwa/unifi2netbox/releases) herunter. `SHA256SUMS.txt` enthält die Prüfsummen aller Dateien.

## Windows 11

1. Laden Sie `unifi2netbox-<version>-setup.exe` herunter.
2. Starten Sie die Datei. Administratorrechte sind nicht nötig; die Anwendung wird für Ihren Benutzer unter `%LOCALAPPDATA%\Programs\unifi2netbox` mit einem Eintrag im Startmenü installiert (ein Desktopsymbol ist optional).
3. Das Programm ist nicht signiert, deshalb kann Windows SmartScreen beim ersten Start warnen. Wählen Sie **Weitere Informationen > Trotzdem ausführen**, wenn Sie dem Download vertrauen.

**Aktualisieren:** Starten Sie den neueren Installer; er ersetzt die Programmdateien und behält Ihre Einstellungen. **Deinstallieren** (Windows-Einstellungen > Apps) lässt Ihre Einstellungen, Snapshots und den Schreibverlauf in `%LOCALAPPDATA%\unifi2netbox` bestehen; löschen Sie diesen Ordner selbst, um alles samt den gespeicherten Tokens zu entfernen. Siehe [Dateien und Daten](../06-reference/03-files-and-data.md).

## Ubuntu (.deb)

```bash
sudo apt install ./unifi2netbox_<version>_amd64.deb
```

Die Anwendung wird nach `/opt/unifi2netbox` installiert, mit Startbefehl und Menüeintrag. Starten Sie sie aus dem Anwendungsmenü oder mit `unifi2netbox`.

## Linux ohne Installation (Tarball)

Entpacken Sie `unifi2netbox-<version>-linux-x86_64.tar.gz` an einem beliebigen Ort und starten Sie `unifi2netbox/unifi2netbox` aus dem entpackten Ordner.

> Die Linux-Pakete werden automatisch und ohne Desktop gebaut und getestet. Auf einem echten Linux-Desktop wurden sie noch nicht geprüft.

## Aus dem Quellcode

Erfordert Python 3.15.1 oder neuer.

```bash
python3.15 -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unifi2netbox
```

`python -m unifi2netbox --version` gibt die Version aus, und `--config PATH` verwendet eine andere Konfigurationsdatei.

Weiter: [Der erste Start](02-first-start.md).
