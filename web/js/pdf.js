// Port of convert_svg_to_pdf(): graph SVG -> A4 PDF with logo and timestamp, built in the browser.
const A4 = [595.2756, 841.8898]; // points, same as reportlab.lib.pagesizes.A4

async function imageDataUrl(src) {
  const blob = await (await fetch(src)).blob();
  return new Promise((resolve, reject) => {
    const r = new FileReader();
    r.onload = () => resolve(r.result);
    r.onerror = reject;
    r.readAsDataURL(blob);
  });
}

function timestamp() {
  const d = new Date();
  const p = (n) => String(n).padStart(2, '0');
  // strftime("LA-1.0-%H:%d:%m:%Y")
  return `LA-1.0-${p(d.getHours())}:${p(d.getDate())}:${p(d.getMonth() + 1)}:${d.getFullYear()}`;
}

/**
 * @param cy        cytoscape instance (with cytoscape-svg registered)
 * @param opts      { filename, landscape, logo, margin? (pt, default 15) }
 */
export async function exportPdf(cy, { filename, landscape, logo, margin = 15 }) {
  const { jsPDF } = window.jspdf;
  const [pw, ph] = landscape ? [A4[1], A4[0]] : A4;
  const doc = new jsPDF({ unit: 'pt', format: 'a4', orientation: landscape ? 'landscape' : 'portrait' });

  // Whole graph (not just the on-screen viewport), so the PDF doesn't depend on the window size.
  const svgText = cy.svg({ full: true, bg: '#ffffff' });
  const svg = new DOMParser().parseFromString(svgText, 'image/svg+xml').documentElement;
  const w = parseFloat(svg.getAttribute('width'));
  const h = parseFloat(svg.getAttribute('height'));
  // Without a viewBox svg2pdf ignores the target width/height and draws at natural size.
  svg.setAttribute('viewBox', `0 0 ${w} ${h}`);

  // Fit the whole graph inside the page minus margin, centered.
  const s = Math.min((pw - 2 * margin) / w, (ph - 2 * margin) / h);
  const dw = w * s;
  const dh = h * s;

  // svg2pdf measures text, so the SVG must be in the document while it renders.
  const holder = document.createElement('div');
  holder.style.cssText = 'position:absolute;left:-99999px;top:0;';
  holder.appendChild(svg);
  document.body.appendChild(holder);
  try {
    await doc.svg(svg, { x: (pw - dw) / 2, y: (ph - dh) / 2, width: dw, height: dh });
  } finally {
    holder.remove();
  }

  // Logo top right (drawn after the graph so it stays visible).
  try {
    const size = 25;
    const m = 5;
    doc.addImage(await imageDataUrl(logo), 'PNG', pw - size - m, m, size, size);
  } catch (e) {
    console.warn('Logo konnte nicht hinzugefügt werden:', e);
  }

  // Timestamp bottom right, grey Helvetica 8.
  doc.setFont('helvetica', 'normal');
  doc.setFontSize(8);
  doc.setTextColor(128, 128, 128);
  doc.text(timestamp(), pw - 5, ph - 5, { align: 'right' });

  doc.save(`${filename}.pdf`);
}
