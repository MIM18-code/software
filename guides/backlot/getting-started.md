# Getting started with Backlot

Start by making a project and importing your screenplay, or add a scene by hand. Backlot includes script import, scene reading, actor sides and PDF output. AI and in-app email are optional setup.

Backlot requires an Apple silicon Mac running macOS 13 or later.

## Install without using Terminal

1. Open the [Backlot downloads page](https://github.com/MIM18-code/homebrew-backlot/releases/latest).
2. Under Assets, click the file whose name ends in `.dmg`. The source archives are for developers.
3. Open the downloaded file. Drag Backlot to the Applications shortcut in the installer window.
4. After copying finishes, eject the Backlot installer in Finder.
5. Open Applications, then double-click Backlot. If macOS asks whether to open an app downloaded from the Internet, click Open.

If the app will not open, download a fresh DMG from that page and copy it again. If it still fails, report the exact message with your Mac model and macOS version on the [public Backlot issue tracker](https://github.com/MIM18-code/homebrew-backlot/issues). You do not need to change security settings to follow this guide.

### Updating

Backlot tells you when a newer version is out, and you install it. It checks GitHub about once a day and sends nothing about you or your project. When there is a newer version, a notice at the top of the window names it. Click **Download** to open the download page in your browser, or **Skip this version** to hide the notice until the next one. To check yourself, choose **Backlot > Check for Updates…**.

To update without Terminal, quit Backlot, repeat the steps above with the newer DMG and choose Replace when Finder asks about the existing app.

## Your first launch

![Projects on a fresh installation, with no recent projects](images/first-run-home.png)

Projects is the starting screen. On a new installation, Recent says "Nothing opened yet". Create a project or open one to start. To see what a working production looks like first, choose **Open the sample**. It is a made-up short film, and the copy is yours to change.

The Mac app includes script import and PDF output. You can follow the steps below without installing Python, Chrome or an AI model.

## Make an empty practice project

1. Click **New project** and enter **Night Ferry Practice** in Title.
2. Click **Choose folder** and select Documents. Backlot will make a folder named Night Ferry Practice inside it. You can also pick a folder when you click Create.
3. Choose **Non-union** for this practice project. For a real production, use its union status or leave **Unknown** until you confirm it. A SAG-AFTRA production also asks for its agreement.
4. Click **Create**. Backlot opens an empty Stripboard, ready for a script or a scene.

If Night Ferry Practice already exists, Backlot keeps your choices and offers Night Ferry Practice 2. Click **Create** again to use the suggested folder, or choose another location.

Keep the whole project folder when you back it up or move it. Its project file, attachments, journal and saved documents belong together.

## Start with a script

If you already have a screenplay, use **Choose script** in New project. Pick a Final Draft or Fountain file. Backlot suggests a title from the filename if Title is blank. Click **Create and review** to go straight to the preview. You can cancel the import and keep the project. Click **Review attached script** in Breakdown to return to the preview.

For a script in Cold Open, choose **Start from Cold Open** in New project and click **Create and see steps**. Open your script in Cold Open and choose **File > Review Draft in Backlot…**. Select the project you just created, check the changes and approve the draft. To follow later edits, choose **Copy script invite for Backlot** in Cold Open’s Co-writing panel. Paste it under **Script > Watch for changes…** in Breakdown.

![Steps for sending a draft from Cold Open](images/cold-open-steps.png)

## Import a screenplay

1. On an empty Stripboard or in Breakdown, click **Import script**.
2. Choose a `.fdx`, `.fountain` or [PDF screenplay with selectable text](script-import-and-revisions.md#import-a-pdf). You can use the [six-scene Fountain sample](sample/Night-Ferry.fountain) or [tagged Final Draft sample](sample/Night-Ferry-tagged.fdx).
3. Review the proposed scenes, page lengths, cast and tags. Cancel keeps the project unchanged.
4. Click **Confirm import** when the preview matches your script. The scenes appear in Breakdown and under Unscheduled in Stripboard.
5. In Breakdown, each scene’s script appears beside its breakdown sheet. In Stripboard, click **Start with scene 1** to schedule the opening scene, or drag a different scene onto the board.

Only a tagged Final Draft file brings in breakdown elements. The Mac app reads all three formats without AI. [Script import and revisions](script-import-and-revisions.md) explains revised drafts and missing-scene choices.

![Imported screenplay scenes in a practice project](images/first-run-import-success.png)

## Add one scene without importing a script

1. Click **Add scene** on an empty Stripboard, or **+ Scene** in Breakdown.
2. Enter `1` for Scene number and `INT. KITCHEN - DAY` for Slug line.
3. Leave Pages (eighths) at `8`, which means one page. Optionally add a short Synopsis.
4. Click **Create**. The scene is now in the breakdown.
5. Click **Stripboard**. The new scene waits under Unscheduled until you add it to the board. Follow [Stripboard](stripboard.md) to build shooting days.

![A manually created scene](images/first-run-manual-scene.png)

A created scene is saved in the project folder. You can stop here and return to the project later. No AI account or model download is required for these edits.

## Add optional features when you need them

| You want to | What to do next |
| --- | --- |
| Use AI suggestions | Follow [Setup and AI providers](setup-and-ai.md). You can close AI settings and keep working. |
| Import a revised screenplay | Follow [Script import](script-import-and-revisions.md) and review the changes before confirming. |
| Save PDFs or issue a call sheet | Use Save PDF or Issue in the app. PDF output is built in. |
| Email a call sheet | Use [Call sheets](call-sheets.md). In-app delivery needs extra configuration; manual email attachments are an alternative after a PDF is saved. |

The sample scripts are fictional and can be imported directly after installing Backlot.

## If a step fails

| What you see | What to do |
| --- | --- |
| Create is unavailable | Enter a title. You can leave Union status at Unknown. |
| The project folder already exists | Click Create again for the suggested folder or choose another location. To resume the original project, cancel and click Open project… |
| A script cannot be read | Keep the original, dismiss the error and check that the file is a valid FDX or Fountain screenplay. The project is unchanged. Update an older Backlot installation if it reports a missing Python reader. |
| An older Backlot asks for Chrome | Update Backlot. It can now make PDFs without a separate copy of Chrome. |
| AI is not ready | Close the AI sheet and keep working, or follow its setup and retry steps in [Setup and AI providers](setup-and-ai.md). |

More recovery steps are in [Troubleshooting](troubleshooting.md).

## Find the next view

Click the view name in the left sidebar. Keyboard shortcuts are optional.

| View | Use it for | Shortcut |
| --- | --- | --- |
| Breakdown | Scenes and production elements | ⌘1 |
| Stripboard | Shooting order and day breaks | ⌘2 |
| Calendar | Shoot dates | ⌘3 |
| Budget | Planned spending | ⌘4 |
| Costs | Money committed and spent | ⌘5 |
| DOOD | Who works on which day | ⌘6 |
| People | Cast, crew, contacts and locations | ⌘7 |
| Call sheets | Daily calls and instructions | ⌘8 |
| Day reports | What happened on the shoot day | ⌘9 |

Photos, Reports and History are further down the sidebar. The appearance button switches Light, Dark and Match macOS. The **?** button under it opens the user guide and the keyboard shortcuts. The AI button at the top reads Set up AI until a provider is ready, then shows which one is in use. AI is optional.

## Homebrew alternative

If you already use Homebrew, you can install with these commands instead of the DMG:

```bash
brew tap MIM18-code/backlot
brew trust MIM18-code/backlot
brew install --cask backlot
```

Homebrew requires [explicit trust for third-party taps](https://docs.brew.sh/Tap-Trust). To update, quit Backlot and run `brew upgrade --cask backlot`.

## Video walkthrough

[First launch and an empty practice project](videos/getting-started.mp4) · [Captions](videos/getting-started.srt). See [video notes and draft narration](videos/index.md).
