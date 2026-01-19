const puppeteer = require('puppeteer');
const fs = require('fs');
const path = require('path');

// Konfiguration
const APP_URL = 'http://localhost:8050';
const EXPORT_DIR = path.join(__dirname, 'export_packages');
const DELAY_BETWEEN_EXPORTS = 2000; // ms
const WAIT_FOR_GRAPH = 3000; // ms - Zeit zum Rendern des Graphen

// Stelle sicher, dass das Export-Verzeichnis existiert
if (!fs.existsSync(EXPORT_DIR)) {
  fs.mkdirSync(EXPORT_DIR, { recursive: true });
  console.log(`✓ Verzeichnis erstellt: ${EXPORT_DIR}`);
}

// Beispielberufe - diese müssen mit den echten Daten aus jobProfiles.json abgeglichen werden
// Später können wir diese aus einer JSON-Datei laden
const BERUFE = [
  { id: 1, name: 'Agrarpraktikerin_EBA' },
  { id: 2, name: 'Agrarpraktikerin_EFZ' },
  { id: 3, name: 'Agrarpraktikerin_BM' },
  // ... weitere Berufe später aus Datei laden
];

async function exportGraphForJob(browser, jobId, jobName, subject) {
  try {
    const page = await browser.newPage();
    page.setDefaultTimeout(30000);
    page.setDefaultNavigationTimeout(30000);

    // URL basierend auf Fach
    const subjectPath = subject === 'deutsch' ? '/deutsch' : '/math';
    const url = `${APP_URL}${subjectPath}`;

    console.log(`  Öffne: ${url}?job=${jobId}`);
    
    // Gehe zur Seite
    await page.goto(url, { waitUntil: 'networkidle2' });

    // Warte kurz zum Laden
    await page.waitForTimeout(1000);

    // Wähle den Beruf aus (falls Select-Element vorhanden)
    // Annahme: Select mit ID 'profile-select-deutsch' oder 'profile-select-math'
    const selectId = subject === 'deutsch' 
      ? '#profile-select-deutsch .mantine-Select-input'
      : '#profile-select-math .mantine-Select-input';
    
    try {
      await page.click(selectId);
      await page.waitForTimeout(500);
      
      // Tippe Job-ID oder Name ein
      await page.type(selectId, jobName);
      await page.waitForTimeout(500);
      
      // Klicke auf erste Option
      const firstOption = await page.$('.mantine-Select-option');
      if (firstOption) {
        await firstOption.click();
        await page.waitForTimeout(1000);
      }
    } catch (e) {
      console.log(`  ⚠ Select nicht gefunden, probiere direkt zu exportieren`);
    }

    // Warte auf Cytoscape-Graph zum Rendern
    await page.waitForTimeout(WAIT_FOR_GRAPH);

    // Exportiere Cytoscape-Graph als PDF
    const sanitizedName = jobName
      .replace(/\//g, '_')
      .replace(/\\/g, '_')
      .replace(/:/g, '_')
      .replace(/\*/g, '_')
      .replace(/\?/g, '_')
      .replace(/"/g, '_')
      .replace(/</g, '_')
      .replace(/>/g, '_')
      .replace(/\|/g, '_');

    const filename = `Graph-${subject.charAt(0).toUpperCase() + subject.slice(1)}-${sanitizedName}.pdf`;
    const filepath = path.join(EXPORT_DIR, filename);

    try {
      // Nutze Cytoscape's eigene PDF-Export-Funktion
      // cy.pdf() gibt Base64-codierte PDF zurück
      const pdfBase64 = await page.evaluate(() => {
        const cy = window.cy;
        if (!cy) {
          throw new Error('Cytoscape instance nicht gefunden');
        }
        // Cytoscape pdf() Methode gibt Promise zurück
        return cy.pdf({ full: true });
      });

      if (pdfBase64) {
        // Dekodiere Base64 zu Binary
        const buffer = Buffer.from(pdfBase64, 'base64');
        fs.writeFileSync(filepath, buffer);
        console.log(`    ✓ Exportiert: ${filename}`);
      } else {
        console.log(`    ⚠ PDF-Export lieferte keine Daten`);
      }
    } catch (e) {
      console.log(`    ⚠ PDF-Export fehlgeschlagen: ${e.message}`);
    }

    await page.close();
  } catch (error) {
    console.error(`  ✗ Fehler bei Export für ${jobName} (${subject}): ${error.message}`);
  }
}

async function loadBerufe() {
  try {
    const jobProfilesPath = path.join(__dirname, 'jobProfiles.json');
    if (fs.existsSync(jobProfilesPath)) {
      const data = fs.readFileSync(jobProfilesPath, 'utf8');
      const jobProfiles = JSON.parse(data);
      
      // Extrahiere Berufe aus jobProfiles
      return jobProfiles.map((job, index) => ({
        id: index,
        name: job.name || job.jobName || `Job_${index}`
      }));
    }
  } catch (e) {
    console.log('⚠ jobProfiles.json nicht gefunden, nutze Fallback');
  }
  
  return BERUFE;
}

async function main() {
  console.log('🚀 Starte Cytoscape-Graph-Export mit Puppeteer\n');
  
  // Lade Berufe
  const berufe = await loadBerufe();
  console.log(`📋 Exportiere ${berufe.length} Berufe × 2 Fächer = ${berufe.length * 2} Graphen\n`);

  let browser;
  try {
    // Starte Browser
    browser = await puppeteer.launch({
      headless: 'new',
      args: [
        '--no-sandbox',
        '--disable-setuid-sandbox',
        '--disable-gpu',
        '--disable-dev-shm-usage'
      ]
    });

    console.log('✓ Browser gestartet\n');

    // Exportiere für jeden Beruf
    for (let i = 0; i < berufe.length; i++) {
      const beruf = berufe[i];
      console.log(`[${i + 1}/${berufe.length}] ${beruf.name}`);

      // Deutsch exportieren
      console.log(`  📖 Deutsch...`);
      await exportGraphForJob(browser, beruf.id, beruf.name, 'deutsch');
      await new Promise(resolve => setTimeout(resolve, DELAY_BETWEEN_EXPORTS));

      // Mathematik exportieren
      console.log(`  🔢 Mathematik...`);
      await exportGraphForJob(browser, beruf.id, beruf.name, 'math');
      await new Promise(resolve => setTimeout(resolve, DELAY_BETWEEN_EXPORTS));
    }

    console.log(`\n✅ Export abgeschlossen!`);
    console.log(`📁 Alle Dateien gespeichert in: ${EXPORT_DIR}`);

  } catch (error) {
    console.error('Kritischer Fehler:', error);
    process.exit(1);
  } finally {
    if (browser) {
      await browser.close();
      console.log('🛑 Browser geschlossen');
    }
  }
}

// Starte Export
main();
