# Don't Melt, Pip — dual-platform release plan

## Release approach

Maintain one shared game source and two platform-specific packaging paths.

1. **HTML5:** package the browser game and its local assets for portal review.
2. **Android:** wrap the same HTML5 game with Capacitor, test a debug APK on physical devices, then prepare a separately signed Android App Bundle (AAB) for Play Console.

## Current project baseline

The supplied v4 source reports:
- 48 campaign days and 8 secret days solved by its look-ahead solver.
- Daily, weekly, eight-swing, creator-dash, and level-code checks reported as passing.
- Browser/editor checks reported as passing in the source README.

These are project-reported results, not a substitute for a fresh CI run or human device testing.

## Release blockers

- Run the automated tests in GitHub Actions and investigate failures.
- Test on real Android phones, including a lower-powered device.
- Test current Chrome, Safari, Firefox, and Edge.
- Run at least five human playtests and adjust difficulty based on observations.
- Verify touch controls, audio, pause/resume, local saves, and offline behavior.
- Confirm the final app ID and store listing assets.
- Complete accurate privacy, content rating, target-audience, and data-safety declarations.
- Prepare a signed AAB and complete the applicable Play Console testing process.
- Submit the HTML5 build for portal review and follow any requested changes.

## Google Play account

The account owner must meet Google's age and identity requirements. If the developer is under 18, a parent or guardian must be the genuine account owner and handle the account agreement and verification. Do not misrepresent account ownership or attempt to bypass age requirements.

New personal developer accounts created after 13 November 2023 have a closed-testing requirement before production access can be requested. Confirm the current requirement in Play Console before scheduling testers.

## Monetization status

The supplied game has no implemented advertising SDK, analytics SDK, cloud saves, sign-in, or in-app purchases. Platform submission does not guarantee approval or revenue. Only integrate platform-approved monetization after the relevant platform review and policy checks.
