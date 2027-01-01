# Writing and formatting

Cold Open types like Final Draft: elements switch automatically as you write, and Return and Tab follow the same flow.

![A script open in Cold Open](images/01-script.png)

## Elements

Every paragraph in a screenplay has an element type. The Format menu and the toolbar list them all:

| Element | Shortcut |
| --- | --- |
| Scene Heading | `⌘1` |
| Action | `⌘2` |
| Character | `⌘3` |
| Parenthetical | `⌘4` |
| Dialogue | `⌘5` |
| Transition | `⌘6` |
| Shot | `⌘7` |
| Cast List | `⌘8` |
| Lyrics | `⌘9` |
| General | `⌘0` |

Other elements have no shortcut and appear under Format > More Elements: New Act, End of Act, Section, Synopsis, Note.

Choose Character (`⌘3`), or press Tab on an empty Action line. Type the character's name, then press Return once to start Dialogue. To start a Parenthetical, type `(` on an empty Dialogue line or press Tab.

Return advances to the next element in screenplay order. You can change what follows each element in Settings > Writing under "What Return starts next". Bold `⌘B`, italic `⌘I` and underline `⌘U` work as usual.

SmartType suggests character names, locations, transitions and times of day while you type. Return accepts a name, a time of day or a transition and starts the next line. After INT., EXT. or a location, Return stays on the line so you can finish the heading. Tab accepts any suggestion and stays on the line. When what you typed is already a complete name, Return keeps it. Use the arrow keys to pick a longer one. You can add or exclude entries per project in Settings > Spelling & SmartType.

## Dual dialogue and acts

- Script > Make Dual Dialogue (`⌘D`) places two speeches side by side.
- Format > More Elements > New Act and Format > More Elements > End of Act mark act breaks. Templates place them on their own pages.

## Templates

File > New from Template… starts a script with a template's layout and act structure:

- Feature screenplay, standard US layout.
- One-hour TV drama, a teaser and five acts.
- Half-hour single-camera comedy, a cold open, three acts and a tag.
- Multi-camera sitcom, double-spaced dialogue and lettered scene numbers.
- Stage play, centered character names and wide dialogue.

### Your own templates

File > Save as Template… saves the open script as a template. Give it a name and choose what to keep:

- Layout and title page only keeps the page layout, element styles, title page and act headings, with an empty line in each act.
- Keep the text too also keeps the script's words. Scenes that had numbers are numbered again from the start.

Both keep your SmartType lists, structure points and scene numbering style. Revisions, locked pages and scene numbers, notes, tags, omitted scenes and Draft History stay with the original script.

Your templates come first in File > New from Template…, under My templates, with Rename and Delete beside each one. Every script you start from a template is separate from the template and from the other scripts made from it.

### Changing a script's layout

To change an existing script's layout, choose Format > Page Layout…. Start from a template or change the page margins and each element's edges, spacing, alignment and style. A page of your script beside the settings updates as you type; click any line to pick its element. The new page count appears below. Nothing changes until you click Apply layout, and one Undo restores the old layout.

## Pasting and cleaning up text

Four paste choices live in the Edit menu:

1. Paste (`⌘V`) preserves screenplay elements and inline formatting when you paste from Final Draft, Fade In, WriterDuet, Arc Studio, Highland, Google Docs, Fountain, or another Cold Open script.
2. Paste and Match Style (`⌘⌥⇧V`) pastes plain text into the current element without splitting or reformatting it.
3. Edit > Paste as Plain Text inserts the clipboard text literally into the current element with no interpretation.
4. Edit > Paste and Clean Up… (`⌘⇧V`) previews screenplay guesses before inserting and never drops lines. For text copied from a PDF, suspected page numbers, headers and footers start unchecked so you check only the lines you want removed, and lowercase continuation lines join only if you turn that option on.

Nothing is discarded without a preview. One Undo restores the original draft.

## A reference script beside yours

