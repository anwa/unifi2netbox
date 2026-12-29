# UniFi Access

Optional. Ergänzt die Prüfung um Hubs, Leser und Sprechstellen von Access.

![Die Einstellungsseite UniFi Access](../../images/settings-unifi-access.png)

- **Base URL**: die Access-API der Konsole, auf der UniFi Access läuft, mit Port `12445`, zum Beispiel `https://unifi.example.lan:12445`.
- **API token**: Legen Sie es in der UniFi-Access-Anwendung als API-Token an, das nur Geräte lesen darf.

## In der Prüfung

Access-Geräte erscheinen mit der Kennzeichnung *from UniFi Access*. Bei gleicher MAC hat UniFi Network Vorrang vor Access und Access vor Protect. Access liefert keine Seriennummern, deshalb werden diese Geräte über Name oder MAC zugeordnet.

Gelesen werden nur Geräte: Benutzer, Türereignisse, Protokolle und Türen werden nie gelesen.
