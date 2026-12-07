# Handoff to Backlot

Backlot is MindInMotion's separate scheduling and production app for breakdowns, schedules, budgets and call sheets. Link a Backlot project only if you are syncing this script with production. Cold Open sends it the script, its breakdown tags, and the scene identity needed for revisions to line up.

## Find and link your Backlot project

Every Backlot project lives in its own folder on disk and contains a `project.json` file alongside its breakdown and schedule data. Choose that `project.json` file to link the project in Cold Open.

You can link a project in any of these places:

- In the **Production changes** panel: choose **Choose Backlot project…** and select the project's `project.json`.
- In **Settings > AI > Production data**: choose **Choose…** and select `project.json` so the AI assistant can also answer read-only production questions.
- In **File > Review Draft in Backlot…**: choose **Choose open Backlot project…** when sending a draft. Cold Open remembers the linked project and reconnects automatically the next time you open the handoff dialog.

## Send the script

File > Review Draft in Backlot… opens the handoff dialog:

![Backlot handoff dialog](images/cmd-backlot.handoff.png)

1. Open the project in Backlot first. If you already linked it, Cold Open reconnects automatically (or offers **Reconnect** after you open Backlot). Otherwise, choose **Choose open Backlot project…** and select that project's `project.json`.
2. Choose **Cast updates**: add script cast and keep existing cast, leave cast assignments unchanged, or synchronize script cast including removals.
3. Keep or edit the **Revision label** (required).
4. Choose **Preview captured draft** to see what will change.
5. Review the **Checked by Backlot** schedule warnings, scene matches, cast changes and breakdown elements in the dialog. Resolve any unmatched scenes. If you change choices, choose **Review revised choices** right above the apply button.
6. Choose **Apply reviewed import…** and confirm to apply the reviewed draft to Backlot. Then review the schedule in Backlot.

Preview saves a read-only Final Draft snapshot inside the selected Backlot project folder without changing the production project. Earlier snapshots stay on disk so Backlot can keep its import history. Cold Open does not change your schedule, send call sheets, or run AI breakdown automatically. If Backlot's own synopsis automation is turned on, it may run after the import.

Matched scenes keep their identities from the last reviewed import, so a renamed heading stays on the same scene and missing scenes stay active unless you deliberately omit them.

## Watch production changes

View > Show Production changes opens a panel that compares this draft with the last Backlot handoff:

![Production changes panel](images/panel-backlot.productionChanges.png)

- Every scene that has not been sent yet shows as Added.
- Choose **Review in Backlot…** to open the handoff dialog, or **Choose Backlot project…** to link a project without going to Settings.
- When Backlot is open on this Mac (or sharing live in a co-writing session), Cold Open reads live schedule and issued call-sheet status directly from Backlot and marks affected scenes with **Needs Backlot review**.
- During a handoff preview, Cold Open sends the outgoing change summary and Backlot checks those changed scenes against its own schedule board, returning a **Checked by Backlot** list that calls out scheduled scenes and any scenes (including split parts) on a day with an issued call sheet.
- When Backlot is closed, Cold Open reads `project.json` if it uses a format Cold Open knows, or keeps the last flags seen in this session with a timestamp until you reopen the project in Backlot.

## From Backlot's side

Backlot imports `.fdx` files (with tags), Fountain, and the same handoff you produced above. Its user guide in the Backlot repo's docs folder covers that side of the flow.

## Save the master

Keep exporting from the same `.screenplay` file. It is the one format that holds revision colors, tags, locked numbers, script notes, project material and structure points together in one place.

## Video walkthrough

[Tag text and review a Backlot handoff](videos/breakdown-to-backlot.mp4) · [Captions](videos/breakdown-to-backlot.srt). See [video notes and draft narration](videos/index.md).
