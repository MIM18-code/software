#!/usr/bin/env python3
"""Build the landing page, one page per app, the sitemap and robots.txt.

    python3 scripts/build-site.py

The words live in this file. Release facts (version, size, links, checksum)
live in releases.json, so a release only edits that file and runs this.
Output is plain HTML checked in beside it; GitHub Pages serves it as is.
"""
import datetime
import hashlib
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://mindinmotionsoftware.com"
RELEASES = {k: v for k, v in json.loads((ROOT / "releases.json").read_text()).items()
            if not k.startswith("_")}
TODAY = datetime.date.today().isoformat()
# Changes with the stylesheet, so a returning visitor never gets new pages with old styles.
CSS_VERSION = hashlib.sha256((ROOT / "assets/site.css").read_bytes()).hexdigest()[:8]

# Most important first. Sets the order on the home page, the nav and the footer.
ORDER = ["cold-open", "backlot", "dumptruck", "writers-block", "lacquer"]

APPS = {
    "cold-open": {
        "name": "Cold Open",
        "icon": "assets/cold-open-512.png",
        "macos": "macOS 14 Sonoma or later", "license": "GPL-3.0",
        "category": "DesignApplication",
        "title": "Cold Open: free screenwriting app for Mac, Final Draft compatible",
        "description": "Cold Open is a free, open-source screenwriting app for Mac. It opens and saves Final Draft files, with outlining, revisions, co-writing, dictation and table reads.",
        "what": "Free screenwriting for Mac, with Final Draft files",
        "tagline": "Write, outline and revise scripts in Final Draft format.",
        "summary": "Write a screenplay, rearrange scenes on cards and hear the cast read it back. Open and save Final Draft files, or work on the same draft with another writer.",
        "shot_alt": "Night Ferry in Cold Open, with scenes on the left and the table read cast on the right.",
        "lede": "Open a Final Draft file or start with a blank page. Read one character’s lines in order, move scenes on cards or work on the same draft with a co-writer.",
        "setup_link": ("cowriting-tailscale", "Watch co-writing setup (48 sec)"),
        "features": [
            ("Writing", "Use Tab and Return to move between scene headings, action and dialogue. Preview margins and line spacing on a page of your script. Save the layout as a template."),
            ("Spelling and grammar", 'Mistakes are underlined as you write, offline, with no AI or account. Right-click one to fix it. <a href="../guides/cold-open/ai.html">Check with AI</a> uses AI on your Mac for spelling and grammar. ChatGPT or an API key also checks continuity.'),
            ("Script files", 'Open and save Final Draft (.fdx) and Fountain files. <a href="../guides/cold-open/exports.html#import-from-another-screenwriting-app">Import an editable copy</a> from Highland, Fade In, Open Screenplay Format or legacy Celtx. Cold Open can also read screenplay PDFs with selectable text.'),
            ("Characters and scenes", "Click a name to jump to the next speech. Review one character’s dialogue in a single list. Move scenes on cards or in the outline, and see where each character appears on the Story Map."),
            ("Planning", 'Keep your <a href="../guides/cold-open/scenes-and-views.html#plan-beside-the-script">cards, outline or beats beside the script</a> as you write. The plan follows the scene at the cursor.'),
            ("Storyboard", 'Sketch shots or add pictures to a scene. Keep a <code>.screenplay</code> file to take the <a href="../guides/cold-open/scenes-and-views.html#storyboard">storyboard</a> to another Mac. Print it as a separate PDF.'),
            ("Revisions", "Review changes by writer and accept or reject edits. Lock pages and scene numbers for production, print revised pages or export a watermarked PDF for an actor."),
            ("Co-writing", 'On the same Wi-Fi, send a script invite. In different locations, share your Mac through Tailscale first, then send the script invite. <a href="../guides/cold-open/co-writing.html#in-another-city-tailscale">Read the steps</a>.'),
            ("iPhone companion", 'Read the live script on your phone and send notes back to your Mac. The <a href="../guides/cold-open/phone.html">pairing guide</a> covers home Wi-Fi and working away from home.'),
            ("Reports and breakdown", "Tag cast, props and wardrobe in the script. Send the draft to Backlot, export a breakdown for Movie Magic Scheduling or save reports as PDFs and spreadsheets."),
            ("Dictation", "Download the speech engine once to dictate offline. Select a passage and choose Format Draft to turn a transcript into scene headings, action and dialogue."),
            ("Table Read", "Assign a voice to each character, adjust the pace and export a WAV. Use the voices on your Mac or download voice packs on macOS 15 or later."),
            ("AI Apps", 'You can <a href="../guides/cold-open/ai.html#connect-another-ai-app-on-your-mac">connect an AI app</a> to one open script. Approve access in Cold Open and review each suggested change before you apply it.'),
        ],
        "clips": [
            ("guides/cold-open/videos/cowriting-tailscale", "Co-writing remotely with Tailscale (48 seconds)"),
            ("editor", "Writing two scenes, saving the script and opening Cards"),
            ("dictation", "Turning rough text into a formatted scene"),
            ("breakdown", "Tagging a prop and sending the draft to Backlot"),
            ("movie-magic", "Exporting for Movie Magic Scheduling"),
        ],
        "gallery": [
            ("characters", "Find a character’s scenes and speeches."),
            ("cards", "Reorder scenes on cards."),
            ("story-map", "Follow a character across the Story Map."),
            ("breakdown", "Tag the cast in a scene."),
            ("revisions", "Start a blue revision set."),
            ("dictation", "Set up offline dictation."),
        ],
        "install_note": "Open the disk image and drag Cold Open to Applications. Requires an Apple silicon Mac with macOS 14 or later. The dictation engine downloads separately the first time you use it.",
        "brew": "cold-open",
        "brew_note": "The second line tells Homebrew to trust this tap, which it asks for once. The install also adds a <code>cold-open</code> command for exporting from Terminal. Update later with <code>brew upgrade --cask cold-open</code>.",
        "guide": ("guides/cold-open/index.html", "downloads/ColdOpen-user-guide.zip"),
        "repo": "https://github.com/MIM18-code/cold-open",
        "faq": [
            ("Is Cold Open free?", "Yes. Cold Open is open source under GPL-3.0. You can start writing without an account."),
            ("Can I send a script back to Final Draft?", "Yes. Open the .fdx file, edit it and save it as .fdx. Cold Open keeps revision colors, script notes, breakdown tags and alternate dialogue."),
            ("Do co-writers share a Tailscale account?", "Use separate accounts. The writer with the script sends a Tailscale link to share their Mac. The other writer accepts it in a browser. Then they open the Cold Open invite and click Join. If both Macs can already reach each other, the script invite is enough."),
            ("Does my script leave my Mac?", "Co-writing shares the draft with the people you invite. The spelling and grammar check runs on your Mac. Check with AI keeps your script on your Mac if you use AI on this Mac, and sends script text to the provider if you use ChatGPT or an API key. Dictation transcribes speech on your Mac. Format Draft sends selected text to the provider you choose in Settings. Choose Only a model on this Mac to keep formatting local. If you connect another app through AI Apps, it can read unsaved script text after you approve access and may send that text to its provider."),
        ],
    },
    "writers-block": {
        "name": "Writers Block",
        "icon": "assets/writers-block-512.png",
        "macos": "macOS 14 Sonoma or later", "license": "MIT",
        "category": "DesignApplication",
        "title": "Writers Block: dictate a screenplay into Final Draft on a Mac",
        "description": "Writers Block is a free Mac app that turns a scene you say out loud into formatted Final Draft paragraphs. The speech recognition runs on your Mac.",
        "what": "Screenplay dictation for Final Draft that runs on your Mac",
        "tagline": "Say a scene out loud and get Final Draft paragraphs.",
        "summary": "Click an empty paragraph in Final Draft, press Command-Option-D and talk through the scene. Writers Block types it up as real Final Draft paragraphs, with the heading, action, character names and dialogue each in its own element. It all runs on your Mac.",
        "shot_alt": "Writers Block: the dictated words on the left and the same scene formatted as a screenplay page on the right.",
        "lede": "Writers Block is for screenwriters who would rather talk a scene through than type it. Click an empty paragraph in Final Draft, press Command-Option-D and say where you are, what happens and who says what. Press it again and the formatted scene opens for you to check, then goes in at your cursor as Final Draft paragraphs. Speech recognition and formatting both run on your Mac.",
        "note": "The formatting model gets most takes right, but not all of them. Read what it pasted the way you'd read any dictated draft. Every recording and transcript is saved, so a take that goes wrong can be fixed or run again.",
        "features": [
            ("Real Final Draft elements", "Scene headings, action, character cues, parentheticals and dialogue go in as Final Draft's own paragraph types, so you don't have to reformat typed text. Turn on automatic insertion in Settings to skip the check and paste straight at your cursor."),
            ("It keeps your words", "The model decides which of your sentences is action and which is dialogue. It isn't asked to rewrite them. When a take drops or changes words, Writers Block tells you which words to check."),
            ("Corrections as you talk", "Writers Block handles “scratch that”, “no wait” and corrections partway through a sentence. Say “interior of Maya's bedroom” and you get INT. MAYA'S BEDROOM. It doesn't make up a time of day."),
            ("Record, open or paste", "Dictate from Final Draft, or use the Writers Block workspace to record a take, open an audio file, or paste text from another dictation app."),
            ("Any writing app", "From the workspace you can copy the scene, send it to any open writing app, or export Fountain, FDX or plain text."),
            ("Where it runs", "One model transcribes your recording and another, running in Ollama, formats it, both on your Mac. On first launch, Writers Block helps you install Ollama and download the two models, about 6 GB in all."),
            ("Command line", "The <code>writers-block</code> command transcribes an audio file, formats and edits takes and exports scripts from Terminal, so a script or an AI agent can do it too. The release notes show how to set it up."),
        ],
        "clips": [
            ("format", "Formatting a pasted transcript with the local model"),
        ],
        "install_note": "Open the disk image and drag Writers Block to Applications. Needs an Apple Silicon Mac with macOS 14 Sonoma or later and about 8 GB free for the models. On first launch it asks for the microphone, and for Accessibility so it can paste into Final Draft. It also helps you install Ollama, the free app that runs the writing model.",
        "faq": [
            ("Do I need Final Draft?", "No. Writers Block pastes into Final Draft if you have it, and its own workspace exports Fountain, FDX or plain text for any other writing app."),
            ("Is my voice sent anywhere?", "No. Speech recognition always runs on your Mac, and so does formatting unless you turn on the optional ChatGPT formatter, which asks before it sends each take."),
            ("How much disk space does it need?", "About 8 GB free. The two models it downloads on first launch are about 6 GB together."),
        ],
    },
    "backlot": {
        "name": "Backlot",
        "icon": "assets/backlot-mark.svg",
        "macos": "macOS 13 Ventura or later", "license": "GPL-3.0",
        "category": "BusinessApplication",
        "title": "Backlot: free film budgeting and scheduling software for Mac",
        "description": "Backlot is a free, open-source production office for Mac: breakdowns, stripboards, budgets, cost tracking, day out of days, call sheets and daily reports.",
        "what": "Free film budgeting, breakdown and scheduling for Mac",
        "tagline": "Budgets, breakdowns, schedules and call sheets for a film shoot.",
        "summary": "Import a Final Draft, Fountain, PDF or Cold Open script. Tag what each scene needs, build a shooting schedule and see which days each actor works. Track spending against the budget.",
        "shot_alt": "Backlot's stripboard: colored scene strips for interior and exterior scenes, split by black end-of-day bars, with the first three shoot days in view.",
        "lede": "Break down a script, arrange the shoot on a stripboard and print the day’s call sheet. The schedule, budget and reports live in one folder on your Mac. Backlot keeps automatic backups.",
        "features": [
            ("Script breakdown", "Import a Final Draft, Fountain or PDF script, or send one over from Cold Open. Work through a breakdown sheet with the script beside it. Select words and press a letter to tag them. When a revised draft comes in, Backlot shows what changed before it touches anything and marks changed scenes in revision colors."),
            ("Stripboard and calendar", "Drag scenes into shoot days on a board colored the way paper stripboards are. Choose Sort board to preview a shooting order grouped by location, set and time of day. Backlot adds up scene time estimates by day and flags days over your page target. The calendar gives each day its date."),
            ("Budget and costs", "Budget lines take rates, fringes and globals such as shoot days, and the budget warns when those disagree with the board. Paste lines from a spreadsheet, or import a whole budget from Excel or CSV. Keep budget alternatives to compare. Post purchase orders, invoices and petty cash to see committed, spent and variance on every line."),
            ("Cast, crew and the DOOD", "People holds cast, crew, vendors and locations, with deal memos and employment dates. The day out of days comes from the board, the calendar and those records, with work days and holds for each cast member."),
            ("Call sheets and day reports", "Draft a call sheet from the day's strips, issue it as a locked PDF, and send it by email, text or a phone page. Check who confirmed and remind anyone who hasn’t. If a call or address changes, Backlot warns you before you resend the old issue. It also checks rest against each person’s call. After wrap, day reports log pages shot, crew and cast times, incidents and photos."),
            ("Reports", "Budget topsheet and detail, cost report, one-line and shooting schedules, DOOD, cast, crew and location lists, department list, sides, shot list, weekly cash flow and more, all as PDFs. Backlot also writes a scheduling export (.sex) for Movie Magic Scheduling, though it has not been tested in Movie Magic yet. Export production book writes every report into one dated folder."),
            ("Sharing a project", "Invite people on other Macs to work in the same project with you, over your network or Tailscale. The files stay on your Mac. You choose who can edit and who can only view."),
            ("Sending a project", "Send a copy packs the whole project into one .backlot file for Mail, Messages or AirDrop. When it comes back, Backlot saves your copy first, then offers to replace it."),
            ("AI, if you turn it on", 'Backlot can suggest breakdown elements and write scene synopses for you. It uses a local Ollama model, your own Anthropic, OpenAI or Google key, or your ChatGPT plan. Importing, scheduling, budgeting and PDFs work without AI. Sign in with ChatGPT and Backlot\'s assists use your ChatGPT plan. Backlot itself is free. <a href="https://help.openai.com/en/articles/20001542">Learn more</a>'),
        ],
        "clips": [
            ("import", "Importing a tagged script"),
            ("schedule", "Building a shooting schedule"),
            ("call-sheets", "Drafting a call sheet"),
        ],
        "gallery": [
            ("budget", "The budget by account, with actual, committed and projected final costs."),
            ("breakdown", "One scene's breakdown sheet beside its script, with the tagged words marked."),
            ("call-sheets", "A call sheet draft beside its PDF preview."),
            ("dood", "Day out of days for cast and elements."),
        ],
        "extras": ("Two things need setting up first.", [
            "Gorilla workbooks and the budget and schedule XML files need a separate tool you set up yourself. Until then those exports stay off. PDF and CSV export work without it.",
            "Email goes through your own Resend account or Google Workspace.",
        ]),
        "install_note": "Open the disk image and drag Backlot to Applications. You need an Apple silicon Mac with macOS 13 Ventura or later. To update, back up the whole project folder first. Install this version on each Mac or use Homebrew.",
        "brew": "backlot",
        "brew_note": "The second line tells Homebrew to trust this tap, which it asks for once. To update later, quit Backlot and run <code>brew upgrade --cask backlot</code>.",
        "guide": ("guides/backlot/index.html", "downloads/Backlot-user-guide.zip"),
        "faq": [
            ("Is Backlot free?", "Yes. It is free and open source under GPL-3.0, and it needs no account."),
            ("How do I update Backlot?", "Download the newest version from this page, quit Backlot and replace the copy in Applications. From 0.8.0 beta 9 on, Backlot checks GitHub about once a day and tells you when a newer version is out, and you can choose Check for Updates… in the Backlot menu. It never installs anything on its own."),
            ("Can I look around before I start?", "On the start screen, choose “Open the sample” to try a 15-scene short film with a breakdown, schedule and budget. You can edit your copy."),
            ("Where is my project stored?", "The project file, attachments, issued PDFs, change history and backups share one folder on your Mac. Back up the whole folder. To share it, open “Copies and backups” and choose “Send a copy…”"),
            ("Can it read my script?", "Yes. It imports Final Draft, Fountain and PDF scripts, reads breakdown tags from a tagged .fdx, and takes drafts sent from Cold Open. When a revised draft comes in, it shows what changed."),
        ],
    },
    "dumptruck": {
        "name": "Dumptruck",
        "icon": "assets/dumptruck-512.png",
        "macos": "macOS 14 Sonoma or later", "license": "Apache-2.0",
        "category": "MultimediaApplication",
        "title": "Dumptruck: free camera card offload for Mac with verification",
        "description": "Dumptruck is a free, open-source Mac app for copying camera cards to backup drives, verifying files with checksums and writing ASC MHL manifests.",
        "what": "Free camera card offload and verification for Mac",
        "tagline": "Copy a camera card to several drives and check the backups.",
        "summary": "Dumptruck copies camera cards to backup drives and verifies the new copies with checksums in Full mode. Pick a folder or a few clips to copy just those files. Keep the card after a partial offload.",
        "shot": "dumptruck-copying",
        "shot_alt": "Dumptruck copying card A001 to two destinations: a truck on an orange bar at 62% copied, and a blue verified bar for each destination.",
        "lede": "Copy a camera card to several drives at once. In Full mode, Dumptruck reads back each new copy and checks it against the source. For a whole-card backup, select the card itself. If you choose a folder, the result covers only that folder.",
        "note": "SAFE TO CLEAR applies to the whole card at the time of the check. A drive can fail later. Dumptruck is still a beta, so keep your usual backup routine and check your copies before erasing a card. Dumptruck has no erase button.",
        "features": [
            ("Verification modes", "Full compares checksums for new copies. Fast compares file sizes only and never gives clearance to erase a card."),
            ("A day's cards", "Add cards in sequence, then check the names and destinations in Review Batch. Run ready jobs together or one at a time. If you shoot more footage on the same card, Dumptruck can add just the new clips."),
            ("Pause and resume", "Pause holds a transfer where it is, and Resume carries on with nothing copied twice. Pull the wrong card or lose power and the next run picks up what is already verified."),
            ("Folders and clips", "Choose a folder or drag in individual clips. A verified folder reads FOLDER VERIFIED · KEEP CARD. To copy the whole card, open the source menu and choose Use All of followed by the card name."),
            ("Presets and folders", "Save your destination drives and transfer settings as a preset for the next shoot day. A folder template such as {Project}/Raws lays out every drive the same way."),
            ("Reports and history", "Search Job History, export a CSV or build a wrap report for the day. View checksums opens the saved list without reading the footage again."),
            ("Check a drive later", "Use Verify Old Copies before handing a drive to post. It reads the files again and flags missing or changed copies. Leave the folder alone while it runs."),
            ("Camera formats", "The optional camera helpers read R3D, BRAW and ARRIRAW metadata. The bundled ARRIRAW helper can render ALEXA Mini previews using the camera’s Rec.709 look. You can copy and verify files without enabling the helpers."),
        ],
        "clips": [
            ("two-destinations", "Copying one card to two destinations",
             "Dumptruck copies A001 to two destinations and verifies every file. The card and both destinations are disk images on one Mac, so it shows VERIFIED and tells you to keep the card."),
        ],
        "install_note": "Open the disk image and drag Dumptruck to Applications. If you have 0.6.8 or earlier, finish your transfers and quit the old version before replacing it. Requires an Apple Silicon Mac with macOS 14 Sonoma or later.",
        "brew": "dumptruck",
        "brew_note": "The same notarized app as the download. Update later with <code>brew upgrade --cask dumptruck</code>.",
        "clone": "https://github.com/MIM18-code/dumptruck.git",
        "repo": "https://github.com/MIM18-code/dumptruck",
        "faq": [
            ("How do I update Dumptruck?", "From 0.6.9 on, choose Check for Updates… in the Dumptruck menu. Click Download Update, then Install and Relaunch when the queue is empty and all checks and ejects have finished. The optional daily check never installs anything on its own."),
            ("How does it check a copy?", "With the Standard preset, Dumptruck hashes each new file as it reads the card. It reads each new copy back from the destination and compares the checksums. A second read of the source is optional."),
            ("When does a card show SAFE TO CLEAR?", "The job must cover the whole card, have at least two independent verified backups and pass all required checks. Two folders or partitions on one disk count as one drive. If you added footage after an earlier offload, recheck the earlier copies too."),
            ("What does it write besides the copies?", "Dumptruck saves a JSON receipt and writes checksum manifests in Full mode. You can add an HTML report with thumbnails and metadata. PDF reports require Chrome or Chromium."),
            ("Does it send anything over the internet?", "The daily GitHub update check includes the app version and no job details, and you can turn it off in Settings. Webhooks are optional and off by default. They send the job label, results and counts to an address you choose."),
        ],
    },
    "lacquer": {
        "name": "Lacquer",
        "icon": "assets/lacquer-512.png",
        "macos": "macOS 13 Ventura or later", "license": "GPL-3.0",
        "category": "MultimediaApplication",
        "title": "Lacquer: free Blu-ray authoring app for Mac, with menus",
        "description": "Lacquer is a free, open-source Blu-ray authoring app for Mac. Turn a ProRes or H.264 master into a Blu-ray disc, ISO or BDMV folder with menus.",
        "what": "Free Blu-ray authoring for Mac, with menus",
        "tagline": "Turns your finished film master into a Blu-ray.",
        "summary": "Lacquer turns your exported ProRes, DNxHR, H.264 or HEVC master into a Blu-ray, with a menu, chapters, subtitles and extras if you want them. Burn it to disc (alpha), or save a BDMV folder, a disc image for a duplicator, or an M2TS for Toast.",
        "shot_alt": "Lacquer's Menu tab: films listed on the left, a menu preview over a film still in the middle, and six menu styles with color choices on the right.",
        "lede": "Lacquer is for filmmakers who need a Blu-ray of the finished film for a festival, a buyer or a duplicator. Give it the ProRes, DNxHR, H.264 or HEVC master you exported and it makes the disc, with a menu and extras if you want them. It sets the bitrate to fill the disc and warns you before it starts if anything is off.",
        "note": "Menus are checked with the library VLC uses to play Blu-ray menus, but players differ. Try one disc on your own player before sending a run to a duplicator.",
        "features": [
            ("Menus", "Choose one of six styles and drag the title and buttons where you want them. Backgrounds can move, and menus can have music. Try It puts a remote next to the preview, so you can walk through the menu before you encode. Save a design and use it on every disc in the list."),
            ("Chapters", "Mark chapters while the film plays, name them, and choose the frame each one shows on the menu. You can also import a list from Resolve, Premiere or a CSV file."),
            ("Extras", "Put trailers, deleted scenes and interviews on the same disc and play them from the menu."),
            ("Burning (alpha)", "Burn to BD-R or BD-RE from Lacquer, one copy or several. Lacquer reads each disc back and compares it with the image."),
            ("Frame rates", "Blu-ray has no 1080p at 25 or 29.97, so Lacquer carries those masters as 1080i without dropping a frame. If a format you pick would drop frames, it tells you."),
            ("Audio", "Lacquer uses a 5.1 track as is. It combines six separate mono tracks from Resolve or Premiere into 5.1, in either common channel order. Audio is AC-3, which every Blu-ray player decodes."),
            ("Disc size", "Pick BD-25 or BD-50 and Lacquer sets the video bitrate from the running time. A bar shows what takes up the room. If the film won't fit, it says so before it starts encoding."),
            ("Subtitles", "Add an .srt and viewers can turn the subtitles on and off."),
            ("HDR and older footage", "Lacquer tonemaps HDR masters to standard Rec.709, converts color on SD footage, and deinterlaces interlaced sources before scaling."),
            ("Queue and job log", "Queue several films and leave them running. The Mac stays awake, and you get a notification when they're done. The queue is still there if you quit and come back. Each job writes a log with every command it ran, so you can trace a problem disc."),
            ("Command line", "The <code>lacquer</code> command checks films, makes discs, previews menus and burns from Terminal, so a script or an AI agent can do it too. Burning asks you to name the burner and confirm. The release notes show how to set it up."),
        ],
        "clips": [
            ("disc", "Adding a menu and starting the encode, in version 0.3"),
        ],
        "gallery": [
            ("disc", "The Disc tab shows how full the disc is and what takes up the room."),
            ("chapters", "Marking chapters while the film plays."),
            ("extras", "Extras on the same disc as the film."),
            ("burn", "Burn a Disc (alpha)."),
        ],
        "install_note": "Open the disk image and drag Lacquer to Applications. Needs an Apple Silicon Mac with macOS 13 Ventura or later. FFmpeg and tsMuxeR are built in, so there's nothing else to install.",
        "faq": [
            ("What can I give it?", "A ProRes, DNxHR, H.264 or HEVC master. Lacquer uses a 5.1 track as is and combines six mono tracks into 5.1."),
            ("What does it make?", "A BDMV folder, a disc image you can upload to a duplicator, or an M2TS for Toast. It can also burn a BD-R or BD-RE (alpha)."),
            ("Do I need to install FFmpeg?", "No. FFmpeg and tsMuxeR are built in."),
        ],
    },
}

