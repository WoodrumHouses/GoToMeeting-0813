# GitHub × GoTo — Executive Onsite (landing page)

A single-page, dark-themed landing page for the GoTo × GitHub onsite. It shows
the agenda at a glance and a **QR code** that opens the full agenda PDF hosted in
this repo via GitHub Pages.

**Live URLs (after Pages is enabled):**
- Site: `https://woodrumhouses.github.io/GoToMeeting-0813/`
- Agenda PDF: `https://woodrumhouses.github.io/GoToMeeting-0813/agenda.pdf`

The QR code in `assets/qr.png` encodes the agenda PDF URL above.

## Structure
```
index.html          # the landing page (self-contained HTML + CSS, no external requests)
agenda.pdf          # the agenda the QR points to (placeholder — replace with the real one)
assets/qr.png       # QR code that links to the agenda PDF
tools/generate_qr.py# regenerate the QR (needs: pip install segno)
tools/make_agenda.py# regenerate the placeholder agenda.pdf (no dependencies)
.nojekyll           # serve files as-is (skip Jekyll processing)
```

## Deploy to GitHub Pages
1. Push the files to the default branch.
2. Repo **Settings → Pages → Build and deployment → Deploy from a branch**.
3. Branch: **main**, folder: **/ (root)** → **Save**.
4. Wait ~1 minute, then open `https://woodrumhouses.github.io/GoToMeeting-0813/`.

## Updating content
- **Replace the agenda:** drop your real `agenda.pdf` in the repo root (keep the
  file name so the QR keeps working), commit, and push.
- **Regenerate the placeholder agenda:** edit `tools/make_agenda.py`, then
  `python tools/make_agenda.py`.
- **Change the QR target** (e.g., different owner/repo): edit `AGENDA_URL` in
  `tools/generate_qr.py`, then `pip install segno && python tools/generate_qr.py`.
- **Edit event details** (date, location, times, agenda rows): update the text in
  `index.html`.
