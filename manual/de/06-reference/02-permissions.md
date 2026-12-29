# Berechtigungen

Verwenden Sie eigene Tokens und Schlüssel mit den geringsten Rechten, die ausreichen.

## API-Token für NetBox

**Zum Prüfen** braucht das Token Lesezugriff (`view`) auf:

- DCIM: Geräte, Device Types, Geräterollen, Standorte, Hersteller, Interfaces, Inventory Items
- IPAM: VLAN-Gruppen, VLANs, Präfixe, IP-Adressen, IP-Bereiche
- Wireless: Wireless LANs
- Extras: Custom Fields

Fehlen optionale Leserechte (zum Beispiel für Wireless LANs), entfällt nur dieser Teil der Prüfung; sie zeigt einen Hinweis.

**Zum Schreiben** braucht es zusätzlich, je nachdem, was Sie schreiben:

| Was Sie schreiben | Berechtigungen |
| --- | --- |
| Geräte | DCIM device: add, change |
| Custom Field für die Firmware (einmalig) | Extras custom field: add |
| Import von Device Types | DCIM device type: add; Vorlagen für DCIM interface, console port, console server port, power port, power outlet, module bay, device bay und inventory item: add |
| Netzwerke | IPAM VLAN group, VLAN, prefix: add, change |
| Interfaces | DCIM interface: change (add für das Interface `Management`) |
| Management-IPs | IPAM IP address: add, change; DCIM device: change |
| Kabel | DCIM cable: add |
| WLANs | Wireless LAN: add, change |
| IP-Bereiche, reservierte IPs | IPAM IP range und IP address: add, change |
| Items für Laufwerke und SFP-Module | DCIM inventory item: add, change |

Das Recht `delete` braucht die Anwendung nur für **Delete in NetBox** beim [Abgleich eines Device Type](../04-device-types/06-netbox-sync.md) und für eine [Wiederherstellung](../07-backup-restore/02-restore.md), die Objekte löscht.

## UniFi-Schlüssel

- **UniFi Network**: ein lokaler API-Schlüssel der Konsole. Er muss die Geräte des gewählten Standorts lesen können.
- **UniFi Protect**: ein lokaler API-Schlüssel der Protect-Konsole.
- **UniFi Access**: ein Access-API-Token, das nur Geräte lesen darf.
- **UniFi Drive**: ein lokaler API-Schlüssel des UNAS.

An UniFi sendet die Anwendung nur Leseanfragen. Ist ein Schlüssel einmal nach außen gelangt (zum Beispiel in ein Ticket kopiert), widerrufen Sie ihn in der Konsole und legen Sie einen neuen an.
