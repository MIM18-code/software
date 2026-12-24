# Exports: PDF, FDX, Fountain, Movie Magic, delivery PDFs and actor sides

Use the File menu to import, print or export a script. See [Export from Terminal](#export-from-terminal) for batch jobs.

## Check the script before sending it

Choose **Tools > Check Script Format** to find incomplete scene headings, unfinished transitions, dialogue without a character cue and cues without lines. The Proofread panel shows the first issue in Write. Choose **Show** to jump to another one, **Accept** to apply a suggested fix or **Ignore** to keep the line as written. **All suggestions** brings back the other proofreading checks.

Cold Open also checks before you print or export a script. If it finds a problem, **Review in Script** takes you to the line. **Print Anyway** or **Export Anyway** keeps your wording. **Cancel** leaves the preview open. Sides and revised pages only flag lines you selected. Movie Magic checks scene headings.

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
2. Optionally set Recipient, Watermark, Header and Footer. Fields available in header and footer: `{title}`, `{date}`, `{page}`, `{pages}`, `{recipient}`, `{source}`. Page counts refer to the delivery itself; `{source}` references the original draft.
3. Optionally check **Bold the character's lines** to bold the actor's own speeches in sides.
4. Choose **Use recipient's name** to fill in the watermark and footer, or **Reset** to clear them, then choose **Export PDF…**.

Source page positions and scene numbers are preserved, and excluded material is omitted rather than covered up. For a full draft with its title page and production revision controls, use the normal Export PDF….

Checking **Fit scenes on fewer pages** repaginates the sides into a compact booklet while keeping original scene and page references so the actor can find their place in the shooting script.

PDF export uses this Mac's fonts. If your script has non-Latin text, check the letter forms and any font substitutions before sending it.

## Export from Terminal

From Cold Open 0.1.0 beta 22, `cold-open export` converts a script to PDF, FDX or Fountain without opening a window. Use it in a script, a batch job or a coding agent. It runs beside an open copy of Cold Open and doesn't touch its settings or recent files.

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

- An existing file is never replaced unless you add `--force`.
- When Courier can't print a character, the command names it and uses a system font, as the app does. Add `--no-system-fonts` to stop instead.
- `--json` prints the result, with page counts, for another program to read.
- `cold-open --help` lists the options and exit codes.

## Full path summary

A production workflow looks like this:

1. Tag the script (see [Breakdown tagging](breakdown.md)).
2. Export `.fdx` with the tags.
3. Import that `.fdx` into Backlot, or use File > Review Draft in Backlot… directly (see [Handoff to Backlot](backlot.md)).
4. In Backlot, use Reports for Movie Magic schedule XML and other production exports. For a `.sex` file, export directly from Cold Open as described above.

## Video walkthrough

[Export for Movie Magic Scheduling](videos/movie-magic-export.mp4) · [Captions](videos/movie-magic-export.srt). See [video notes and draft narration](videos/index.md).
