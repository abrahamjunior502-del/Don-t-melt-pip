# HTML5 portal submission notes

## Build contents

The game is a self-contained HTML5 project. The portal archive must include:
- `index.html`
- `store/icon.svg`
- `store/icon-512.png`
- `store/thumbnail-1280x720.png`
- `store/screenshot-1.png`, `store/screenshot-2.png`, and `store/screenshot-3.png`

Keep the `store/` directory because the HTML document references the thumbnail and icon using relative paths.

## Submission checks

- Test the packaged ZIP in a clean browser before submission.
- Confirm touch and mouse input, audio, pause/resume, and viewport scaling.
- Check legibility at desktop and mobile dimensions.
- Follow the portal's current technical, content, SDK, storage, and advertising requirements at the time of submission.
- Do not claim approval or monetization until the portal confirms it.

## Launch sequence

Start with the portal's basic HTML5 review path where available. Add the platform SDK only when required for the next launch tier. Do not bundle third-party advertising into a portal build where platform rules require its own approved ad system.
