# Das Prüffenster

Nach einer Aktualisierung zeigt das Hauptfenster alles, was die Anwendung schreiben könnte. Das Fenster folgt dem hellen oder dunklen Modus des Systems; der Knopf mit Mond oder Sonne wechselt zwischen hell und dunkel, und sein Pfeilmenü bietet **Follow system**.

![Die Teile des Prüffensters](../../images/review-overview.png)

![Das Prüffenster im dunklen Modus](../../images/dark-mode.png)

## Kopfzeile

- **Verbindungsanzeigen**: eine je eingerichtetem Dienst, siehe [Der erste Start](../01-getting-started/02-first-start.md#die-verbindungsanzeigen).
- **Check connections** (runde Pfeile): prüft alle Verbindungen erneut.
- **Refresh** (F5): liest alle Inventare und baut die Prüfung neu auf.
- **Manual** (F1): öffnet dieses Handbuch.
- **Device types**: öffnet den [Editor für Device Types](../04-device-types/02-editor.md).
- **Settings**: siehe [Einstellungen](../02-settings/index.md).
- Knopf für **hell/dunkel**.
- **⋯ More**: **Write history**, **Export UniFi API dump**, **Copy summary**, **Device types...**, **Manual** und **Exit**.

In einem schmalen Fenster wird die Kopfzeile kompakt: Die Anzeigen nennen nur noch den Dienst (die Farbe zeigt weiterhin den Zustand; Version und Einzelheiten erscheinen beim Darüberfahren mit der Maus), und **Manual** und **Device types** werden zu Symbolen.

## Übersichtskarten und Filter

Die Karten zählen neue Geräte, geänderte Geräte, übereinstimmende Geräte, Zeilen mit Handlungsbedarf, Geräte nur in NetBox, Netzwerkänderungen, Interface-Änderungen und Kabelvorschläge. Ein Klick auf eine Karte filtert die Tabelle.

Die Filterknöpfe darunter stehen in zwei Reihen:

- **Devices**: All, New, Changed, In sync, Needs attention, NetBox only. Siehe [Geräte](01-devices.md).
- **Infrastructure and objects**: [Networks](03-networks.md), [Interfaces](04-interfaces.md), [Cables](05-cables.md), [Addresses](06-addresses.md), [Wireless](07-wireless.md) und [Modules](08-modules.md).

Das Suchfeld filtert die sichtbare Liste nach Name, Modell, Port, VLAN oder Subnetz.

## Tabelle und Detailbereich

Die Tabelle zeigt einen Eintrag je Zeile mit Kontrollkästchen, Art der Änderung und Status:

| Status | Bedeutung |
| --- | --- |
| Ready | ausgewählt und wird geschrieben |
| Not selected | könnte geschrieben werden, ist aber nicht angehakt |
| Needs attention | eine Entscheidung fehlt (Device Type, Rolle, Standort), oder etwas blockiert das Schreiben |
| Conflict | NetBox enthält Daten, die die Anwendung nicht überschreibt; siehe Hinweis |
| Written / Verified | in dieser Sitzung geschrieben; Verified nach dem Zurücklesen |
| Skipped | nicht geschrieben, zum Beispiel weil sich Daten seit der Vorschau geändert haben |
| Failed | NetBox hat das Schreiben abgelehnt; der Detailbereich nennt den Grund |

Der Detailbereich rechts zeigt den gewählten Eintrag: die Werte aus UniFi und NetBox nebeneinander, ein Kontrollkästchen je schreibbarem Feld, Hinweise und nach einem Lauf das Ergebnis.

## Leiste zum Schreiben

Unten fasst die Leiste die Auswahl zusammen (zum Beispiel *1 Custom Field, 5 of 5 devices selected, 7 network writes …*) und bietet **Select all** und **Select none** für die sichtbare Liste, den Schalter **Dry run (no changes)** und **Apply N changes**. Siehe [Änderungen schreiben](../05-applying/index.md).
