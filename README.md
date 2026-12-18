# SEO Operations & Automated CRM (GitHub Pages + GitHub Actions)

Upload the contents of this folder to a GitHub repository to run your CRM with **automated Monday Content Request generation** and **daily 9:30 PM IST email reports** to `kirti.mozwebmedia@gmail.com`.

## What's Inside
- `index.html` — Your interactive CRM dashboard (with localStorage auto-save, Hold/Closed suppression, PM/Exec dropdowns, and a built-in **9:30 PM pending-task popup alert**).
- `data/crm-data.json` — Structured data file read by GitHub Actions.
- `.github/workflows/monday-cr-task.yml` — Runs every **Monday at 9:00 AM IST** to add the weekly Content Request task (for CR dates falling Monday–Sunday).
- `.github/workflows/daily-eod-email.yml` — Runs every **day at 9:30 PM IST** to email your EOD report to `kirti.mozwebmedia@gmail.com`.
- `scripts/` — Python scripts powering the automation.

## 5-Minute Setup on GitHub
1. Create a new repository on GitHub (e.g., `seo-workflow-crm`).
2. Upload all files from this ZIP (keeping `.github/workflows/`, `data/`, and `scripts/` folders intact).
3. Go to **Settings → Pages** → under **Branch**, select `main` and `/ (root)` → click **Save**. Your CRM will be live at `https://<your-username>.github.io/seo-workflow-crm/`.
4. Go to **Settings → Secrets and variables → Actions** and add two repository secrets:
   - `GMAIL_USER`: `kirti.mozwebmedia@gmail.com`
   - `GMAIL_APP_PASSWORD`: Your 16-character Gmail App Password (from Google Account → Security → 2-Step Verification → App Passwords).
5. Go to the **Actions** tab and enable workflows. You can click **Run workflow** on either job anytime to test it immediately!