File > Open Reference Script… opens another script in the Reference right panel, read-only, to read and copy from while you write. You can also drop an `.fdx`, `.fountain`, `.screenplay`, `.spmd` or `.txt` file on the panel. Jump to a scene from the menu at the top. Copied text pastes into your script with its element types. Cold Open never saves the reference file. Choose another… swaps it, Close puts it away, and the panel's edge drags wider.

## Spelling and grammar

Cold Open checks spelling and grammar as you write. It works offline right away, with no AI or account. Misspellings get a red wavy underline, and grammar mistakes get a green one.

- Right-click an underlined word to pick a correction, ignore it, or choose **Learn Spelling** to add it to your Mac's dictionary. **Ignore All** skips the word in this script only.
- Tools > Check Spelling and Grammar opens the Proofread panel at the first suggestion, and Next Proofreading Suggestion (`⌘;`) steps through the rest. **Change all** fixes a repeated misspelling across the script, and one Undo reverts them all.
- Character names and locations are not marked as misspellings.
- In dialogue, slang and bad grammar are left alone. Only mistakes an audience can't hear are marked, such as *their* for *they're*.
- To look up a word or find a synonym, select it, right-click and choose **Look Up**.

![The Proofread panel](images/panel-proofread.png)

The Proofread panel also lists repeated words, spacing and punctuation mistakes, missing capitals, misspelled character names and script structure problems. Turn any check on or off in Settings > Spelling & SmartType.

For a closer read, use [Check with AI](ai.md#check-with-ai).

## Rhyming dictionary

Tools > Find Rhymes for Word (or the Rhymes right panel) searches an offline rhyming dictionary built into the app. Nothing goes to the network.

- Opening the panel looks up the word under your cursor, or the last word of a selected phrase.
- Results group perfect rhymes by syllable count, followed by last-syllable rhymes and near rhymes.
- Rare words, names and places stay hidden until you check Include rare words.
- Click a word to copy it; press Return on a word, or click `↵`, to insert it at your cursor.

## Finding things

- Edit > Find… (`⌘F`), Find Next (`⌘G`), Find Previous (`⌘⇧G`).
- Edit > Find and Replace… (`⌘⌥F`) shows the changes before it applies them.
- Straight and curly quotes and apostrophes match each other.
- Edit > Search Across Scripts… searches the saved versions of up to 30 scripts you choose. It looks nothing up with AI and indexes nothing outside the dialog.

## Renaming characters

Script > Rename Character… lists every character with its speech count and the names that appear in action lines. Choose one, type the new name, and every cue and capitalized or title-case mention changes. Characters who only appear in action lines are also listed so you can rename them too. A mention that has the new name already stays as it is: when DANA becomes Dana Reyes, a Dana Reyes in the script does not change. When she becomes Rose Reyes, a Dana Reyes becomes Rose Reyes too. A longer name that has its own cues is someone else: COP #2 stays COP #2 when COP becomes Ray. A character's [other names](scenes-and-views.md) and silent appearances follow the rename. Omitted scenes keep the old name, so rename it again if you restore one.

## Document tabs and focus

- File > New Document Tab (`⌘T`) opens another script in a tab; `⌃Tab` and `⌃⇧Tab` move between them. Each tab keeps its own save state and undo history.
- View > Focus Mode (`⌘⇧F`) hides both sidebars; Escape brings them back.
- View > Typewriter Mode keeps the line you type near the center of the window.
- Click a gold marker in the script to read or edit an inline note. Moving the cursor away folds the note so the lines wrap as they will in print. Continuous view leaves notes open.
- View > Zoom > Zoom In (`⌘=`), Zoom Out (`⌘-`), Actual Size (`⌘⌥0`), Fit Width. These work in Write, and the line you're on stays where it is. A fixed zoom percentage stays the same when a sidebar opens. Fit Width trims the empty margins first. If the text still needs more room, you can scroll sideways.
