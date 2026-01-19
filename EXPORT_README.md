# Cytoscape-Graph Export mit Puppeteer

Dieses Script exportiert alle Cytoscape-Netzwerk-Graphen aus der Lernatlas-App als PNG-Bilder.

## Installation

### 1. Node.js installieren
Lade Node.js herunter von https://nodejs.org/ (LTS-Version empfohlen)

Überprüfe die Installation:
```bash
node --version
npm --version
```

### 2. Dependencies installieren
```bash
npm install
```

Das installiert Puppeteer (ca. 200MB).

## Verwendung

### Voraussetzungen
1. Die Dash-App muss laufen: `python3 app.py`
2. App ist verfügbar unter: `http://localhost:8050`

### Script ausführen
```bash
npm run export
```

Das Script wird dann:
1. Browser starten (headless)
2. Für jeden Beruf zur Deutsch- und Mathe-Seite navigieren
3. Den Beruf im Dropdown auswählen
4. Den Cytoscape-Graph als PNG exportieren
5. Alle Bilder in `export_packages/` speichern

### Ausgabe
Alle exportierten Bilder landen hier:
```
/Users/danielschmocker/Documents/Projekte/Benjamin/Berufsprofile/export_packages/
```

Dateien haben Format:
```
Graph-Deutsch-{BerufName}.png
Graph-Mathematik-{BerufName}.png
```

## Konfiguration

Bearbeite `exportGraphsPuppeteer.js` um zu ändern:

- **APP_URL**: URL der Dash-App (Standard: `http://localhost:8050`)
- **EXPORT_DIR**: Ausgabeverzeichnis (Standard: `export_packages/`)
- **DELAY_BETWEEN_EXPORTS**: Pause zwischen Exports in ms (Standard: 2000ms)
- **WAIT_FOR_GRAPH**: Zeit zum Warten auf Graph-Rendering (Standard: 3000ms)

## Troubleshooting

**Fehler: "Cannot find module 'puppeteer'"**
→ Führe aus: `npm install`

**Fehler: "Browser could not be launched"**
→ Manchmal braucht Puppeteer zusätzliche Abhängigkeiten:
```bash
# macOS:
brew install chromium

# Linux (Ubuntu/Debian):
sudo apt-get install libgconf-2-4
```

**App ist nicht erreichbar**
→ Stelle sicher, dass die Dash-App läuft: `python3 app.py`
→ Standardport: 8050

**Keine Bilder exportiert**
→ Überprüfe die Konsolen-Ausgabe auf Fehler
→ Stelle sicher, dass die Select-Elemente die IDs haben (siehe Script)

## Debug-Modus

Um mehr Informationen zu sehen:
```bash
DEBUG=puppeteer npm run export
```

## Nächste Schritte

Nach dem Export:
1. PDFs generieren aus den PNG-Bildern (optional)
2. Downloads-Seite in Dash erstellen, die diese Dateien anbietet
3. Script als Cronjob regelmäßig ausführen

