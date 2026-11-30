# Photo Backup downloads

The [Photo Backup website](https://obartra.github.io/photo-backup-downloads/) introduces the Windows app and links to the installer published in [GitHub Releases](https://github.com/obartra/photo-backup-downloads/releases).

The site publishes from `main` → `/docs`. Edit the layout in `src/page.html` and the copy in `src/locales`, then run `python3 build.py`. Commit the generated HTML under `docs`. Each language has a shareable URL and works without JavaScript.

To point the download buttons at another release, publish its Windows x64 ZIP in this repository and update `src/release.json`. Run `python3 build.py` and `python3 build.py --check` before pushing.
