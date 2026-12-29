# Der lokale Typordner und die Bibliothek

## Lokaler Typordner

Definitionen, die Sie anlegen oder bearbeiten, liegen in einem Ordner mit dem Aufbau der devicetype-library:

```text
devicetype-library/
  device-types/
    Ubiquiti/
      UA-Intercom.yaml
      U6-Pro.yaml
  elevation-images/
    Ubiquiti/
      ubiquiti-ua-intercom.front.png
```

Standardmäßig ist das `devicetype-library` neben der Konfiguration (`%LOCALAPPDATA%\unifi2netbox` unter Windows, `~/.config/unifi2netbox` unter Linux). Ändern können Sie das unter **Settings > Device types**.

![Die Einstellungsseite Device types](../../images/settings-device-types.png)

## Zur Bibliothek beitragen

Dateien, die die Anwendung schreibt, folgen der `CONTRIBUTING.md` der Bibliothek (Dateinamen, Slugs, Stil). Felder, die nur NetBox kennt (Owner, Standardplattform, Tags, Custom Fields, Kühlverfahren, End of Life, Ausschluss aus der Auslastung und die Abschnitte zur Kühlung), gehören nicht zum Schema der Bibliothek: Entfernen Sie sie aus einer Kopie, bevor Sie diese einreichen. So reichen Sie Definitionen ein:

1. Forken Sie [netbox-community/devicetype-library](https://github.com/netbox-community/devicetype-library) und klonen Sie Ihren Fork.
2. Stellen Sie unter **Settings > Device types** den **Local type folder** auf den Klon.
3. Legen Sie die Definitionen in der Anwendung an oder bearbeiten Sie sie; sie landen in `device-types/<Manufacturer>/`.
4. Ergänzen Sie `weight`, `weight_unit` und `airflow`, soweit bekannt, vergleichen Sie die Daten mit dem Datenblatt und führen Sie die pre-commit-Prüfungen der Bibliothek aus.
5. Committen Sie auf einem Branch wie `ubiquiti-access` und öffnen Sie einen Pull Request.

## Die devicetype-library als Suchquelle

Ist **Search netbox-community/devicetype-library** angehakt (Standard), bezieht die Auswahl die Bibliothek ein. **Refresh index** (in den Einstellungen oder in der Auswahl) liest die Dateiliste einmal von GitHub und bewahrt sie neben der Konfiguration auf; eine Datei wird heruntergeladen, wenn Sie sie wählen, und nach ihrer Version aufbewahrt. **Repository** und **Branch** können auf Ihren Fork zeigen.

Entfernen Sie den Haken, um ohne GitHub zu arbeiten. **Look up UniFi models on techspecs.ui.com** schaltet die Abfragen bei techspecs ein oder aus.
