English Listening Lab v5 — upload package

Files to upload to the ROOT of the existing GitHub repository:
- index.html
- manifest.json
- service-worker.js
- icon-192.png
- icon-512.png
- news.json
- update_news.py

Create the workflow file separately in GitHub as `.github/workflows/update-news.yml` using the provided workflow text.

Implemented in this package:
1. Scheduled BBC World News RSS metadata refresh through GitHub Actions (every 6 hours) plus manual workflow dispatch. It stores headlines and short RSS descriptions only, not full articles. The first update requires running the workflow once; schedule execution is not immediate.
2. English voice selection using voices installed on the device; voice quality depends on Android/Chrome and installed speech voices.
3. Existing curated bilingual lessons retain their checked Japanese model translations and fixed comprehension questions. News items provide a comprehension quiz based on the headline and a link to check Japanese translation externally. News translations are NOT stored or verified in this app.
4. Dictation word-difference feedback and keyword coverage feedback for the curated lessons. This is deterministic feedback, not AI semantic grading. News Japanese answers are not auto-scored because no verified Japanese reference is available.

No API key, paid AI API, or third-party user data transmission is included. RSS is fetched by GitHub Actions; the app reads the same-origin news.json. If BBC RSS or GitHub Actions stops, curated lessons and local passage generation still work.

After uploading, check GitHub Actions -> Update BBC World News -> Run workflow once. Then wait for the workflow to finish and GitHub Pages to redeploy. Open the app and use the ニュース教材 tab. Existing PWA installs may need a reload; if the service worker is stale, close and reopen the app after the deployment completes.
