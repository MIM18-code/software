# Breakdown

Breakdown lists what each scene needs: cast, props, vehicles, special equipment and other production elements. Backlot counts page eighths and records which characters appear in each scene. The stripboard, schedule, budget and call sheets all read from here, so tag first.

![A scene's breakdown sheet beside its page of the script](images/breakdown-stripboard.png)

The left column lists each scene with its page count and element count. The open scene's breakdown sheet is in the middle, and its script is on the right.

## Find a scene

Use **Find a scene** to search by scene number, set name, cast member or element. Type `sc 4` to find scene 4. Press Return to open the first match. Press Escape to clear the search.

## Bring in a script

1. Open Breakdown (`⌘1`) and choose **Script > Import script…**.
2. Choose a Final Draft (`.fdx`), Fountain (`.fountain`) or [PDF script](script-import-and-revisions.md#import-a-pdf). You can also [enter scenes by hand](getting-started.md#add-one-scene-without-importing-a-script).
3. Check the scenes, cast and any changes to scheduled shoot days. Choose **Confirm import** when you’re ready. A tagged Final Draft file brings its breakdown elements with it.

## Read and tag a scene

The script beside the sheet marks every element where it appears. **Show script** hides the script or brings it back.

1. Select the words in the script, such as “brass key”.
2. Click a category above the script, or press its letter: `P` for Props, `W` for Wardrobe, `V` for Vehicles.
3. Backlot adds the element to the sheet and marks it in the script.

Click an element on the sheet to see its lines in the script. Click a marked word in the script to find it on the sheet.

Backlot keeps character appearances from the script’s dialogue automatically. If an action line names someone who does not speak, the sheet lists them under **Named in action, no line**. Click the name to add them.

## Add elements from the keyboard

1. Press `/` to go to **Add an element**.
2. Type the category’s letter, a space and the name: `p brass key`. You can also type the start of the category’s name and a colon: `ward: apron`.
3. Press Enter. The category stays selected, so you can type the next prop right away. Type another letter and a space to change category, or press Delete in the empty field to clear it. Only the first letter sets the category, so `e C stand` adds “C stand” to Special Equipment. If you click a category on the sheet first, the next name goes in just as you type it.

As you type, Backlot lists elements the production already has. Use the arrow keys and Enter to pick one, so the same prop keeps the same name in every scene.

`[` and `]` open the previous and next scene. Press `⌘/` for every shortcut.

## Add an item to scenes that share a vehicle or prop

Open the picture car’s **Details** and choose **Add a related item…**. Pick **Stunts** and enter `Precision driver`. Uncheck scenes where the car stays parked. Backlot skips omitted scenes and any scene that already has the tag.

If two scenes are selected, choose **Add to 2 scenes**. Undo removes only the tags you just added. This edit doesn’t book a person or add the driver to future scenes.

An agent can do the same thing. Have it read `/script/scenes`, match both category and name, and show you the scenes with the car. When you approve the list, it can submit one `project_transact` with the reviewed revision and a `scene.addElement` operation for each selected scene that needs the driver.

## Give an element a quantity or a note

Point at an element and choose **Details**. The quantity and note belong to this scene.

## Follow one element through the picture

**Details** also lists every scene the element is in, with its shoot days. Click a scene or a day to open it.

- **Name** and **Category** change the element in every scene at once.
- **Add to scenes** takes numbers and ranges, such as `4, 7-9, 12A`.
- **On the day out of days** gives the element its own row in the DOOD.
- If the same thing is written two ways, choose **Make them one**. If a similar element is listed under **May be the same**, choose **Merge into this**.

Undo takes back any of these in one step.

## Link one item to another

A pickup needs its matching keys in every scene where it appears. It only needs a precision driver for the chase.

1. In **Breakdown**, open the pickup’s **Details** and click **Link another item…**.
2. Choose a category and enter the item name.
3. Choose what happens when the pickup appears, then click **Save link**.

**Suggest for review** is the default. To review the precision driver, open **Linked items**, check the chase scenes, and click **Add to selected**. Check the scenes with the parked pickup and click **Skip selected**. Leave any scene unchecked to decide later.

**Always add automatically** fits items like the keys. Check how many scenes will change before you save. Backlot adds the keys to every current and future scene with the pickup, including scenes from a new draft. A linked item can trigger its own automatic links, and each item appears once per scene.

### Make an exception

To exclude scenes from a link, open **Linked items**, select the scenes, and click **Skip selected**. Backlot remembers each skipped scene even when scene numbers change. When you skip an automatic link, Backlot removes only the tag that link added. Existing tags from the script, another active link, or a manual entry stay on the breakdown sheet. Any tag with a quantity or note also stays. To reverse a skip, open **Skipped** and choose **Restore** for an automatic link or **Reconsider** for a suggestion.

**Switch to review** keeps all existing tags on the breakdown sheets. **Switch to automatic…** asks you to confirm, then adds the item to the remaining matching scenes. Both options keep your skipped scenes. Undo takes back one change, including any tags that change added.

Links work one way, so adding keys does not add a pickup. **Remove link** deletes the rule and keeps all existing tags. **Rename it in all of them** updates the link rule to the new name. Renaming an item in one scene leaves the link rule on the original name. Tagging the driver does not book anyone.

Once you save a link, everyone opening this project needs a version of Backlot with Linked items. Removing the link later doesn’t change that. If someone uses an older version, send a PDF of the breakdown.

## Flag an unavailable vehicle, prop or piece of equipment

In Breakdown, open **Details** for an item and click **Add dates** under **Unavailable dates**. Enter a start date and an end date. Both dates count. Use the same date for one day, for example when the hero car goes into the shop Tuesday. Remove a date range with the **×** beside it.

Once you add dates, everyone opening this project needs Backlot 0.8.0 beta 8 or later.

- The stripboard flags each shoot day that calls for that name and category during the blocked dates.
- An item tracked in Day out of days gets an outline there. The printed grid leaves out the reason.
- Merging items keeps dates from both.
- Renaming the item in some scenes keeps the dates under both names.

## Keep track of what is done

Choose **Mark broken down** when a scene is finished, or press `⌘Enter` to mark it and open the next scene left. The list shows how far you are, such as “41 of 118 scenes broken down”. Click **Show 77 left** to list only the rest.

If you accept a script change to a scene after marking it, the scene counts as unfinished again and Backlot shows what changed. Look it over and mark it again.

For a breakdown you started before Backlot had this mark, choose **Script > Mark scenes with elements done**.

## Reorder, split and number scenes

The **Scene** menu moves a scene in the script, splits it, omits it or deletes it. You can also drag a scene in the list. **Script > Scene numbering…** locks the numbers, renumbers scenes or letters the ones added since the lock.

Page eighths are counted from the scenes: Backlot writes two and five eighths as 2 5/8, the same as paper stripboards.

## Reading a script while it is written

Choose **Script > Watch for changes…** and paste the link from **Copy script invite for Backlot** in Cold Open’s Co-writing panel. Choose **Review changes** to check the draft before updating the project. See [Script import, revisions and live script](script-import-and-revisions.md).

## What comes next

When every scene is broken down, move to the [stripboard](stripboard.md) to arrange the shooting order.
