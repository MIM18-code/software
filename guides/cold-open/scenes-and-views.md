# Scenes, the navigator, and views

The left sidebar lists your scenes and your characters. Six more views let you work on the same script.

## The scene navigator

View > Left Sidebar > Scenes toggles it; View > Toggle Left Sidebar (`⌘⌥S`) hides and shows the whole sidebar. In a blank new script, the sidebar lists your recent scripts. The Scenes and Characters tabs appear when you start writing.

The list shows every scene with its number, its length in page eighths, and totals ("6 scenes · 2 1/8 pp"). Click a scene to go to it. Start typing, or press Return on a scene, to write in the script.

- Reorder by dragging, or click a scene and press `⌥↑` or `⌥↓`.
- Right-click a scene to move it, rewrite it in a new window, omit it or restore it. **⋯** at the bottom of the list has the same choices for the current scene.
- View > Previous Scene (`⌘⌥Up`) and Next Scene (`⌘⌥Down`) walk scene to scene.
- Edit > Select Current Scene (`⌘⇧A`) selects the whole current scene.
- Script > Go to Scene… (`⌘⇧J`) opens the same list as a picker.
- View > Go to Page… (`⌘⌥G`) jumps to a page; locked page numbers such as 12A work.
- View > Back to Previous Location (`⌘⌥Left`) and Forward to Next Location (`⌘⌥Right`) retrace your cursor's path while the script is open, skipping deleted positions.

## The Characters panel

![The Characters panel beside the script](images/panel-characters.png)

Choose **Characters** at the top of the left sidebar, or View > Left Sidebar > Characters. Each row shows a character's name, number of speeches and number of scenes, counted as in [Reports](reports.md). Sort by speeches, by entrance (who appears first in the script) or by name. Characters who are introduced in action but never speak come last.

- Click a character to go to their next speech after the cursor. Shift-click goes to the previous one. After the last speech it starts again from the first. While the cursor is in one of their speeches, the row shows which one, such as "12 of 92".
- From the keyboard, `↑` and `↓` move between characters, Return goes to the next speech and Shift+Return to the previous one.
- Script > Next Speech by This Character (`⌘⌥⇧Down`) and Previous Speech by This Character (`⌘⌥⇧Up`) do the same from the page. They use the character chosen in the panel. With the panel closed or nobody chosen, they use whoever speaks at the cursor.
- Select the box beside a name, or press Space, to tint that character's lines on the page. You can highlight several characters at once. **Clear highlights** removes them all. Highlights last until you close the script. They are not saved, printed or exported.
- Right-click a character, or use the **⋯** button, for **Rename…**, **Other names…**, **Scenes…**, **Edit dialogue…** and **Export sides…**.

### One character, two names

Action may introduce DANA REYES while the cues say DANA. When two names look like one person, the panel asks. **Same person** counts them together in the panel, the planning views, Reports and Table Read. **Different people** ends the question. Cold Open never joins names by itself.

To join any two names, choose **Other names…**, pick the other name and click **Same person**. A name that only stands in the action can be typed. **Separate** takes a name back out. The script's text never changes, and Undo works on both.

### Characters without a line

**Scenes…** lists every scene for one character. Scenes where they speak are checked and fixed. "Named in action" means the action mentions them but nobody has said whether they are there: check the scene to confirm it, or click it twice to rule it out. "No lines" marks the scenes you confirmed.

**Add to scene 12** and **Remove from scene 12** in the same menu do this for the scene at the cursor, shown by its number. When the action names the character, the choices are **Confirm in scene 12** and **Not in scene 12**. For someone the panel does not list yet, such as a dog or a crowd, type the name in the filter and choose **Add … to scene 12**.

Confirmed scenes count on the cards, in the outline, on the Story Map, in Reports and in editable sides.

## Rewrite a scene on a blank page

On the Mac, click in a scene, open **⋯** at the bottom of the Scenes panel and choose **Rewrite Scene in New Window**. You can also choose **Script > Rewrite Scene in New Window**.

The new window opens on an empty Action line under the scene heading. The number, page layout and character suggestions come from your script. You can edit the heading and use Return, Tab and the usual element shortcuts. Keep the rewrite to one scene. The original stays in place while you write.

Choose **Review rewrite…** when you're ready.

- **Whole scene** replaces the scene through its last line. The next heading, section or act break stays in place.
- **Opening only** lets you choose the first original line to keep. Check where the new text meets the old, then choose **Replace opening**. A character cue, its parentheticals and dialogue stay together, as do both halves of dual dialogue.

