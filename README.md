# OZ MACHINE USA – Customer & service portal

Static web app (no build step) served with GitHub Pages. Back end: Supabase (auth, database, storage).
- `index.html` – the whole app
- `models.json` – machine list (same ids as OZ Machine Advisor)
- `cut/` – machine photos without background
- `lib/` – supabase-js, jsPDF, jspdf-autotable, qrcode-generator

Database setup scripts are kept outside this repo (Desktop\Claude\Uygulama\OZ Machine Portal).
- `help/` – role guides shown on the Help page (`<role>.<lang>.html`, pictures in `help/img/`, PDFs)
- `help/src/` – guide sources (`*.md`), the builder (`build.py`, `print.css`, `pdf.py`) and the sample-data screenshot scripts. After a text change: edit the `.md`, run `build.py`, then `pdf.py`, and copy the PDFs into `help/`. The scripts expect the work folder `/home/claude/guide`.
