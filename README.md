<p align="center">
  <img src="docs/assets/photo-backup.png" width="96" height="96" alt="Photo Backup logo — a cloud with a check mark">
</p>

<h1 align="center">Photo Backup</h1>

<p align="center">
  <strong>Your photos, backed up. ☁️</strong><br>
  An encrypted cloud copy of your photo folder, quietly kept up to date.<br>
  <sub>Windows x64 · Backblaze B2 · English, Català, Español, Français & Português (Brasil)</sub>
</p>

<p align="center">
  <a href="https://obartra.github.io/photo-backup-downloads/"><strong>⬇️ Download for Windows</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/obartra/photo-backup-downloads/releases/latest">Latest release</a>
  &nbsp;·&nbsp;
  <a href="#share-configuration">Share a setup file</a>
</p>

<p align="center">
  <img src="docs/assets/house-en-US.webp" width="520" alt="Photo Backup showing a completed backup and the Little Red Doghouse illustration">
</p>

Keep your original photos on your drive. Photo Backup saves an encrypted copy to your own private Backblaze B2 bucket, uploads changed data, and keeps **the latest three backup days** to browse or restore.

📸 **Automatic backups** — new photos are picked up automatically, normally within 8 seconds. Changes made during a backup are picked up on the next pass.<br>
🔒 **Private cloud storage** — your backup password unlocks the encrypted copy.<br>
🗂️ **Easy recovery** — **View photos** expands the same window into a gallery, with folders directly under each saved backup day. Go back to return to the compact illustration and progress. Save a copy or open a backup in Windows File Explorer.<br>
💬 **A way to ask for help** — send a personal note to your backup helper from Settings.

