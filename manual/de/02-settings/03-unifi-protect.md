# UniFi Protect

Optional. Ergänzt die Prüfung um den NVR und die Kameras.

![Die Einstellungsseite UniFi Protect](../../images/settings-unifi-protect.png)

- **Base URL**: die Konsole, auf der Protect läuft, zum Beispiel ein UNVR. Das kann eine andere Konsole als die von UniFi Network sein.
- **Local API key**: ein lokaler API-Schlüssel für Integrationen, der auf dieser Konsole angelegt wurde.

## In der Prüfung

Protect-Geräte erscheinen als Geräte mit der Kennzeichnung *from UniFi Protect*. Ein Gerät, das auch UniFi Network meldet (gleiche MAC), kommt aus Network. Kameras und NVRs erhalten nie die Standardrolle für Netzwerkgeräte: Legen Sie passende Rollen in NetBox an (zum Beispiel `Camera` und `NVR`) und wählen Sie sie je Gerät. Kameras anderer Hersteller erhalten nur bei exakt gleichem Modell einen Device Type.

Auf Aufzeichnungen und Videostreams wird nie zugegriffen. Lässt sich Protect nicht lesen, arbeiten NetBox und UniFi Network wie gewohnt.
