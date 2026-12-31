# Exports: PDF, FDX, Fountain, Movie Magic, delivery PDFs and actor sides

Use the File menu to import, print or export a script. See [Export from Terminal](#export-from-terminal) for batch jobs.

## Check the script before sending it

Choose **Tools > Check Script Format** to find incomplete scene headings, unfinished transitions, dialogue without a character cue and cues without lines. The Proofread panel shows the first issue in Write. Choose **Show** to jump to another one, **Accept** to apply a suggested fix or **Ignore** to keep the line as written. **All suggestions** brings back the other proofreading checks.

Cold Open also checks before you print or export a script. If it finds a problem, **Review in Script** takes you to the line. **Print Anyway** or **Export Anyway** keeps your wording and doesn't ask about those lines again while the script is open. **Cancel** leaves the preview open. Sides and revised pages only flag lines you selected. The Movie Magic Scheduling export checks scene headings.

To skip the automatic check, uncheck **Check script format before printing or exporting** in **Settings > Printing**. You can still run it from Tools. Saving your draft never runs this check.

## Exchange formats

| Command (File menu) | Produces | Keeps |
| --- | --- | --- |
| Export Final Draft (.fdx)… | `.fdx` | Revision colors, tags, script notes, scene numbers, dual dialogue, styles and [alternate dialogue](script-notes.md#alternate-dialogue). |
| Export Movie Magic Scheduling (.sex)… | `.sex` | Scene data and breakdown tags for Movie Magic Scheduling. |
| Export Fountain… | `.fountain` | Text, element types, scene numbers, sections, synopses and Fountain notes. No locked pages, revision marks, tags, script notes or scene colors. |
| Save As… (`⌘⇧S`) | `.screenplay` | Everything, including its Draft History link, notes, bookmarks, cuts, alternate lines, beats and structure points. |

Save (`⌘S`) updates the open file in its current format. Choose Save As… to keep an original Final Draft or Fountain file untouched and continue in a Cold Open copy.

When a Final Draft or Fountain file can't hold something in your script, Cold Open lists it before writing the file, with counts: locked pages, revision marks, breakdown tags, notes, beats and so on. You can go ahead, or save a Final Draft or Cold Open copy that keeps more. After you go ahead, saving again in the same format doesn't ask until the script gains another kind of item the file can't hold.

Two cautions before an export:

- Draft History stays on this Mac. A Cold Open file (`.screenplay`) stays linked to those versions here. Copying or exporting the file to another Mac leaves the saved versions behind.
- If a script note lost the text it was pinned to, Cold Open blocks the FDX export and tells you, rather than silently saving a changed note. Reattach the note and export again.

[Draft History](title-page-and-revisions.md#draft-history) shows which version of a saved Cold Open file (`.screenplay`) each export came from.

File > Show in Finder reveals the saved screenplay you have open. To find an export, use the folder you chose in its save dialog.

## Import from another screenwriting app

1. Choose **File > Import Screenplay…** or press `⌘O`. Pick a Highland (`.highland`), Fade In (`.fadein`), Open Screenplay Format (`.osf`) or legacy Celtx (`.celtx`) file.
2. If a Celtx project contains several scripts, choose one. Check the scene, note and revision counts and review the first 150 elements.
3. Choose **Open editable copy**. Press `⌘S` to save the new script. The original file stays unchanged.

Highland imports the current Fountain or plain text draft. Header, footer, marker and include instructions appear as notes. Add linked scenes separately. Fade In and OSF bring over the title, script, notes, scene numbers and revision marks the reader can identify. Check title page placement and colors. Celtx imports script pages and leaves scratch pages and media in the project.

Check the copy against your original before sending it out. Custom layouts, alternate takes, page locks, production tags and revision history stay in the source file.

Cold Open reads projects up to 50 MB with up to 32 scripts and 8 MB of script text in total. Each script can have up to 50,000 paragraphs. For a larger project or a protected file, export the script as Final Draft or Fountain from its original app.

## Import a PDF

1. Choose **File > Import PDF…** or open a PDF with `⌘O`. Cold Open reads selectable text on your Mac.
2. Check **First page is a title page** if the first page contains credits. Check the title and author in the preview. Uncheck it to keep that page in the script.
3. Review the element labels and line breaks. The option to remove page numbers and repeated headers or footers appears when Cold Open detects them. Turn it off to keep those lines.
4. Choose **Open editable copy**. If another draft is open, the copy opens separately. Check character cues, columns, scene numbers and page breaks against the original. You can edit credits in **File > Title Page…**.
5. Press `⌘S` to save the new script. The original PDF stays unchanged.

The preview shows up to 150 script elements. Import includes all detected text after the choices above. A PDF describes where text sits on a page, so unusual layouts may need manual corrections. Image-only pages need text recognition (OCR) first. For password-protected files choose an unlocked copy. Split large files into parts of at most 50 MB, 1,000 pages and two million characters each.

### Send a PDF to Backlot from Terminal

Run `cold-open import-pdf Draft.pdf --lines --json` to inspect the scene count and element labels without saving a file. Compare the headings, scene numbers, and dialogue to the original PDF. Cold Open needs selectable text, so run OCR first on an image-only PDF.

If `emptyPages` lists page numbers, check each page in the original and run OCR if it has text. Use `--allow-blank-pages` only after confirming those pages contain no script text.

Run `cold-open import-pdf Draft.pdf --out Draft.fdx` to create a new file, then import it into Backlot. You can also write `.screenplay` or `.fountain` files. Cold Open will not replace an existing file. To stop if the PDF has changed since the preview, pass its `sourceHash` value to `--expect-hash` when you save.

Cold Open detects the title page automatically and removes page numbers along with repeated headers and footers. Add `--title yes` or `--title no` to correct title page detection, or add `--keep-headers` to keep them. Use the same options for preview and export.

## PDF and printing

- File > Export PDF… (`⌘⇧E`) writes the screenplay with its pagination to a PDF.
- File > Print… (`⌘P`) prints. Print Preview has a check box to print only the revised pages, and it applies to that printout only.
- Write shows an automatic (CONT'D) in gray after the name wherever it will print. It is not part of your text. Type your own (CONT'D) and only yours prints.
- Settings > Printing controls scene number placement (left, right, both, none), automatic (CONT'D), (MORE) and (CONT'D) at page breaks, header text, paper (US Letter or A4), title page, revision marks in the margin and revised pages in their revision color.

PDF export keeps every character even when the script font lacks it. It tells you which system font it will borrow and asks first. Cyrillic and Greek render in Courier New, which is lighter than Courier.

## Delivery PDFs and actor sides

![Delivery preview](images/cmd-delivery.open.png)

File > Actor Sides PDF… opens the scene picker. File > Watermarked PDF… starts with the full screenplay without a title page. Both use the working draft named in the preview.

For shoot-day sides, check the approved draft in [Backlot](backlot.md), then open Call sheets and choose Make sides.

1. For actor sides, choose a speaking character or check scene numbers. Scenes you added them to without a line in the [Characters panel](scenes-and-views.md) are checked too and say "No lines". To switch to Final Draft or Fountain with those scenes selected, click **Export editable sides…**.
2. Type a **Recipient** to print "For" and the name across each page, or type your own **Watermark**. The name stays with this script. Your other choices carry over to the next one. You can also set **Header** and **Footer** using these fields: `{title}`, `{date}`, `{page}`, `{pages}`, `{recipient}`, `{source}`. `{page}` and `{pages}` count the exported pages; `{source}` is the script page number.
3. Optionally check **Bold the character's lines** to bold the actor's own speeches in sides.
4. Choose **Use recipient's name** to put the name in the Watermark box and the date in the footer, or **Reset** to clear them, then choose **Export PDF…**.

Source page positions and scene numbers are preserved, and excluded material is omitted rather than covered up. For a full draft with its title page and production revision controls, use the normal Export PDF….

Checking **Fit scenes on fewer pages** repaginates the sides into a compact booklet while keeping original scene and page references so the actor can find their place in the shooting script.

PDF export uses this Mac's fonts. If your script has non-Latin text, check the letter forms and any font substitutions before sending it.

## Export from Terminal

Use `cold-open export` to make a PDF, Final Draft file, Fountain file or Movie Magic Scheduling breakdown. It reads the saved script without opening a window or changing your settings or recent files.

Homebrew installs the `cold-open` command with the app. If you installed from the DMG, link it once:

```bash
mkdir -p ~/.local/bin
ln -s "/Applications/Cold Open.app/Contents/Resources/bin/cold-open" ~/.local/bin/cold-open
```

`~/.local/bin` must be on your `PATH`. Then:

```bash
cold-open export "My Script.fdx" --pdf "My Script.pdf"
cold-open export draft.fountain --fdx draft.fdx --pdf draft.pdf --no-title-page
cold-open export draft.screenplay --pdf blue-pages.pdf --revised-only
```

The PDF is the same one File > Export PDF… makes. Its options match Settings > Printing: `--title-page` or `--no-title-page`, `--scene-numbers both|left|right|none`, `--revised-only`, `--paper letter|a4`, `--header TEXT`, `--no-revision-marks` and `--revision-colors`. Anything you leave out uses the default, not your saved settings.

- `export` refuses to replace an existing file unless you add `--force`. Even with `--force`, choose a different file from the input script.
- When Courier can't print a character, the command names it and uses a system font, as the app does. Add `--no-system-fonts` to stop instead.
- `--json` prints the result, with page counts, for another program to read.
- `cold-open --help` lists the options and exit codes. For an AI app or script, use `cold-open help --json`. It returns the version, command names, AI Apps tools, exit codes and full help without opening a script. Listing a tool doesn’t give it permission to read a draft.

## Inspect or edit a saved script

Run `cold-open --help` first to check that `inspect` and `edit` appear in your installed copy. Both commands read the saved file on disk, so save your work in the editor first. If you want another app to read a draft while you type and ask before each change, use **Tools > AI Apps…** instead.

`cold-open inspect draft.fdx` lists page and word counts, scene numbers and lengths, characters, and formatting problems. Add `--json` for another program to read. Add `--lines` only if you want the script's text in the output. Keep that output private.

```sh
cold-open inspect draft.fdx --lines --json > draft.json
```

Open `draft.json` and copy `sourceHash`, the `line` number, and the exact `text` of any line marked `editable: true`. Create a separate file named `edits.json` and replace the example values with your own.

```json
{"sourceHash":"paste the hash here","changes":[{"line":2,"before":"The phone rings.","after":"The phone buzzes."}]}
```

```sh
cold-open edit draft.fdx --changes edits.json
cold-open edit draft.fdx --changes edits.json --out second.screenplay
```

The first command previews the changes. The second writes a new Cold Open file. Neither command overwrites an existing file. Each change replaces one paragraph at a time. One file can hold up to 1,000 changes, with one change per line number. If the script changed on disk, any text does not match, or any change is invalid, the whole batch stops. Run `inspect` again before you retry. Paragraphs with inline notes, soft returns or more than 6,000 characters stay read-only. The line numbers refer to paragraphs in this saved copy, so they can skip over hidden notes.

With Revision Mode on, edits count toward the active revision set. With Track Changes on, the copy lists them under **Cold Open CLI** for you to accept or reject.

## Preview a scene move from Terminal

Run `cold-open outline draft.screenplay --json` to list scenes, sections and act lengths. The line numbers count paragraphs in the saved script, starting at 1. Use the numbers in this report, including the ones for scene headings. Keep the `sourceHash` so Cold Open can tell if the file changed.

Suppose the scenes on lines 12 and 18 should move together, just before the scene on line 64 in section 52. Save the following as `move.json` and replace the example values with the ones from your outline.

```json
{
  "sourceHash": "paste the sourceHash from the outline here",
  "sceneLines": [12, 18],
  "sectionLine": 52,
  "beforeSceneLine": 64,
  "targets": [{ "sectionLine": 52, "eighths": 240 }]
}
```

Use `null` for `beforeSceneLine` to place the scenes at the end of the section. Setting `sectionLine` to `null` means the part before the first section, or the whole script if there are no sections. Targets are optional. This example sets a top-level act’s target to 30 pages.

```sh
cold-open outline draft.screenplay --plan move.json --json
cold-open outline draft.screenplay --plan move.json --out rearranged.screenplay
```

The first command previews the new order and act lengths using the default print settings. Check `afterSceneLines`, `afterEighths` and any `blocked` message. The second writes a new file. It refuses to overwrite a file or apply a move to a numbered or locked script. If the script changed, run `outline` again and check the line numbers before updating your plan.

## Review a writer’s pending edits from Terminal

```sh
cold-open review earlier.screenplay later.screenplay --author "Mira" --from 2026-12-01 --through 2026-12-15 --json
```

Both dates include the full day in your local time. Omit `--author` to see all writers. Add `--include-shared` to see edits that stayed the same. An edit that appears only in the earlier draft may have been accepted, rejected or revised again. Use **Tools > Compare Drafts…** to check the actual wording.

The `review` command omits private notes and new words it can no longer locate. Older drafts don’t record whether a deleted phrase came from a private note, so the command can leave out those deletions too. Use **Track Changes** in the app to read the original passage. For a move with `proposedBy` set to `ai-apps`, the writer in `author` approved the suggestion.

## Send a breakdown to the scheduler

`cold-open export draft.screenplay --sex breakdown.sex` writes the same Movie Magic Scheduling breakdown as **File > Export Movie Magic Scheduling (.sex)…** with the default print settings. Add `--pdf draft.pdf` to the same command when you need a PDF and breakdown with matching page numbers. Check the imported scene numbers and lengths in the scheduling app.

## Take a tagged script into Backlot

1. Tag the script (see [Breakdown tagging](breakdown.md)).
2. Export `.fdx` with the tags.
3. Import that `.fdx` into Backlot, or use File > Review Draft in Backlot… directly (see [Handoff to Backlot](backlot.md)).
4. If you’ve updated the breakdown in Backlot, open **Reports** there and export **Scheduling export (.sex)**. Movie Magic Scheduling needs the `.sex` file. The Schedule XML option is for other tools.

## Video walkthrough

[Export for Movie Magic Scheduling](videos/movie-magic-export.mp4) · [Captions](videos/movie-magic-export.srt). See [all videos](videos/index.md).
