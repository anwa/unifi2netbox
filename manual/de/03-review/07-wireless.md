# WLANs

Der Filter **Wireless** listet die UniFi-WLANs als Wireless LANs in NetBox für den NetBox-Standort.

![WLANs](../../images/review-wireless.png)

| NetBox-Feld | Aus UniFi |
| --- | --- |
| SSID | der Name des WLANs |
| Status | *active*, oder *disabled* bei einem ausgeschalteten WLAN |
| Authentication | `open`, `wep`, `wpa-personal` (WPA PSK) oder `wpa-enterprise` |
| Cipher | `aes` (CCMP/GCMP), `tkip` oder `auto` |
| VLAN | das VLAN des Netzwerks, zu dem das WLAN gehört, aus der VLAN-Gruppe `UniFi <site>` |
| Site | der NetBox-Standort aus Sync defaults |

Die Passphrase wird nie gelesen und nie geschrieben.

- Deaktivierte WLANs werden angezeigt, sind aber nicht vorausgewählt.
- Fehlt das VLAN noch in NetBox, wird das WLAN ohne VLAN geplant, und ein Hinweis nennt das; schreiben Sie die [Netzwerke](03-networks.md) und aktualisieren Sie.
- Ein vorhandenes Wireless LAN in NetBox mit derselben SSID übernimmt Status und Authentifizierung aus UniFi, und ein leeres VLAN oder ein leerer Standort wird gefüllt. Ein anderes VLAN oder ein anderer Standort ist ein Konflikt. Zwei NetBox-WLANs mit derselben SSID sind ebenfalls ein Konflikt.

WLANs werden nur mit der gesamten Auswahl geschrieben.
