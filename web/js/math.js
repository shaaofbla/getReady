import { initGraphPage } from './graph-page.js';

initGraphPage({
  filePrefix: 'Kompetenzen-Mathe',
  elementsFile: 'mathElements_withField.json',
  stylesheetFile: 'stylesheet.json',
  allLabel: 'Alle Lernziele anzeigen',
  fields: [
    { value: 'all', label: 'Alle Felder', color: '#212529' },
    { value: 'ZuV', label: 'Zahl und Variable', color: '#76B7B2' },
    { value: 'FuR', label: 'Form und Raum', color: '#E15759' },
    { value: 'GFDuZ', label: 'Grössen, Funktionen, Daten und Zufall', color: '#F28E2B' },
  ],
  annotationPositions: {
    ZuV: { x: -20, y: 350 },
    FuR: { x: 370, y: 350 },
    GFDuZ: { x: 700, y: 300 },
    all: { x: -40, y: 350 },
  },
  compareColors: { A: '#f3722c', B: '#43aa8b', both: '#f8961e' },
  pdf: {
    logo: 'assets/logo_green_notext_400x400.png',
    landscapeAlways: false,
  },
});
