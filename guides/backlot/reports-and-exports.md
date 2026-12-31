# Reports and exports

The Reports view previews and saves production reports in standard printed layouts.

![Reports list](images/reports.png)

## The reports

Budget topsheet and detail, selected accounts, cost report, budget comparison, stripboard, one-line schedule, shooting schedule, breakdown sheets, element list, department list, day out of days, cast list, crew list, location list, shot list, production calendar, cash flow by week, deal memos, editor log, purchase orders, and petty cash reconciliation.

Select a report to preview its printed layout before saving anything. The preview is what prints. Type in **Search reports** to find one by name or by what it holds.

### Print a department budget

In **Reports**, choose **Selected accounts**. Search by account number or name, then check each account you want. New searches keep the accounts you already checked.

The preview shows line descriptions, quantities, rates, estimated amounts and a subtotal before fringes and contingency. Formula lines show the amount only. The report leaves out actuals, notes, formulas and production totals. Check the line descriptions for anything private before you click **Save PDF**.

### Print cost groups

Use **Reports > Cost groups** to print lines that belong together across departments. [Set up the groups in Budget](budget-and-costs.md#estimate-a-second-unit) first. Check the groups, review the preview and choose **Save PDF**.

The PDF lists a total for each group and then the lines by account. When you select several groups, each line shows which of those groups include it. If two groups share a truck, the combined subtotal counts it once. The estimate includes line descriptions, quantities, rates and estimated amounts before fringes and contingency. Formula lines show the amount only. The PDF leaves out actuals, formulas, notes, unselected lines and the budget grand total.

### Breakdown sheets

One page per scene: set, page count, cast, and everything tagged in the breakdown, boxed by category. Under **Print**, choose the whole script, one shoot day or one scene. **Strip colors** tints the heading of each sheet to match its strip on the board.

### Department list

What each department needs ready, and when. Choose one department, such as Props or Vehicles, or print every department starting on its own page. **By shoot day** follows the board and shows when each item works next, or marks its last day. **By scene** follows the script. Unscheduled scenes appear at the end.

## Export production book

Export production book writes every report into one dated folder. Purchase orders, petty cash envelopes, deal memos, call sheets and day reports each get their own file, named by vendor, holder, character or day. Keep it for your records, or give it to a producer or bond company.

## Interchange exports

In **Search reports**, type `Movie Magic` and press Return. Choose **Save** next to **Scheduling export**. The `.sex` file contains the scene lengths, cast and elements. Import it as a script in Movie Magic Scheduling. You still need to build the board there.

Type `payroll` to find the timecard CSV or `Gorilla` for workbooks. Choose **Show all files** to return to the full list.

| Export | Format |
| --- | --- |
| Budget for Gorilla | Excel workbook (.xlsx) that Gorilla's budget import opens |
| Stripboard and day out of days | Excel workbooks (.xlsx) |
| Budget and schedule | XML |
| Breakdown for Movie Magic Scheduling | Scheduling export (.sex) |
| Ledger and payroll | Transactions CSV and timecard CSV (hours from each day report's [crew in and out](day-reports.md#crew-in-and-out)) |

**Movie Magic does not open the XML files.** Movie Magic Budgeting can save a budget as XML but cannot open one, and Movie Magic Scheduling opens its own files and imports scripts. Use the XML when another program or person asks for the figures in that format. Backlot can also read its own schedule XML back in. To get a breakdown into Movie Magic Scheduling, use the [scheduling export](how-do-i.md#get-a-breakdown-into-movie-magic-scheduling).

The transactions CSV starts with vendor, account, line, and the amount and tax in dollars. Credits are negative. Record IDs and amounts in cents come last, for other software.

The Gorilla and XML exports need a separate budget tool that does not come with Backlot. In a standard install their buttons are disabled; see [Gorilla or XML export is disabled](troubleshooting.md#gorilla-or-xml-export-is-disabled). The scheduling export and the transactions and payroll timecard CSVs need nothing extra.

### Get a breakdown into Gorilla

1. In Breakdown, choose **Script > Save a tagged copy…** and pick the Final Draft script. Backlot saves a tagged copy beside it.
2. In Gorilla, import that copy as a Final Draft screenplay.

Each element arrives with its category and scene. The script comes in too, which the scheduling export (.sex) leaves out. If a scene never mentions an element, Backlot tags it on another word in that scene. That means the highlighted word in Final Draft may not match the element’s name.

## Script imports and the Cold Open handoff

FDX with breakdown tags, Fountain files, and the "Review Draft in Backlot…" handoff from Cold Open all land in the Breakdown view; see [Script import, revisions and live script](script-import-and-revisions.md).

## Printing prerequisites

PDF output is built into Backlot, so you do not need Chrome. See [Troubleshooting](troubleshooting.md) if a report will not print.
