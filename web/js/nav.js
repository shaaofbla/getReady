// Shared header + burger drawer (port of app.py layout / toggle_navbar)
const LINKS = [
  ['Home', 'index.html'],
  ['About', 'about.html'],
  ['Übersicht: Berufe', 'stats.html'],
  ['Mathematik', 'math.html'],
  ['Deutsch', 'deutsch.html'],
];

function currentPage() {
  const file = location.pathname.split('/').pop() || 'index.html';
  return file.endsWith('.html') ? file : `${file}.html`;
}

export function mountNav() {
  const here = currentPage();
  const header = document.createElement('header');
  header.className = 'site-header';
  header.innerHTML = `
    <button class="burger" aria-label="Navigation öffnen" aria-expanded="false" aria-controls="navbar">
      <span></span><span></span><span></span>
    </button>
    <h1>Lernatlas</h1>
    <img class="logo" src="assets/logo_blue_400x400.png" alt="Lernatlas Logo">`;

  const backdrop = document.createElement('div');
  backdrop.className = 'drawer-backdrop';

  const drawer = document.createElement('aside');
  drawer.className = 'drawer';
  drawer.id = 'navbar';
  drawer.innerHTML = `
    <div class="drawer-head"><strong>Lernatlas</strong>
      <button class="drawer-close" aria-label="Schliessen">×</button></div>
    <nav>${LINKS.map(([label, href]) =>
      `<a href="${href}"${href === here ? ' aria-current="page"' : ''}>${label}</a>`).join('')}</nav>`;

  document.body.prepend(header, backdrop, drawer);

  const burger = header.querySelector('.burger');
  const setOpen = (open) => {
    document.body.classList.toggle('drawer-open', open);
    burger.setAttribute('aria-expanded', String(open));
  };
  burger.addEventListener('click', () => setOpen(!document.body.classList.contains('drawer-open')));
  backdrop.addEventListener('click', () => setOpen(false));
  drawer.querySelector('.drawer-close').addEventListener('click', () => setOpen(false));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
}