def esc(text):
    return html.escape(text, quote=True)


def head(*, title, description, path, root, image, extra_ld=None):
    url = SITE + path
    ld = [{
        "@context": "https://schema.org", "@type": "Organization",
        "name": "MindInMotion", "url": SITE + "/",
        "logo": SITE + "/assets/mindinmotion-logo.png",
    }]
    if extra_ld:
        ld.append(extra_ld)
    blocks = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>"
                       for x in ld)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MindInMotion Software">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{root}assets/mindinmotion-logo.png">
<link rel="preload" href="{root}assets/fonts/libre-franklin-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css?v={CSS_VERSION}">
{blocks}
</head>
"""


def masthead(root, current=None):
    links = "".join(
        f'<a href="{root}{slug}/"{" aria-current=\"page\"" if slug == current else ""}>{esc(APPS[slug]["name"])}</a>'
        for slug in ORDER)
    home = "./" if root == "" else root
    return f"""<header class="masthead">
  <div class="wrap">
    <a class="wordmark" href="{home}"><img src="{root}assets/mindinmotion-logo.png" alt="" width="30" height="30">MindInMotion Software</a>
    <nav aria-label="Apps">{links}</nav>
  </div>
</header>"""


def shot(slug, root, *, lazy, wide=False, link=None):
    app = APPS[slug]
    from PIL import Image  # only for the real pixel sizes
    pic = app.get("shot", slug)
    w, h = Image.open(ROOT / f"assets/shots/{pic}-1600.webp").size
    loading = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    sizes = "(max-width: 1280px) 94vw, 1200px" if wide else "(max-width: 1000px) 94vw, 784px"
    img = (f'<img src="{root}assets/shots/{pic}-1600.webp" '
           f'srcset="{root}assets/shots/{pic}-800.webp 800w, {root}assets/shots/{pic}-1600.webp {w}w" '
           f'sizes="{sizes}" width="{w}" height="{h}" alt="{esc(app["shot_alt"])}"{loading}>')
    if link:
        img = f'<a href="{link}" aria-label="More about {esc(app["name"])}">{img}</a>'
    return f'<figure class="shot">{img}</figure>'


def footer(root):
    links = "".join(f'<a href="{root}{slug}/">{esc(APPS[slug]["name"])}</a>' for slug in ORDER)
    return f"""<footer>
  <div class="wrap">
    <div>
      <p class="foot-h"><img src="{root}assets/mindinmotion-logo.png" alt="" width="24" height="24">MindInMotion</p>
      <p>MindInMotion is a film and video production company in Baltimore. See our work at <a href="https://mindinmotion.tv/">mindinmotion.tv</a>.</p>
      <p class="fine">Copyright MindInMotion LLC. Cold Open, Backlot and Lacquer are open source under GPL-3.0, and Dumptruck under Apache-2.0. Writers Block is free to use under the MIT license; its source code is not published. No warranty. Third-party components keep their own licenses, listed in each release.</p>
    </div>
    <nav aria-label="All apps"><p class="foot-h">Apps</p>{links}<a href="https://github.com/MIM18-code">GitHub</a></nav>
  </div>
