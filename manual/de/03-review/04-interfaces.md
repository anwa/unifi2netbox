# Interfaces

Der Filter **Interfaces** vergleicht die Konfiguration der UniFi-Switch-Ports mit den zugehörigen NetBox-Interfaces zugeordneter Geräte.

![Änderungen an Interfaces](../../images/review-interfaces.png)

## Wie Ports gepaart werden

UniFi-Ports und NetBox-Interfaces desselben Geräts werden nach Anschlussart (Kupfer, SFP, SFP+, …) gepaart, dann nach Familie, in der Reihenfolge ihrer Nummern. Ports oder Interfaces ohne Gegenstück stehen in der Portliste des Geräts.

## Was geschrieben werden kann

| Feld | Quelle |
| --- | --- |
| Enabled | der Port ist in UniFi ein- oder ausgeschaltet (nicht der Link-Zustand) |
| 802.1Q mode | access, tagged oder tagged-all, aus Portprofil und Overrides |
| Untagged and tagged VLANs | aus der VLAN-Gruppe `UniFi <site>`; schreiben Sie zuerst die Netzwerke |
| Description | der UniFi-Portname, außer bei einem Standardnamen wie `Port 3` |
| Speed and duplex | nur wenn die automatische Aushandlung in UniFi ausgeschaltet ist |
| PoE mode and type | `pse` mit dem PoE-Standard des Ports |

Jedes Feld hat ein eigenes Kontrollkästchen. Leere NetBox-Werte sind vorausgewählt; andere vorhandene NetBox-Werte (zum Beispiel PoE aus dem Device Type oder eine von Hand geschriebene Beschreibung) werden angezeigt, aber nur ersetzt, wenn Sie sie anhaken. Eine VLAN-Änderung gehört immer mit der Änderung des Modus zusammen.

Interfaces werden nur geändert, nie angelegt oder gelöscht. Der aktuelle Link-Zustand und die aktuelle Geschwindigkeit werden nie geschrieben. LAGs werden angezeigt, aber nicht geändert.
