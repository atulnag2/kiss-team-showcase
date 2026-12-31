# KISS Team Showcase

A WordPress plugin for managing faculty/team member profiles and displaying reusable, responsive team showcases.

## Current release: v0.3.8

The complete installable WordPress plugin package is available under [Releases](releases/README-v0.3.8.md). The ZIP is stored as Base64 segments in the repository so its binary contents remain intact.

### Reconstruct the installable ZIP

From a local clone of this repository, run:

**Windows PowerShell**
```powershell
./scripts/assemble-release.ps1
```

**Python 3 (Windows, Linux, or macOS)**
```bash
python scripts/assemble-release.py
```

The script downloads the release segments, reconstructs the archive, and verifies its ZIP integrity. It creates `kiss-team-showcase-0.3.8.zip` in the current directory.

## Main capabilities

- WordPress Team Member custom post type with Classic Editor biographies.
- Structured professional details, featured photographs, and team/department/expertise taxonomies.
- Reusable showcases with manual or taxonomy-driven member selection.
- Per-showcase custom ordering and global member display order, including Quick Edit.
- Grid, list and featured layouts, configurable portrait shape, aspect ratio and image fitting.
- Popup-only, popup-with-full-profile-link, and direct full-profile navigation.
- Per-member public visibility controls for email and phone in plugin-rendered cards and popups.
- CSV import/export with validation, previews and row-level error reporting.
- Gutenberg block and shortcode integration; Avada Builder pages can use the native Shortcode element.

## Installation

1. Reconstruct the ZIP using one of the commands above.
2. In WordPress, open **Plugins → Add Plugin → Upload Plugin**.
3. Select `kiss-team-showcase-0.3.8.zip`, install and activate it.

Back up the website before updating an existing installation. Team Member and Showcase records are stored in the WordPress database and are not part of the plugin ZIP.

## Repository structure

- `releases/` — release archive segments and reconstruction instructions.
- `scripts/` — scripts to download and rebuild the installable release ZIP.
- `LICENSE` — project licence.