</footer>
<script src="{root}assets/site.js" defer></script>
</body>
</html>
"""


def download_button(slug):
    rel = RELEASES[slug]
    return (f'<a class="button" data-app="{slug}" data-href="dmg" href="{rel["dmg"]}">Download '
            f'<small><span data-app="{slug}" data-field="size">{rel["size"]}</span></small></a>')


def build_index():
    parts = [head(
        title="Free Mac apps for filmmakers | MindInMotion Software",
        description="Free Mac apps for filmmakers from MindInMotion: write a script, dictate into Final Draft, budget and schedule the shoot, back up camera cards and make a Blu-ray.",
        path="/", root="", image="assets/og/index.png",
        extra_ld={"@context": "https://schema.org", "@type": "WebSite",
                  "name": "MindInMotion Software", "url": SITE + "/"})]
    parts.append('<body>\n' + masthead("") + """
<main class="wrap">
<section class="intro">
  <h1>Free Mac apps for filmmakers</h1>
  <p>Made by <a href="https://mindinmotion.tv/">MindInMotion</a>, a film and video production company in Baltimore. Four of the five are open source, and all of them need an Apple Silicon Mac.</p>
</section>
""")
    first = True
    for slug in ORDER:
        app, rel = APPS[slug], RELEASES[slug]
        parts.append(f"""<section class="app" id="{slug}" aria-labelledby="{slug}-title">
  <div class="app-text">
    <div class="app-head">
      <img src="{app["icon"]}" alt="" width="52" height="52">
      <h2 id="{slug}-title"><a href="{slug}/">{esc(app["name"])}</a></h2>
    </div>
    <p class="tagline">{esc(app["tagline"])}</p>
    <p class="summary">{esc(app["summary"])}</p>
    <div class="actions">
      {download_button(slug)}
      <a class="more" href="{slug}/">More about {esc(app["name"])}</a>
    </div>
    <p class="fineprint">Version <span data-app="{slug}" data-field="version">{rel["version"]}</span>. {esc(app["macos"])}. {app["license"]}.</p>
  </div>
  {shot(slug, "", lazy=not first, link=f"{slug}/")}
