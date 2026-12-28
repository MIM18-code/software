# Troubleshooting

## Where to look first

1. **Tools > Recent Errors…** lists the last 50 errors from this session. Open it to read a message after it disappears.
2. Check the status bar or the top of the panel for the feature you’re using. You can retry failed operations there.
3. **Tools > Command Palette…** lists each command and explains why it is unavailable.

## The AI provider is not ready

1. Settings > AI: choose Test connection. A provider that passes can still fail a request or hit a usage limit.
2. For Ollama, open Tools > Set Up AI… and choose **Set up local AI** or **Download writing model**. For a custom model, check that the name in Settings > AI > Advanced matches an entry in `ollama list`.
3. ChatGPT: sign in again from Settings > AI if the status is stale; the browser opens, then the connection resumes. Usage limits are your plan's, not Cold Open's.
4. API keys: check the key and its remaining balance with your provider.

Apart from draft formatting, which follows Format with under Settings > AI, nothing switches from local to cloud (or the reverse) by itself. Even for formatting, if the chosen provider fails partway through a take, Cold Open keeps your text rather than falling back to another model.

## Format Draft says it has no model

Format Draft uses your selected AI model when **Settings > AI > Format with** is set to "My selected AI model" and a cloud provider is ready. Otherwise (or when set to "Only a model on this Mac"), it uses the local Ollama model:

1. Open Local Formatting Model… from the Command Palette (or Settings > AI under Formatting on this Mac).
2. Choose Set up formatting on this Mac… and confirm Download Model.
3. Wait for the download to finish (about 3.1 GB for the model alone). Optionally expand **Versions** and choose **Keep and use** to lock that version.
4. A broken or partial download resumes rather than restarting; **Pause download** stops Cold Open's download and keeps what already finished.

Format Draft for pasted text needs no microphone, only a ready formatter (your selected AI provider, or this local model).

## Dictation does not start

1. Dictate panel or Settings > Dictation & Voices: download the offline Parakeet speech engine once (about 603 MB; a paused or interrupted download resumes from where it stopped), then choose **Load speech engine** if needed. Apple speech requires macOS 26 or later and may download the system speech asset for your language; load it before going offline.
2. macOS needs microphone permission the first time. Check System Settings > Privacy & Security > Microphone.
3. The speech helper is found automatically; if it is not, open **Advanced** in Settings > Dictation & Voices and choose **Choose…** to locate it.

## Voice packs fail to download

1. Settings > Dictation & Voices (under Table read voices): Refresh voice packs.
2. Choose **Cancel download**, then **Resume install…**; a resumed download keeps what already finished.
3. Downloadable voice packs need Apple silicon and macOS 15 or later. On macOS 14, use installed Apple Premium or Enhanced voices (System Settings > Accessibility > Spoken Content > System Voice > Manage Voices). Quick Read uses a downloadable voice pack and also needs macOS 15.
4. Clear saved speech deletes generated audio only; downloaded voice packs stay installed.

## Co-writing will not connect

