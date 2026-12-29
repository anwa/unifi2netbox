# Firmware und Management-IP

Beides erscheint im Detailbereich eines zugeordneten Geräts.

![Firmware, Custom Field und Management-IP eines Geräts](../../images/review-firmware.png)

## Firmware

Die von UniFi gemeldete Firmware-Version wird in das NetBox-Custom-Field `firmware` des Geräts geschrieben.

- Hat NetBox kein solches Feld, zeigt der Bereich **Create the NetBox Custom Field 'firmware' (text, devices)**. Der Haken ist standardmäßig gesetzt, und das Feld wird einmal angelegt, vor allen anderen Schreibvorgängen.
- Entfernen Sie den Haken, entfallen auch alle Firmware-Werte, weil sie ohne das Feld nicht geschrieben werden können. Haken Sie einen Firmware-Wert an, wird auch das Feld wieder angehakt.
- Gibt es bereits ein Feld namens `firmware` mit anderem Typ oder für andere Objekte, ändert die Anwendung es nie, und die Firmware wird nicht geschrieben.

Das ist das einzige Custom Field, das die Anwendung je anlegt. Für diesen einen Schritt braucht das NetBox-Token das Recht, Custom Fields anzulegen.

## Management-IP

Die IP-Adresse, die UniFi für das Gerät meldet, wird zu seiner primären IPv4-Adresse in NetBox. Das Kontrollkästchen beschreibt die geplanten Schritte, zum Beispiel *Primary IPv4 10.20.0.1/24: create interface Management, create IP, set primary IPv4*.

- Die Präfixlänge stammt aus dem UniFi-Netzwerk, das die IP enthält.
- Die IP kommt auf das Interface des Geräts, das nur dem Management dient, auf ein Interface namens `Management` oder auf ein neues virtuelles Interface `Management`, das nur dem Management dient.
- Eine fehlende IP wird angelegt; eine nicht zugewiesene wird zugewiesen.
- Konflikte, die nie überschrieben werden: Das Gerät hat schon eine andere primäre IPv4-Adresse, die IP ist einem anderen Objekt zugewiesen, die IP ist doppelt vorhanden, oder das Gerät hat mehrere Interfaces nur für das Management.
- Öffentliche Adressen (WAN) werden nur vermerkt, nie geschrieben.
- Geräte, die im selben Lauf angelegt werden, erhalten ihre Management-IP nach der nächsten Aktualisierung.

Alle Management-IPs stehen auch unter [Adressen](06-addresses.md).