</section>
""")
        first = False
    parts.append("</main>\n" + footer(""))
    (ROOT / "index.html").write_text("".join(parts))


def media_size(path):
    from PIL import Image
    return Image.open(ROOT / path).size


def clips_section(slug, root):
    app = APPS[slug]
    if "clips" not in app:
        return ""
    figures = []
    for name, title, *caption in app["clips"]:
        # Guide walkthroughs already have on-screen instructions timed for normal playback.
        walkthrough = name.startswith("guides/")
        video = name if walkthrough else f"assets/video/{slug}-{name}"
        w, h = media_size(f"{video}.webp")
        figure = f'<figure class="walkthrough" id="{pathlib.Path(name).name}">' if walkthrough else "<figure>"
        track = f'<track kind="captions" src="{root}{video}.vtt" srclang="en" label="English">' if walkthrough else ""
        figures.append(
            f'{figure}<video controls muted playsinline preload="none" width="{w}" height="{h}" '
            f'poster="{root}{video}.webp" aria-label="{esc(title)}">'
            f'<source src="{root}{video}.mp4" type="video/mp4">{track}</video>'
            f"<figcaption>{esc(caption[0] if caption else title)}</figcaption></figure>")
    hint = ""
    if "guide" in app:
        guide = app["guide"][0].rsplit("/", 1)[0] + "/videos/index.html"
        hint = f'\n      <p class="hint"><a href="{root}{guide}">More videos are in the user guide.</a></p>'
    return f"""<section{" class=\"media\"" if len(figures) > 1 else ""} aria-labelledby="clips-title">
      <h2 id="clips-title">See it work</h2>{hint}
      <div class="clips{" one" if len(figures) == 1 else ""}">
        {chr(10).join("        " + f for f in figures).strip()}
      </div>
    </section>