[What you need](#requirements) · [Set up](#setup) · [Everyday use](#everyday-use) · [Share configuration](#share-configuration) · [Help](#help)

<a id="requirements"></a>

## 🧰 What you need

| You need | Details |
| --- | --- |
| A Windows PC | Windows 10 version 2004 or later, or Windows 11, on an x64 Intel/AMD PC. |
| Your photo folder | An ordinary folder of local files, often on an external drive. It must be writable so the app can remember it. Copy or export photos from online-only storage or a managed photo library into this folder first. |
| A cloud destination | A Backblaze **B2 Cloud Storage** account and a dedicated private bucket. A prepared setup file can already contain these details. |
| Your backup password | The password for the encrypted cloud copy. Use the existing password when connecting to an existing backup. |
| Time for the first copy | Internet access, the photo drive connected, and the computer awake. Allow local free space for temporary files and restored photos. |

**The download includes .NET and restic.** You do not need to install developer tools. Alerts are optional. On-demand File Explorer browsing needs Windows Cloud Files support; the app's own browser and downloads remain available without it.

<a id="setup"></a>

## 🚀 Set up

### 1. Install the app

1. [Download the Windows ZIP](https://obartra.github.io/photo-backup-downloads/).
2. Right-click it and choose **Extract All**.
3. Open the extracted folder and double-click **Install.cmd**.
4. Open **Photo Backup** from the desktop or Start menu.

Installation is for your Windows user. Keep all the extracted files together while installing.

### 2. Choose your setup path

**Someone sent you a `.photobackup` setup file?** This is the easiest option:

1. Double-click the file, or open **Settings → Setup files → Open setup file…**.
2. Enter its passphrase if asked, then review the cloud bucket, alert destination and update destination.
3. Choose your photo folder when prompted, or use **Settings → Backup → Link a folder…**.
4. Click **Save**. Leave the drive connected and the PC awake for the first backup.

**Setting everything up yourself?** Prepare Backblaze, then enter its details:

1. In Backblaze, create a **dedicated private B2 bucket** and copy its S3 endpoint. [Backblaze's bucket setup guide](https://www.backblaze.com/docs/cloud-storage-developer-quick-start-guide) shows where to find it.
2. Create a **standard application key** restricted to that bucket, with **Read and Write** access. Save both the **keyID** and **applicationKey** when shown. The app needs to list, read, write and delete backup objects. For a simple setup, leave the file-name prefix restriction empty. See [Backblaze's application-key guide](https://www.backblaze.com/docs/cloud-storage-create-and-manage-app-keys).
3. In **Settings → Cloud access**, fill in these fields:

   | App field | What to enter |
   | --- | --- |
   | B2 endpoint | Your bucket's endpoint, such as `https://s3.us-west-004.backblazeb2.com`. Use your own region; do not append the bucket name. |
   | Private bucket | The exact bucket name. |
   | Key ID | The application's `keyID`. |
   | B2 key | The application's `applicationKey`. |
   | Backup password | A strong, unique password for a new backup, or the original password for an existing backup. |

4. Click **Check and set up cloud backup**. An empty repository is initialized automatically. The optional read-only Explorer key can stay empty.
5. In **Settings → Backup**, choose **Link a folder…**, select your photo folder and click **Save**.

> [!IMPORTANT]
> Keep the **backup password** in your password manager. It is needed to recover the photos on another PC. Let Photo Backup manage its cloud files; do not add lifecycle rules that automatically delete live backup objects.

### 3. Check your first backup

Wait for **Backup complete**, then open **View photos**, choose a photo and save a copy. Open the saved file to check it. Once this works, you are ready for everyday use.

<a id="everyday-use"></a>

## 📸 Everyday use

| To… | Do this |
| --- | --- |
| Back up new photos | Add them to the linked folder. The app watches for changes and also rescans periodically. New additions avoid the app’s repeated full-folder checks. Periodic safety scans still run, and the backup tool checks file details to build a complete restore point. There is no idle-drive wait. Reconnecting an unchanged, completed backup does not reread all its photo data. |
| Leave it running | Syncing starts automatically whenever the app is open and setup is complete. Close the window to keep it in the tray, near the Windows clock. **Quit** from the tray menu stops the app. |
| Start at sign-in | Enable **Settings → Backup → Back up automatically when I sign in**. |
| Find an older photo | Choose **View photos**, select a backup date, then click a folder or photo. Use search to find a name in the current folder. |
| Arrange the gallery | Use the folder-tree and preview buttons to show or hide either pane. Drag the grip between panes to resize them. The app remembers the layout. The folder tree uses the full sidebar height; long paths have a menu of parent folders. The two buttons beside **Saved copies** expand the current copy’s folders or collapse the whole tree without changing the folder you are viewing. Going back restores the compact home view, including after maximizing the gallery. |
| Recover a file or folder | Select it and choose **Save a copy**. **Open in File Explorer** browses the same cloud backup on compatible PCs. |
| Download an entire backup | Choose a saved day, open **⋯ → Download entire copy**, and choose a destination folder. Choose the same folder to resume its matching unfinished copy, or a different folder to start fresh. No original drive is needed. |
| Continue an interrupted download | Choose **Resume download** in **View photos**. You can pause, close the app, or restart Windows without throwing away saved download data. |
| Change the language or look | Open **Settings → Appearance**. Choose a language and **Little Red Doghouse**, or **None** to hide the illustration. |
| Ask your helper a question | Open **Settings → Alerts**, type a note and choose **Send message**. Alerts must already be configured. |
| Remove the drive | Use Windows' **Safely Remove Hardware**. Windows handles ejection. |
| Control automatic updates | **Settings → Updates → Update automatically** is on by default. Turn it off and save to stop background downloads and installation; you can still check manually. |
| Get an update now | Open **Settings → Updates**, click **Check for updates**, then **Save**. When the backup is idle, the app installs the signed update and returns to the window or tray you were using. |

Today’s saved copy keeps updating as you add, edit or remove photos. The other slots preserve the latest two earlier backup days, so leaving the app running does not fill the history with tiny changes. Deleted photos disappear from today’s copy and remain recoverable in a retained earlier day.

Downloads show progress and verify the original contents before making the finished folder available through **Open downloaded copy**. Resuming rechecks the saved data and downloads missing or damaged parts. It can take time to read a large partial download, but it does not need to download every file again. Unfinished data stays inside a separate `.photo-backup-….partial` folder in your chosen destination; keep it until the download completes. **Cancel download** removes that unfinished data and leaves completed folders alone. The app protects the source revision from its own daily cleanup while a download is unfinished. Keep the destination connected, leave enough space for the uncompressed originals, and use a filesystem that supports your largest videos (FAT32 has a 4 GB file limit).

Folder tiles show up to three photos from inside, including nested folders, and reveal a little more on hover or keyboard focus. Photo tiles use a Polaroid-style frame with the filename printed in the border. Documents, spreadsheets, presentations, ZIP and other archives, audio and code files have distinct icons. Hidden preview panes keep a download action in the toolbar.

The expanded browser keeps navigation and backup status compact so the folder grid and selected preview have more room. Folder covers show a large photo with others behind it; hover gently fans the rear photos out, while reduced motion changes the state immediately. Use the **⋯** copy-actions menu for the whole-copy download and Windows Explorer actions. Folder-tree and preview widths and visibility remain adjustable.

ZIP files have a zipper icon and open like folders, so you can browse their photos and video previews. **Download ZIP** saves the complete original archive, including when you select a photo inside it. ZIP browsing becomes available after the app has prepared the archive from your connected photo drive.

PDFs show their first page. Text, Markdown, CSV and source files show a readable excerpt. Word, Excel, PowerPoint and OpenDocument files use an embedded preview when present, or a content excerpt; legacy Office files can use a Windows-provided thumbnail when available. These are quick previews, so download the original for its complete layout and contents. No Office installation is needed for DOCX, XLSX or PPTX previews. Existing backups gain previews from matching files on the connected source drive, including documents inside ZIPs. The app stores previews separately and encrypted, and never downloads original documents just to create them.

In **Settings → Appearance**, turn **Hide known file extensions** on or off. Search and downloads always use the original filenames; files with otherwise identical names keep their extensions visible.

Windows housekeeping files (`Thumbs.db`, `desktop.ini`, `ehthumbs.db` and `ehthumbs_vista.db`, including differently cased names) are excluded from new backups and full/folder downloads. Actual hidden photos and documents are preserved. Existing cloud snapshots are unchanged by this policy.

Apple photo-sync folders (`iPod Photo Cache` and `iPad Photo Cache`) are excluded when they contain only recognized cache data. A similarly named folder containing ordinary photos or documents stays in the backup. After a successful backup, idle maintenance also cleans recognized caches from existing cloud copies, preserves their dates and photo/ZIP previews, and reclaims unused space. It defers copies needed by browsing or unfinished downloads, resumes safely after interruption, and gives new backups priority. Copies containing only cached images are preserved. Nothing is deleted from the original drive, and cleanup does not re-upload the photo library.


Photos appear directly in the gallery. Videos show their duration and animate on hover or selection; reduced motion keeps a still image. Files that cannot be opened inside the app can still be downloaded in full. Browsing stays quiet while the app prepares images in the background. If only thumbnails are being uploaded, the bottom bar shows **Uploading thumbnails…** until that upload finishes.

You can browse cloud backups even when the original drive is unplugged. With the linked drive connected, right-click a photo, folder or ZIP in the latest saved copy to **Rename** or **Delete** its original; folders and ZIPs have the same menu in the tree. Deletion asks for confirmation and uses Windows’ Recycle Bin where supported. The app syncs the change into the current backup and keeps older saved days. Older copies and files inside ZIPs stay read-only.

Below the preview, compact details show file type, size, last modified date and location from the saved listing, without downloading the original. Unknown details are omitted.

<p align="center">
  <img src="docs/assets/photos-en-US.webp" width="800" alt="Cloud photos browser with backup dates, folders, photo preview and download controls">
</p>

<a id="share-configuration"></a>

## 📦 Save and share the configuration

A **`.photobackup` setup file** lets you prepare the settings once and hand them to someone else. It contains the cloud credentials, backup password, language, appearance, start-at-sign-in preference, alert settings, update settings, cloud budget and optional drive picture.

It **does not contain your photo library or backups**, and each PC chooses its own local photo folder.

### Prepare the file — for the person helping

1. Open **Settings** and check the cloud, appearance and optional alert settings.
2. Open **Setup files → Save setup file…** and choose a filename, such as `Family photos.photobackup`.
3. Protect it with a **separate passphrase of at least 12 characters**, then repeat the passphrase to confirm.
4. Send the file privately. Share its passphrase separately, for example by phone.
5. Keep the backup password in your password manager as well, so you can recover the photos later.

### Use the file — for the person receiving it

1. Install Photo Backup on the Windows PC.
2. Open the `.photobackup` file and enter its passphrase.
3. Review the destinations, choose the local photo folder and click **Save**.
4. Leave the PC awake for the first backup, then restore a sample photo to check the setup.

| Password | What it does |
| --- | --- |
| **Backup password** | Unlocks the encrypted photos in the cloud. Keep it for recovery. |
| **Setup-file passphrase** | Unlocks the shared `.photobackup` file. It can be different from the backup password. |

Forgot the setup-file passphrase? On a Windows PC where Photo Backup is still configured, open **Settings → Setup files → Save setup file…** and protect the new file with a new passphrase. The configured app uses its saved credentials, so exporting a replacement does not rebuild or change the cloud backup.

> [!NOTE]
> Setup files contain passwords and access keys. **Save without a code** creates a file anyone holding it can read. A protected file is the better choice for sharing. After import, Windows protects the saved credentials for that user; you can remove the transferred file from the receiving PC.

## 💬 Optional alerts and personal messages

Your helper can include the alert destination in the setup file. In **Settings → Alerts**, choose **Send a test alert** and check that it reaches the intended person.

Once connected, type up to **500 characters** and click **Send message** to send a personal note to the same destination. A failed send keeps the text available for retry; a successful send clears it. Notes are not saved in the automatic report queue.

ntfy works with the existing alert setup. If you use the optional custom reporting server, update its worker to support personal messages and the richer diagnostics. **Backups work without alerts.**

<a id="help"></a>

## 🛟 If something needs attention

| What you see | What to check |
| --- | --- |
| Drive or folder missing | Reconnect the original drive and check the linked folder. A changed drive letter is handled automatically. |
| Connection or cloud error | Check internet access, the B2 endpoint, key permissions, bucket and original backup password. Use **Retry now** when available. |
| File Explorer will not open the backup | Use the app's **View photos** browser and download a copy instead. |
| A message will not send | Check the connection and alert setup. Keep the text and retry; ask your helper to check the service if needed. |
| The original drive failed | Install on another Windows PC, connect with the same cloud settings and backup password, then recover the saved photos before linking a replacement folder. |

Crash reports are sent automatically to the configured alert destination, with offline delivery retried later. There is no report to export or error popup to dismiss. For other troubleshooting, open **Settings → Alerts → View diagnostics** and share the report ID with your helper. Automatic alerts include Windows/app details, backup progress, recent activity and error codes. They exclude photo names, folder paths, passwords and photo contents.

If “connect the hard drive” appears unexpectedly, the diagnostics distinguish a volume Windows cannot identify, an attached drive that is not ready, and a missing/unreadable photo folder or pairing marker. Reports include Windows error codes, a short connection/recovery history and recent wake-from-sleep timing. Update failures go privately to your configured alert destination and do not show an error popup.

To uninstall, use **Windows Settings → Apps → Installed apps → Photo Backup → Uninstall**, or run **Uninstall.cmd** from the extracted download.

---

<details>
<summary><strong>🛠️ For maintainers: website and screenshots</strong></summary>

This repository contains the download website. The Windows application source is maintained separately.

The website needs Python 3 and no third-party packages:

```sh
python3 build.py
python3 build.py --check
```

Edit `src/page.html` and the five `src/locales/*.json` catalogs, regenerate `docs/`, and commit the result. GitHub Pages serves `main` → `/docs`. Update `src/release.json` only after publishing the matching Windows ZIP.

The screenshots are real WPF renders of the Windows 1.0.53 release, verified in all five languages on 2 December 2026. To refresh them, build on Windows with `Build.ps1`, run `publish/PhotoBackup.exe --self-test-ui`. Import the PNG captures from `%TEMP%/PhotoBackup-Interface` with Python and Pillow:

```sh
python3 scripts/import-screenshots.py /path/to/PhotoBackup-Interface
python3 build.py
python3 build.py --check
```

</details>

<p align="center">
  Made for keeping family photos safe. 💚<br>
  <a href="docs/assets/artwork-credits.txt">Artwork and icon credits</a>
</p>
