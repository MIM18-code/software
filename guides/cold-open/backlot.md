# Handoff to Backlot

Backlot is MindInMotion's separate scheduling and production app for breakdowns, schedules, budgets and call sheets. Link a Backlot project only if you are syncing this script with production. Cold Open sends it the script, its breakdown tags, and the scene identity needed for revisions to line up.

## Find and link your Backlot project

Open your production in Backlot. In Cold Open, open the script you want to send. Choose **File > Review Draft in Backlot…** or open **Production Changes**. When Backlot already has a project open on this Mac, click **Connect to “\<Project\>”** directly (or choose **Choose Backlot project…** / **Choose folder…** to pick a folder on disk).

Cold Open remembers the production for this script on this Mac. **Save As…** carries the link with you. Open **Production Changes** to check the title, change projects or unlink. A new script needs its own selection. Giving **Ask** access to Backlot is a separate choice in **Settings > AI**.

## Send the script

1. Choose **File > Review Draft in Backlot…**. Check the project title. If the production was closed, open it in Backlot and choose **Reconnect** (or click the open project button).
2. Review **Cast updates** and **Revision label**. By default Backlot adds new names and keeps existing cast.
3. Choose **Preview changes**. Cold Open includes the scene lengths and start pages from the printed layout. If you edit the script while reviewing, click **Update preview** to pull in your latest edits without closing the window.
4. Check the highlighted shooting days and call sheets. Match any uncertain scenes. A missing scene stays active by default. For each missing scheduled scene, choose **Keep active** or **Mark omitted**. Choose **Update preview** if prompted.
5. Choose **Update Backlot…** and confirm. You can undo the import in Backlot. With a compatible Backlot open on this Mac, use the button to open an affected day or the shooting schedule.

![An edit to the parking lot scene affects Day 1 in Backlot](images/backlot-preview.png)

Preview uses a temporary Final Draft file on this Mac. Cold Open removes it after Backlot reads it. Closing the preview leaves the project folder untouched. When you approve **Update Backlot**, Cold Open saves a full FDX in the project folder and checks the changes again. Anyone with access to that folder can read the file. Keep earlier copies in place for Backlot’s import history.

Matched scenes keep their identities from the last reviewed import, so a renamed heading stays on the same scene and missing scenes stay active unless you deliberately omit them.

## Watch production changes

View > Right Sidebar > Production Changes opens a panel that compares this draft with the last draft sent to Backlot:

![Production Changes panel](images/panel-backlot.productionChanges.png)

- The first time you connect, the panel counts the scenes in the draft and marks them **Added**. After Backlot accepts a draft, the panel counts only the scenes that changed and shows when you last sent it.
- Choose **Review Draft in Backlot…** to open the review dialog, click **Connect to “\<Project\>”** if Backlot is already open, or use **Choose Backlot project…** to pick a project folder without going to Settings.
- When Backlot is open on this Mac (or sharing live in a co-writing session), Cold Open reads live schedule and issued call-sheet status directly from Backlot and marks affected scenes with **Needs Backlot review**.
- During a handoff preview, Cold Open sends the outgoing change summary and Backlot checks those changed scenes against its own schedule board, returning a list of affected shooting days that calls out scheduled scenes and any scenes (including split parts) on a day with an issued call sheet.
- When Backlot is closed, Cold Open reads `project.json` if it uses a format Cold Open knows, or keeps the last flags seen while Cold Open stays open, with a timestamp, until you reopen the project in Backlot.

## Watch for changes as you write

In **Co-writing**, start sharing and choose the connection. Click **Copy script invite for Backlot** there or under **Follow edits live** in the handoff dialog. In Backlot, open **Breakdown > Script > Watch for changes…** and paste the invite. Choose **Review changes** to check the next draft before applying it.

This invite shares the screenplay, including script notes, breakdown tags, page locks and cast names. It leaves out the storyboard and Brainstorm notes. A regular **Read-only invite** shares the whole draft. To switch an existing production to the smaller feed, stop watching and paste the new invite.

A change to a line of action or dialogue can affect production even when the scene length stays the same. After the first handoff, Cold Open compares the text itself and shows only the current excerpt.

## From Backlot's side

Backlot imports `.fdx` files (with tags), Fountain, and the same handoff you produced above. The [Backlot user guide](https://mindinmotionsoftware.com/guides/backlot/index.html) covers that side.

## Keep one Cold Open file

Keep exporting from the same Cold Open file (`.screenplay`). It is the one format that holds revision colors, tags, locked numbers, notes, cuts, alternate lines, beats and structure points together in one place.

## Video walkthrough

[Tag text and review a Backlot handoff](videos/breakdown-to-backlot.mp4) · [Captions](videos/breakdown-to-backlot.srt). See [video notes and draft narration](videos/index.md).