"""


def gallery_section(slug, root):
    app = APPS[slug]
    if "gallery" not in app:
        return ""
    figures = []
    for name, caption in app["gallery"]:
        w, h = media_size(f"assets/shots/{slug}-{name}-720.webp")
        figures.append(
            f'<figure><a href="{root}assets/shots/{slug}-{name}-1440.webp">'
            f'<img src="{root}assets/shots/{slug}-{name}-720.webp" width="{w}" height="{h}" '
            f'alt="{esc(app["name"])} screenshot" loading="lazy" decoding="async"></a>'
            f"<figcaption>{esc(caption)}</figcaption></figure>")
    title = "More screenshots" if len(figures) > 1 else "Another screenshot"
    return f"""<section{" class=\"media\"" if len(figures) > 1 else ""} aria-labelledby="gallery-title">
      <h2 id="gallery-title">{title}</h2>
      <div class="gallery{" one" if len(figures) == 1 else ""}">
        {chr(10).join("        " + f for f in figures).strip()}
      </div>
    </section>
"""


def install_section(slug, root):
    app, rel = APPS[slug], RELEASES[slug]
    out = [f"""<section id="install" aria-labelledby="install-title">
      <h2 id="install-title">Install</h2>
      <div>
      <p>{esc(app["install_note"])}</p>
      <p class="actions">{download_button(slug)}</p>
