# Stripboard

![Scenes and day breaks on the stripboard](images/stripboard.png)

The stripboard is the shooting order: scenes as strips, arranged into days. (`⌘2`)

## Reading the board

Strips show their scene number, INT or EXT, set, time of day, cast, location and page eighths. Backlot colors strips by interior or exterior and day or night, using standard paper stripboard colors: INT day, EXT day, INT night, EXT night, with purple for dusk and dawn. The Board menu says what each color means.

To change those colors, choose Strip colors in the Board menu and pick from the strip stock list. The colors are saved with the project, and the printed stripboard and cut strips use them too. Any set given its own color in the scene inspector keeps that color.

Page lengths are in eighths. A day break ends the day above it and shows that day's date, scenes, call times, cast and pages. When more cast are called than fit on the row, it ends with a count such as +3. Point at the count, or open the strip, to see everyone.

Comfortable shows each strip with its synopsis on a second line. Compact puts everything on one line, so two or three shoot days fit on the screen. Backlot remembers your choice on this Mac.

## Find a day

Type a day number or a date in the Day field above the board and press Enter. `3/20`, `Mar 20` and `2027-03-20` all work. If nothing shoots on that date, Backlot takes you to the next shoot day and says so. Previous and Next step one day at a time, and so do `[` and `]`.

## Find a strip

Press `⌘F`, or click the search field above the board, and type a scene number, set, cast name, location or words from the synopsis. Matching strips stay bright and the rest fade. Enter goes to the next match, `⇧Enter` goes to the previous match, and Esc clears the search while keeping you on that strip.

Several words narrow the search: `church night ext` finds the night exteriors at the church. `12` finds scenes 12 and 12A but not 112, and `#5` finds everything cast member 5 is in. Matches that are not on the board are counted as unscheduled.

## Unscheduled scenes

Scenes that are not on the board wait in the panel on the left. The Unscheduled button shows how many there are and opens or closes the panel. Drag a scene from the panel to the board, or drag a strip onto the panel or the button to take it off the board.

## Arrange the board

1. Drag strips into shooting order, or select several and move them together.
2. Point at a strip and choose End day to close the day after it. Day break at the top of the view does the same after the selected strip, or at the end of the board when nothing is selected.
3. Choose Banner to add a non-scene row, such as a meal or a company move. Its color and Remove banner are in the Banner menu on the row.
4. `↑` and `↓` go from row to row. `⌥↑` and `⌥↓` move the focused strip, banner or day break.
5. Enter opens the scene inspector; Esc closes it. Press Enter again to move into the inspector, and press Esc from there to return to the strip.
6. Pressing Enter on an unscheduled scene adds it to the end of the board and moves to the next one, so you can schedule a run of scenes with Enter alone.

To name a day, click Add a label on its day break and type a name, or choose Add a label in its Day menu. When space is tight on the board, a warning replaces the label. Click the day break to read the label in the day's panel.

Backlot warns when a cast member is double-booked across units. The day break shows the conflict or conflict count, and the day's panel lists each one.

## Move a whole day

1. Click a day break to select its day. `⌘`-click adds another day, and `⇧`-click selects every day between.
2. Drag any row of the day to its new place. It lands between days, never in the middle of one.
3. Or press `⌥↑` or `⌥↓` on the day break, or choose Move day in the panel on the right.

The panel also shows the day's cast, call times, locations, sets and conflicts. The whole move is one undo.

To keep the order and change the dates instead, choose Change dates from here in the same panel. It moves the day and every day after it earlier or later by a number of working days.

## Estimated time

In the scene inspector, enter how long a scene should take to shoot under Est. time: `90`, `1:30` or `1h 30m`. Once one scene has an estimate, the board shows a column for it, and each day break totals that day. A plus after a day's total means some of its scenes have no estimate yet.

A scene shot over several days splits its estimate across those days by page count. To give one day its own estimate, open that day under On the board in the inspector and fill in Est. time on this day. A pickup has no estimate until you give it one there.

Splitting a scene divides its estimate between the two parts by page count. A day with its own estimate keeps the share for its remaining pages, and a pickup's estimate stays as it is. If the scene has no estimate, the new part has none either and each day keeps its own.

Backlot measures a day from its call to its estimated wrap in Day details, or 12 hours if those are blank. When the scene estimates add up to more, the day break shows how far over they run. It is only a note, and Backlot does not block or move anything.

The one-line schedule and the shooting schedule print the estimates once a scene has one.

## Sort board

Sort board groups scenes by location, set and time of day against a page target. Review the result before accepting: location availability, company moves and night shoots matter, so treat the sort as a starting draft, not a schedule. Backlot asks you to confirm the sort before applying it.

## Boards and units

The Board menu at the top of the view shows the active board and lets you switch, add, rename or delete boards. Sheets, schedule, DOOD and call sheets all read the active board. The shoot start, the work week, days off, Sort board, Strip colors and Import schedule are in the same menu.

Unit, call times, meals and company moves for one day are in the Day menu on its day break. Click the date on a day break to pin that day to a date. In Day details, type a time as `7:00 AM` or `19:00`. Where the location changes between two scenes, the Day menu offers to add a company move banner unless one for that move is already there.

## Video walkthrough

[Build a shooting schedule](videos/building-a-schedule.mp4) · [Captions](videos/building-a-schedule.srt). See [video notes and draft narration](videos/index.md).
