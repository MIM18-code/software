# Call sheets

![A draft call sheet](images/call-sheets.png)

Open Call sheets (`⌘8`) to prepare a shoot day. You can review a draft, save a numbered PDF and send it to the crew in separate steps.

## Draft and review

1. Choose **Draft** beside the day you want. Backlot fills in the scheduled scenes, roles and linked locations.
2. Use **Before issuing** at the top of the sheet to go straight to missing details. Enter the date and calls, check the crew list and confirm each location's address and nearest emergency room. A date entered here applies to this sheet. Clear it to use the board date.
3. If a role needs an actor, select the prompt to open [People](people-and-dood.md). Add the actor or link an existing contact, then use the return link above the People tabs to reopen the same draft.
4. The page beside the form is the sheet as it will print. Choose **Preview draft** in **Sheet options** to open it on its own.
5. Choose **Issue PDF** to review any remaining warnings. Cancel to make changes or continue if the omissions are intentional. If the sheet or its day changes elsewhere while you review it, Backlot does not issue it and asks you to review it again. Issuing locks a numbered copy. Nobody receives a message until you send one.

You can type times the short way: `7`, `730a` and `19:30` all work, and Return moves down the column.

On an AM/PM sheet, if you leave off AM or PM, Backlot picks the half of the day that fits the call. On a 5:00 PM call, `430` becomes 4:30 PM and a wrap of `5` becomes 5:00 AM. If a time could be either, the field asks **AM or PM?** and does not save until you type `a` or `p`. On a new sheet there is no call to go by yet, so type the first one in full: `7a`. While a call is waiting for AM or PM, any times that depend on it wait too. Answer the call first, then press Tab through the others. A time typed with AM or PM, or in 24-hour format, stays as you typed it.

If you use Backlot on an iPhone, check the calls and directions in Today against the issued PDF.

A new issue keeps the calls and directions printed on its PDF. Changing a department or address later can make that issue out of date. Review the warning before sending again and issue a correction if the crew needs new instructions. The phone keeps showing the current issue until the correction takes effect. For older issues, open the PDF to check the details.

## Rest, meals and long days

When everyone has an individual or department call, the sheet says **See individual calls**. Backlot still checks each person’s rest. To see company totals and meal timing, enter a crew or general call.

Under **Calls**, Backlot works out how long the day runs, when the first meal comes, and how much rest the crew and each performer get from the previous day and before the next. It warns before you issue when rest is short, the first meal is late or the day runs long.

The limits are your production's own. Choose **Rest and meal rules** to set them. Until you do, Backlot uses 10 hours of rest for crew, 12 for cast, a first meal within 6 hours and a 14-hour day. Those are common practice on small features, not union or legal advice, so set yours from your own agreements.

Leave **Meal 1** blank and the sheet prints an estimate: the crew call plus your first-meal limit. When the clocks change during the night, the sheet asks you to set the meal by hand. Backlot uses the location's time zone from [People](people-and-dood.md#people), or your Mac's time zone if the location has none.

## Sunrise and sunset

Backlot works out sunrise and sunset on your Mac from the date and the location's coordinates. Nothing is looked up online. Open the location in [People](people-and-dood.md#people), paste its map link or type its coordinates, and set its time zone. The sheet then shows the times under **Sunset** with a **Use** button.

## Make sides

Sides are the script pages for that day's scenes. The **Sides** section lists the scene numbers and the source Backlot will read. **Choose script** attaches a file for reading. If the script changed, review the new pages with **Import script** in Breakdown before making sides. When Backlot reports changes from a live Cold Open session, choose **Review changes** in Breakdown.

Choose **Make sides** for your day to save a PDF. It works before and after you issue the sheet. Once the call sheet is issued, the sides keep the scenes on that issue even if the board changes later. The file and its pages name the issue. Backlot reads each scene from the currently attached script, so import new pages in Breakdown and make the sides again. If a scene on the issue is no longer in the script, Backlot names it. Draft a correction for that day.

If the attached pages differ from the last import, choose **Cancel** to review them or **Make sides anyway** to print the attached draft. If someone edits those pages again before you confirm, check the latest pages and try again. To include sides when emailing the issued sheet, select **Attach sides** under Distribute.

To mark sides with each person's name, check **A copy for each person, marked with their name** and pick the people. The cast working that day are selected for you. Backlot saves one PDF for each person in a folder beside the call sheets, with their name across every page. Sides attached to the call sheet email are the unmarked copy.

When you ask an agent to make sides, it checks each scene against the last import. Review changed pages before asking the agent to retry. If the pages change again, the agent must show you the new warning. For a call sheet with changed sides, import the new draft in **Breakdown**, or review the pages in **Distribute** and send the sheet yourself. The same rule applies to PDF, Final Draft and Fountain attachments. Named copies are PDFs only.

## Distribute

Issue a call sheet, then send it by email, as a text message, or as a phone-friendly published page. The Distribute list shows everyone on the sheet, one row per person. Switch between **Email** and **Text**, select who to send to and choose **Send**. Recipients confirm receipt from their copy, and you can remind anyone who has not confirmed.

Confirmation links need a confirmation site you have set up and its shared secret (see [Setup and AI providers](setup-and-ai.md#email-and-confirmation-links)); without them, choose **Reveal issued PDF in Finder** under **Sheet options** and attach the file yourself in your mail app. Backlot cannot email the PDF without those links.

## What the phone page uploads

When the confirmation site is set up, every email or text you send uploads one phone page per recipient to that site, which is your office's own Netlify site. The pages are kept there in a store named `sheets`. Each page holds the same details as that person's call sheet:

- the production name, shoot day, date and general call
- the recipient's name and their own call, pickup, makeup and on-set times, and any personal note
- each location's address, parking and notes, and the site contact's name and phone number
- the nearest hospital, today's scenes with their synopses, the notes and safety notes
- background performers' names and notes, and the advance schedule for the next day

Only someone with that person's link can open the page. The link carries a long random code, and the page is never listed or indexed by search engines. Anyone the recipient forwards the link to can open it too.

When they tap "Got it", the site also records the issue, the time and the phone's browser name for that link.

While Backlot is open, it checks now and then for shoot days more than 30 days past. For the issues this Mac sent for those days, it saves any confirmations, then removes the pages and confirmation records. Pages you send or bring back after the shoot stay online for 30 days from when they last went up. Otherwise, Backlot leaves a day already more than 90 days past to the confirm site. Publishing a page starts the confirm site's periodic cleanup, which removes pages last published more than 60 days ago. When you send a correction, each earlier page shows only a notice that the sheet was replaced, without the earlier sheet's names, times or phone numbers.

## Corrections

To change an issued sheet, choose **Correct**, edit the new draft and issue it. While a correction is drafted, the button on the issued sheet reads **Open correction** and takes you to it. Backlot marks the change inside the corrected sheet; the original stays as issued. Then choose Distribute for the new issue and send it to the recipients. Issuing alone does not notify them. When a day has more than one issue, Distribute sends the issue you have open.

## Delivery history

Once an issue has gone out, each person's row shows their status by email and by text. The filters above the list show only those **Not sent**, **Not confirmed**, **Confirmed** or with **Problems**. You can search the list by name, role or job.

1. Retry failed deliveries from the person's row.
2. Send the same issue to recipients added late.
3. Remind recipients who have not confirmed.
4. A delivery with an unknown outcome must be resolved before retrying, so one retry cannot become a duplicate send.

## Video walkthrough

[Draft and preview a call sheet](videos/call-sheets.mp4) · [Captions](videos/call-sheets.srt). See [video notes and draft narration](videos/index.md).
