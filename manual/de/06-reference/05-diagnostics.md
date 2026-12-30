# Diagnose und Export

## Zusammenfassung kopieren

**⋯ More > Copy summary** kopiert die Zahlen der letzten Aktualisierung (neu, geändert, übereinstimmend, Handlungsbedarf, nur in NetBox, Änderungen an Netzwerken, Interfaces und Kabeln) und ihre Hinweise in die Zwischenablage. Die Hinweise können Geräte nennen; lies den Text, bevor du ihn weitergibst.

## Einzelheiten kopieren

**Copy details** im Detailbereich eines Geräts kopiert dessen Felder als Text, zum Beispiel für ein Ticket.

## UniFi-Daten exportieren

- **Export UniFi data** im Detailbereich speichert den rohen UniFi-Datensatz des gewählten Geräts.
- **⋯ More > Export UniFi API dump** speichert die rohen Antworten der letzten UniFi-Abfrage.

Diese Exporte sind **nicht bereinigt**. Sie enthalten Namen, MAC-Adressen, Seriennummern und IP-Adressen. Sieh sie durch und schwärze sie, bevor du sie weitergibst, und committe sie nie in ein Repository.

## Ein Problem melden

Gib an:

- die Version der Anwendung (Fenstertitel oder `unifi2netbox --version`),
- die Versionen von NetBox und UniFi aus den Verbindungsanzeigen,
- das Betriebssystem,
- was du getan hast, was du erwartet hast und die genaue Meldung (Meldungen zeigen der Detailbereich und der [Schreibverlauf](../05-applying/03-write-history.md)).

Füge nie `config.toml`, Tokens oder ungeprüfte Exporte bei.
