# Der lokale Typordner und die Bibliothek

## Lokaler Typordner

Definitionen, die du anlegst oder bearbeitest, liegen in einem Ordner mit dem Aufbau der devicetype-library:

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

Standardmäßig ist das `devicetype-library` neben der Konfiguration (`%LOCALAPPDATA%\unifi2netbox` unter Windows, `~/.config/unifi2netbox` unter Linux). Ändern kannst du das unter **Settings > Device types**.

![Die Einstellungsseite Device types](../../images/settings-device-types.png)

## Zur Bibliothek beitragen

Dateien, die die Anwendung schreibt, folgen der `CONTRIBUTING.md` der Bibliothek (Dateinamen, Slugs, Stil). Felder, die nur NetBox kennt (Owner, Standardplattform, Tags, Custom Fields, Kühlverfahren, End of Life, Ausschluss aus der Auslastung und die Abschnitte zur Kühlung), gehören nicht zum Schema der Bibliothek: Entferne sie aus einer Kopie, bevor du diese einreichst. So reichst du Definitionen ein:

1. Forke [netbox-community/devicetype-library](https://github.com/netbox-community/devicetype-library) und klone deinen Fork.
2. Stelle unter **Settings > Device types** den **Local type folder** auf den Klon.
3. Lege die Definitionen in der Anwendung an oder bearbeite sie; sie landen in `device-types/<Manufacturer>/`.
4. Ergänze `weight`, `weight_unit` und `airflow`, soweit bekannt, vergleiche die Daten mit dem Datenblatt und führe die pre-commit-Prüfungen der Bibliothek aus.
5. Committe auf einem Branch wie `ubiquiti-access` und öffne einen Pull Request.

## Die devicetype-library als Suchquelle

Ist **Search netbox-community/devicetype-library** angehakt (Standard), bezieht die Auswahl die Bibliothek ein. **Refresh index** (in den Einstellungen oder in der Auswahl) liest die Dateiliste einmal von GitHub und bewahrt sie neben der Konfiguration auf; eine Datei wird heruntergeladen, wenn du sie wählst, und nach ihrer Version aufbewahrt. **Repository** und **Branch** können auf deinen Fork zeigen.

Entferne den Haken, um ohne GitHub zu arbeiten. **Look up UniFi models on techspecs.ui.com** schaltet die Abfragen bei techspecs ein oder aus.
