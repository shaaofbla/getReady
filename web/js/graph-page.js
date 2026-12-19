// Shared logic for the math and deutsch competence maps (port of pages/math.py + pages/deutsch.py)
import { mountNav } from './nav.js';
import { loadJSON, jobOptions, makeSelect } from './data.js';
import { exportPdf } from './pdf.js';

const ANNOTATION_STYLE = (big) => ({
  selector: "[field = 'annotation']",
  style: {
    label: 'data(label)',
    'font-size': big ? '14' : '10',
    'background-color': '#aaaaaa',
    'border-color': '#888888',
    'text-max-width': big ? '300px' : '250px',
    'text-wrap': 'wrap',
    'text-justify': 'left',
    'text-border-color': 'black',
    shape: 'rectangle',
    'border-width': '3px',
    'text-rotation': '270deg',
    width: big ? '40' : '20',
    height: big ? '330' : '250',
  },
});

const isNode = (e) => e.type === 'node' || 'position' in e;
const hasProfile = (e, p) => Array.isArray(e.data.profile) && e.data.profile.includes(p);
const clone = (e) => ({ ...e, data: { ...e.data } });

/** Profil tab: filter by field, then by profile, and add the rotated job-name annotation. */
export function filterElements(all, cfg, jobs, field, profile) {
  const els = field === 'all' ? all : all.filter((e) => e.data.field === field);
  if (profile === 'all') return els.map(clone);

  const keep = new Set();
  const nodes = [];
  for (const e of els) {
    if (!isNode(e)) continue;
    const lvl = e.data.level;
    if ((lvl === 3 && hasProfile(e, profile)) || lvl <= 2) {
      nodes.push(clone(e));
      keep.add(e.data.id);
    }
  }
  const edges = els.filter((e) => !isNode(e) && keep.has(e.data.target)).map(clone);

  return [...nodes, ...edges, {
    data: { id: 'annotation', label: jobs[profile].replaceAll('/', '/\n'), field: 'annotation' },
    position: { ...cfg.annotationPositions[field] },
  }];
}

/** Vergleichen tab: color leaves by profile A, B or both; drop leaves (and their edges) in neither. */
export function compareElements(all, a, b) {
  const out = [];
  const removed = new Set();
  for (const e of all) {
    if (!isNode(e)) continue;
    if (e.data.level !== 3) { out.push(clone(e)); continue; }
    const inA = hasProfile(e, a);
    const inB = hasProfile(e, b);
    if (!inA && !inB) { removed.add(e.data.id); continue; }
    const c = clone(e);
    c.data.classes = inA && inB ? 'both' : inA ? 'A' : 'B';
    out.push(c);
  }
  for (const e of all) if (!isNode(e) && !removed.has(e.data.target)) out.push(clone(e));
  return out;
}

function buildStylesheet(base, cfg, state) {
  const sheet = [...base, ANNOTATION_STYLE(state.field === 'all')];
  if (state.tab === 'compare') {
    const { A, B, both } = cfg.compareColors;
    sheet.push(
      { selector: "[classes *= 'A']", style: { 'background-color': A, 'border-color': A } },
      { selector: "[classes *= 'both']", style: { 'background-color': both, 'border-color': both } },
      { selector: "[classes *= 'B']", style: { 'background-color': B, 'border-color': B } },
    );
  }
  return sheet;
}

/** Filename rule from export_svg(). */
function pdfFilename(cfg, jobs, profile, field) {
  let job = 'AlleKompetenzen';
  if (profile !== 'all') {
    job = jobs[profile];
    if (job.includes('/')) job = job.split('/')[0].replaceAll(' ', '');
    else if (job.includes('(')) job = job.split('(')[1].replaceAll(')', '').replaceAll(' ', '-');
  }
  return `${cfg.filePrefix}-${job}-${field === 'all' ? 'AlleFelder' : field}`;
}

