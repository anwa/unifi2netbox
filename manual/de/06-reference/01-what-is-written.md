# Was geschrieben wird

Jedes Schreiben braucht Ihre Auswahl und Bestätigung. „Anlegen“ heißt, dass das Objekt angelegt wird, wenn es fehlt; „Ändern“ heißt, dass vorhandene Objekte wie beschrieben ergänzt oder angeglichen werden.

| NetBox-Objekt | Anlegen | Ändern | Felder |
| --- | --- | --- | --- |
| Custom Field `firmware` | ja | nein | Text, für Geräte |
| Device Type (gewählte Definition) | ja | nein | Modell, Slug, Teilenummer, Höhe, Tiefe, Luftstrom, Gewicht, Beschreibung, Kommentare, Komponentenvorlagen |
| Gerät | ja | ja | Name, Seriennummer, Standort (Ändern); Name, Device Type, Rolle, Standort, Status, Seriennummer, Firmware (Anlegen) |
| Custom Field am Gerät | – | ja | `firmware` |
| VLAN-Gruppe `UniFi <site>` | ja | nein | mit dem Standort als Geltungsbereich |
| VLAN | ja | ja | VID, Name |
| Präfix | ja | ja | Präfix, Standort als Geltungsbereich, VLAN (gefüllt, wenn leer) |
| Interface | nur `Management` | ja | Aktiv-Zustand, Modus, ungetaggte und getaggte VLANs, Beschreibung, Geschwindigkeit, Duplex, PoE-Modus und PoE-Typ |
| IP-Adresse (Management) | ja | zuweisen | Adresse, Status *active*, Interface, primäre IPv4-Adresse des Geräts |
| Kabel | ja | nein | zwischen zwei Interfaces ohne Kabel |
| Wireless LAN | ja | ja | SSID, Status, Authentifizierungsart und Verschlüsselung, VLAN, Standort als Geltungsbereich |
| IP-Bereich | ja | ja | Anfang, Ende, Status *active*, Beschreibung (gefüllt, wenn leer) |
| IP-Adresse (reserviert) | ja | ja | Adresse, Status *reserved*, DNS-Name und Beschreibung (gefüllt, wenn leer) |
| Inventory Item (Laufwerk) | ja | ja | `Disk <slot>`: Teile-ID, Seriennummer, Beschreibung |
| Inventory Item (SFP) | ja | ja | `Transceiver <interface>`: Teile-ID, Seriennummer, Beschreibung, Hersteller, Interface |

Nie geschrieben werden: irgendetwas in UniFi; Löschungen jeder Art; Standorte, Rollen, Hersteller, Tags; Device Types, die Sie nicht gewählt haben; der aktuelle Link-Zustand und die aktuelle Geschwindigkeit von Ports; LAGs; WLAN-Passphrasen.
