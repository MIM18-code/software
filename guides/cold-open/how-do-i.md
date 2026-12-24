# How do I…?

Short recipes for common jobs.

## Tag a script and send it to Backlot

1. Tag the script: Tools > Tag Selected Text… per passage (see [Breakdown tagging](breakdown.md)), or Tools > Suggest Breakdown Tags for a first pass.
2. Open the project in Backlot.
3. In Cold Open, File > Review Draft in Backlot….
4. Pick the project, set Cast updates, and choose Preview changes.
5. Review the scene matches, cast changes, and tags in Cold Open. Match any uncertain scenes and choose Update preview if prompted.
6. Choose Update Backlot…. Then check the affected days in Backlot.

## Export a breakdown to Movie Magic

1. Tag the script in Cold Open.
2. File > Export Movie Magic Scheduling (.sex)….
3. Import the `.sex` in Movie Magic Scheduling. Cold Open's `.sex` export carries the scene data and tags the breakdown needs.

## Co-write with someone in another city

1. Both writers install Tailscale, sign in with separate accounts and turn it on.
2. In Cold Open, choose **File > Share for Co-writing**, then **In a different location**. Click **Watch setup** for the [48-second walkthrough](co-writing.md#in-another-city-tailscale).
3. Unless your co-writer already has access to this Mac, [send a Tailscale link](co-writing.md#connect-the-macs). They open it in a browser and accept.
4. Send the **Editing invite** privately from Cold Open. They paste that second link into **File > Join Co-writing Session…** and click **Join**.

No Tailscale and not on one network? Follow the [self-hosted relay setup](co-writing.md#in-another-city-your-own-relay), then put its address in Settings > Co-writing and share as usual.

## Get AI working

### On this Mac

1. Open Tools > Set Up AI….
2. Choose **Set up local AI**. If Ollama is running, choose **Download writing model** or **Use AI on this Mac**.
3. Choose **Done**, then open Tools > Ask About the Script.

For Format Draft and dictation, choose the model separately under Settings > AI > Format with.

### With your ChatGPT plan

1. Tools > Set Up AI… > Sign in with ChatGPT.
2. Complete the browser sign-in and enable plan usage if requested. If already signed in, choose Use ChatGPT, then Done.
3. Open Tools > Ask About the Script. Requests count toward your plan.

## Get Table Read set up

1. Tools > Table Read (Listen panel).
2. Choose Manage voice packs… and download a local voice pack (see sizes in [Table Read](table-read.md)). Local voice packs need Apple silicon and macOS 15 or later.
3. Assign a voice per character, Recast until you like them, Lock the ones you want to keep.
4. Press Play. Choose Export audio… to save a WAV file.

## Produce sides for tomorrow's rehearsal

1. Choose File > Actor Sides PDF… and check the working draft name.
2. Select the speaking character. Check any scenes where they appear without speaking.
3. To bold their lines, check Bold the character's lines. Review the preview and choose Export PDF….
4. For a Final Draft or Fountain file, choose **Export editable sides…** to keep your scene selection.

For a shoot day, check the approved draft in [Backlot](backlot.md), then open Call sheets and choose Make sides.

## Number scenes and start a revision pass

1. Script > Number Scenes.
2. Production > Revision Mode.
3. Production > New Revision Set…: pick the color of your next draft, set the date and mark, Create revision set.
4. Rewrite. Changed text carries the mark; Settings > Printing decides whether marked pages print in color.

## Rewrite the opening and keep the ending

Click in the scene and choose **Script > Rewrite Scene in New Window**. Write the new opening under the heading. Choose **Review rewrite…**, select **Opening only**, pick the first line of the ending you want to keep and choose **Replace opening**. See [Rewrite a scene on a blank page](scenes-and-views.md#rewrite-a-scene-on-a-blank-page).

## Keep a dangerous cut

1. Select the passage.
2. Tools > Save Selection to Cuts.
3. Delete the passage from the script. The copy stays in the Notes panel under Cuts; nothing prints.

## Draft in bed on the phone

1. Mac and iPhone on one Wi-Fi, or Tailscale on both (see [Phone Companion](phone.md)).
2. Open Tools > Phone Companion, choose the connection, and click Start phone pairing…. The link is encrypted.
3. On the iPhone, open Cold Open, pick a line, and leave notes or dictate takes.
4. On the Mac, notes appear in Notes; accept the good takes from the Review inbox.