"""]
    if "guide" in app:
        page, bundle = app["guide"]
        out.append(f"""      <p>The <a href="{root}{page}">{esc(app["name"])} user guide</a> has screenshots and captioned walkthroughs. You can also <a href="{root}{bundle}" download>download the whole guide</a> to read offline.</p>
""")
    tech = []
    if "brew" in app:
        tap = app["brew"]
        tech.append(f"""        <h3>Homebrew</h3>
        <div class="code">
          <pre id="brew-{slug}">brew tap MIM18-code/{tap}
brew trust MIM18-code/{tap}
brew install --cask {tap}</pre>
          <button class="copy" type="button" data-copy="brew-{slug}">Copy</button>
        </div>
        <p class="small">{app["brew_note"]}</p>
""")
    if "clone" in app:
        tech.append(f"""        <h3>Build from source</h3>
        <div class="code">
          <pre id="src-{slug}">git clone {app["clone"]}</pre>
          <button class="copy" type="button" data-copy="src-{slug}">Copy</button>
        </div>
        <p class="small">The README walks through the Python engine, FFmpeg and the SwiftUI app build.</p>
""")
    rows = []
    if "repo" in app:
        rows.append(f'<li><a href="{app["repo"]}">Source code</a><span class="aside">{app["license"]}, on GitHub</span></li>')
    if "source" in rel:
        label = "Source archive" if "repo" in app else "Source code"
        note = rel["source_note"] if "repo" in app else f'{app["license"]}, {rel["source_note"]}'
        rows.append(f'<li><a data-app="{slug}" data-href="source" href="{rel["source"]}">{label}</a><span class="aside">{note}</span></li>')
    if "sums" in rel:
        rows.append(f'<li><a data-app="{slug}" data-href="sums" href="{rel["sums"]}">SHA-256 checksums</a><span class="aside">App release files</span></li>')
    if "guide" in app:
        rows.append(f'<li><a href="{root}downloads/GUIDE-SHA256SUMS">Guide checksums</a><span class="aside">SHA-256 for the guide ZIPs</span></li>')
    rows.append(f'<li><a data-app="{slug}" data-href="release" href="{rel["release"]}">Release notes</a><span class="aside">On GitHub</span></li>')
    has_source = "repo" in app or "source" in rel
    if "brew" in app:
        summary = "Homebrew, source code and checksums"
    elif has_source:
        summary = "Source code and checksums"
    else:
        summary = "Checksums and release notes"
    out.append(f"""      <details class="tech">
        <summary>{summary}</summary>
{"".join(tech)}        <ul class="links">
          {chr(10).join("          " + r for r in rows).strip()}
        </ul>
        <p class="hash" data-app="{slug}" data-field="sha" data-file="{rel["dmg_file"]}">DMG SHA-256: {rel["sha256"]}</p>
      </details>
      </div>
    </section>
