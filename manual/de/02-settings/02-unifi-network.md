# UniFi Network

![Die Einstellungsseite UniFi Network](../../images/settings-unifi-network.png)

- **Base URL**: die lokale Adresse der Konsole, auf der UniFi Network läuft (zum Beispiel Ihr Gateway oder Cloud Key), etwa `https://192.168.1.1` oder `https://unifi.example.com`.
- **Local API key**: Legen Sie ihn auf dieser Konsole in den UniFi-Einstellungen unter **Integrations** an (lokaler API-Schlüssel). Cloud-Schlüssel (Site Manager) funktionieren nicht.
- **Site**: **Automatic** verwendet den einzigen Standort, den der Schlüssel sieht. Sieht er mehrere, wählen Sie einen aus der Liste (gefüllt nach **Check connections**) oder geben Sie Name oder ID ein.

## Was gelesen wird

- Aus der offiziellen Integration API: Geräte (Name, Modell, MAC, Seriennummer, Zustand, IP-Adresse, Firmware), Ports, Netzwerke.
- Ab UniFi Network 11.0 zusätzlich, mit GET-Anfragen und einer festen Liste erlaubter Felder: Portkonfiguration (Namen, VLANs, Profile, LAG, feste Geschwindigkeit), Uplinks und LLDP-Nachbarn, SFP-Module, WLANs (nie ihre Passphrasen), DHCP-Pools und feste Client-IPs.

Schlägt eine dieser zusätzlichen Abfragen fehl, kommt der Rest trotzdem an, und die Prüfung zeigt einen Hinweis. Die Anwendung meldet sich nie mit Benutzername und Passwort an und schreibt nie nach UniFi.
