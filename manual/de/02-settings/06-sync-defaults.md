# Vorgaben für den Abgleich

![Die Seite Sync defaults](../../images/settings-sync.png)

## NetBox site for UniFi devices

Der NetBox-Standort, zu dem Ihre UniFi-Geräte gehören. Er gilt für die Zuordnung, für neue Geräte, als Geltungsbereich von VLAN-Gruppe, Präfixen und Wireless LANs und begrenzt die Liste der Geräte, die es nur in NetBox gibt. Wählen Sie einen vorhandenen NetBox-Standort; beim Schreiben von Änderungen werden nie Standorte angelegt.

Ohne diese Angabe wird ein UniFi-Standortname, den NetBox nicht kennt, nie geschrieben, neue Geräte brauchen einen Standort je Zeile, und Netzwerke, WLANs, IP-Bereiche und Reservierungen lassen sich nicht planen.

## Default device role

Die NetBox-Rolle für neue Geräte. Sie können die Rolle vor dem Schreiben je Gerät ändern. Geräte aus Protect und Access erhalten diese Vorgabe nie.

## Show NetBox-only devices from all sites

Aus (Standard): Die Liste **NetBox only** enthält nur Geräte des oben gewählten NetBox-Standorts. Ein: alle NetBox-Geräte, die UniFi nicht meldet. In beiden Fällen dient die Liste nur der Prüfung: Die Anwendung löscht diese Geräte nicht.

Ganz unten zeigt die Seite den Pfad der Konfigurationsdatei.