""")
    return "".join(out)


def build_app(slug):
    app, rel = APPS[slug], RELEASES[slug]
    root = "../"
    ld = {
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": app["name"], "description": app["description"],
        "url": f"{SITE}/{slug}/",
        "applicationCategory": app["category"],
        "operatingSystem": app["macos"].replace("macOS", "macOS").split(" or later")[0] + " or later (Apple Silicon)",
        "softwareVersion": rel["version"],
        "downloadUrl": rel["dmg"],
        "license": "https://spdx.org/licenses/" + {"GPL-3.0": "GPL-3.0-only"}.get(app["license"], app["license"]) + ".html",
        "image": f"{SITE}/{app['icon']}",
        "screenshot": f"{SITE}/assets/shots/{app.get('shot', slug)}-1600.webp",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": {"@type": "Organization", "name": "MindInMotion", "url": SITE + "/"},
    }
    features = "".join(f"        <div><dt>{esc(label)}</dt><dd>{body}</dd></div>\n" for label, body in app["features"])
    note = f'<p class="note">{esc(app["note"])}</p>\n    ' if "note" in app else ""
    size_note = f' {esc(app["size_note"])}' if "size_note" in app else ""
    guide_link = f'<a class="more" href="{root}{app["guide"][0]}">User guide</a>' if "guide" in app else ""
    if "setup_link" in app:
        target, label = app["setup_link"]
        guide_link += f'\n        <a class="more" href="#{esc(target)}">{esc(label)}</a>'
    extras = ""
    if "extras" in app:
        intro, items = app["extras"]
        extras = ('<section aria-labelledby="extras-title">\n      <h2 id="extras-title">Optional extras</h2>\n'
                  f"      <div>\n      <p>{esc(intro)}</p>\n      <ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>\n      </div>\n    </section>\n    ")
    faq = "".join(f"      <h3>{esc(q)}</h3>\n      <p>{esc(a)}</p>\n" for q, a in app["faq"])
    others = "".join(
        f'<li><a href="{root}{o}/"><img src="{root}{APPS[o]["icon"]}" alt="" width="44" height="44" loading="lazy"><b>{esc(APPS[o]["name"])}</b><span>{esc(APPS[o]["tagline"])}</span></a></li>'
        for o in ORDER if o != slug)
    page = head(title=app["title"], description=app["description"], path=f"/{slug}/", root=root,
                image=f"assets/og/{slug}.png", extra_ld=ld)
    page += f"""<body>
{masthead(root, slug)}
<div class="wrap">
  <header class="app-top">
    <div>
      <img class="app-icon" src="{root}{app["icon"]}" alt="" width="72" height="72">
      <h1><span class="name">{esc(app["name"])}</span> <span class="what">{esc(app["what"])}</span></h1>
    </div>
    <div>
      <p class="lede">{esc(app["lede"])}</p>
      <div class="actions">
        {download_button(slug)}
        {guide_link}
      </div>
      <p class="fineprint">Version <span data-app="{slug}" data-field="version">{rel["version"]}</span>. {esc(app["macos"])}, Apple Silicon. Free, {app["license"]}.{size_note} <a href="#install">Other ways to install</a></p>
    </div>
  </header>
  {shot(slug, root, lazy=False, wide=True)}
  <main class="page">
    {note}<section aria-labelledby="features-title">
      <h2 id="features-title">What it does</h2>
      <dl class="features">
{features}      </dl>
    </section>
    {clips_section(slug, root)}{gallery_section(slug, root)}{extras}<section class="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">Questions</h2>
      <div>
{faq}      </div>
    </section>
    {install_section(slug, root)}  </main>
  <nav class="others" aria-label="The other apps">
    <h2>The other apps</h2>
    <ul>{others}</ul>
  </nav>
