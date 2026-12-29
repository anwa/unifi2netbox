# Diagnose und Export

## Zusammenfassung kopieren

**⋯ More > Copy summary** kopiert die Zahlen der letzten Aktualisierung (neu, geändert, übereinstimmend, Handlungsbedarf, nur in NetBox, Änderungen an Netzwerken, Interfaces und Kabeln) und ihre Hinweise in die Zwischenablage. Die Hinweise können Geräte nennen; lesen Sie den Text, bevor Sie ihn weitergeben.

## Einzelheiten kopieren

**Copy details** im Detailbereich eines Geräts kopiert dessen Felder als Text, zum Beispiel für ein Ticket.

## UniFi-Daten exportieren

- **Export UniFi data** im Detailbereich speichert den rohen UniFi-Datensatz des gewählten Geräts.
- **⋯ More > Export UniFi API dump** speichert die rohen Antworten der letzten UniFi-Abfrage.

Diese Exporte sind **nicht bereinigt**. Sie enthalten Namen, MAC-Adressen, Seriennummern und IP-Adressen. Sehen Sie sie durch und schwärzen Sie sie, bevor Sie sie weitergeben, und committen Sie sie nie in ein Repository.

## Ein Problem melden

Geben Sie an:

- die Version der Anwendung (Fenstertitel oder `unifi2netbox --version`),
- die Versionen von NetBox und UniFi aus den Verbindungsanzeigen,
- das Betriebssystem,
- was Sie getan haben, was Sie erwartet haben und die genaue Meldung (Meldungen zeigen der Detailbereich und der [Schreibverlauf](../05-applying/03-write-history.md)).

Fügen Sie nie `config.toml`, Tokens oder ungeprüfte Exporte bei.
