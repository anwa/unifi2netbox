# Geräte

Die Gerätefilter (**All**, **New**, **Changed**, **In sync**, **Needs attention**, **NetBox only**) listen UniFi-Geräte und ihre Gegenstücke in NetBox.

## Wie Geräte zugeordnet werden

Für jedes UniFi-Gerät sucht die Anwendung ein NetBox-Gerät in dieser Reihenfolge:

1. eine Zuordnung, die Sie früher bestätigt haben,
2. derselbe Name (ohne Beachtung von Groß- und Kleinschreibung und Leerzeichen),
3. dieselbe Seriennummer,
4. dieselbe MAC-Adresse.

Findet ein Schritt mehr als ein NetBox-Gerät, ist die Zeile ein Konflikt wegen Mehrdeutigkeit und wird nie automatisch zugeordnet. Benennen Sie das doppelte Gerät in NetBox um oder berichtigen Sie es, und aktualisieren Sie dann.

## Geänderte Geräte

![Ein geändertes Gerät mit Firmware und Management-IP](../../images/review-firmware.png)

Der Detailbereich stellt die Felder nebeneinander. Kontrollkästchen erscheinen nur bei Feldern, die die Anwendung schreiben kann: **Name**, **Serial number**, **Site** und **Firmware**. Andere Unterschiede (zum Beispiel der UniFi-Modellname gegenüber dem Device Type in NetBox) werden nur zur Information angezeigt. Leere UniFi-Werte löschen nie einen Wert in NetBox.

Unter den Feldern zeigt der Bereich die Management-IP und bei Switches die Portliste. Siehe [Firmware und Management-IP](02-firmware-and-management-ip.md).

## Neue Geräte

![Ein neues Gerät mit Device Type, Rolle, Standort und Status](../../images/review-new-device.png)

Ein UniFi-Gerät ohne Gegenstück in NetBox lässt sich anlegen. Wählen Sie:

- **Device type**: Ein passender Device Type aus NetBox ist vorausgewählt, wenn er eindeutig ist. **Choose...** öffnet die [Auswahl der Device Types](../04-device-types/01-choosing.md), die auch Definitionen in Ihrem lokalen Typordner und in der devicetype-library findet oder eine neue entwirft; diese werden [beim Schreiben importiert](../04-device-types/04-import.md).
- **Role**: die Standardrolle aus den [Vorgaben für den Abgleich](../02-settings/06-sync-defaults.md) oder eine beliebige NetBox-Rolle.
- **Site** und **Status**.

Zeilen ohne Device Type oder Rolle zeigen **Needs attention** und blockieren das Schreiben der gesamten Auswahl, bis Sie sich entscheiden oder den Haken entfernen.

## Übereinstimmende Geräte

Zugeordnete Geräte ohne Unterschiede. Hier ist nichts zu tun.

## Geräte nur in NetBox

![Geräte, die nur NetBox kennt](../../images/review-netbox-only.png)

NetBox-Geräte, die UniFi nicht meldet, standardmäßig nur vom NetBox-Standort aus Sync defaults. Sie werden nur zur Prüfung aufgelistet: Die Anwendung löscht sie nicht. Entscheiden Sie in NetBox, ob das Gerät nicht mehr da, ausgeschaltet oder an anderer Stelle dokumentiert ist.

## Ein einzelnes Gerät schreiben

**Apply this device** im Detailbereich schreibt nur das gewählte Gerät (mit Firmware und Management-IP), zum Beispiel wenn andere Zeilen noch eine Entscheidung brauchen.
