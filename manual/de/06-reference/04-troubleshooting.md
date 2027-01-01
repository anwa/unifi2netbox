# Fehlerbehebung

## Verbindungen

**Die Anzeige von NetBox oder UniFi ist rot.** Klicke darauf, um den Grund zu sehen.

- *Unauthorized / forbidden*: Token oder Schlüssel ist falsch, abgelaufen oder hat kein Leserecht.
- *TLS / certificate error*: Der Server verwendet ein Zertifikat, dem dein System nicht vertraut. Wähle die CA-Datei unter **CA bundle**, statt die Prüfung auszuschalten.
- *Timeout*: Der Server antwortet nicht rechtzeitig; prüfe URL und Netzwerk oder erhöhe **Request timeout**.
- *Redirect*: Die URL führt zu einer Anmeldeseite oder einer anderen Adresse. Verwende die Basis-URL des API-Hosts selbst.

**Die UniFi-Anzeige verlangt einen Standort.** Der Schlüssel sieht mehrere Standorte. Wähle einen auf der Seite [UniFi Network](../02-settings/02-unifi-network.md).

**Die Anzeige ist gelb.** Die Verbindung funktioniert, aber mit einer Sicherheitswarnung, meist weil die TLS-Prüfung ausgeschaltet ist oder die URL `http://` verwendet.

## Aktualisieren

**„Configure NetBox and UniFi Network in Settings before refreshing.“** Beide erforderlichen Verbindungen brauchen URL und Token.

**Die Prüfung zeigt veraltete Daten.** Eine Quelle ließ sich nicht lesen; angezeigt wird der letzte gute Snapshot. Behebe das Verbindungsproblem und aktualisiere. Veraltete Daten erlauben nie ein Schreiben.

**Portkonfiguration, SFP-Module, WLANs oder DHCP-Daten fehlen.** Sie kommen aus zusätzlichen UniFi-Endpunkten, die nur bei UniFi Network 11.0 gelesen werden. Ein Hinweis in der Prüfung nennt die fehlgeschlagene Abfrage.

## Prüfen

**Ein neues Gerät zeigt „Needs attention“.** Wähle Device Type und Rolle. Passt kein Device Type, entwirf mit **Choose...** > **New...** einen; siehe [Device Types](../04-device-types/index.md).

**„Manufacturer ... is not in NetBox“.** Die gewählte Definition lässt sich erst importieren, wenn der Hersteller in NetBox vorhanden ist; lege ihn mit **New...** im Editor für Device Types (oder in NetBox) an und aktualisiere.

**Die Auswahl meldet, dass der Index der Bibliothek nicht geladen ist.** Klicke auf **Refresh library** (oder Settings > Device types > **Refresh index**). „GitHub rate limit reached“ bedeutet zu viele Anfragen von deiner Adresse in der letzten Stunde; versuche es später erneut.

**techspecs findet keine Seite.** Füge im Editor die URL der Produktseite von techspecs.ui.com ein und klicke erneut auf **Look up specs**.

**Ein Gerät wird nicht zugeordnet.** Die Zuordnung verwendet Name, Seriennummer und MAC. Gleiche Name oder Seriennummer in NetBox an oder suche nach Dubletten (zwei Treffer sind ein Konflikt).

**Netzwerke, WLANs oder Adressen melden „Set 'NetBox site for UniFi devices'“.** Wähle einen vorhandenen NetBox-Standort in den [Vorgaben für den Abgleich](../02-settings/06-sync-defaults.md).

**VLANs an Interfaces oder WLANs fehlen.** Die VLANs sind noch nicht in NetBox. Schreibe die [Netzwerke](../03-review/03-networks.md) und aktualisiere; danach werden die VLANs geplant.

**Eine Zeile zeigt einen Konflikt.** NetBox enthält Daten, die die Anwendung nicht überschreibt. Lies den Hinweis im Detailbereich, berichtige das Objekt in NetBox, wenn der UniFi-Wert stimmt, und aktualisiere.

## Schreiben

**„Refresh before applying changes.“** Die Prüfung ist nicht aktuell. Aktualisiere.

**Änderungen werden mit „changed since the preview“ übersprungen.** UniFi oder NetBox hat sich zwischen Aktualisieren und Schreiben geändert. Aktualisiere und prüfe erneut.

**Ein Schreiben ist mit HTTP 403 fehlgeschlagen.** Dem Token fehlt das Schreibrecht für dieses Objekt; siehe [Berechtigungen](02-permissions.md).

**Das Zurücklesen zeigt „Mismatch“.** NetBox enthält andere Werte als geschrieben, zum Beispiel weil ein Skript oder Webhook sie geändert hat. Prüfe das Objekt.
