# Don’t Melt, Pip (v2)
Drag the sun so cloud shadows keep Pip frozen on his walk home. One file, no dependencies, works offline once downloaded.

## Controls
Drag: aim the sun. Chill button or Space: stop Pip for 2 s (twice a level). Arrows: nudge sun. Esc: pause.

## Features
24 days in 4 worlds, a flare boss each world; 3 stars (home, all flowers, 60% snow); daily (rotating goal), weekly, endless, eight-swing modes; 9 achievements in 6 categories; 4 hats, 4 scarves; snowflake collection; XP levels; statistics; music and effect volumes; versioned save with v1 migration.

## Five added ideas
1. Rain clouds: their shadow melts Pip, so the nearest shade is not always right.
2. Chill: stop Pip to buy the slow sun time.
3. Mirrors: two spots need shade at once.
4. Eight swings: turns the action into planning.
5. Burn-out parasols: shelter that runs out.

## Testing report (actually run)
`node test/solve.js`: look-ahead bot wins 24/24 days (3 stars on 20); five simple bots win at most 2/24 each; 60 dailies from 27 Dec 2026, 24 weeklies and 60 eight-swing levels winnable.
`python3 test/browser.py`: Chromium at 320×568, 390×760, 1280×720 with touch: menus, modes, pause, restart, Chill, win, loss, save, volume, erase, migration.
Not tested: real phones, Safari, Firefox, audio by ear, frame rate on low-end Android, human difficulty, clicking every cosmetic, earning every achievement.

## Known issues
Dailies beyond 24 Feb 2027 are unchecked. Daily dates use UTC. Saves depend on browser storage. Art and music are simple.

## Ads and analytics
No ads, no rewarded offers, no external tracking. `Ads.naturalBreak()` runs after a win: put the portal's commercial break there, and pause audio and input while it shows. `track()` counts locally; sending data needs a consent and privacy review.

## Deployment
Upload `index.html` to the portal or any static host. Before Poki or CrazyGames: add their SDK, gameplay start/stop events, their storage rules, a thumbnail; check current requirements. Not publisher-approved.
Release checklist: 5 human testers; real iPhone and Android; name/trademark check; SDK; thumbnail and screenshots; privacy note; account holder aged 18+ or a guardian.

## Not built
Desert-to-volcano worlds 5-8, reflective objects beyond floor mirrors, time trial, seasonal events, outfits and accessories, loading screen art, logo file, gameplay event analytics beyond counts.

## Next
Human difficulty test, then SDK, then world 5.

## v3
Now 48 days in 8 worlds. New: swaying palms, sun-pushing gusts, erupting vents, bobbing clouds; redrawn Pip with expressions, particles, world scenery, result delay; per-world music and boss bass; Creator mode, 3 Creator dashes with copyable results and bests; 6 more awards, 2 hats, 2 scarves. Fixed: Chill could be spent before starting; unreadable saves are now backed up.

Latest tests: look-ahead bot wins 48/48 days (38 with 3 stars); simple bots win at most 4/48; checked dailies, weeklies, eight-swing levels and dashes winnable; browser suite passed twice (one earlier save-migration failure did not recur); 61 fps on the build machine only. Still not tested on real phones, Safari, Firefox or by ear.

Store kit: `store/` (icon, thumbnail, 3 screenshots; confirm each portal's sizes). Description: "Drag the sun. Move the shadows. Get your snowman home across 8 worlds before he melts."

## Portal notes (checked 27 Dec 2026, docs.crazygames.com/requirements)
CrazyGames Basic Launch needs no SDK; without it total size must be 50 MB or less (this game is tiny). Full Launch needs their SDK, gameplay start event, mute setting, their ads only, and they ask to land directly in gameplay (ours opens on a menu: change that for Full Launch). Check readability at 800x450. Poki: SDK and review; see its current docs. Android: not wrapped yet; Google Play needs an adult account and testing.

## v4
Added: Level maker (place clouds, drifters, rain, parasols, flowers, mirror, ice, vent, snowstorm; test, save 10, share `PIP1.` codes; a code appears only after you beat your own level; custom levels give no rewards). A named rule for each world boss. 8 secret days (collect a world's 6 snowflakes). Snowstorms. Best snow per day. Defeat puddle, world banners, mute, cosmetic rarity labels.

Run: open `index.html`. Tests: `node test/solve.js`, `python3 test/browser.py`, `python3 test/editor.py`. After changing level generation run `node test/find.js` and paste the output into `const FIX`. Publish: upload `index.html`; see portal notes above.

Results this version: bot wins 48/48 days and 8/8 secret days; checked daily, weekly, eight-swing and dash levels winnable; level codes round-trip and invalid codes are rejected; browser tests pass, including the level maker at 320, 390 and 907 px wide. No real-device, Safari, Firefox, audio-by-ear or human testing.

Not done: extra characters (cactus, plant), online leaderboards or competitions, seasonal variants, rewarded ads or purchases (only `Ads.naturalBreak`), keyboard placement in the level maker, speedrun timing (walking speed is fixed, so best snow is the record).


## Release candidate polish (28 Dec 2026)
- Added installable PWA metadata and a service worker for offline shell caching after the first successful visit.
- Added search/social metadata, a proper app icon reference, and accessible menu-dialog announcements.
- Added `PRIVACY.md` and `RELEASE_CHECKLIST.md` to distinguish the current local-only build from future portal/Android integrations.
- Browser tests still require real-device and cross-browser verification; this environment could not launch its browser suite.
- This is a browser/PWA package, not an Android APK/AAB.


## Dual-platform release preparation

The `release-preparation` branch contains platform build scaffolding and submission notes.

- [Dual-platform release plan](docs/DUAL_PLATFORM_RELEASE_PLAN.md)
- [Android build guide](docs/ANDROID_BUILD.md)
- [CrazyGames submission notes](docs/CRAZYGAMES_SUBMISSION.md)

The repository now keeps store artwork under `store/`, matching the paths referenced by the game, manifest, and service worker.

A GitHub Actions workflow can package the HTML5 build and produce a **debug APK for device testing**. A signed Play Store AAB is a separate release step and is not claimed to be ready by this workflow.
