# Adressen

Der Filter **Addresses** listet drei Arten von Einträgen:

- **Management IP**: die primäre IPv4-Adresse eines zugeordneten Geräts, siehe [Firmware und Management-IP](02-firmware-and-management-ip.md).
- **IP range**: der DHCP-Pool eines UniFi-Netzwerks.
- **Reserved IP**: ein Client mit fester IP-Adresse in UniFi.

![Die Liste Addresses](../../images/review-addresses.png)

## IP-Bereiche

Jedes UniFi-Netzwerk mit aktivem DHCP-Server wird zu einem IP-Bereich in NetBox, von der ersten bis zur letzten Adresse des Pools, mit der Präfixlänge des Netzwerks, dem Status *active* und der Beschreibung `DHCP <network>`.

Ein vorhandener Bereich mit denselben Grenzen wird nur ergänzt (eine leere Beschreibung wird gefüllt). Ein NetBox-Bereich, der sich mit anderen Grenzen überschneidet, ist ein Konflikt.

## Reservierte IPs

Jeder UniFi-Client mit fester IP wird zu einer IP-Adresse in NetBox mit dem Status *reserved*, die keinem Gerät zugewiesen ist:

- **Address**: die feste IP mit der Präfixlänge des UniFi-Netzwerks, das sie enthält. IPs außerhalb aller UniFi-Netzwerke werden nur vermerkt.
- **DNS name**: nur aus einem aktiven lokalen DNS-Eintrag in UniFi.
- **Description**: der Client-Name, sonst sein Hostname.

Eine vorhandene NetBox-IP wird nur ergänzt: Leere DNS-Namen und Beschreibungen werden gefüllt; ein anderer DNS-Name oder eine andere Beschreibung ist ein Konflikt. Der Status einer vorhandenen IP wird nie geändert. Eine IP, die für mehrere UniFi-Clients reserviert ist, wird ausgelassen.

## Auswählen

Jeder Eintrag hat ein Kontrollkästchen in der Liste und im Detailbereich. **Select none** leert die Auswahl der ganzen sichtbaren Liste, zum Beispiel um nur einige Reservierungen zu schreiben. IP-Bereiche und reservierte IPs werden nur mit der gesamten Auswahl geschrieben, nicht mit **Apply this device**.
