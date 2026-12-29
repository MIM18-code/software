# Co-writing

Co-writers edit the same draft. Each writer has a separate cursor. You can also send a read-only invite.

![Co-writing panel](images/panel-collab.png)

## Share

Before you share, ask every writer to choose **Cold Open > Check for Updates…** and install any available update. Even if the host has updated, a writer on an older version can still change a paragraph’s type for everyone by pressing Undo.

Open the script and choose **File > Share for Co-writing**. Choose [the same network](#on-the-same-network) if you’re both on the same Wi-Fi. Otherwise, follow the [Tailscale steps](#in-another-city-tailscale) below. If your team runs its own server, see [your own relay](#in-another-city-your-own-relay).

Keep your Mac awake and the script open while you write together. **Waiting for a co-writer** means nobody else has joined yet. Once they join, you’ll see both names in the Co-writing panel.

## On the same network

Choose **On the same Wi-Fi or local network**. If you see **On this Mac only**, connect to the same trusted network as your co-writer first. Send the [script invite](#open-the-script) privately. You can skip Tailscale.

## In another city: Tailscale

The first time you write together, you usually send two links. The Tailscale link lets your co-writer’s computer reach your Mac. The Cold Open invite opens the script.

<video controls playsinline preload="none" width="1280" style="max-width:100%;height:auto" poster="videos/cowriting-tailscale.webp" aria-label="How two writers connect over Tailscale in 48 seconds" src="videos/cowriting-tailscale.mp4"></video>

[Download the video](videos/cowriting-tailscale.mp4) · [Captions](videos/cowriting-tailscale.srt)

Both writers [install Tailscale](https://tailscale.com/download/mac), sign in with **separate accounts** and turn it on. Signing in alone doesn’t invite anyone to the script. In Cold Open, choose **In a different location (over the internet)**. If you see **Check Tailscale on this Mac**, click it.

### Connect the Macs

If your co-writer can already reach this Mac through Tailscale, [skip to the script invite](#open-the-script).

1. **You** open [Tailscale Machines](https://console.tailscale.com/admin/machines) in your browser. Find the Mac with the same address Cold Open shows in the Co-writing panel.
2. Click the three dots next to that Mac and choose **Share**. On the **Copy invite link** tab, leave **Reusable link** off. Click **Copy share link** and send it privately to your co-writer.
3. **Your co-writer** opens that link in a browser, signs in with their own account and accepts. You can check for their name in the Mac’s **Share** window.

Only share your Mac with someone you trust. Tailscale can also let them reach other services running on this Mac. If either of you uses a work account and can’t share or accept, ask your Tailscale administrator. See [Tailscale’s sharing instructions](https://tailscale.com/docs/features/sharing).

### Open the script

1. **You** click **Copy** next to **Editing invite** in Cold Open. Send that link privately. For someone who only needs to follow along, send the **Read-only invite** instead.
2. **Your co-writer** opens the link in Cold Open and clicks **Join**. If their messaging app shows plain text, they choose **File > Join Co-writing Session…**, paste the entire link starting with `screenplay://` and click **Join**.

**Stop sharing** ends the script session. To remove Tailscale access too, open [Machines](https://console.tailscale.com/admin/machines), choose **Share** for this Mac, click the three dots next to your co-writer and choose **Revoke invite**.

## In another city: your own relay

Settings > Co-writing has a **Your team's relay address (optional)** box. Leave it blank to share over Wi-Fi or Tailscale. Otherwise run the relay from a clone of this repository after installing its dependencies with `npm install`. It requires the Node version listed in the repository's `package.json`. From the repository root:

```bash
node packages/relay/src/cli.ts --port 4455 --host 0.0.0.0
```

Put the relay address in Settings > Co-writing. The [relay setup instructions](https://github.com/MIM18-code/cold-open/blob/main/packages/relay/README.md) cover its address, TLS and room lifetime. You own the relay; Cold Open and the writers' Macs send script data through it.

## When a co-writer removes your line

If someone deletes or omits the line you are typing in, Cold Open tells you. Keep typing and your words start a new action line there.

## The writer's name

Settings > Co-writing: "Your name, as other writers see it". Set it before you share; co-writers see this name next to edits.

## Folder sync through iCloud or Dropbox

Choose **File > Sync Through Folder** to share a Cold Open file through a synced folder. You can also turn on **Sync through folder** in the Co-writing panel.

1. The status shows only what happened on this Mac. It does not confirm that iCloud or Dropbox uploaded the file or that another Mac received it.
2. Keep a saved local copy and check the receiving draft before relying on the sync.

## Invites and leaving

Use the copy buttons in the Co-writing panel (or Copy Editing Invite and Copy Read-only Invite in the Command Palette) to re-copy invites. A regular read-only invite includes planning material such as notes and pictures. Stop sharing ends a session hosted on your Mac. On a team relay, Leave session disconnects your Mac. Other writers can keep working and the existing invites can still be used. To return to that session, join with an invite you copied earlier. Sharing again starts a new session.

## Let Backlot follow the script

Choose **Copy script invite for Backlot** and send it privately to production. In Backlot, open **Breakdown > Script > Watch for changes…** and paste it there. Production can read script notes, tags, cast names and locked pages. Your storyboard and Brainstorm notes stay out of this copy.

The hosting Mac can see scheduling and call-sheet flags in **Production Changes**. Keep the script open on this Mac. Stopping sharing ends the feed. See [Handoff to Backlot](backlot.md) for how to review and apply an update.
