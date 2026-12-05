# Rahul Portfolio — Editor-ready project

The restored original design, packaged with Vite. HTML, CSS and JavaScript are editable source files. No React knowledge is required.

## Start (Windows, macOS or Linux)
1. Install Node.js 22.12 or newer (Node.js 24 LTS works).
2. Extract this entire ZIP. Do not run files from inside the ZIP.
3. Open the extracted Rahul-Portfolio-Editor-Ready folder in VS Code, Cursor, WebStorm or any editor.
4. Open a terminal in that folder (the folder containing package.json).
5. Run `npm install` once.
6. Run `npm run dev`.
7. Open the localhost URL printed in the terminal, usually http://127.0.0.1:5173.

Stop the server with Ctrl+C. If Windows PowerShell blocks npm.ps1, use Command Prompt or run `npm.cmd install` and `npm.cmd run dev`.

## Edit
- `index.html`: page content, navigation, ID card and contact details.
- `src/styles.css`: colors, typography, layout and animations.
- `src/main.js`: projects, demo video URLs, navigation and interactions.
- `public/assets/rahul.png`: portrait used by the hero and ID card.
- `vite.config.js`: dev server and build configuration.

Save a source file while the development server runs to see updates.

## Production
Run `npm run build`. Upload the CONTENTS of the generated `dist` folder to a static website host. Use `npm run preview` to check the production build locally. Relative build paths also support hosting in a subfolder.

## Included and external resources
All original page code and the portrait are included. Google Fonts and the three external demo videos require internet access. Demo videos are inspiration placeholders, not client projects; their availability depends on the external host. The page includes text fallbacks when previews fail. You may replace each video URL in src/main.js with your own file under public/videos.

Dependencies are installed by npm and are not bundled as node_modules. A lockfile is included for reproducible installs (`npm ci`). No API keys, backend, paid account, or environment variables are needed. The hosted ChatGPT sign-in gate is not part of this standalone code.

## Controls
Use portfolio / my studio, mouse wheel, arrow keys or touch swipes. Use previous/next buttons to browse projects. Contacts opens the contact dialog. Escape returns to the studio.
