// JSON loading + job-select helpers
const cache = new Map();

export function loadJSON(name) {
  if (!cache.has(name)) {
    cache.set(name, fetch(`data/${name}`).then((r) => {
      if (!r.ok) throw new Error(`${name}: HTTP ${r.status}`);
      return r.json();
    }));
  }
  return cache.get(name);
}

/** [{value, label}] with an "all" entry first (same as profilesLabelsSelectData in the Dash pages). */
export function jobOptions(jobNames, allLabel) {
  return [{ value: 'all', label: allLabel },
    ...Object.entries(jobNames).map(([value, label]) => ({ value, label }))];
}

/** Searchable select (replaces dmc.Select). Calls onChange(value) on every change. */
export function makeSelect(el, options, onChange, initial = 'all') {
  const ts = new TomSelect(el, {
    options,
    items: [initial],
    valueField: 'value',
    labelField: 'label',
    searchField: ['label'],
    maxOptions: null,
    allowEmptyOption: false,
    onChange: (v) => { if (v) onChange(v); },
  });
  return ts;
}