If you end on an action paragraph or complete speech that appears exactly once in the original, Cold Open suggests keeping the lines that follow. You can change the choice before applying. For example, if you like the last exchange, choose the first speaker in that exchange under **Keep the original from**. You don't have to retype it.

The cursor lands at the end of your new text. One Undo (`⌘Z`) in the script restores the original. For a saved Cold Open file (`.screenplay`) with automatic [Draft History](title-page-and-revisions.md#draft-history) on, Cold Open also keeps the previous draft there.

The scene keeps its number, synopsis and standalone notes. Tags and inline notes on words you replace go with those words. Notes pinned to deleted text may need to be [reattached](script-notes.md#when-a-passage-is-deleted).

**Save Rewrite** (`⌘S`) saves a separate file. Close the rewrite without applying it to leave the original unchanged. You can keep editing other scenes while the rewrite is open. If the original scene changes, nothing is replaced until you check it. Review Rewrite shows the current scene with the changed lines marked so you can decide whether to replace it. If you close the original script, the rewrite stays open so you can copy or save it separately.

## Scene operations

Script > Duplicate, Move, Split or Merge Scene… opens the Edit Scene dialog with a preview before it touches anything:

1. Choose the scene.
2. Choose the action: duplicate after this scene, move before another scene, split at the cursor, or merge into the previous scene.
3. For duplicate, choose whether attached notes, replies and alternate lines come along to the new scene.
4. Choose the action button (Duplicate scene, Move scene, Split scene, or Merge scenes). Each operation is one Undo.

Numbered or page-locked drafts are refused. Split needs the cursor placed in the script first.

To start a new scene right from the script page, highlight text inside a scene and click **New scene here** in the margin beside it (or choose Script > New Scene at Selection). In a narrow margin the button is a plus sign. Cold Open inserts a blank scene heading right before the selection with your cursor ready to type, keeping your words and attached notes intact. One Undo restores the original scene.

## The views

Choose a view in the middle of the title bar. In a narrow window, choose **Plan** to see the planning views. Cold Open starts in Write. For loose ideas, see [Brainstorm](script-notes.md#brainstorm).

| View | Shortcut | What it shows |
| --- | --- | --- |
| Write | `⌃⌘1` | The page. |
| Cards | `⌃⌘2` | One card per scene with cast, page position, a preview of the scene's opening when it has no synopsis, and optional AI summaries, in small, medium or large. |
| Outline | `⌃⌘3` | One line per scene: heading, synopsis or opening words, who is in it and its length, under collapsible sections. |
| Story Map | `⌃⌘4` | Timeline of scenes by page length, with target structure points and a chart of where each character appears. |
| Beats | `⌃⌘5` | Ideas that are not scenes yet, as cards on a board or as a list. `⌃⌘6` opens the board. |
| Brainstorm | `⌃⌘7` | A new note ready to type or dictate, with your open notes under it. |
| Storyboard | `⌃⌘8` | Sketches, pictures and shot descriptions in script order. |

![Cards view](images/view-cards.png)

Cards and Outline open on the scene your cursor is in, marked with a thin line at its edge. If the cursor is still in that scene the next time you open them, they stay where you left them. Until you close the script, Outline also remembers which sections are collapsed, and Story Map and Beats keep their zoom and position.

In Cards and Outline, the arrow keys go from scene to scene. Drag a scene to move it, or press `⌥` with an arrow key.

In Outline, **Add section** puts a new section before the scene your cursor is in. If a section already starts there, or you’re in the last scene of an outline with sections, it goes at the end.

In Cards and Outline, scenes without a synopsis show their opening in gray until you type one: the action, or the first lines of dialogue when a scene has no action. To color a scene, point at it or move the keyboard focus to it and use the circle beside its heading. When an AI provider is ready in Settings > AI, each card offers **Summarize** (or **⋯ > Rewrite synopsis** once a synopsis exists), and the bar above the cards offers **Summarize all cards** to fill cards without a synopsis while keeping any synopsis you already wrote. Every synopsis is one Undo step.

## Move several scenes and check act lengths

1. In **Outline > Plan scenes**, set a page target for each act you want to track. Each top-level section counts as an act. On a TV script, **New Act** starts an act and **End of Act** closes it. Moving a scene leaves New Act and End of Act lines in place. Enter a whole number, a fraction like 24 3/8, or a decimal like 24.375. The up and down arrows adjust the target by 1/8 page. The targets stay in this window until you close the script.
2. Check the scenes to move, even if they’re in different acts. Shift-click or press Shift+Space to select a visible range. Collapsing a section keeps its checked scenes selected.
3. Pick the destination section. Choose the scene to insert before, or the end of the section. If that spot falls inside a sequence, the menu names the sequence.
4. Compare the current and projected lengths above the outline. Cold Open uses your print settings and adds up scene lengths rounded to eighths of a page. The sum can differ from the printed page count.
5. Click **Move scenes**. The scenes stay in script order and remain checked. One Undo puts them back. Choose **Clear selection** before you start another group.

A scene ends at the next scene heading or section. An act’s page count includes printed action before its first scene. Moving a scene leaves that action in place.

Omitted scenes stay in place. You can preview a move in a read-only, numbered or locked script. To apply it, use an editable draft without scene numbers or production locks.

## Plan beside the script

In Cards, Outline, Beats or Storyboard, click **Beside script**. You can also choose **View > Show Cards Beside Script** while writing. The plan opens on the right. Drag its left edge to resize it.

Choose a different plan above the cards, or use the expand button to return to the full view. In Cards and Outline, the highlighted scene follows the cursor. Double-click a card heading or press Return on a card to go to that scene without closing the plan. Changes on both sides share one Undo history.

## Storyboard

1. Put the cursor in a scene, open **Storyboard** and click **New shot**. Pick the framing and write what the camera sees.
2. Choose **Draw** to sketch the shot. **Undo stroke** takes back the last stroke. **Use drawing** saves the picture. You can also choose **Add picture…**, or drag a file onto the shot, to use a JPEG, PNG or WebP picture up to 20 MB. Cold Open keeps a smaller copy with the script. Everyone you co-write with can see it.
3. Use the arrows to move the shot within its scene. Choose another scene below the picture to move the shot there. If you cut a scene, its pictures stay at the end under **Scene removed** until you reassign them or bring back the scene.
4. Choose **Export storyboard PDF…** for a separate document you can print. A regular script PDF leaves out the storyboard.

Save the script in Cold Open format (`.screenplay`) to keep the board. FDX and Fountain leave it out. A board can hold 16 MiB of pictures. Before adding one, Cold Open also checks that the complete draft will fit the 32 MiB limit for Draft History and project search. If a picture would cross either limit, you can remove a picture or use a smaller one.

On Mac, the storyboard PDF uses system fonts for characters outside the standard PDF font. For production, use [Copy script invite for Backlot](backlot.md#watch-for-changes-as-you-write) to share the script without the pictures.

## Story Map and structure points

![Story Map view](images/view-storyMap.png)

A structure point marks where a beat should land, for example "end of act one". Add one with Add point, or start from a preset (Three-act, Beat sheet). Pin a structure point to a scene to see how many pages early or late it lands relative to your target.

### Characters by scene

Under the scenes, each character has a row with a mark for every scene they are in. A tall mark means they speak there; a thin one means they are in the scene without a line. Rows start with whoever speaks most, and **Show all** adds the rest.

Pages counts the pages of the scenes they are in. Gap is the longest run of pages between two scenes where they speak. A narrow window shows only Gap. Point at a mark to see the scene and the number of speeches, and click it to go there. From the keyboard, Tab to the chart, move between marks with the arrow keys and press Return.

### What a file leaves out

Final Draft files cannot store sections, structure points, beats, or synopses that do not sit right under a scene heading. They keep characters without a line as Final Draft's non-speaking characters. Joined names and who you ruled out of a scene are kept too, for Cold Open and Backlot; Final Draft doesn't show them. Fountain files cannot store structure points, beats, joined names or silent appearances. When your script holds any of these, the planning views show one line saying so. Use Save as… to keep them in a Cold Open file (`.screenplay`), or close the line for as long as the script is open. Saving still warns you.

## Beats

Double-click the board or choose **New beat**, then type a title. Adding a beat never inserts a hidden scene; you move text into a scene yourself when you are ready.

Switch between **Board** and **List** at the top. Cold Open remembers your choice. On the board, drag a card anywhere (the board scrolls when you reach its edge), or focus the dots at its top left and press an arrow key; `⇧` moves it farther. Give a beat a lane, such as a storyline, and link it to a scene. Zoom sits at 50 to 125 percent. Moving a card never moves screenplay text, and removing one takes a single Undo to bring back.

When a beat is linked to a scene that has no synopsis, **Use as synopsis** writes the beat's text there. The beat stays. A beat made from a Brainstorm note has a small note button that goes back to it.
