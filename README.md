# Photo Backup for Windows

Photo Backup automatically keeps an encrypted, incremental copy of your photo folder in a private Backblaze B2 bucket. Keep editing your local library while the app runs in the background, then browse or recover a previous cloud copy when you need it.

[Download Photo Backup](https://obartra.github.io/photo-backup-downloads/) · [Windows releases](https://github.com/obartra/photo-backup-downloads/releases)

![Photo Backup main window](docs/assets/house-en-US.webp)

## Features

- Incremental backups upload changed data, with three verified restore points.
- Little Red Doghouse shows a continuous photo-to-cloud animation during backups, using small thumbnails of uploaded photos. Choose **None** for a compact view.
- The inline **Cloud photos** browser opens folders and photo previews on click, with search, breadcrumbs and keyboard navigation. The download icon saves a photo or folder.
- **Open in File Explorer** browses cloud snapshots in Windows and downloads files on demand on compatible systems, with loading feedback during launch.
- English, Catalan, Spanish, French and Brazilian Portuguese are available in Settings.
- Backups start without an idle-drive wait. Folder monitoring picks up new photos automatically, including changes made during a backup.
- Pause, resume and stop controls and visible retry countdowns keep the backup state clear. Windows handles drive ejection.
- **Settings → Alerts → Send message** sends a personal note to the configured backup helper.

![Cloud photos browser](docs/assets/photos-en-US.webp)

## Windows requirements and installation

Use a Windows 10 (version 2004 or later) or Windows 11 x64 PC, a locally stored photo folder (typically on an external drive), and a Backblaze B2 account with a private bucket. The packaged app includes its .NET runtime and restic. Cloud Files support is needed for on-demand File Explorer integration; the inline browser and downloads remain available when it is unavailable.

1. Download the Windows x64 ZIP from [Releases](https://github.com/obartra/photo-backup-downloads/releases) and extract it.
2. Run **Install.cmd**. Installation is per user.
3. Open a setup profile or enter your B2 endpoint, bucket, application key and backup password.
4. Link your photo folder and save. Leave the computer awake for the first backup.

Keep the backup password somewhere safe: it is required to recover your encrypted photos on another computer. The app can start at sign-in; closing its main window hides it to the tray.

## Build the website

This repository contains the download website. The Windows application source and its `Build.ps1` build are maintained separately in the Photo Backup application repository.

The site needs Python 3 and no third-party packages:

```sh
python3 build.py
python3 build.py --check
```

Edit `src/page.html` and the five `src/locales/*.json` catalogs, then regenerate and commit `docs/`. GitHub Pages serves `main` → `/docs`; each language has its own URL and needs no JavaScript. Update `src/release.json` to point the download buttons at a published Windows ZIP.

## Refresh application screenshots

On Windows, build the updated app with `Build.ps1`, set `PHOTO_BACKUP_CAPTURE_UI=1`, and run `publish/PhotoBackup.exe --self-test`. The real WPF capture fixtures write PNGs to `%TEMP%/PhotoBackup-Interface` for all five languages. Review them, then import them here with Python and Pillow:

```sh
python3 scripts/import-screenshots.py /path/to/PhotoBackup-Interface
python3 build.py
python3 build.py --check
```

The committed screenshots are real WPF renders of the updated interface in all five languages, verified against the packaged Windows 1.0.36 release on 1 December 2026 after its automated checks. The importer also refreshes the doghouse theme preview.

See [artwork and icon credits](docs/assets/artwork-credits.txt).
