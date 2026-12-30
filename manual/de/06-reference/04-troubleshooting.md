# Fehlerbehebung

## Verbindungen

**Die Anzeige von NetBox oder UniFi ist rot.** Klicken Sie darauf, um den Grund zu sehen.

- *Unauthorized / forbidden*: Token oder Schlüssel ist falsch, abgelaufen oder hat kein Leserecht.
- *TLS / certificate error*: Der Server verwendet ein Zertifikat, dem Ihr System nicht vertraut. Wählen Sie die CA-Datei unter **CA bundle**, statt die Prüfung auszuschalten.
- *Timeout*: Der Server antwortet nicht rechtzeitig; prüfen Sie URL und Netzwerk oder erhöhen Sie **Request timeout**.
- *Redirect*: Die URL führt zu einer Anmeldeseite oder einer anderen Adresse. Verwenden Sie die Basis-URL des API-Hosts selbst.

**Die UniFi-Anzeige verlangt einen Standort.** Der Schlüssel sieht mehrere Standorte. Wählen Sie einen auf der Seite [UniFi Network](../02-settings/02-unifi-network.md).

**Die Anzeige ist gelb.** Die Verbindung funktioniert, aber mit einer Sicherheitswarnung, meist weil die TLS-Prüfung ausgeschaltet ist oder die URL `http://` verwendet.

## Aktualisieren

**„Configure NetBox and UniFi Network in Settings before refreshing.“** Beide erforderlichen Verbindungen brauchen URL und Token.

**Die Prüfung zeigt veraltete Daten.** Eine Quelle ließ sich nicht lesen; angezeigt wird der letzte gute Snapshot. Beheben Sie das Verbindungsproblem und aktualisieren Sie. Veraltete Daten erlauben nie ein Schreiben.

**Portkonfiguration, SFP-Module, WLANs oder DHCP-Daten fehlen.** Sie kommen aus zusätzlichen UniFi-Endpunkten, die nur bei UniFi Network 11.0 gelesen werden. Ein Hinweis in der Prüfung nennt die fehlgeschlagene Abfrage.

## Prüfen

**Ein neues Gerät zeigt „Needs attention“.** Wählen Sie Device Type und Rolle. Passt kein Device Type, entwerfen Sie mit **Choose...** > **New...** einen; siehe [Device Types](../04-device-types/index.md).

**„Manufacturer ... is not in NetBox“.** Die gewählte Definition lässt sich erst importieren, wenn der Hersteller in NetBox vorhanden ist; legen Sie ihn mit **New...** im Editor für Device Types (oder in NetBox) an und aktualisieren Sie.

**Die Auswahl meldet, dass der Index der Bibliothek nicht geladen ist.** Klicken Sie auf **Refresh library** (oder Settings > Device types > **Refresh index**). „GitHub rate limit reached“ bedeutet zu viele Anfragen von Ihrer Adresse in der letzten Stunde; versuchen Sie es später erneut.

**techspecs findet keine Seite.** Fügen Sie im Editor die URL der Produktseite von techspecs.ui.com ein und klicken Sie erneut auf **Look up specs**.

**Ein Gerät wird nicht zugeordnet.** Die Zuordnung verwendet Name, Seriennummer und MAC. Gleichen Sie Name oder Seriennummer in NetBox an oder suchen Sie nach Dubletten (zwei Treffer sind ein Konflikt).

**Netzwerke, WLANs oder Adressen melden „Set 'NetBox site for UniFi devices'“.** Wählen Sie einen vorhandenen NetBox-Standort in den [Vorgaben für den Abgleich](../02-settings/06-sync-defaults.md).

**VLANs an Interfaces oder WLANs fehlen.** Die VLANs sind noch nicht in NetBox. Schreiben Sie die [Netzwerke](../03-review/03-networks.md) und aktualisieren Sie; danach werden die VLANs geplant.

**Eine Zeile zeigt einen Konflikt.** NetBox enthält Daten, die die Anwendung nicht überschreibt. Lesen Sie den Hinweis im Detailbereich, berichtigen Sie das Objekt in NetBox, wenn der UniFi-Wert stimmt, und aktualisieren Sie.

## Schreiben

**„Refresh before applying changes.“** Die Prüfung ist nicht aktuell. Aktualisieren Sie.

**Änderungen werden mit „changed since the preview“ übersprungen.** UniFi oder NetBox hat sich zwischen Aktualisieren und Schreiben geändert. Aktualisieren und prüfen Sie erneut.

**Ein Schreiben ist mit HTTP 403 fehlgeschlagen.** Dem Token fehlt das Schreibrecht für dieses Objekt; siehe [Berechtigungen](02-permissions.md).

**Das Zurücklesen zeigt „Mismatch“.** NetBox enthält andere Werte als geschrieben, zum Beispiel weil ein Skript oder Webhook sie geändert hat. Prüfen Sie das Objekt.
