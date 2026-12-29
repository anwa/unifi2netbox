# UniFi Drive

Optional. Ergänzt ein UniFi UNAS und seine Laufwerksschächte.

![Die Einstellungsseite UniFi Drive](../../images/settings-unifi-drive.png)

- **Base URL**: die Verwaltungsadresse der UNAS-Konsole.
- **Local API key**: ein lokaler API-Schlüssel, der auf dem UNAS angelegt wurde.

## In der Prüfung

Das UNAS erscheint als ein Gerät. Seine Laufwerksschächte (Modell, Seriennummer, Firmware, Größe, Zustand) stehen im Detailbereich des Geräts. Sobald das UNAS in NetBox vorhanden ist, lässt sich jedes Laufwerk als Inventory Item `Disk <slot>` schreiben (Teile-ID, Seriennummer, Beschreibung). Items werden angelegt und geändert, nie gelöscht.

Ubiquiti hat noch keine Drive-API dokumentiert; die Anwendung liest die öffentlichen Systeminformationen und die Speicherübersicht mit GET-Anfragen. Auf Dateiinhalte wird nie zugegriffen.
