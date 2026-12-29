# Sichern und wiederherstellen

Die Anwendung kann ein ganzes NetBox in einer Datei sichern und eine solche Datei in einem NetBox wiederherstellen, zum Beispiel für den Umzug auf einen neuen Server, um eine Testinstanz neu aufzubauen oder um zu einem bekannten Stand zurückzukehren.

- [Sichern](01-backup.md): alle Daten des eingerichteten NetBox in eine JSON- oder YAML-Datei Ihrer Wahl lesen.
- [Wiederherstellen](02-restore.md): eine Sicherung in ein NetBox schreiben, das Sie im Dialog angeben, in der richtigen Reihenfolge und mit einer Prüfung vorab.

## Was eine Sicherung enthält

Alle Objekte der NetBox-Bereiche Circuits, DCIM (Standorte, Racks, Geräte, Device Types und ihre Vorlagen, Interfaces, Kabel, ...), Extras (Tags, Custom Fields, Config Contexts, Webhooks, ...), IPAM, Tenancy, Virtualization, VPN und Wireless, dazu Owner und Owner-Gruppen. Bilder (Bilder von Device Types, Bildanhänge) sind enthalten, wenn **Include images** angehakt ist.

Nie enthalten sind:

- Benutzer, Gruppen, Tokens und Berechtigungen;
- Geheimnisse, zum Beispiel das Secret eines Webhooks oder der Pre-Shared Key eines WLANs (die Sicherung listet die ausgelassenen Felder);
- das Änderungsprotokoll, Jobs und andere Systemdaten;
- Daten von Plugins, Journaleinträge und persönliche Objekte (Lesezeichen, Benachrichtigungen, Abonnements, Dashboards, gespeicherte Filter).

Eine Sicherungsdatei enthält die Daten Ihres Netzwerks (Namen, Adressen, Seriennummern). Halten Sie sie unter Verschluss.
