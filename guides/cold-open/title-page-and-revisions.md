# Title page, revisions, and locked scene numbers

Use Edit > Track Changes to review wording with a co-writer. Use the Production menu to mark a revision set or lock scene numbers for a shoot.

![Revisions dialog with a new revision set](images/cmd-revisions.newSet.png)

## Title page

File > Title Page… opens the title page editor: Title, Credit ("written by" wording), Author(s), Source, Draft date, Contact, and Copyright and notes.

1. Fill in the fields you want.
2. Choose Save.

The title sits centered a third of the way down the page, the contact block prints at the bottom left and the draft date at the bottom right. The title page prints with the script when "Print the title page" is checked in Settings > Printing.

## Track changes

1. Choose **Edit > Track Changes**. Check your name. This is also the name other writers see when you co-write.
2. Turn on **Track changes** for the script. New insertions, replacements, deletions and paragraph breaks appear in the panel. A run of typing usually counts as one change. A moved scene or section also counts as one change, and rejecting the move puts it back with any edits made inside it since. Each writer has a color.
3. Use **Previous** and **Next** to move through the script, or click marked words with the panel open. **Go to change** takes you to the passage. The panel shows the deleted wording so it stays off the printed page.
4. **Accept** keeps the new wording. **Reject** restores the earlier wording, including its formatting. **Accept all…** and **Reject all…** ask before applying the whole batch. Press `⌘Z` to undo a decision.
5. Turn off **Show changes on page** to read a clean page while continuing to track. Turn off **Track changes** to stop recording edits. Pending changes stay available from the status bar.

If another edit overlaps a proposal, review the newer one first. Cold Open disables Reject where it can no longer identify the passage. If two writers replaced overlapping parts of a sentence while disconnected, you may need to edit the sentence by hand. Accept clears that mark and keeps the current text.

