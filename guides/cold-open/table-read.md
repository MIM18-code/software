# Table Read and voice packs

Tools > Table Read (`⌘⇧L`) opens the Table Read panel, which reads the script aloud with distinct voices per character.

![Table Read panel](images/panel-tableRead.png)

## Voice engines

The Voice engine list shows the engines and their tiers. Cold Open checks what is ready as the panel opens.

| Tier | Voices | Setup |
| --- | --- | --- |
| Quick Read | Phonon or Kokoro | Download an optional local voice pack. |
| Local presets | Ming | Download an optional local voice pack. |
| Performance | Qwen3-TTS Base | Download a compatible local voice pack. |
| Apple | Apple Premium and Enhanced voices | Install voices in System Settings > Accessibility > Spoken Content > System Voice > Manage Voices if none are installed. |

Quick Read also needs a download; it is not preinstalled. Downloadable voice packs need Apple silicon and macOS 15 or later. Settings > Dictation & Voices shows each pack's size, memory requirement and license before you download it.

Choose **Download voice** in the Table Read panel. When the download finishes, the voice loads and the playback controls appear. To use a different voice engine, open **Other voices** first. You can cancel and resume a download; Cold Open verifies the files automatically. After restarting Cold Open, choose **Load voice engine** to use a downloaded voice again. Choose **Manage voice packs…** to install or remove voice packs. Nothing downloads unless you ask for it.

Settings > Dictation & Voices > Clear saved speech deletes cached audio for all scripts. It keeps voice packs and exported audio files.

## Run a read

1. Choose the mode: Full script, Dialogue only, Scene or selection, or Compare takes.
2. Choose the reading range: Current scene, Whole script, From current paragraph, or Selected paragraphs. Rehearsal tools let you repeat when finished, mute a role to read your own lines, or Compare takes.
3. Choose Play.

Speed runs 0.75× to 1.5×; the pause between lines is 180, 400 or 800 ms, or No pause. Dual dialogue reads sequentially or simultaneously. The panel estimates the read's duration, for example "About 1 min".

Tools > Pause / Resume Table Read (`⌘⇧Space`) and Tools > Stop Table Read control playback from the menu at any time.

## Casting

The Cast section lists the speaking characters. **What to read aloud** controls whether action, scene headings, parentheticals and character names are spoken. Gender is taken from the script itself: descriptions, role words, pronouns and first names; where those say nothing, the provider in Settings > AI reads the character's scenes.

1. Choose a voice per character with Choose voice and audition it with the play button beside it.
2. Choose Recast to give the character a different voice right away. To compare options first, open Audition N voices and choose Use beside the one you want.
3. Choose Lock to protect a choice from automatic recasting.
4. Choose Design a voice… to create a custom voice for that role. It needs the VoiceDesign pack: choose Manage voice packs…, then More voices.

## Save and export

A `.fountain` or `.fdx` file does not store the table read. The panel offers:

1. Save table-read file next to this script: a read file that keeps voices, locks and pronunciations beside the script.
2. Export bundle… / Import bundle…: moves the whole setup to another Mac. Turn on Include a rendered WAV to add the audio. Importing a bundle with audio asks whether to save the recording.
3. Export cast… / Import cast…: only the voice assignments.
4. Export audio…: writes a WAV file. Exports use normal speed, the chosen pause between lines and the captured draft; playback speed, looping and role rehearsal do not affect the file.

## Read along on the phone

Table Read works with [Phone Companion](phone.md): incoming notes attach to the line being read.

## Video walkthrough

[Table Read](videos/table-read.mp4) · [Captions](videos/table-read.srt). See [all videos](videos/index.md).