</div>
"""
    page += footer(root)
    out = ROOT / slug
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page)


def build_meta():
    urls = ["/"] + [f"/{slug}/" for slug in ORDER] + ["/guides/cold-open/", "/guides/backlot/"]
    body = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    page = head(title="Page not found | MindInMotion Software",
                description="That page isn't here. The five MindInMotion apps are listed on the home page.",
                path="/404.html", root="/", image="assets/og/index.png")
    page = page.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    page += ('<body>\n' + masthead("/") + '<div class="wrap">' + """
<section class="intro">
  <h1>That page isn't here</h1>
  <p>It may have moved when each app got a page of its own. <a href="/">The five apps are listed on the home page.</a></p>
</section>
<div class="page-end"></div>
</div>
""" + footer("/"))
    (ROOT / "404.html").write_text(page)


def build_og():
    """Share images: the name, one line about it, and the app's window, on black like the site."""
    from PIL import Image, ImageDraw, ImageFont
    ink, soft, line = "#ffffff", "#c8c8c8", "#3a3a3a"

    def face(size, weight):
        font = ImageFont.truetype(str(ROOT / "assets/fonts/libre-franklin-latin.woff2"), size)
        font.set_variation_by_axes([weight])
        return font

    def window(slug, width):
        shot = APPS[slug].get("shot", slug)
        s = Image.open(ROOT / f"assets/shots/{shot}-1600.webp").convert("RGB")
        s = s.resize((width, round(s.height * width / s.width)), Image.LANCZOS)
        frame = Image.new("RGB", (s.width + 2, s.height + 2), line)
        frame.paste(s, (1, 1))
        return frame

    out = ROOT / "assets/og"
    out.mkdir(exist_ok=True)
    for slug in ORDER:
        app = APPS[slug]
        im = Image.new("RGB", (1200, 630), "black")
        d = ImageDraw.Draw(im)
        d.text((60, 44), app["name"], font=face(80, 700), fill=ink)
        d.text((62, 150), app["what"], font=face(34, 430), fill=soft)
        im.paste(window(slug, 1080), (60, 226))
        im.save(out / f"{slug}.png", optimize=True)
    im = Image.new("RGB", (1200, 630), "black")
    d = ImageDraw.Draw(im)
    d.text((60, 44), "Free Mac apps for filmmakers", font=face(72, 700), fill=ink)
    d.text((62, 144), ", ".join(APPS[s]["name"] for s in ORDER), font=face(32, 430), fill=soft)
    im.paste(window("backlot", 800), (460, 290))
    im.paste(window("cold-open", 800), (60, 226))
    im.save(out / "index.png", optimize=True)


if __name__ == "__main__":
    build_index()
    for slug in ORDER:
        build_app(slug)
    build_meta()
    build_og()
    print("built index.html,", ", ".join(f"{s}/index.html" for s in ORDER), "sitemap.xml, robots.txt, 404.html and share images")
