# Bundled third-party libraries (served by server.py's /lib/ route)

Shipped with the app so it works with no internet. All MIT-licensed.

- `chart.umd.js` - Chart.js 4.4.1 (see `chart.LICENSE.md`)
- `jspdf.umd.min.js` - jsPDF 2.5.1, https://github.com/parallax/jsPDF
- `jspdf.plugin.autotable.min.js` - jsPDF-AutoTable 3.8.2, https://github.com/simonbengtsson/jsPDF-AutoTable
- `jszip.min.js` - JSZip 3.10.1, https://github.com/Stuk/jszip (MIT option of its dual MIT/GPLv3 licence)
- `pdf.js`, `pdf.worker.js` - PDF.js 3.11.174, https://github.com/mozilla/pdf.js (Apache-2.0, see `pdfjs.LICENSE`). Loaded only when you choose a PDF receipt; runs on this device.
- `py/fitdecode/` - fitdecode 0.11.0, https://github.com/polyvertex/fitdecode (MIT, see `py/fitdecode/LICENSE.txt`). Reads FIT workout files in `exercise_sessions.py`; pure Python, so FIT import needs no pip install.
