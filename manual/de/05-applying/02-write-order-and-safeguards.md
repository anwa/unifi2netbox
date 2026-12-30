# Reihenfolge und Absicherung

## Reihenfolge in einem Lauf

1. Custom Field `firmware` (falls es fehlt und angehakt ist)
2. Device Types aus dem lokalen Ordner oder der Bibliothek, mit ihren Komponentenvorlagen
3. VLAN-Gruppe, VLANs und Präfixe
4. WLANs und IP-Bereiche
5. Interfaces (Modus, VLANs, Beschreibung, Geschwindigkeit, PoE)
6. Kabel
7. Geräte (erst anlegen, dann ändern, einschließlich Firmware)
8. Management-IPs (Interface, IP, primäre IPv4-Adresse) und reservierte IPs
9. Inventory Items: UNAS-Laufwerke und SFP-Module

## Vor jedem Schreiben

- **UniFi wird einmal neu gelesen.** Eine Änderung wird übersprungen, wenn ihre UniFi-Werte von der Vorschau abweichen oder UniFi das Gerät nicht mehr meldet. Lässt sich UniFi nicht lesen, wird nichts geschrieben, was davon abhängt.
- **NetBox wird für jede Änderung neu gelesen.** Eine Änderung wird übersprungen, wenn das Objekt gelöscht wurde oder sich ein geplantes Feld seit der Vorschau geändert hat; ein Anlegen wird übersprungen, wenn inzwischen ein Objekt mit demselben Namen, derselben Adresse oder derselben SSID vorhanden ist.
- Übersprungene Änderungen nennen den Grund. Aktualisieren Sie, prüfen Sie die Zeile und schreiben Sie erneut.

## Unterbrochenes Anlegen

Wird ein Anlegen unterbrochen (Zeitüberschreitung, Verbindungsabbruch, HTTP 502/503/504), wiederholt die Anwendung es nie blind. Sie sucht das Objekt in NetBox und meldet es als angelegt (mit seiner ID), als nach einer Aktualisierung gefahrlos wiederholbar oder als von Hand zu prüfen.

## Nach jedem Schreiben

Jedes geschriebene Objekt wird aus NetBox zurückgelesen:

- **Verified**: NetBox enthält die geschriebenen Werte.
- **Mismatch**: NetBox enthält andere Werte (zum Beispiel durch ein NetBox-Skript geändert); prüfen Sie das Objekt.
- **Not verified**: Das Zurücklesen ist fehlgeschlagen.

Die Anwendung schreibt nie von sich aus ein zweites Mal.

## Was ein Lauf nie tut

- nach UniFi schreiben,
- etwas in NetBox löschen,
- einen NetBox-Wert leeren, weil UniFi keinen hat,
- Standorte, Rollen, Hersteller oder andere Custom Fields als `firmware` anlegen, oder einen Device Type, den Sie nicht gewählt haben,
- eine andere primäre IPv4-Adresse, das VLAN eines Präfixes oder WLANs oder ein Kabel überschreiben.

Andere Aktionen, die Sie jeweils eigens bestätigen, können einiges davon: Die Dialoge **New...** im Editor für Device Types legen Hersteller und Tags an, der [Abgleich eines Device Type](../04-device-types/06-netbox-sync.md) kann eine Komponentenvorlage löschen, und eine [Wiederherstellung](../07-backup-restore/02-restore.md) kann Objekte anlegen, ändern und löschen.
