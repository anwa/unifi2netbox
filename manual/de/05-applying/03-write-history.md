# Schreibverlauf

**⋯ More > Write history** listet die letzten Läufe, echte und Probeläufe, mit ihren Ergebnissen.

![Der Schreibverlauf](../../images/write-history.png)

- Links: ein Eintrag je Lauf mit Datum, *Applied* oder *Dry run* und einer Zusammenfassung (erfolgreich, fehlgeschlagen, übersprungen, bestätigt).
- Rechts: eine Zeile je Änderung mit Objekt, Vorgang, Ergebnis, Zurücklesen und Meldung. Fahren Sie mit der Maus über eine Meldung, um die Einzelheiten des Zurücklesens zu sehen.

Der Verlauf liegt in `write-journal.sqlite3` neben der Konfiguration (siehe [Dateien und Daten](../06-reference/03-files-and-data.md)). Er hält fest, was die Anwendung geschrieben hat und warum etwas übersprungen wurde; behalten Sie ihn deshalb beim Aktualisieren der Anwendung.
