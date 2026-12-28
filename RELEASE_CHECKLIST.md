# Don’t Melt, Pip — Release checklist

## Included in this candidate
- [x] Eight-world, 48-day campaign and challenge modes
- [x] Level maker with validated share codes
- [x] Existing save migration and local progress
- [x] Store icon, thumbnail, and screenshots
- [x] PWA manifest and offline shell cache
- [x] Privacy note for the standalone build
- [x] Automated gameplay solver

## Required before public launch
- [ ] Human playtest with at least five people who have not seen the game
- [ ] Test touch controls on real Android and iPhone devices
- [ ] Test current Chrome, Safari, Firefox, and Edge versions
- [ ] Check audio mix and mute behavior on real speakers/headphones
- [ ] Confirm readable UI at small phone sizes and 800×450 landscape
- [ ] Review every level for fairness, clarity, and softlocks
- [ ] Confirm all achievements and cosmetic unlocks can be earned
- [ ] Verify save behavior, export/recovery expectations, and storage failure handling
- [ ] Check game title and artwork for trademark/confusion risks
- [ ] Replace this privacy note if any SDK, analytics, ads, or online service is added
- [ ] Confirm each portal's current SDK, ad, storage, and asset requirements
- [ ] Prepare platform-specific listing copy and age/content questionnaire

## Distribution status

This package is a browser/PWA release candidate. It is not an Android APK/AAB and is not yet approved by any game portal. Google Play publication requires a separately packaged Android app, store assets, policy declarations, and the applicable developer-account and testing steps.

## Run locally

Serve this folder over HTTP (service workers do not run from `file://`):

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Automated checks

```bash
node test/solve.js
python3 test/browser.py
python3 test/editor.py
```
