# Android build guide

This repository uses Capacitor to package the existing HTML5 game as an Android app.

## Local prerequisites

- Node.js 22 or later
- Android Studio with a current Android SDK
- Java 21 (Temurin is used in CI)
- A physical Android device for final testing

## Prepare the web assets

The workflow copies the root game files into `www/` and includes the `store/` artwork directory. Keep those relative paths intact: the game and manifest refer to assets under `store/`.

## Generate and open Android project

```bash
npm install
mkdir -p www
cp index.html manifest.webmanifest service-worker.js www/
cp -R store www/store
npx cap add android
npx cap sync android
npx cap open android
```

To run on a connected test device:

```bash
npx cap run android
```

## GitHub Actions artifact

The repository workflow creates a **debug APK** for installation and device testing. It is not a Play Store release artifact.

## Before Play Console upload

- Confirm `com.abrahamjunior502.dontmeltpip` is the final, available application ID. The ID cannot be casually changed after publishing.
- Test back navigation, touch input, screen sizing, audio, save persistence, app pause/resume, and offline launch.
- Generate a signed release AAB using a securely stored upload key.
- Never commit keystores, passwords, signing credentials, or API keys to this repository.
- Complete Play Console declarations using the actual app behavior and SDK inventory.
- Review the privacy notice whenever a new SDK or online service is introduced.

The GitHub workflow intentionally does not sign a production bundle or store any signing secrets.
