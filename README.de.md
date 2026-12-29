# unifi2netbox

[English version](README.md)

Den Windows-Installer und das `.deb` für Ubuntu gibt es im [neuesten Release](https://github.com/anwa/unifi2netbox/releases/latest).

unifi2netbox vergleicht das Inventar von UniFi Network mit NetBox in einem modernen Prüffenster (heller und dunkler Modus), erklärt Zuordnungen, Konflikte und Vorschläge für Device Types und schreibt ausgewählte, bestätigte Änderungen nach NetBox. Vor dem Schreiben wird neu gelesen, danach wird das Ergebnis zurückgelesen und geprüft, und jeder Lauf wird im Schreibverlauf gespeichert. Neben Geräten deckt die Anwendung VLANs und Präfixe, die Portkonfiguration von Switches auf NetBox-Interfaces und Kabelvorschläge aus LLDP ab, optional auch den NVR und die Kameras von UniFi Protect, die Hubs, Leser und Sprechstellen von UniFi Access und ein UNAS mit seinen Laufwerken (UniFi Drive). Dazu kommen Firmware (Custom Field `firmware`), Management-IPs, Portdetails, SFP-Module, WLANs, DHCP-Bereiche und Reservierungen. UniFi wird nur gelesen. Die Referenzschemas und die versionsabhängigen Grenzen der Prüfung stehen in [API capabilities](docs/API_CAPABILITIES.md).

Python-Desktop-Anwendung, mit der sich Unterschiede im UniFi-Inventar prüfen lassen, bevor ausgewählte Änderungen nach NetBox geschrieben werden. Die Geschichte der einzelnen Versionen steht in [CHANGELOG.md](CHANGELOG.md).

Die Oberfläche der Anwendung ist englisch. Namen von Knöpfen, Menüs und Feldern stehen hier deshalb so, wie sie im Programm erscheinen.

## Aktueller Funktionsumfang

### Inventar und Snapshots

- Lesezugriffe mit Seitenaufteilung holen das Inventar von NetBox und UniFi Network und vereinheitlichen Geräte sowie Device Types, Rollen, Standorte und Gerätestatus aus NetBox.
- Snapshots liegen in einer lokalen SQLite-Datei neben der Konfiguration, je Quelle mit aktuellem und vorherigem Stand. Schlägt eine Aktualisierung ganz oder teilweise fehl, bleibt der letzte gute Snapshot erhalten, wird als veraltet markiert und die Diagnose wird angezeigt.
- Fehlt der Hersteller in UniFi, gilt `Ubiquiti`. Ist der NetBox-Endpunkt für die Gerätestatus mit einem eingeschränkten Token nicht erreichbar, werden die Status aus vorhandenen Geräten abgeleitet.
- Ein bereinigter Export von Testdaten und Berichten, der ausdrücklich eingeschaltet werden muss, pseudonymisiert IDs, Seriennummern, MAC-Adressen und Standortnamen. Eine Fähigkeitsmatrix hält fest, welche Felder für Port, Profil, Override, VLAN, PoE, Geschwindigkeit/Duplex, LAG und LLDP geprüft sind.

### Zuordnung und Vorschau

- Die Zuordnung nutzt zuerst bestätigte Zuordnungen und dann für jedes UniFi-Gerät eine feste Reihenfolge: normalisierter Name, Seriennummer, MAC-Adresse. Mehrere Treffer in einem Durchgang sind ein Konflikt und werden nie automatisch zugeordnet.
- Nicht zugeordnete UniFi-Geräte erhalten bewertete, nachvollziehbare Vorschläge für einen Device Type aus den vorhandenen Device Types in NetBox, anhand von Modellnamen, Teilenummern und gängigen UniFi-Aliasnamen. Kandidaten mit anderer Portzahl oder nur gleichem Hersteller werden nicht vorgeschlagen. Ein eindeutiger Treffer ist als `Device type` der neuen Zeile vorausgewählt.
- Die Vorschau zeigt Quell- und Zielwerte mit Herkunft, trennt konfigurierte von Betriebswerten und kennzeichnet nicht unterstützte Felder. Ausgewählt wird gesammelt, je Gerät oder je Feld; Abhängigkeiten beim Schreiben werden ausdrücklich angezeigt.
- **NetBox site for UniFi devices** in den Einstellungen ordnet den UniFi-Standort einem vorhandenen NetBox-Standort zu, und zwar für die Zuordnung, für neue Geräte und für den Umfang der Löschvorschläge. Ohne diese Einstellung wird ein UniFi-Standortname, den es in NetBox nicht gibt, nie durch Aktualisierungen geschrieben, und neue Zeilen zeigen eine Warnung, bis ein `Device site` gewählt ist.
- Bei geänderten Geräten sind nur Felder vorausgewählt, die die Anwendung schreiben kann (`name`, `serial`, `site`). Andere Unterschiede, etwa UniFi-Modellnamen gegenüber Device Types in NetBox, werden nur angezeigt. Leere UniFi-Werte löschen nie Werte in NetBox.
- Der Filter **Networks** listet die UniFi-Netzwerke und plant das IPAM in NetBox für den eingestellten NetBox-Standort: eine VLAN-Gruppe „UniFi <site>“, ein VLAN je aktivem Netzwerk und je Subnetz ein dem Standort zugeordnetes Präfix mit Verknüpfung zu seinem VLAN. Namen vorhandener VLANs werden angeglichen und fehlende VLANs an Präfixen ergänzt. Konflikte (ein Präfix mit anderem VLAN, doppelte Präfixe oder VLAN-IDs) werden angezeigt, aber nie geschrieben. Deaktivierte Netzwerke dienen nur der Information. Für Netzwerke gelten beim Schreiben dieselben Absicherungen wie für Geräte: neu lesen, zurücklesen, Verlauf.
- Mit UniFi Network 11.0 zeigt die Portliste zusätzlich den Namen und die wirksame Konfiguration jedes Ports (Modus, natives VLAN und getaggte VLANs, Profil, LAG), gelesen aus internen Network-Endpunkten und nur mit GET. Trunks mit allen VLANs bleiben `tagged-all`; unbekannte Profile oder Netzwerke werden gemeldet, nie geraten.
- Ist UniFi Protect eingerichtet, erscheinen der NVR und die Kameras als Geräte in derselben Prüfung (gekennzeichnet mit „from UniFi Protect“). Geräte, die auch UniFi Network kennt, kommen aus Network. Kameras und NVRs erhalten nie die Standardrolle für Netzwerkgeräte: Legen Sie eine passende Rolle in NetBox an (zum Beispiel „Camera“, „NVR“) oder wählen Sie je Gerät eine. Kameras anderer Hersteller erhalten nur bei exakt gleichem Modell einen Device Type.
- Ist UniFi Access eingerichtet, erscheinen Hubs, Leser und Sprechstellen auf dieselbe Weise (gekennzeichnet mit „from UniFi Access“). Bei gleicher MAC hat Network Vorrang vor Access und Access vor Protect. Access liefert keine Seriennummern.
- Der Filter **Interfaces** vergleicht die wirksame UniFi-Portkonfiguration mit den zugehörigen NetBox-Interfaces zugeordneter Geräte. Je Feld lassen sich der Aktiv-Zustand, der 802.1Q-Modus, ungetaggte und getaggte VLANs, die Beschreibung (UniFi-Portname), eine feste Geschwindigkeit und Duplex (nur ohne automatische Aushandlung) sowie PoE-Modus und PoE-Typ schreiben. Andere vorhandene NetBox-Werte werden angezeigt, aber nur ersetzt, wenn sie angehakt sind. Die VLANs stammen aus der VLAN-Gruppe „UniFi <site>“ des Standorts; schreiben Sie deshalb zuerst die Netzwerke und aktualisieren Sie dann. Interfaces werden nur geändert, nie angelegt oder gelöscht; LAGs und Kabel bleiben unverändert, und ein zweites Schreiben nach einer Aktualisierung schreibt nichts.
- Der Filter **Cables** listet Verbindungen, die UniFi zwischen Geräten meldet (kabelgebundene Uplinks und LLDP). Ein NetBox-Kabel wird nur vorgeschlagen, wenn die Hinweise auf beide Ports übereinstimmen, beide Enden Interfaces zugeordneter Geräte sind und keines schon ein Kabel hat; zweifach belegte Vorschläge sind vorausgewählt. Vorhandene Kabel werden nie geändert oder gelöscht.
- Für zugeordnete Switches listet der Detailbereich jeden UniFi-Port mit seinem NetBox-Interface (gepaart nach Anschlussart und Nummer), Anschluss und Geschwindigkeit, aktuellem Link-Zustand und PoE, dazu Hinweise auf Unterschiede bei Geschwindigkeit oder PoE und auf Ports oder Interfaces ohne Gegenstück. Link-Zustand und Geschwindigkeit werden nie geschrieben. Gesteckte SFP-Module (Teilenummer, Tooltip mit Hersteller und Seriennummer) und fest eingestellte Geschwindigkeiten werden ebenfalls angezeigt. SFP-Module zugeordneter Geräte lassen sich als NetBox-Inventory-Items `Transceiver <interface>` schreiben, verknüpft mit ihrem Interface (nur anlegen und ändern, nie löschen).
- Die Firmware ist ein Gerätefeld: Die von UniFi gemeldete Version wird in das NetBox-Custom-Field `firmware` geschrieben. Fehlt dieses Feld in NetBox, bietet der Detailbereich „Create the NetBox Custom Field 'firmware'“ an (vorausgewählt, einmalig vor dem ersten Gerät angelegt); ohne diesen Haken entfällt auch die Firmware. Ein vorhandenes Feld mit anderem Typ wird nie geändert und verhindert das Schreiben der Firmware.
- Die von UniFi gemeldete Management-IP wird zur primären IPv4-Adresse eines zugeordneten Geräts in NetBox (Kontrollkästchen im Detailbereich). Sie kommt auf das Interface, das nur dem Management dient, oder auf ein virtuelles Interface `Management`, das bei Bedarf angelegt wird; die Präfixlänge stammt aus dem UniFi-Netzwerk. Eine andere vorhandene primäre IPv4-Adresse, eine anderswo zugewiesene IP und öffentliche Adressen (WAN) werden nie geschrieben.
- Der Filter **Wireless** listet die UniFi-WLANs als Wireless LANs in NetBox für den eingestellten Standort: SSID, Status, Authentifizierungsart und Verschlüsselung sowie das VLAN aus der VLAN-Gruppe des Standorts (Passphrasen werden nie gelesen). Deaktivierte WLANs werden angezeigt, sind aber nicht vorausgewählt.
- Der Filter **Addresses** listet Management-IPs, DHCP-Pools als IP-Bereiche in NetBox (`DHCP <network>`) und feste Client-IPs als reservierte, nicht zugewiesene IP-Adressen (DNS-Name nur aus einem aktiven lokalen DNS-Eintrag, Beschreibung aus dem Client-Namen). Vorhandene Objekte werden nur ergänzt; ein anderes VLAN, ein anderer Standort, DNS-Name oder eine andere Beschreibung, überlappende Bereiche und Dubletten sind Konflikte und werden nie geschrieben.
- Der Filter **Modules** listet die SFP-Module zugeordneter Geräte.
- In diesen Listen hat jeder Eintrag ein Kontrollkästchen; der Detailbereich zeigt die geplanten Felder mit Namen statt NetBox-IDs. **Select all** und **Select none** wirken auf die sichtbare Liste.
- Geräte, die es nur in NetBox gibt (Löschvorschläge), sind standardmäßig auf den aktiven UniFi-Standort begrenzt; eine Einstellung bezieht alle NetBox-Geräte ein. Gelöscht wird nichts.

### Hauptfenster

Das Fenster folgt dem hellen oder dunklen Modus des Systems und ist um einen Ablauf herum aufgebaut: verbinden, aktualisieren, prüfen, schreiben. Der Knopf mit Mond oder Sonne neben **Settings** wechselt zwischen hell und dunkel; sein Pfeilmenü bietet **Follow system**. Die Wahl wird als `[ui] theme` gespeichert (`system`, `light` oder `dark`). Unter Windows folgen auch die Titelleisten aller Fenster dem Farbschema (dunkel im dunklen Modus, unter Windows 11 in den Farben der Anwendung und passend zur Kopfzeile), und die Anwendung hat ein eigenes Symbol in Titelleiste, Taskleiste und Programmdatei.

- Die Kopfzeile zeigt je Verbindung ein Statusfeld (grün: online, gelb: online mit Sicherheitswarnung, rot: Fehler). Ein Klick darauf zeigt Endpunkt, Version, letzte Prüfung und **Check again**. **Refresh** (F5) liest beide Inventare; daneben liegen **Manual** (F1), **Settings** und das Menü **More** (Schreibverlauf, UniFi-API-Dump, Zusammenfassung kopieren).
- **Device types** öffnet den Editor für Device Types: den lokalen Typordner (`device-types/<Manufacturer>/<model>.yaml`, Form der devicetype-library, erweitert um jedes Device-Type-Feld von NetBox) als Baum und jede Definition als Tabelle mit Felderklärungen oder als YAML-Text, geprüft gegen das Schema der Bibliothek, die NetBox-Felder und `CONTRIBUTING.md`. Ubiquiti-Modelle lassen sich mit Angaben von techspecs.ui.com vervollständigen. Neue Geräte erhalten ihren Typ über eine Auswahl nach dem Vorbild von NetBox (Filter, Suche in NetBox, im lokalen Ordner und in netbox-community/devicetype-library, **New** aus UniFi-Daten). Fehlt eine gewählte Definition in NetBox, wird sie als sichtbarer Schreibschritt mit allen NetBox-Feldern, Vorlagenarten und Bildern importiert. Owner, Plattform, Tags, Hersteller und Rollen für Inventory Items sind Auswahllisten aus NetBox; **New...** legt ein solches Objekt in NetBox an, nachdem Sie den kleinen Dialog bestätigt haben (nie Standorte oder Geräterollen). Der Baum im Editor zeigt jede lokale Definition grün (gleich wie in NetBox), gelb (abweichend) oder rot (fehlt); abweichende Werte sind mit dem NetBox-Wert markiert und lassen sich übernehmen. **Sync with NetBox** schreibt gewählte Werte in beide Richtungen (einzeln oder NetBox überschreibend), nach Prüfungen, die eingebaute Geräte schützen. **New** beginnt mit NetBox, der devicetype-library oder einer leeren Definition.
- **⋯ More > Backup NetBox...** speichert alle NetBox-Daten (DCIM, IPAM, Circuits, Tenancy, Virtualization, VPN, Wireless, Extras, Owner; Bilder optional) in eine JSON- oder YAML-Datei Ihrer Wahl, nur lesend und ohne Benutzer, Tokens, Berechtigungen, Geheimnisse oder das Änderungsprotokoll. **Restore NetBox...** schreibt eine Sicherung in ein Ziel, das im Dialog eingegeben und nicht gespeichert wird, in der Reihenfolge der Abhängigkeiten und mit Zuordnung vorhandener Objekte über ihre natürlichen Schlüssel: fehlende anlegen, abweichende ändern oder vorher leeren (nach einer automatischen Sicherung des Ziels und Eingabe seines Hostnamens), immer nach einer Prüfung als Probelauf.
- **Manual** öffnet das Benutzerhandbuch aus [`manual/`](manual/index.md): links der Kapitelbaum, rechts die Seite mit Bildern, beginnend mit der Übersicht, dazu eine Volltextsuche (Strg+F) mit Trefferliste und markierten Wörtern; F3 springt von Treffer zu Treffer. Das Handbuch öffnet sich auf [Deutsch](manual/de/index.md); ein Knopf wechselt die gezeigte Seite zu [Englisch](manual/index.md) und zurück, und die Wahl wird als `[ui] manual_language` gespeichert (`de` oder `en`). Dieselben Markdown-Seiten lassen sich auf GitHub lesen.
- Übersichtskarten zählen neue Geräte, Geräte mit Änderungen, übereinstimmende Geräte, Geräte mit Handlungsbedarf und Geräte nur in NetBox; ein Klick auf eine Karte filtert die Tabelle. Filterknöpfe und eine Suche nach Name oder Modell grenzen die Liste weiter ein.
- Die Prüftabelle zeigt ein Gerät je Zeile mit Kontrollkästchen, Art der Änderung, UniFi-Modell, zugeordnetem NetBox-Gerät oder gewähltem Device Type und Status (Ready, Needs attention, Not selected, Written, Skipped, Failed).
- Der Detailbereich des gewählten Geräts stellt seine Felder nebeneinander. Bei geänderten Geräten bestimmt ein Kontrollkästchen je schreibbarem Feld, was geschrieben wird. Bei neuen Geräten werden Device Type, Rolle, Standort und Status aus NetBox gewählt; eindeutige Typvorschläge sind vorausgewählt. Außerdem gibt es **Apply this device**, **Export UniFi data** und **Copy details**.
- Die Leiste zum Schreiben zeigt die Auswahl, **Select all** / **Select none**, **Dry run (no changes)** und **Apply N changes**. Ergebnisse erscheinen in der Tabelle und in einem Hinweisbalken, nach echtem Schreiben mit **Refresh now**.
- UniFi-Dumps enthalten unbereinigte Inventardaten; committen oder teilen Sie sie nie ungeprüft.

### Bestätigtes Schreiben nach NetBox

- Aus der Auswahl entsteht ein geordneter Schreibplan (Anlegen vor Ändern) mit Vorabprüfungen und einer gemeinsamen Bestätigung. Neue Geräte brauchen eine Standardrolle für NetBox-Geräte in den Einstellungen oder eine Rolle je Zeile.
- **Apply N changes** fragt einmal und schreibt dann; **Dry run (no changes)** hält die Ergebnisse fest, ohne NetBox zu ändern. **Apply this device** im Detailbereich schreibt ein einzelnes Gerät, etwa wenn andere Zeilen den ganzen Plan blockieren.
- Unmittelbar vor dem Schreiben wird UniFi neu gelesen: Ein Gerät, dessen gewählte UniFi-Werte sich seit der Vorschau geändert haben oder das UniFi nicht mehr meldet, wird übersprungen. Lässt sich UniFi nicht lesen, wird nichts geschrieben.
- Vor jedem Schreibvorgang wird NetBox neu gelesen: Eine Änderung entfällt, wenn das Zielgerät gelöscht wurde oder ein gewähltes Feld sich seit der Vorschau geändert hat. Ein Anlegen entfällt, wenn inzwischen ein Gerät mit gleichem Namen oder gleicher Seriennummer vorhanden ist. Aktualisieren Sie dann die Vorschau und prüfen Sie die Zeile, bevor Sie es erneut versuchen.
- Wird ein Anlegen unterbrochen (Zeitüberschreitung, Verbindungsabbruch, HTTP 502/503/504), wiederholt die Anwendung es nie blind: Sie sucht das Gerät in NetBox und meldet es als angelegt (mit ID), als nach einer Aktualisierung gefahrlos wiederholbar oder als von Hand zu prüfen.
- Nach dem Schreiben wird jedes erfolgreiche Gerät aus NetBox zurückgelesen und mit **Verified**, **Mismatch** (NetBox enthält andere Werte) oder **Not verified** (Zurücklesen fehlgeschlagen) gekennzeichnet. Die Anwendung schreibt nie von sich aus ein zweites Mal.
- Jeder Lauf wird in `write-journal.sqlite3` neben der Konfiguration gespeichert; **More > Write history** zeigt die letzten Läufe mit Ergebnissen je Gerät.
- Jeder Vorgang wird als erfolgreich, fehlgeschlagen oder übersprungen protokolliert. Lehnt NetBox etwas ab, werden die Einzelheiten je Feld ausgewertet. Unklare Anlegevorgänge werden für den Abgleich von Hand gekennzeichnet, und für erfolgreiche Schreibvorgänge ist das Zurücklesen eingeplant.

## Ziele

- Lokale UniFi-APIs lesen; UniFi nie ändern.
- Einzelne Felder, Geräte oder Sammlungen vor dem Schreiben nach NetBox anzeigen und freigeben. Die Freigabe eines Geräts fragt nicht noch einmal für jedes Feld nach.
- UniFi-Geräte in fester Reihenfolge (Name, Seriennummer, MAC) mit NetBox abgleichen, mehrdeutige Treffer zeigen und Device Types aus NetBox nur für Geräte vorschlagen, die noch nicht zugeordnet sind.
- Portprofile und Overrides, natives VLAN und getaggte VLANs, Interfaces, IP/MAC, PoE, LAG und LLDP abdecken, soweit geprüfte API-Daten und die Standardfelder von NetBox es erlauben.
- Konfiguration und Betriebszustand trennen. Keine automatischen Löschungen und keine nicht freigegebenen Custom Fields (das einzige ist `firmware`, bei Auswahl sichtbar angelegt). Zuerst Network, dann Protect, Access und Drive.
- Ohne Verbindung die letzten erfolgreichen Snapshots zeigen; Prüfungen beim Start und Refresh bedeuten nie eine Erlaubnis zum Schreiben. Apply setzt eine bestätigte, aktuelle Vorschau voraus.

Zunächst wird ein Controller mit einem Standort unterstützt. Zum Geräteinventar gehören Kameras, NVRs, Access-Hardware und UNAS, soweit ihre jeweiligen APIs es erlauben. Aufzeichnungen, Dateiinhalte und persönliche Zutrittsdaten sind ausgeschlossen. Oberfläche, Code und Dokumentation sind englisch; diese README und das Benutzerhandbuch gibt es auch auf Deutsch.

## Kompatibilität

| Komponente | Ziel / Nachweis |
| --- | --- |
| Python | >=3.15.1; Standard-CPython 3.15.1 lokal geprüft |
| Oberfläche | PySide6 6.12.0; einfacher Start unter Windows geprüft |
| NetBox | Community 4.7.x; Ziel 4.7.3 / netbox-docker 5.1.1 |
| Client | pynetbox 7.9.0 |
| Windows | Windows 11; Installer, Upgrade und Ablauf mit reinem Lesezugriff auf der Entwickler-Workstation abgenommen (2026-11-14) |
| Linux | Ubuntu/Kubuntu 26.04 LTS/26.10 als Ziel; `.deb` und Tarball in der CI auf Ubuntu 24.04 gebaut und ohne Bildschirm kurz getestet; echter Desktop nicht geprüft |
| Network | Network 11.0.99 auf der Entwickler-Workstation nur lesend im Echtbetrieb geprüft (2026-11-14); Reihe 10.6 nach vom Benutzer gemeldeten M2-Tests abgenommen |
| Protect | UNVR 6.0.11 / Protect-Reihe 7.3; 7.3.74 nur lesend im Echtbetrieb geprüft, dazu ein freigegebener NetBox-Schreibtest (2026-11-14) |
| Access | 4.3.22 (Angabe des Benutzers; die API meldet keine Version); Entwickler-API nur lesend im Echtbetrieb geprüft, dazu ein freigegebener NetBox-Schreibtest (2026-11-14) |
| Drive | UNAS Pro 6.0.11 / Drive 4.4.20; keine dokumentierte API, öffentliche Systeminformationen und interner Speicher-Endpunkt nur lesend im Echtbetrieb geprüft, dazu ein freigegebener NetBox-Schreibtest (2026-11-14) |

Künftige Python-Versionen gelten nicht automatisch als geprüft. Der Benutzer hat am 2026-10-25 gemeldet, dass alle NetBox-Online-Tests bestanden sind; Nachweise und Einschränkungen stehen im [Abnahmeprotokoll](docs/TESTING.md#acceptance-record). Der Start der eigenständigen Windows-Fassung ist lokal geprüft; Linux und die genauen Zielbetriebssysteme sind weiterhin ungeprüft. Die Standardtests nutzen Testdaten und sperren echte Netzwerkverbindungen; Prüfungen im Echtbetrieb laufen nur auf der Entwickler-Workstation mit Zugang zu NetBox und UniFi, als ausdrücklich eingeschaltete `integration`-Tests oder durch Starten der Anwendung von Hand.

## Installation

Installieren Sie Python >=3.15.1 und prüfen Sie `python --version` innerhalb von `.venv`.

Windows PowerShell mit dem Python-Launcher:

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Alternativ mit uv: `uv venv --python 3.15.1 --seed .venv`, danach aktivieren und wie oben installieren. Ubuntu/Kubuntu mit getrennt installiertem Python 3.15:

```bash
python3.15 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Installieren Sie bei Bedarf das passende venv-Paket. Ersetzen Sie nie das Python des Systems und verwenden Sie nie `--break-system-packages`. Unter Windows lässt sich die Anwendung auch je Benutzer mit dem Installer installieren, den `tools/build_windows.ps1` baut (`unifi2netbox-<version>-setup.exe`, ohne Administratorrechte); Upgrades und Deinstallation lassen Ihre Einstellungen in `%LOCALAPPDATA%\unifi2netbox` bestehen. Für Ubuntu baut der Workflow **Packages** ein `.deb` und einen eigenständigen Tarball (nur in der CI ohne Bildschirm getestet; ein echter Linux-Desktop ist noch nicht geprüft). Siehe [Hinweise zur Bereitstellung](docs/DEPLOYMENT.md); echte Einstellungen und Tokens werden nie mitgeliefert.

## Start

Nach dem Aktivieren von `.venv` und der Installation der Abhängigkeiten:

```powershell
python -m unifi2netbox
```

Alternativ starten Sie `unifi2netbox` oder mit `python -m unifi2netbox --config PATH` eine bestimmte lokale TOML-Datei. `python -m unifi2netbox --version` gibt die installierte Version aus. Installieren Sie die Abhängigkeiten nach dem Auschecken eines neuen Commits erneut, damit die Paketdaten und die angezeigte Version stimmen.

Der erste Start öffnet **Settings** mit drei Seiten: **NetBox**, **UniFi Network** und **Sync defaults**. Geben Sie für jeden Dienst URL und Token oder Schlüssel ein und wählen Sie die jeweiligen TLS- und CA-Optionen. **Check connections** prüft die aktuellen, noch nicht gespeicherten Werte beider Seiten und speichert nichts. **Save** prüft beide Verbindungen auf gültige Angaben, schreibt alle Abschnitte gemeinsam und unteilbar und prüft danach beide gespeicherten Verbindungen erneut. Schlägt die Prüfung oder das Speichern fehl, wird nichts geschrieben. **Cancel** verwirft alle Änderungen. Tokens bleiben standardmäßig verdeckt.

Auf der Seite **UniFi Network** geben Sie die Basis-URL der Konsole und einen lokalen API-Schlüssel für Integrationen ein. Gibt der Schlüssel genau einen Standort frei, wählt Automatic ihn aus. Andernfalls wählen Sie einen gefundenen Standort aus dem bearbeitbaren Menü Site oder geben seine eindeutige ID, seinen Namen oder seine interne Bezeichnung ein, prüfen erneut und speichern. Bei einem gefundenen Eintrag wird die ID gespeichert, nicht der Anzeigename. Für Online ist Lesezugriff auf das Geräteinventar nötig; eine erreichbare Konsole, ein ausgeschalteter Switch und ein ungültiger Schlüssel sind verschiedene Zustände.

**Sync defaults** enthält den NetBox-Standort für UniFi-Geräte, die Standardrolle für neue Geräte und die Wahl, ob Geräte, die es nur in NetBox gibt, aus allen Standorten aufgelistet werden.

Beide gespeicherten Verbindungen werden beim Start unabhängig geprüft und in der Kopfzeile angezeigt. Ein ausgefallener Dienst verdeckt nicht das Ergebnis des anderen. Nur **Apply** schreibt nach NetBox. Beim Schließen wartet die Anwendung im Hintergrund, bis alle laufenden Prüfungen beendet sind; das Fenster bleibt bedienbar, und jede Anfrage behält ihr eingestelltes Zeitlimit.

## Konfiguration und Sicherheit

Lokale TOML-Konfiguration, standardmäßig außerhalb des Repositorys:

NetBox verwendet `[netbox]`; UniFi Network verwendet `[unifi_network]` mit eigenen Werten für `url`, `token` (lokaler API-Schlüssel), `site`, `verify_tls`, `ca_bundle` und `timeout`. Fehlt der UniFi-Abschnitt, gilt UniFi als nicht eingerichtet, und eine vorhandene NetBox-Verbindung bleibt davon unberührt. Der Dialog speichert beide Abschnitte gemeinsam und erhält fremde Einstellungen und Kommentare. Ein leerer Standort erlaubt das Finden eines einzelnen zugänglichen Standorts; bei mehreren ist eine ausdrückliche Wahl nötig. UniFi Protect ist optional und verwendet `[unifi_protect]` mit `url`, `token` (lokaler API-Schlüssel der Protect-Konsole), `verify_tls`, `ca_bundle` und `timeout` der Konsole, auf der Protect läuft; das kann eine andere als die Network-Konsole sein. UniFi Access ist ebenfalls optional und verwendet `[unifi_access]` mit der URL der Access-API (Port 12445 der Konsole, auf der Access läuft) und einem Access-API-Token mit Leserecht für Geräte. Auch UniFi Drive ist optional und verwendet `[unifi_drive]` mit der URL der UNAS-Konsole und einem lokalen API-Schlüssel; solange Ubiquiti keine Drive-API dokumentiert, werden nur die öffentlichen Systeminformationen und der interne Speicher-Endpunkt gelesen (Laufwerksschächte: Modell, Seriennummer, Firmware, Größe, Zustand). Das UNAS erscheint als ein Gerät; seine Laufwerksschächte stehen in den Details. Sobald das UNAS in NetBox vorhanden ist, lassen sich seine Laufwerke als Inventory Items schreiben (`Disk <slot>`: Teile-ID, Seriennummer, Beschreibung); Items werden nie gelöscht. Optionale Dienste erscheinen in der Kopfzeile, sobald sie eingerichtet sind.

- Windows: `%LOCALAPPDATA%\unifi2netbox\config.toml`.
- Linux: `${XDG_CONFIG_HOME:-~/.config}/unifi2netbox/config.toml`.

[config.example.toml](config.example.toml) enthält Platzhalter. Geben Sie eine vollständige Basis-URL mit `http://` oder `https://` ein, ohne `/api`, Zugangsdaten, Abfrage oder Fragment. Unterpfade hinter einem Reverse-Proxy werden unterstützt; Port 8000 bestimmt nicht das Schema.

Die TLS-Prüfung ist standardmäßig eingeschaltet. Verwenden Sie eine eigene CA-Datei oder schalten Sie die Prüfung je Verbindung ausdrücklich ab. Selbst signierten Zertifikaten lässt sich mit der richtigen CA vertrauen. HTTP überträgt Tokens unverschlüsselt; ohne Prüfung ist die Authentifizierung geschwächt. Tokens liegen zunächst lokal im Klartext und sind nicht verschlüsselt. Beschränken Sie den Zugriff auf die Datei. Committen Sie nie echte Konfiguration, Tokens, Protokolle, Rohmitschnitte, Inventar-Caches oder das Schreibjournal.

Verwenden Sie eigene Tokens und Schlüssel mit den geringsten verfügbaren Leserechten für das Inventar. NetBox gilt als Online, wenn Status und Version sowie das Geräteinventar mit Anmeldung gelesen werden können. UniFi braucht für Online zusätzlich einen zugänglichen, eindeutig gewählten Standort. Ein leeres Geräteinventar ist gültig. Es gibt keinen Rückgriff auf Weiterleitungen, Anmeldung oder interne APIs. Der lokale UniFi-Zugriff ignoriert Proxy-Einstellungen der Umgebung. Ergebnisse und Zeitlimits beschreibt das [Verbindungsverhalten](docs/CONNECTIONS.md). Eine fehlerhafte Konfiguration wird gemeldet und nicht überschrieben. Verschieben Sie die defekte Datei in eine private Sicherung außerhalb des Repositorys, starten Sie neu und geben Sie die Einstellungen erneut ein.

## Entwicklung und Tests

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -m "not integration"
python -m ruff check .
python -m ruff format --check .
```

Die [Testanleitung](docs/TESTING.md) beschreibt die Offline-Tests und den getrennten Ablauf für die Abnahme im Echtbetrieb auf der Entwickler-Workstation. Geben Sie nur bereinigte Berichte weiter, mit genauen Angaben zu Commit, Anwendung, Python, Betriebssystem und API-Versionen. Standardmäßig wird nie in echte Systeme geschrieben.

## Fahrplan und Regeln

Siehe [den ausführlichen Plan](docs/IMPLEMENTATION_PLAN.md), die [Projektregeln](AGENTS.md) und das [Änderungsprotokoll](CHANGELOG.md). M1 ist die Verbindung zu NetBox; M2 ergänzt den unabhängigen Status von Network. Inventar und Snapshots, Zuordnung, freigegebenes Schreiben, Ports und VLANs, Protect, Access, Drive und Bereitstellung folgen als eigene funktionale Meilensteine.

Jeder Meilenstein erhält einen Branch und kleine Commits. Gewöhnliche Commits mit Codeänderungen erhöhen die Patch-Version; freigegebene Merges von Meilensteinen erhöhen die Minor-Version und setzen Patch zurück. Eine neue Major-Version braucht eine Anweisung des Benutzers. Reine Dokumentations-Commits erhalten keine Version und kein Tag. Commit-Nachrichten haben eine englische Betreffzeile und kurze Stichpunkte. Direkte Commits sind erlaubt; jeder Merge nach main braucht eine ausdrückliche Freigabe.

## Lizenz

MIT; siehe [LICENSE](LICENSE). Für Abhängigkeiten gelten ihre jeweiligen Lizenzen.
