# Der erste Start

Beim allerersten Start öffnet die Anwendung **Settings**, weil noch keine Verbindung eingerichtet ist. Schließt du den Dialog, zeigt das Fenster **Open settings**.

![Das Fenster, bevor etwas eingerichtet ist](../../images/first-start.png)

## Verbindungen eingeben

1. Gib auf der Seite **NetBox** die Basis-URL (zum Beispiel `https://netbox.example.com`, ohne `/api`) und ein API-Token ein.
2. Gib auf der Seite **UniFi Network** die URL der Konsole und einen lokalen API-Schlüssel ein. Sieht der Schlüssel mehrere Standorte, wähle den Standort.
3. Wähle auf **Sync defaults** den Standort unter **NetBox site for UniFi devices** und unter **Default device role** eine Standardrolle für neue Geräte.
4. Optional: Fülle **UniFi Protect**, **UniFi Access** und **UniFi Drive** aus.
5. Klicke auf **Check connections**, um die Werte zu prüfen, ohne zu speichern, und dann auf **Save**. Save prüft die Verbindungen noch einmal und schreibt alle Seiten gemeinsam; schlägt etwas fehl, wird nichts gespeichert.

Jede Seite ist unter [Einstellungen](../02-settings/index.md) beschrieben.

## Die Verbindungsanzeigen

Nach dem Speichern zeigt die Kopfzeile je eingerichtetem Dienst eine Anzeige.

![Beide Verbindungen sind online](../../images/connected.png)

- **Grün** mit Version: Der Dienst antwortet, und das Inventar lässt sich lesen.
- **Gelb**: online, aber mit einer Sicherheitswarnung (zum Beispiel ausgeschaltete TLS-Prüfung).
- **Rot**: Der Dienst ist nicht erreichbar, oder Token oder Schlüssel werden abgelehnt.

Ein Klick auf eine Anzeige zeigt Endpunkt, Version und letzte Prüfung sowie **Check again**. Der Knopf mit den runden Pfeilen neben **Refresh** prüft alle Verbindungen. Verbindungsprüfungen lesen nur; sie erlauben nie ein Schreiben.

Weiter: [Die erste Aktualisierung](03-first-refresh.md).
