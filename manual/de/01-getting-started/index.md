# Erste Schritte

Dieser Teil führt dich vom Download bis zum ersten Vergleich von UniFi und NetBox. Nach NetBox wird dabei nichts geschrieben.

1. [Installation](01-installation.md): Windows-Installer, Ubuntu-Paket, Linux-Tarball oder Start aus dem Quellcode.
2. [Der erste Start](02-first-start.md): Verbindungen eingeben und prüfen.
3. [Die erste Aktualisierung](03-first-refresh.md): beide Inventare lesen und die Zusammenfassung verstehen.

## Was du brauchst

- **NetBox** 4.7 mit einem API-Token. Zum Umsehen reicht Lesezugriff; zum Schreiben braucht das Token Schreibrechte (siehe [Berechtigungen](../06-reference/02-permissions.md)).
- **UniFi Network** mit einem lokalen API-Schlüssel der Konsole (für Portkonfiguration, SFP-Module, WLANs und DHCP-Daten ist UniFi Network 11.0 nötig).
- Optional: UniFi Protect, UniFi Access und ein UniFi UNAS mit jeweils eigenem Schlüssel.
- In NetBox am besten schon einen **Standort** für deine UniFi-Geräte, die **Rollen**, die du verwenden möchtest, und die **Hersteller** deiner Geräte. Beim Schreiben von Änderungen legt die Anwendung nie Standorte, Rollen oder Hersteller an. Einen fehlenden Hersteller kannst du mit **New...** im Editor für Device Types anlegen, fehlende Device Types lassen sich importieren (siehe [Device Types](../04-device-types/index.md)).
