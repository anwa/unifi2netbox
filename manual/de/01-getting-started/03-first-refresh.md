# Die erste Aktualisierung

Klicken Sie auf **Refresh** (oder drücken Sie **F5**). Die Anwendung liest NetBox und UniFi (und die optionalen Dienste), ordnet die Geräte einander zu und baut die Prüfung auf. Dabei wird nur gelesen und nichts geschrieben.

![Nach der ersten Aktualisierung](../../images/review-overview.png)

## Die Zusammenfassung lesen

Die Karten oben zählen, was die Aktualisierung gefunden hat:

| Karte | Bedeutung |
| --- | --- |
| new devices | UniFi-Geräte ohne Gerät in NetBox; sie lassen sich anlegen |
| with changes | zugeordnete Geräte, deren Werte in NetBox abweichen |
| in sync | zugeordnete Geräte ohne Unterschiede |
| need attention | Zeilen, die eine Entscheidung brauchen (zum Beispiel einen Device Type) |
| only in NetBox | NetBox-Geräte, die UniFi nicht meldet |
| network changes | VLANs und Präfixe, die anzulegen oder anzugleichen sind |
| interface changes | Switch-Ports, deren NetBox-Interface abweicht |
| cable suggestions | Verbindungen, die UniFi zwischen zwei Geräten meldet |

Ein Klick auf eine Karte filtert die Tabelle. Die Filterknöpfe unter den Karten tun dasselbe und öffnen außerdem die Listen für Adressen, WLANs und Module.

## Snapshots und Arbeiten ohne Verbindung

Jede erfolgreiche Aktualisierung wird als Snapshot neben der Konfiguration gespeichert. Lässt sich ein Dienst nicht lesen, wird der letzte gute Snapshot angezeigt und als veraltet markiert; veraltete Daten lassen sich ansehen, erlauben aber nie ein Schreiben.

## Nächste Schritte

- Das Fenster verstehen: [Das Prüffenster](../03-review/index.md).
- Entscheiden, was geschrieben wird: [Geräte](../03-review/01-devices.md).
- Gefahrlos ausprobieren: [Probelauf und Schreiben](../05-applying/01-dry-run-and-apply.md).
