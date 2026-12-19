// Port of pages/stats.py
import { mountNav } from './nav.js';
import { loadJSON, jobOptions, makeSelect } from './data.js';

mountNav();

// plotly.express default qualitative palette (template "plotly")
const PX_COLORS = ['#636efa', '#EF553B', '#00cc96', '#ab63fa', '#FFA15A', '#19d3f3', '#FF6692', '#B6E880', '#FF97FF', '#FECB52'];
// showSendToCloud: false hides the "Share chart…" button, which would upload the data to Plotly's cloud.
const CONFIG = { displaylogo: false, responsive: true, showSendToCloud: false, showEditInChartStudio: false };

const CATEGORIES = [
  'Sprechen', 'Schreiben', 'Hören', 'Lesen',
  'Zahlen & Variablen', 'Form & Raum', 'Grössen, Funktionen, Daten & Zufall',
];

const EMPTY_LAYOUT = (text, top) => ({
  title: { text, x: 0.5, xanchor: 'center', font: { size: 14 } },
  xaxis: { visible: false }, yaxis: { visible: false },
  height: 400, margin: { l: 0, r: 0, t: top, b: 0 },
  paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)',
});

/** statData.json is column-oriented ({col: [values]}, like a pandas DataFrame); turn it into rows. */
function toRows(cols) {
  const keys = Object.keys(cols);
  const n = cols[keys[0]].length;
  return Array.from({ length: n }, (_, i) => Object.fromEntries(keys.map((k) => [k, cols[k][i]])));
}

function drawScatter(rows, selected) {
  const levels = [...new Set(rows.map((r) => r.Level))];
  const traces = levels.map((level, i) => {
    const pts = rows.filter((r) => r.Level === level);
    const match = pts.map((r) => selected !== 'all' && r.jobId === selected);
    return {
      type: 'scatter', mode: 'markers', name: level,
      x: pts.map((r) => r.nTargetsGerman),
      y: pts.map((r) => r.nTargetsMath),
      customdata: pts.map((r) => r.jobName),
      hovertemplate: `Level=${level}<br>nTargetsGerman=%{x}<br>nTargetsMath=%{y}<br>jobName=%{customdata}<extra></extra>`,
      marker: {
        color: PX_COLORS[i % PX_COLORS.length],
        size: match.map((m) => (m ? 15 : 8)),
        opacity: match.map((m) => (m ? 1.0 : 0.4)),
      },
    };
  });
  Plotly.react('scatter-plot', traces, {
    title: { text: 'Scatter Plot: Deutsch vs Mathematik' },
    xaxis: { title: { text: 'Anzahl Kompetenzen Deutsch' } },
    yaxis: { title: { text: 'Anzahl Kompetenzen Mathematik' } },
    legend: { title: { text: 'Level' } },
    height: 600,
  }, CONFIG);
}

function drawSpider(rows, selected) {
  if (!selected || selected === 'all') {
    Plotly.react('detail-plot', [], EMPTY_LAYOUT(
      'Wähle einen Beruf, um detaillierte Informationen zu den <br> Kompetenzbereichen Hören, Sprechen, Lesen und Schreiben<br> im Deutsch sowie Zahlen & Variablen, Form & Raum und<br> Grössen, Funktionen, Daten & Zufall in der Mathematik<br> zu erhalten.', 100), CONFIG);
    return;
  }
  const row = rows.find((r) => r.jobId === selected);
  if (!row) {
    Plotly.react('detail-plot', [], EMPTY_LAYOUT('Beruf nicht gefunden', 60), CONFIG);
    return;
  }
  const pct = (k) => (row[k] ?? 0) * 100;
  const deutsch = [pct('nTargetsGerman_Sprechen_relativ'), pct('nTargetsGerman_Schreiben_relativ'),
    pct('nTargetsGerman_Hören_relativ'), pct('nTargetsGerman_Lesen_relativ'), 0, 0, 0];
  const math = [0, 0, 0, 0, pct('nTargetsMath_ZuV_relativ'), pct('nTargetsMath_FuR_relativ'),
    pct('nTargetsMath_GFDuZ_relativ')];

  Plotly.react('detail-plot', [
    { type: 'scatterpolar', r: deutsch, theta: CATEGORIES, fill: 'toself', name: 'Deutsch', line: { color: 'blue' }, marker: { color: 'blue' } },
    { type: 'scatterpolar', r: math, theta: CATEGORIES, fill: 'toself', name: 'Mathematik', line: { color: 'red' }, marker: { color: 'red' } },
  ], {
    title: { text: row.jobName.replaceAll(' / ', '<br>'), x: 0.5, xanchor: 'center', font: { size: 14 } },
    polar: { radialaxis: { visible: true, range: [0, 100], ticksuffix: '%' } },
    showlegend: true, height: 400, margin: { t: 80 },
  }, CONFIG);
}

const [stat, jobs] = await Promise.all([loadJSON('statData.json'), loadJSON('jobIdsToJobNames.json')]);
const rows = toRows(stat);
const update = (v) => { drawScatter(rows, v); drawSpider(rows, v); };
makeSelect(document.getElementById('search-input-stats'), jobOptions(jobs, 'Alle Berufe anzeigen'), update);
update('all');
