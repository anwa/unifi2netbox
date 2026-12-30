# NetBox

![Die Einstellungsseite NetBox](../../images/settings-netbox.png)

- **Base URL**: die Adresse deines NetBox, zum Beispiel `https://netbox.example.com`. Hänge kein `/api` an.
- **API token**: Lege es in NetBox in deinem Benutzerprofil an (**API Tokens**). Zum reinen Prüfen reicht Lesezugriff. Zum Schreiben braucht das Token Schreibzugriff auf die Objekte, die die Anwendung schreibt; die vollständige Liste steht unter [Berechtigungen](../06-reference/02-permissions.md).
- **Verify TLS certificate**, **CA bundle**, **Request timeout**: siehe [Einstellungen](index.md#gemeinsame-felder).

Die NetBox-Anzeige wird grün, wenn sich Version und Geräteinventar lesen lassen. Auch ein Token, das lesen, aber nicht schreiben darf, zeigt Grün; Schreibfehler erscheinen erst beim Schreiben.

Unterstützt wird NetBox Community 4.7. Wireless LANs brauchen NetBox 4.2 oder neuer.
