# Projects, backups, and sending a copy

![The project change journal](images/history.png)

A Backlot project is one folder: `project.json` with attachments, issued PDFs, the journal and the backups beside it.

## The Home view

![Home, with the next shoot day, what needs attention, pages and money](images/home.png)

Click the Backlot icon at the top of the sidebar. Home shows the next shoot day, anything that needs attention before it, pages shot, money spent and your recent projects. Click a line to go to it.

**Copies and backups** holds Send a copy, Open shared copy, Restore a backup and the sample production.

## Look around in a sample production

Choose **Open the sample** on a new installation, or **Copies and backups > Open the sample production** later. It is a made-up short film on its second day of shooting, with a script, breakdown, board, budget, costs, a day report and a draft call sheet. Each time you open it, Backlot makes a new copy, so change anything you like. Its phone numbers and email addresses are not real.

Each copy has its own folder in **Backlot Samples** in your home folder. If an older sample on the Projects screen offers **Copy to Backlot Samples**, use that button to keep your edits and make the script available for Breakdown, sides and shared copies. The original stays in place.

## Back the right thing up

Back up the entire project folder, not `project.json` alone. Attachments and issued call sheets live beside it.

## Undo and the journal

The History view lists changes, who made them and when, and offers Undo where it is available. You can search the list or filter by one person or one kind of change. Press `⌘Z` outside a text field to undo the latest eligible change. Sent call sheets and reports remain sent; their delivery records and changes they lock cannot be undone. History explains other blocked actions, including gaps in the journal.

1. Undo and redo add new entries rather than rewriting existing ones, so the journal is a complete record.
2. If an undo would overwrite a later edit, Backlot blocks it and names the conflicting entry.

## Backups and restores

1. Backlot writes a backup once a day, and before risky operations such as restoring, renumbering and sorting the board.
2. The thirty newest backups of each kind are kept, so a run of sorts or imports cannot push out the daily backups.
3. Restore one from the Home view: **Copies and backups > Restore a backup…**. The restore is recorded in the journal and is undoable like any other change.

Posted costs stay when you restore a backup. If you moved a budget line to another account after the backup and then posted a cost to it, the line stays in the new account with its cost. The line’s estimate and any final cost set by hand go back to what was in the backup. If the backup had no final cost, the line has none after the restore.

Backlot asks you to confirm before it sorts, renumbers or re-imports a draft.

## Send a project

1. File > Send a Copy, or **Copies and backups > Send a copy…** on the Home view.
2. Backlot saves one `.backlot` file holding the project, its history, attachments, saved call sheets and reports, then offers Mail, Messages or AirDrop.
3. The other person opens the `.backlot` file with Backlot.

When they send it back and you double-click it, Backlot recognizes the project and offers to replace your copy. Your own copy is saved first, as a `.backlot` file in the project's backups folder; files you keep in the project folder stay where they are. If you were sharing the project, sharing is off afterwards. Turn it on again in Share.

To work in one project together instead of passing copies, see [Sharing a project](sharing.md).

Backlot cannot combine two sets of edits. While the other person has the project, leave your copy alone. If both copies changed, Backlot says so before replacing. Replacing keeps only theirs, and you can go back to the saved backup whenever you want. To keep both side by side, choose Open as Separate Project.

## Review a crew message

Open the project in Backlot on the host Mac before connecting an agent. If the agent opened the project first, disconnect the agent and reopen the project in Backlot. Only that window can approve call sheets, reminders, texts or day reports. Guests can’t see approval requests.

Click the badge by **Share** to open **Approvals**. Check the sending account, note, attachments, sides, recipients and anyone skipped. Look for warnings about a sheet that no longer matches the board, someone missing from the sheet or contact details an agent changed.

**Approve and Send** asks for confirmation. You still send texts yourself in Messages. **Decline** cancels the request and lets you say why.

If the sheet, an address or the sending account changes, Backlot blocks the request. Ask the agent to prepare a new one. Unanswered requests expire after 24 hours.
