# Getting started with Cold Open

Cold Open is a free, open-source screenwriting app for the Mac. It opens and saves Final Draft (`.fdx`) and Fountain files.

You need an Apple silicon Mac running macOS 14 Sonoma or later. Local Table Read voices need macOS 15.

![Cold Open's first-run screen](images/00-first-run.png)

## Install

### Download the app

1. Open [the releases page](https://github.com/MIM18-code/cold-open/releases) (or [mindinmotionsoftware.com](https://mindinmotionsoftware.com)).
2. Download the `.dmg`.
3. Double-click the `.dmg` and drag Cold Open to Applications.
4. Eject the `.dmg`.

### Install with Homebrew

```bash
brew tap MIM18-code/cold-open
brew trust MIM18-code/cold-open
brew install --cask cold-open
```

Homebrew requires explicit trust for third-party taps. The second command grants it for this tap; see [Homebrew tap trust](https://docs.brew.sh/Tap-Trust).

### First launch

The app is signed and notarized, so macOS shows the standard "Cold Open is an app downloaded from the Internet" question the first time:

1. Open Cold Open from Applications or Launchpad.
2. Click Open in the question.

That question appears once. After that the app opens normally.

### Updates

Once a day Cold Open asks GitHub for the list of its releases. When a new version is out, **Update available** appears in the status bar. Click it, then choose Download to open the release page, Later, or Skip this version. If you installed with Homebrew, the dialog shows the command to run instead:

```bash
brew upgrade --cask cold-open
```

To check right away, choose Cold Open > Check for Updates…. To stop the daily check, turn off Check for updates automatically in Settings > General.

## Five-minute first project

1. Open Cold Open.
2. Press `⌘N` (File > New) to start a new script.
3. Type a scene heading, for example `INT. KITCHEN - NIGHT`.
4. Press Return once. The new paragraph is Action. Type a line of action.
5. Press Return, then Tab on the blank action line. Type the speaker's name, `DANA`.
6. Press Return once. The paragraph becomes Dialogue. Type the speech.
7. Start the next scene on a blank action line: type `INT.` or `EXT.` and a space, and the line becomes a scene heading. To keep it as action, press `⌘Z` once.
8. Repeat with any element from the Format menu or the element picker in the top toolbar: Scene Heading `⌘1`, Action `⌘2`, Character `⌘3`, Parenthetical `⌘4`, Dialogue `⌘5`, Transition `⌘6`, Shot `⌘7`, General `⌘0`.
9. Click **Save script…** or press `⌘S`. Name the file and choose where to keep it.

The tips above the page follow your first scene through the first line of dialogue. Click **Hide tips** to turn them off. Turn them on again in Settings > Writing.

A dot beside the script name means you have unsaved changes. Cold Open also keeps a recovery copy of them on this Mac. Rest the pointer on the Save button to see when it was last made. To update a saved `.screenplay` file every 30 seconds, turn on autosave in Settings > Saving & History.

A Cold Open file (`.screenplay`) keeps the storyboard, notes, revision colors, tags, scene number locks, structure points and the link to Draft History on this Mac. The older versions stay on this Mac when you copy the file.

**Text saved** means the FDX or Fountain file left something out. To keep the full draft with you, choose **File > Save As…** and save a Cold Open file. If you already closed the script after **Save Anyway**, choose **File > Recover Unsaved Scripts…** on the same Mac to find the full draft. Each new save updates that local copy until you save the full script.

## Try the sample

Download [Night Ferry](sample/Night-Ferry.fountain) to follow the examples in this guide.

The [tagged Final Draft sample](sample/Night-Ferry-tagged.fdx) includes prop and vehicle tags for the import and export examples.

## Bring in an existing draft

1. Press `⌘O` (File > Open…).
2. Choose a `.fdx`, `.fountain` or `.screenplay` file. You can also [import from Highland, Fade In, OSF or Celtx](exports.md#import-from-another-screenwriting-app). For a PDF, [preview the layout and open an editable copy](exports.md#import-a-pdf).
3. To keep a Final Draft or Fountain original untouched, choose File > Save As… and save a Cold Open copy. After that, `⌘S` updates your copy.
4. If Cold Open says it opened a file as Windows, Mac Roman or UTF-16 text, check the accents and quotes. Older apps saved text that way. `⌘S` changes the file to UTF-8, which current apps read.

Every page in this guide:

- [Writing and formatting](writing.md)
- [Format Draft and dictation](dictation.md)
- [Scenes, the navigator, and views](scenes-and-views.md)
- [Title page, revisions and locked scene numbers](title-page-and-revisions.md)
- [Notes, bookmarks, cuts and alternate lines](script-notes.md)
- [Reports and sides](reports.md)
- [Breakdown tagging](breakdown.md)
- [Exports: PDF, FDX, Fountain, Movie Magic](exports.md)
- [Table Read and voice packs](table-read.md)
- [Ask and AI setup](ai.md)
- [Co-writing](co-writing.md)
- [Phone Companion](phone.md)
- [Handoff to Backlot](backlot.md)
- [Settings](settings.md)
- [How do I…?](how-do-i.md)
- [Troubleshooting](troubleshooting.md)

## Video walkthrough

[Write, save and look around](videos/getting-started.mp4) · [Captions](videos/getting-started.srt). See [all videos](videos/index.md).
