# Kabel

Der Filter **Cables** listet Verbindungen, die UniFi zwischen zwei Geräten meldet: kabelgebundene Uplinks und LLDP-Nachbarn.

![Kabelvorschläge](../../images/review-cables.png)

Ein NetBox-Kabel wird nur vorgeschlagen, wenn

- beide Enden Interfaces zugeordneter Geräte sind,
- die Hinweise auf beide Ports übereinstimmen und
- keines der Interfaces schon ein Kabel hat.

Die Spalte **Evidence** zeigt, wie viele Beobachtungen die Verbindung stützen. Zweifach belegte Vorschläge (zum Beispiel Uplink und LLDP) sind vorausgewählt; eine einzelne Beobachtung wird angezeigt, aber nicht angehakt. Haken Sie sie selbst an, nachdem Sie die Verbindung überprüft haben.

Kabel werden nur angelegt. Vorhandene Kabel werden nie geändert oder gelöscht. Verbindungen, deren anderes Ende kein NetBox-Interface ist, erscheinen als *Reference*.
