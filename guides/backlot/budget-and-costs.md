# Budget and costs

![A sample production budget](images/budget.png)

The Budget view (`⌘4`) plans spending. The Costs view (`⌘5`) records what actually went out.

## Build the budget

1. In an empty budget, choose **Preview default chart** to see the account names and numbers. **Add default chart** creates the empty accounts. If the budget is already in a spreadsheet, choose **Import a spreadsheet** instead.
2. The budget opens on its topsheet, with one row for each account. Choose an account to open its lines, then choose **Add line** to add a cost. Enter a quantity, unit and rate. To use a formula for a line's total, choose **Line details**.
3. For a cost that depends on the length of the shoot, choose **Globals and settings** and **Add number**. Backlot suggests the current number of shoot days on the board. For a rate that several lines share, such as a crew day rate, choose **Add rate** and type it in dollars. Then link the lines in Line details. A global number sets a line's quantity, and a global rate sets its rate. Changing a global recalculates every linked line.
4. If the schedule changes, check **Mismatches**. Choose Review, then a row, to go to the line or the global. The board leaves your quantities and rates alone. A crew member who works through prep and wrap may need more days than the shoot.
5. Fringes, contingency, sections, the union status and the agreement are in **Globals and settings** too. Changing the union status updates the DOOD and rule checks and keeps the rates you entered.

An account's lines work like a spreadsheet. Enter saves and moves down, Tab moves to the next cell, the arrow keys move between cells, `⌘Enter` adds a line below the current line, and `1,000` is read as 1000. Hold Shift and press an arrow key, or drag, to select a block. You can copy that block into a spreadsheet, or paste a block from a spreadsheet. Backlot shows what will change before applying it.

**Find a code, name or amount** at the top looks through every line in the budget and shows the total of what it finds.

## Estimate a second unit

1. In **Budget > Budget tools > Cost groups…**, choose **New group** and enter “Second unit”.
2. Check the lines you need in Camera, Transport and Locations. New searches keep the lines you already checked. Clear the search and choose **Selected only** to see the whole group.
3. Review the total before fringes and contingency, then choose **Save group**.
4. In **Reports > Cost groups**, check the groups to print, review the estimate and choose **Save PDF**.

A group includes each whole line in the active budget alternative. If the second unit only needs the truck for two of its five days, put those two days on their own line before grouping. Changing or removing a group leaves the lines and the budget total alone.

