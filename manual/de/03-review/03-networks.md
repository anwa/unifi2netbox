# Netzwerke

Der Filter **Networks** listet die UniFi-Netzwerke und plant das IPAM in NetBox für den NetBox-Standort aus den [Vorgaben für den Abgleich](../02-settings/06-sync-defaults.md).

![Anzulegende Netzwerke](../../images/review-networks.png)

Für den Standort plant die Anwendung:

- eine VLAN-Gruppe **UniFi \<site\>** mit dem Standort als Geltungsbereich,
- ein VLAN je aktivem UniFi-Netzwerk in dieser Gruppe,
- ein Präfix je Subnetz mit dem Standort als Geltungsbereich, verknüpft mit seinem VLAN.

Jede Netzwerkzeile hat im Detailbereich zwei Kontrollkästchen: das VLAN und das Präfix. Die VLAN-Gruppe wird zusammen mit dem ersten VLAN automatisch angelegt.

## Vorhandene Objekte

- Ein VLAN mit anderem Namen erhält den UniFi-Namen.
- Ein Präfix ohne VLAN erhält das VLAN.
- **Konflikte** (angezeigt, nie geschrieben): ein Präfix mit einem anderen VLAN, dasselbe Präfix zweimal, zwei UniFi-Netzwerke mit derselben VLAN-ID.
- Deaktivierte UniFi-Netzwerke werden nur zur Information angezeigt.

Schreiben Sie zuerst die Netzwerke: Interfaces, WLANs und die VLANs der Ports verwenden die VLAN-Gruppe. In einem Lauf schreibt die Anwendung Netzwerke vor allem, was davon abhängt; VLANs aus demselben Lauf stehen für Interfaces und WLANs nach der nächsten Aktualisierung bereit.
