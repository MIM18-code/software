# Script import, revisions, and live script

Import a file to work from a saved draft. If the writer uses Cold Open, they can send a draft directly or let you watch for changes as they write.

## Import a file

1. Open Breakdown (`⌘1`) and choose **Script > Import script…**.
2. Choose a Final Draft (`.fdx`), Fountain (`.fountain`) or [PDF script](#import-a-pdf). You can also [enter scenes by hand](getting-started.md#add-one-scene-without-importing-a-script).
3. Check the proposed scenes, cast and page counts. A tagged Final Draft file also brings in breakdown elements such as props.
4. Choose **Confirm import** to update the project.

Dialogue cues supply cast names. NELL and NELL (V.O.) count as one character. YOUNG NELL stays separate, unless the writer has marked two names as one person in Cold Open.

Someone can also be in a scene without a line:

- If the writer adds a character to the scene in Cold Open, they join its cast.
- If an action line only names someone (“Jo’s jacket hangs on the door”), Backlot asks. Check the box beside each person who is in the scene. Nobody joins a scene or a call sheet from an action line unless you check their box.
- If the writer marks someone as not in the scene, Backlot leaves them off and doesn’t ask.

If two names look like one person, Backlot asks before merging them. It keeps them apart until you say yes, then remembers your choice. If you rename a role in Backlot, it also remembers the script’s name for it.

A scene’s breakdown sheet lists anyone named in the script who isn’t in the cast. Click a name to add them.

Backlot uses scene lengths measured by Cold Open or stored in a Final Draft file. If a file leaves lengths out or uses placeholders, Backlot marks its own estimates. A new estimate won’t replace a page count you already have.

If a file won’t open, keep the original and see [Troubleshooting](troubleshooting.md).

## Import a PDF

When Backlot detects a cover page, it leaves it out of the saved copy. A PDF has no locked script pages, so importing it clears old script page numbers on matched scenes. It keeps production lengths you’ve set.

Start with an unlocked PDF up to 8 MB. Try selecting a line of dialogue. If the whole page is a single image, run text recognition (OCR) first.

1. In **Breakdown > Script > Import script…**, choose the PDF.
2. If Backlot finds pages before the first scene, check the original PDF. Leave **Keep these pages in the script** unchecked for a cover or contact information. Check it only when those pages belong in the script. Anyone who gets a shared copy can read them.
3. Open **Scenes in PDF order** and compare the headings, numbers and lengths with the original. **Assigned** means Backlot filled in a missing number. Starting pages and lengths are estimates and may differ from the PDF.
4. Compare any pages without selectable text against the original PDF. Check the box only if they contain no script text. If they do, cancel and run OCR first.
5. Choose **Confirm import**.

Backlot reads the PDF on your Mac and leaves the original untouched. It saves an FDX copy in the project’s `pdf-script` folder for reading and printing sides. Keep that folder with the project. When revisions arrive, import the new PDF. Your existing breakdown tags stay in place.

A shared `.backlot` copy includes only the current script. If you use Undo to restore an earlier breakdown, choose its matching script again.

## Review a revised draft

Choose **Script > Import script…** again for a revised file. To send a draft from Cold Open, choose **File > Review Draft in Backlot…** in Cold Open and check the project name before you approve it.

- Check the matches, especially when a scene changed numbers or two scenes share a heading.
- Look for script edits and check the shoot days they affect. A single line can change without changing the page count. If production split the scene across days, check each day.
- Check cast changes. Cast members you added by hand stay, and Backlot tells you when the script drops one of them. Backlot also lists other cast members the script dropped, and removes them only if you choose **Add and remove cast to match the draft**, on this import or a later one. If you split the scene, Backlot removes them from every part. If you choose **Leave cast unchanged**, the next import offers the same cast changes again.
- Backlot lists any scene that moved in the script. Your shooting order, splits and day assignments don’t change.
- If a day already has an issued call sheet, check that copy before deciding whether to send a correction. Importing a draft never sends one.
- In Backlot, decide what to do with each missing scene. **Keep active** leaves it in the breakdown. **Omit** keeps its record at zero pages so you can restore it later. Scheduled scenes need a choice. If the draft reuses the number, omit the old scene or cancel and renumber it first.

Confirm the import when the preview matches your decisions. Backlot marks changed scenes with the revision’s color, and any scene you had [marked broken down](breakdown.md#keep-track-of-what-is-done) is flagged to check again.

## Live script

1. In Cold Open, the writer chooses **File > Share for Co-writing…**. They choose **Copy script invite for Backlot** and send you the link. That invite carries the script and cast names without the writer’s storyboard or Brainstorm notes. A regular read-only invite also works, but includes the full draft. If they are in another location, follow the [co-writing walkthrough](https://mindinmotionsoftware.com/cold-open/#cowriting-tailscale) first: they share their Mac in Tailscale, and you accept with your own account.
2. In Backlot, open Breakdown, choose **Script > Watch for changes…** and paste the invite. If you paste something else, such as an editing invite, a Backlot project invite or a Tailscale link, Backlot says what it is and what to do with it. The writer hosting the session can see which scenes are scheduled and which are on a day with an issued call sheet.
3. When the writer pauses, Backlot lists what an import would change: new, missing, moved, renumbered or retitled scenes, text edits, length changes as small as 1/8 page, cast, and breakdown tags. Each change names its shoot days and whether a call sheet has been issued.
4. Choose **Review changes** to check a copy of the script as it stood when you clicked. You decide which changes to import. The writer can keep working.

Backlot cannot edit the writer’s script. If the writer stops sharing, you can still review the last copy Backlot received, unless part of it was missing.

If Breakdown says that part of the live script hasn’t arrived, an edit is still on its way from a writer’s Mac. **Review changes** turns back on when it arrives. If it doesn’t, ask the writers to check that they’re connected in Cold Open.

### Save a live draft for review

In **Breakdown**, choose **Script > Watch for changes…** and paste the read-only invite from Cold Open. Once the link connects, ask your agent to run `script_live_snapshot`. It saves an FDX file in the project's `live-script` folder. If you edited an earlier copy, Backlot keeps your edits and saves the current draft separately. Pass the returned `path` to `breakdown_import` as `scriptPath`. Review the scene changes before you apply the import. Saving a snapshot does not change the script or board.

## Video walkthrough

[Import a tagged script](videos/import-tagged-script.mp4) · [Captions](videos/import-tagged-script.srt). See [video notes and draft narration](videos/index.md).