Each group has its own estimate. The combined subtotal counts a shared line only once. See [Print cost groups](reports-and-exports.md#print-cost-groups) for what the PDF includes.

## Import a budget from a spreadsheet

Backlot reads Excel workbooks (.xlsx), CSV files and tab-separated text.

1. Choose **Budget tools** > **Import a spreadsheet…**. An empty budget has the same button in the middle.
2. Backlot finds the row with the headings and matches the columns. On the **Columns** tab, check what each column holds, and pick another sheet or heading row if the guess is wrong.
3. **Accounts and lines** previews the budget from your file. Backlot checks every total in the file against the lines it covers. The top of the window says whether they agree, by how much the grand total differs, and which rows to check before you import.
4. **Left out** lists every row Backlot could not import as written, with its amount and the reason. Backlot leaves out total rows because it calculates its own totals. A total row appears here only when its lines don't add up to it. Backlot also leaves out fringe and contingency rows because it calculates them from Globals and settings. Set those rates there.
5. Choose **Import**. One undo takes the whole import back.

Importing never overwrites an existing budget. The file opens as an alternative, next to the budget you have. Accounts and lines with the same codes stay linked to their actuals and purchase orders, and a line with posted costs stays in the budget at zero if the file leaves it out.

Some files can be read two ways. Movie Magic prints a Subtotal on every line and the account's Total beside its last line, and a European file writes 1,250.50 as 1.250,50. In some files **Amount** is how many days or units, and in others it is what the line costs. Backlot uses the reading whose lines add up to the file's own totals, and says at the top which one that is. If the file doesn't settle it, choose on the **Columns** tab before you import.

Where a file's total for a line is not its quantity times its rate, Backlot keeps the file's total as a flat amount and writes the quantity and rate in the line's notes. It does the same with a rate in fractions of a cent, such as 0.585 a mile.

**Budget tools** > **Save as a spreadsheet** saves every account and line as a CSV file. You can import that file again here, or into another budget program that reads spreadsheets.

### Preview a budget with an agent

Copy your budget rows and column headings from the spreadsheet. Pass the copied CSV, tab-separated or semicolon-separated text to `budget_import_preview` in `sheet`. If `ask` comes back, set the columns or the decimal mark and preview again. Use `european: true` for a decimal comma and `european: false` for a decimal point.

Review `left` for any skipped rows or cells. A line with a quantity and two unreadable prices can appear at zero. Correct the rate or total in the sheet and preview it again. Compare the totals against your spreadsheet. Check which budget the import will open. If your current budget already has lines, the import creates and opens a new alternative. The original stays available. Ask the agent to wait for your approval before it passes `transaction` to `project_transact`. If `transaction` is null, nothing is ready to save. For an Excel workbook, use the import window in Backlot.

## Alternatives

An alternative is a full second plan. Making one copies lines and rates, never money spent. Every alternative shows the same actuals, so switching changes only the plan. Use one to compare a five-day and a six-day shoot.

Choose **Budget tools** > **New alternative…** to make the first. After that, the name beside the Budget title says which budget is open. Choose that name to see every alternative with its total and its difference from the main budget. From that menu you can open, rename or remove one. The main budget is the one you started with. While an alternative is open, a bar under the title gives the difference in total, and the topsheet and the lines show it row by row. Its name is also beside the total on Home and at the top of the window.

To keep a copy of the numbers as they are now, choose **Budget tools** > **Snapshot…** and name it. Compare it with the budget later in **Reports > Budget comparison**.

If a project saved in an older version had separate actuals per alternative, Backlot keeps the active budget's actual when the alternatives disagreed, and the line's notes record what the others had.

## Actuals, cost to complete and final cost

The topsheet gives every account its budget, actual, committed, cost to complete, final cost and variance. In an account, choose **Costs so far** to see the same for each line. All amounts are stored in whole cents.

- **Actual** is what has been spent. **Committed** is what approved purchase orders hold until they are billed or paid.
- **To complete** is what is still to be spent after those two. **Final cost** is the three together, and **variance** is the budget less the final cost. A variance in red is over budget.
- Backlot expects a line to cost its budget, or what is already spent and committed when that is more. If you have a better number, choose the line's final cost, enter what is left to spend or the final cost, and give a reason. Backlot saves it when you move on. If the amount or reason is missing, Backlot asks before closing the line's details or opening another alternative. The figure gets a mark, the reason shows when you point at it, and the printed cost report lists it. **Use the forecast** goes back to Backlot's own figure.
- Type an actual on a budget line when there is no invoice for it. It counts for that line's account, once for the project, in every alternative. In an alternative without that line, the actual still counts toward the account, on a row marked "not in this alternative". Clear it from that row's menu.
- A posted purchase order, invoice or receipt on the line replaces a typed actual with what was posted, credits included.
- A posted credit alone reduces the typed actual: type $500.00, post a $50.00 refund, and the line shows $450.00.
- Drafts and voided records change nothing.

## The cost register

The Costs view lists every purchase order, invoice, receipt and credit, one to a line. Choose a heading to sort by it. The search box and the lists beside it narrow the register, and the bar says how many costs match and what they come to. Choose a cost to see its full details, or point at its row for the next step, such as Approve or Pay.

To approve or pay several at once, select them, or check the box in the heading to select every matching cost. **Approve** and **Pay** say how many of the selected costs they apply to, and show the total before anything changes. One undo takes it back.

**Cost summary** is the budget's topsheet again. Choose an account there to see its costs in the register.

## Purchase orders, invoices, petty cash

1. Raise a purchase order (New PO) to reserve a number before committing. It starts as a draft. Approve it, then Receive it when the goods or service arrive. An approved or received PO counts as committed.
2. When the vendor's bill for that PO arrives, either choose Pay on the PO, which moves the amount from committed to spent, or enter the bill with New invoice and choose the PO under Bills PO. A linked invoice counts as spent and takes its amount off the PO's commitment, so the charge counts once. An invoice with no PO chosen is added on top of the PO, so the charge counts twice.
3. For a charge that had no PO, use New invoice and leave Bills PO at No PO. Backlot adds an invoice as received, which counts as spent at once; choose Pay when you pay it.
4. Void a PO, invoice or credit to keep it in the journal and remove its effect on the totals.
5. For petty cash, issue an envelope to a contact and reconcile it later. Each receipt goes on a budget line, so its account needs at least one line.

## Which board am I looking at

When a total surprises you, check the active board (Board menu, Stripboard) and the active alternative (the name beside the Budget title) before anything else. See [Troubleshooting](troubleshooting.md).

![Spending records in Costs](images/costs.png)