function renderControls(root, cfg) {
  const radios = cfg.fields.map((f, i) => `
    <label style="--c:${f.color}"><input type="radio" name="field" value="${f.value}"${i === 0 ? ' checked' : ''}>${f.label}</label>`).join('');
  root.innerHTML = `
    <div class="tabs" role="tablist">
      <button role="tab" data-tab="explorer" aria-selected="true">Profil</button>
      <button role="tab" data-tab="compare" aria-selected="false">Vergleichen</button>
    </div>
    <div class="panel" data-panel="explorer">
      <div class="field"><label class="label" for="profile-select">Wähle einen Beruf</label>
        <select id="profile-select" placeholder="Wähle einen Beruf"></select></div>
      <fieldset class="radio-group"><legend>Felder</legend>${radios}</fieldset>
      <button class="btn btn-gray" id="generate-pdf-button">Generate PDF</button>
      <div class="status" id="pdf-status"></div>
    </div>
    <div class="panel" data-panel="compare" hidden>
      <div class="field"><label class="label" for="profile-selectA">Berufsprofil A</label>
        <select id="profile-selectA" placeholder="Berufsprofil A"></select></div>
      <div class="field"><label class="label" for="profile-selectB">Berufsprofil B</label>
        <select id="profile-selectB" placeholder="Berufsprofil B"></select></div>
      <div class="badges">
        <span class="badge" style="background:${cfg.compareColors.A}">Profil A</span>
        <span class="badge" style="background:${cfg.compareColors.B}">Profil B</span>
        <span class="badge" style="background:${cfg.compareColors.both}">Beide</span>
      </div>
    </div>`;
}

export async function initGraphPage(cfg) {
  mountNav();
  // The stylesheets map data(label) on edges without a label: harmless, but it floods the console.
  cytoscape.warnings(false);
  if (window.cytoscapeSvg) { try { cytoscape.use(cytoscapeSvg); } catch { /* already registered */ } }

  const side = document.getElementById('side');
  renderControls(side, cfg);

  const [all, base, jobs] = await Promise.all([
    loadJSON(cfg.elementsFile), loadJSON(cfg.stylesheetFile), loadJSON('jobIdsToJobNames.json'),
  ]);

  const state = { tab: 'explorer', field: 'all', profile: 'all', a: 'all', b: 'all' };

  const cy = cytoscape({
    container: document.getElementById('cy'),
    elements: all.map(clone),
    style: buildStylesheet(base, cfg, state),
    layout: { name: 'preset' },
  });

  function render() {
    const els = state.tab === 'explorer'
      ? filterElements(all, cfg, jobs, state.field, state.profile)
      : compareElements(all, state.a, state.b);
    cy.batch(() => {
      cy.elements().remove();
      cy.add(els);
    });
    cy.style(buildStylesheet(base, cfg, state));
    // No animation: quick successive changes (e.g. A then B) would interrupt an animated fit.
    cy.stop(true, true);
    cy.layout({ name: 'preset', fit: true, padding: 30 }).run();
  }

  const opts = jobOptions(jobs, cfg.allLabel);
  makeSelect(side.querySelector('#profile-select'), opts, (v) => { state.profile = v; render(); });
  makeSelect(side.querySelector('#profile-selectA'), opts, (v) => { state.a = v; render(); });
  makeSelect(side.querySelector('#profile-selectB'), opts, (v) => { state.b = v; render(); });

  side.querySelectorAll('input[name="field"]').forEach((r) =>
    r.addEventListener('change', () => { state.field = r.value; render(); }));

  side.querySelectorAll('[data-tab]').forEach((btn) => btn.addEventListener('click', () => {
    state.tab = btn.dataset.tab;
    side.querySelectorAll('[data-tab]').forEach((b) => b.setAttribute('aria-selected', String(b === btn)));
    side.querySelectorAll('[data-panel]').forEach((p) => { p.hidden = p.dataset.panel !== state.tab; });
    render();
  }));

  const pdfBtn = side.querySelector('#generate-pdf-button');
  const status = side.querySelector('#pdf-status');
  pdfBtn.addEventListener('click', async () => {
    pdfBtn.disabled = true;
    status.textContent = 'PDF wird erstellt …';
    try {
      const field = state.field === 'all' ? 'AlleFelder' : state.field;
      await exportPdf(cy, {
        filename: pdfFilename(cfg, jobs, state.profile, state.field),
        landscape: cfg.pdf.landscapeAlways || field === 'AlleFelder',
        logo: cfg.pdf.logo,
      });
      status.textContent = '';
    } catch (err) {
      console.error(err);
      status.textContent = 'PDF konnte nicht erstellt werden.';
    } finally {
      pdfBtn.disabled = false;
    }
  });

  window.addEventListener('resize', () => cy.resize());
}
