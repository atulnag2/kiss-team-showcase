# KISS Team Showcase v0.3.8

The installable WordPress plugin package is stored here as Base64 segments so that it can be reconstructed without changing the ZIP's binary contents.

## Rebuild the plugin ZIP

From the repository root:

**Windows (PowerShell)**

```powershell
./scripts/assemble-release.ps1
```

**Linux / macOS**

```bash
chmod +x scripts/assemble-release.sh
./scripts/assemble-release.sh
```

Both scripts download the segments from this public repository, concatenate them in the correct order, decode the archive, and verify the ZIP.

The resulting file is:

`kiss-team-showcase-0.3.8.zip`

## Release contents

The ZIP contains the complete WordPress plugin directory, including PHP classes, CSS, JavaScript, Gutenberg block files, readme, and implementation documentation.

## Highlights in v0.3.8

- Team Member profiles use the WordPress Classic Editor.
- Showcase selection supports manual and taxonomy-driven selection.
- Per-showcase custom member ordering.
- Member Display Order is available in Quick Edit.
- Photograph fit supports cover and contain modes.
- Card click actions: popup only, popup with full-profile link, or direct full profile.
- Per-member public visibility controls for email and phone in KISS Team Showcase cards and popups.
- CSV import/export with validation and error reporting.
- Avada Builder integration instructions using the native Shortcode element.

## Install

In WordPress, go to **Plugins → Add Plugin → Upload Plugin**, select the reconstructed ZIP, install, and activate it.

Back up the site before updating an existing installation. Member and Showcase content is stored in WordPress and should remain in place during a plugin-file update.
