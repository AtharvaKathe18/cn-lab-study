# CN Lab Study Hub — UBTCE303

A simple, responsive, static study website for the nine Computer Networks Lab practicals.

## Run locally

Open `index.html` in a modern browser. No installation, backend, or build step is required.

## Deploy online

### GitHub Pages
1. Create a new GitHub repository (for example, `cn-lab-study`).
2. Upload `index.html` and `README.md` to the repository root.
3. Open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**.
5. Select the `main` branch and `/ (root)`, then Save.
6. Wait for GitHub Pages to publish the site. Open the URL shown in the Pages settings from any device.

### Netlify
Drag the `cn-lab-study` folder into Netlify's manual deploy area, or connect the GitHub repository. No build command is needed; publish directory is the repository root.

## Notes
- Study completion is saved in browser local storage on that device. It does not sync between devices.
- The content is a study-oriented summary of the uploaded `CN All Lab Manual.pdf` (UBTCE303). Check your lab manual and instructor's instructions before using commands in a live environment.
- Experiment 3 retains the PC2 address as printed in the manual and flags that it does not match the stated network.
- Experiment 9 identifies the manual's Python socket sample as a teaching demonstration rather than a complete standards-compliant FTP server.
