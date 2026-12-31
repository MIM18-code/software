# People and the DOOD

![Contacts in the People view](images/people.png)

People (`⌘7`) holds contacts, cast, crew and locations. The DOOD (`⌘6`) is the day out of days: who works when, and their holds.

## People

**Cast** lists roles from the script. **Contacts** holds real people, including actors, crew and vendors. After importing a script you can have four roles and no actors assigned yet.

1. Open **Cast** and select a role. Choose **Add actor** to make a new contact with the role already selected. If the actor is in Contacts, choose **Use existing contact**. This list excludes people who already play a role or appear on a crew list. You can also choose a role under **Plays** on a contact. A role has one actor, so to recast it, set the first actor's **Plays** to **Not cast**.
2. For crew and vendors, open **Contacts**, choose **Add contact** and leave **Plays** at **Not cast**. Add a role, department and contact details.
3. In **Locations**, check which sets use each shooting location. Add the address, parking instructions and nearest emergency room. Paste a map link or type the coordinates so the [call sheet](call-sheets.md#sunrise-and-sunset) can calculate sunrise and sunset. Set the **Time zone** if the location is in a different time zone from your Mac.
4. Review the actor's deal and employment dates. Under **Unavailable dates**, add the days the actor can't work. The same list is in the DOOD when you click the actor's role. Assigned actors appear on [call sheets](call-sheets.md) for their scenes.

### Import a crew list

If the crew is already in a spreadsheet, bring everybody in at once.

1. Choose **People tools > Import crew list…**, then **Choose a CSV file…**. Excel, Numbers and Google Sheets can all export a CSV. You can also copy the rows in the spreadsheet and paste them. The list needs names and at least one more column, such as role, phone or email.
2. Backlot reads the headings and works out which column is which. If a column is wrong, open **Columns** and change it.
3. Check the list. **New** people are added. **Changed** people are already in Contacts and get the details shown. Rows under **Look at these** need your decision, for example when a name matches but the phone number doesn't, or when a new name has the phone number or email of somebody already in Contacts. Backlot adds that new name as another person unless you choose **Update**. If a role in the file already has an actor, Backlot imports the person without that role and notes it in the list.
4. Choose **Import**. It is one change, so `⌘Z` takes the whole list back out.

Contacts prints as the crew list from [Reports](reports-and-exports.md), grouped by department in call sheet order.

### Preview a crew list with an agent

Paste spreadsheet rows into `sheet` for `crew_import_preview`. It reads CSV or tab-separated text and shows who is new, who matches an existing contact, and which fields would change. Check `needsChoice`. Pass a `choices` list with `row` and `choice` for each entry and run the preview again. The choices are `add`, `update` and `skip`. If `transaction` is null, there are no edits to save or a row still needs a decision. Once you approve the changes, pass the returned `transaction` to `project_transact`. It checks the revision and saves all edits together. Backlot sends nothing to the crew.

## DOOD

The DOOD uses the [stripboard](stripboard.md) days, the [calendar](calendar.md) dates and the People data, so set those up first. It reports each cast member's work days, travel days and holds. On a SAG-AFTRA agreement, a performer kept on an overnight location is held, and paid, for every day away from home. Other holds between work days appear only while union status is unknown or when a performer's engagement allows holds: non-union projects and the SAG-AFTRA low budget agreements waive them.

The DOOD prints in standard form from [Reports](reports-and-exports.md).

![The cast day out of days](images/dood.png)
