import { initGraphPage } from './graph-page.js';

initGraphPage({
  filePrefix: 'Kompetenzen-Deutsch',
  elementsFile: 'germanElements.json',
  stylesheetFile: 'stylesheetGerman.json',
  allLabel: 'Alle Kompetenzen anzeigen',
  fields: [
    { value: 'all', label: 'Alle', color: '#212529' },
    { value: 'Hören', label: 'Hören', color: '#59A14F' },
    { value: 'Lesen', label: 'Lesen', color: '#F28E2B' },
    { value: 'Sprechen', label: 'Sprechen', color: '#4E79A7' },
    { value: 'Schreiben', label: 'Schreiben', color: '#E15759' },
  ],
  annotationPositions: {
    Hören: { x: -25, y: 170 },
    Lesen: { x: -25, y: 500 },
    Sprechen: { x: 430, y: 170 },
    Schreiben: { x: 435, y: 520 },
    all: { x: -25, y: 350 },
  },
  compareColors: { A: '#f3722c', B: '#43aa8b', both: '#f9c74f' },
  pdf: {
    logo: 'assets/logo_blue_notext_400x400.png',
    landscapeAlways: true,
  },
});
