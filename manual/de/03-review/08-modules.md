# Module

Der Filter **Modules** listet die SFP-Module, die in Ports zugeordneter Geräte stecken.

![SFP-Module](../../images/review-modules.png)

Jedes Modul wird zu einem Inventory Item des Geräts in NetBox:

| Feld | Wert |
| --- | --- |
| Name | `Transceiver <interface>`, zum Beispiel `Transceiver SFP+ 1` |
| Component | das zugehörige NetBox-Interface |
| Part ID, serial | aus dem Modul |
| Description | Standard und Revision des Moduls, zum Beispiel `10G BASE-SR, rev A` |
| Manufacturer | der NetBox-Hersteller, der zum Lieferanten passt (`UBNT` und `Ubiquiti Inc.` passen zu `Ubiquiti`) |

Passt nicht genau ein NetBox-Hersteller, bleibt das Item ohne Hersteller, und ein Hinweis nennt das; die Anwendung legt nicht von sich aus Hersteller an. Legen Sie den Hersteller in NetBox an (oder mit **New...** im Editor für Device Types) und aktualisieren Sie, damit er eingetragen wird.

Items werden angelegt und geändert, nie gelöscht. Wird ein Modul entfernt, bleibt sein Item bestehen; wird ein anderes Modul gesteckt, wird das Item geändert, und ein Hinweis zeigt den Wechsel. Ein Port ohne zugehöriges NetBox-Interface wird vermerkt.

## Laufwerke eines UNAS

Die Laufwerksschächte eines UniFi UNAS funktionieren genauso (Items `Disk <slot>`), stehen aber im Detailbereich des UNAS statt hier. Siehe [UniFi Drive](../02-settings/05-unifi-drive.md).