1. Open **Connection details** in the Co-writing panel to check the live connection status and whether your local draft has unsaved changes.
2. Same-network share: both Macs need the same Wi-Fi. On a hotel or captive network this may fail; use Tailscale.
3. With no network at all, the invite only works on this Mac; Cold Open says so when you share.
4. Make sure Tailscale is running on both Macs if you’re using it. Check that your co-writer [accepted the link to this Mac](co-writing.md#connect-the-macs) in a browser or already has access. Send the Cold Open invite for **In a different location**. Only the link starting with `screenplay://` goes into **Join Co-writing Session…**.
5. A self-hosted relay: check the relay address in Settings > Co-writing and that the relay is running.
6. Folder sync: the status covers only this Mac. Confirm the file arrived on the other Mac before you rely on it.

## The iPhone can't reach the Mac

1. Check that the Mac is awake and the paired script is open in Cold Open. In the Phone panel, turn on **Keep this Mac awake while it shares with an iPhone**.
2. Paired at home: the iPhone has to be on the same network as the Mac. Away from home this pairing never connects. Back at the Mac, pair through Tailscale ([Phone Companion](phone.md#connect-from-anywhere-tailscale)).
3. Paired through Tailscale: check that Tailscale is on and signed in to the same account on the iPhone and on the Mac.
4. What you wrote is not lost. It waits on the iPhone, or goes to the iCloud Drive folder if you chose one, and sends when the iPhone reaches the Mac again.
5. If the iPhone says to review the saved phone items, it did reach the Mac, but the Review inbox is full. Accept or discard some items in the Phone panel.

## Backlot will not connect or schedule flags are missing

1. "Open this project in Backlot first, then try again." A handoff talks to the running Backlot project. Open that exact project in Backlot, then choose Reconnect in the handoff dialog (or pick the open project from the list).
2. "That file is not valid JSON" or "This is not a Backlot project file." Select the folder Backlot created for your project (or its `project.json` file), not a script file or unrelated JSON. Cold Open keeps your previous linked project if you pick an invalid file.
3. "The Backlot project file can't be found." The project folder moved or was renamed. Choose Change project… in the Production Changes panel (or Choose… in Settings > AI) to point at the new location.
4. "This version of Backlot is newer than Cold Open supports." Update Cold Open so it works with the newer Backlot version.
5. Update Backlot… is disabled. Resolve every unmatched scene in the preview list (match it to an existing scene or choose Create a new scene) and choose Update preview so Cold Open gets a fresh preview before updating Backlot.
6. Duplicate scene numbers block preview. Open Production > Scene Number Conflicts… to resolve duplicate scene numbers before sending a draft to Backlot.

## One scene number, two scenes

1. Production > Scene Number Conflicts….
2. Cold Open shows each conflict. Resolve it by renumbering or choosing which scene keeps which number.
3. Coordinate anything already published with your production team before renumbering.

## Someone's typing ended up in the wrong place after a scene move

Typing in a scene that a co-writer moves at that moment normally goes along with the scene. It stays where the scene was if its exact place is gone or the script is read-only.

1. Production > Scene Move Conflicts….
2. Cut the flagged text and paste it into the moved scene. Cold Open never deletes it for you. If a co-writer used an older version of Cold Open, check the original location as well. Older files can lack the information needed to flag the text.

## Two writers moved the same scene

If both copies still match and Cold Open can verify the moves, the scene stays in the first of the two positions. You can move it again. If the copies differ, Cold Open keeps both.

1. Choose Production > Scene Move Conflicts… to compare them.
2. Choose Show first copy or Show second copy to edit that version. Copy across any changes you want before removing a scene.
3. If you want both scenes, choose Keep both to clear the notice.

Update Cold Open on both Macs before moving scenes together. An older version can leave words or formatting behind.

## An FDX export refuses to run

A script note is detached from the text it was pinned to. Select the text it belongs to, choose Reattach on the note in the Notes panel, and export again. Cold Open blocks the export instead of saving a changed note.

## The script couldn't be saved

If the file was moved, renamed or locked, its drive isn't connected or the disk is full, the message says so. Your edits stay open in the window. Choose **Save As…** to keep them in another file. Autosave tries again every 30 seconds.

## The file changed while Cold Open was saving

If the file changes outside Cold Open, autosave pauses. Open Settings > Saving & History > Review file conflict… and choose **Save a Copy…** to keep both versions. Reloading the disk version discards edits that only exist in the open draft.

## Cold Open crashed

Recovery is separate from autosave and from Draft History. Accept the recovery prompt the next time you open Cold Open. You recover each script separately. If you chose Keep for later, open File > Recover Unsaved Scripts… to bring the prompt back. File > Draft History… (`⌘⇧H`) holds up to 64 versions (128 MB) per script with up to 20 named versions protected from automatic cleanup.

## macOS will not open the app

Cold Open ships signed and notarized. "Cold Open is an app downloaded from the Internet" needs one click on Open, once. If macOS shows "damaged" instead, the download is broken. Delete the app and download the `.dmg` again, or reinstall the Homebrew cask.
