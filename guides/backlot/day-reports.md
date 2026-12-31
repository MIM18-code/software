# Day reports

![Daily production reports](images/day-reports.png)

After wrap, file the day's daily report and enter the day's costs. (`⌘9`)

1. Open Day reports, pick the shoot day and choose **Start report**. Backlot fills it in from the call sheet and the board.
2. Fill in the day's times, what was shot, the cast, the crew and anything that went wrong.
3. Enter costs as you incur them, in [Costs](budget-and-costs.md#purchase-orders-invoices-petty-cash).
4. Attach production photos in the Photos view when you want them with the day's records.

## Fill it in from the keyboard

Tab moves across a row and Return moves down the column. You can type times the short way: `1130p`, `11:30` and `2330` all work. Backlot reads a time without AM or PM [the same way as on a call sheet](call-sheets.md#draft-and-review). It places a call near the crew call and a wrap or out after the day's work. If a time could be either, such as `11` on a day that ran until 11:00 PM, it asks **AM or PM?**. Type `"` in a cell to repeat the value above it. On a scene, press **C** for complete, **P** for partial or **N** for not shot, and use the up and down arrows to move between scenes. **Wrap the rest at** sets the same wrap time for everyone still open.

Gray figures are what the call sheet or the board planned. They stay gray until you type over them. The report warns about short rest, a late first meal and a long day using the [rules set on the call sheet](call-sheets.md#rest-meals-and-long-days).

## Cast time sheet

The Cast section has four sets of columns: **Times**, **Meals**, **Travel** and **Other**. **Use the day's meals** fills in the company's meal breaks for each performer who was there for them. Payroll timecards use a performer's own first meal if you enter one here, and the company meal otherwise.

Choose **Open cast time sheet** or **Save cast time sheet** in **Report options** for a printed sheet with the columns a SAG-AFTRA Exhibit G asks for. It is filled in from the report and left blank where nothing is recorded. Backlot makes its own sheet rather than the official union form, so check with your payroll company or the union before you file it.

## Crew in and out

**Crew in and out** lists the crew by department. Each department starts with its own call and the company wrap. Type over a department's times to change everyone in it, or choose the department's name to see its crew and give one person their own times. Uncheck someone who did not work, and use **Add crew** for someone who was not on the sheet. These hours go into the payroll timecard CSV in [Reports](reports-and-exports.md).

## Save and send

The page beside the form is the report as it will print. Choose **Save PDF** to save it, or **Send** to email it. You pick who gets it and see their names before it goes. If you change a report after sending it, Backlot says whose last copy is out of date, even if you change the report back after sending a correction. Choose **Send** again and pick the correction to send them the current one, marked corrected. People who share an email address get one copy between them.

The cost report in [Reports](reports-and-exports.md) tracks financial figures; enter spending separately in Costs.