Choose **File > Save As…** and keep a Cold Open file (`.screenplay`) to reopen or share the review. FDX, Fountain and PDF exports carry the current script wording. Track Changes records text edits. If [Revision Mode](#revisions) is also on, it marks edits for production, including wording restored with Reject.

## Number scenes

Script > Number Scenes numbers scenes 1, 2, 3. Template choice controls the style: multi-camera sitcom numbers with letters (A, B, C). Script > Remove Scene Numbers takes them off.

Locked numbers keep their value even when earlier scenes change length; A-numbers (8A) appear when scenes are inserted without renumbering the whole draft.

## Revisions

Use the Production menu for revisions:

1. Choose Production > Revision Mode to start marking changes.
2. Choose Production > Current Revision… to see and clear the current set. A first set defaults to Blue dated today.
3. Choose Production > New Revision Set… to open a new color. Colors follow the standard order: White, Blue, Pink, Yellow, Green, Goldenrod, Buff, Salmon, Cherry, Second Blue, Second Pink, Second Yellow, Second Green, Second Goldenrod, Second Buff, Second Salmon, Second Cherry.
4. A mark character (an asterisk by default) can label the set. Set its Name, Date and Mark before Create revision set.
5. Each revised line gets the set's mark in the right margin, on the same lines in Write, Print Preview and the PDF. In Write, new marks appear when you pause typing. Revised pages can print in their revision color (Settings > Printing).
6. Choose Production > Clear Revision Marks… when the marking pass ends. Show Revision Marks toggles display.

## Locks and omissions

Also in the Production menu:

- Lock Pages freezes page breaks so a locked page never reflows, and Unlock Pages turns locks off. Unlock Pages asks first, because it renumbers the pages in order and Undo can't bring the locks back. Locked numbers such as 12A keep the script stable across rewrites.
- Lock Scene Numbers protects the published numbers. If you delete a numbered scene, an OMITTED heading keeps its number. If you delete only the text and leave the empty heading, the heading keeps the number for the scene you write there.
- Omit Scene replaces a scene with OMITTED and keeps its text. The scene is gray in the scene lists and has no length. The Locations report and Statistics leave it out. Restore Omitted Scene brings it back.

## Co-writing conflicts

Two dialogs under Production help when two writers edit the same script at once:

1. Production > Scene Number Conflicts… reviews scenes that ended up with the same number, and reports when every number is already unique.
2. Production > Scene Move Conflicts… lets you compare two versions of a scene after simultaneous moves, with the lines that differ marked. Keep one copy or both. It also lists text left behind when the other writer moved or omitted the scene. What you type in a scene while someone moves it normally goes along with the scene. If the exact spot is gone (for example, the other writer also deleted the word before it), or the other writer omitted the scene, your words stay where the scene was. You get a notice and can cut and paste them. Cold Open never deletes your words.

If you both move the same scene, Cold Open keeps one copy when it can verify that the two versions match. Otherwise you can compare them in Scene Move Conflicts. If you quit while offline, reopen the saved Cold Open file on the Mac where you made the edits. Each draft keeps a record of your cuts, formatting and line types so those edits can follow a scene when you reconnect. Only the Cold Open profile that saved the draft can use that record.

When two writers edit scene numbers at once, Cold Open keeps the numbers unique and in order, and tells you which scene moved where.

## Draft history

File > Draft History… (`⌘⇧H`) lists the versions of this script kept on your Mac. Cold Open keeps one a minute while a saved Cold Open file is changing, unless you turn that off in Settings > Saving & History. To keep a version under a name, type the name at the top and choose Save version.

Choose a version to see what has changed since then: the scenes that differ, then each changed line with added and removed words marked. Choose a line to go to it in the script. Full text shows the whole version.

- **Compare with current** opens the version beside the current draft in Compare Drafts, in two columns.
- **Compare saved versions…** appears when you select an older version. Choose a later version from the menu. Both drafts stay as you saved them, even if someone is still editing the open script.
- **Open as new draft** opens the version as an unsaved script in its own window, with its notes, beats, tags and locks. The script you have open stays as it is.
- **Restore…** puts the whole version, or one scene of it, back into the open script. Your current draft is kept in the history first, and Undo reverses the restore.
- **Remove…**, in the menu at the end of a version's row, deletes that version.

When you export a PDF, Final Draft, Fountain or Movie Magic file, a watermarked PDF or sides, the version it came from is kept and lists the file name, so you can find the draft someone else is reading. This follows the same setting as automatic versions, and works for saved Cold Open files (`.screenplay`).

Draft History holds up to 64 versions and 128 MiB for each script. Each version can be up to 32 MiB, including pictures. When it is full, the oldest automatic versions go first, and the last 10 exported versions after those. Up to 20 named versions are never cleared to make room. The history is separate from the screenplay file and from crash recovery.

A Cold Open file keeps its link to Draft History across restarts. Final Draft and Fountain files cannot hold one.

## Compare a writer’s edits

1. In **File > Draft History…**, select the earlier version and choose **Compare with current** or **Compare saved versions…**. To compare a file on disk with your open script, use **Tools > Compare Drafts…**.
2. In **Tracked edits**, choose a writer or set **From** and **Through**. Each date includes the whole day in your local time. The filter uses the day Track Changes recorded the edit. The dates beside the draft names show when you saved each version.
3. Each entry shows which draft had the pending edit. Check **Include edits in both drafts** to see edits that stayed the same. When you compare with the open script, **Go to edit** jumps to the passage and selects the change in the Track Changes panel.

When a scene move is marked **Suggested via AI Apps**, the writer shown approved the move.

If an edit appears only in the earlier draft, someone may have accepted it, rejected it or changed it again. Check **Inline** or **Side by side** to see which words made it into the later draft. These views include untracked changes, which don’t record an author.

FDX and Fountain files don’t store Track Changes. When you choose one as the earlier draft, **Tracked edits** lists the open script’s pending edits. Some may predate that file.
