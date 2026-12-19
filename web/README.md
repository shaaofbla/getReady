# Lernatlas – static version (for Infomaniak web hosting)

This folder is the complete website. It runs in the browser alone: no Python, no server, no build step.
It replaces the Dash app (`app.py`, `pages/`), which needs a Python server and so can't run on Infomaniak shared hosting.

## Try it locally

```bash
python3 -m http.server -d web 8000
```

Open http://localhost:8000. Opening the HTML files directly with `file://` doesn't work, because the pages load their JSON with `fetch`.

## Deploy to Infomaniak

1. In the Infomaniak Manager, open **Web Hosting → your site** and note the FTP/SFTP access (or create an FTP user).
2. Upload the **contents** of `web/` (not the folder itself, and including the hidden `.htaccess`) into the site's root folder, e.g. with FileZilla over SFTP. From the command line:
   ```bash
   rsync -avz --delete web/ USER@HOST:sites/YOUR-DOMAIN/
   ```
3. In the Manager, turn on the free Let's Encrypt SSL certificate for the domain.
4. Point the domain to the Infomaniak site (DNS), check it, then delete the Render service.

## Updating the data

The Python tools in the repo root (`statisticsBerufsprofile.py`, `positioningEditor*.py`, `merge*.py`, …) still produce the JSON files in `data/`.
After running them, copy the changed files to `web/data/` and upload them again:

| used by        | file(s) |
|----------------|---------|
| math.html      | `mathElements_withField.json`, `stylesheet.json` |
| deutsch.html   | `germanElements.json`, `stylesheetGerman.json` |
| stats.html     | `statData.json` |
| all            | `jobIdsToJobNames.json` |

## Structure

- `index.html`, `about.html`, `stats.html`, `math.html`, `deutsch.html`: the pages
- `js/graph-page.js`: shared filtering, compare and styling logic for math and deutsch; `js/math.js` and `js/deutsch.js` hold the per-subject settings
- `js/pdf.js`: PDF export in the browser (jsPDF + svg2pdf)
- `js/stats.js`: scatter and spider plots (Plotly)
- `vendor/`: libraries, stored locally (cytoscape 3.35.1, cytoscape-svg 0.4.0, plotly.js-strict 4.3.1, jsPDF 4.2.1, svg2pdf.js 2.9.0, tom-select 2.7.0)
