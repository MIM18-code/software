# Phone Companion

An iPhone can read the live script, send notes straight into Notes, and send writing, dictation and scene suggestions to the Review inbox on the Mac.

Tools > Phone Companion opens the Phone panel.

## Connect at home (Wi-Fi)

1. Connect the Mac and iPhone to the same Wi-Fi.
2. Open Tools > Phone Companion and check that **Connect through** shows **Home network**. You can skip **Use from anywhere** on the same Wi-Fi.
3. Choose Start phone pairing….
4. In Cold Open on the iPhone, tap **Pair** at the top left (or swipe left), then tap **Scan code** and point at the QR code on the Mac. Or choose **Copy app pairing code** on the Mac and **Paste a pairing code** on the phone.
5. The Phone panel says **iPhone connected**. Choose **Show pairing code** if you need the code again.

A pairing made this way works only while the iPhone is on the same network as the Mac, which usually means your home Wi-Fi. To keep working after you leave the house, pair through Tailscale instead (next section). That pairing works at home too.

The link is encrypted. The QR code carries a secret that never crosses the network, and both devices encrypt everything they send with keys made from it. There is no certificate to install and nothing to choose. Keep the QR code and the copied pairing code private. Anyone who has one can read the script while the pairing lasts.

A one-off pairing expires after two hours. To reconnect after a restart, save the script first and select **Remember this iPhone** before pairing. Keep the port under Advanced unchanged while the phone is remembered.

If the iPhone won't accept a fresh code (for example, an older build asking you to scan the code in the Mac's Phone panel), update Cold Open on the iPhone. An iPhone that an earlier Cold Open remembered over Wi-Fi no longer connects, because that pairing was not encrypted. The Mac lists it with "Pair this iPhone again": pair it again, then revoke the old entry. Takes still waiting on that iPhone can be sent to the Mac by AirDrop first.

### The Table Read page in Safari

The Phone panel can also make a Safari link that plays the table read and controls playback on the Mac. A web page cannot use the encrypted link. If you use Tailscale, choose **Copy Safari link** to open the page over HTTPS. On home Wi-Fi the page is off unless you open Advanced and check Also make a Safari link (not encrypted) before a one-off pairing. Anyone on that Wi-Fi could then read what the page shows and sends. The iPhone app's link stays encrypted either way.

The page keeps working when the script changes on the Mac. Its playback buttons carry on, and a note you send goes through as long as its passage still has the same words. If the words changed, the page keeps your text and asks you to attach it to a passage again.

## Connect from anywhere (Tailscale)

Set up Tailscale on both devices before you leave the Mac. In Phone Companion, open **Use from anywhere**. Choose **Check again** to refresh the checklist.

1. **Install Tailscale on the Mac.** Choose Install Tailscale in the panel.
2. **Sign in.** Open Tailscale on the Mac and sign in, or make an account. Its icon sits in the menu bar.
3. **Turn on MagicDNS.** Choose Open Tailscale's DNS page in the panel. On that page, turn on MagicDNS if it is off. It gives the Mac a name the iPhone can find.
4. **Turn on HTTPS.** On the same page, find HTTPS Certificates and choose Enable HTTPS. Cold Open uses it to encrypt the link. When you pair, Cold Open gets a certificate for the Mac, and certificates are listed in a public record along with the Mac's Tailscale name. If the name says more than you'd like, such as your full name, rename the Mac on Tailscale's Machines page before you pair.
5. **Install Tailscale on the iPhone.** On the pairing screen, tap **Connect away from home**, then **Get Tailscale**. Sign in with the same account as the Mac and allow the VPN configuration when prompted.
6. **Pair through Tailscale.** In the Phone panel, choose Tailscale under Connect through, check Remember this iPhone, choose Start phone pairing…, and confirm with Start Pairing. Scan the QR code in Cold Open on the iPhone. If the panel shows a pairing code instead of **Connect through**, choose **Pair another iPhone** (or **Stop phone link** for a one-off pairing) to show **Connect through** again. The list checks off this step once the iPhone has connected.

An iPhone you already paired at home has to be paired again this way, because a home pairing only ever reaches the Mac on its own network. Do it at home, after everything you wrote has reached the Mac: what is still waiting belongs to the old pairing and is not sent through the new one. On the iPhone, open the script, tap **Status** at the top right and check that nothing says Pending. Then choose Disconnect and pair again, confirm Disconnect, and scan the new code.

When you leave:

- In the Phone panel, check Keep this Mac awake while it shares with an iPhone. Leave Cold Open and the paired script open, and Tailscale connected.
- On a MacBook, leave the lid open and the charger in. A closed lid still puts the Mac to sleep, unless the MacBook is connected to a display. The screen can still turn off and lock.
- Keep Tailscale on in the iPhone.
- If the iPhone can't reach the Mac, what you write waits on the phone and sends when it reaches the Mac again.

The last, optional item on the list is an iCloud Drive folder. Choose it in the Mac's Phone panel, under **Remembered iPhones and Review inbox**, then choose the same folder on the iPhone: open the script, tap **Status**, then tap **Choose iCloud Drive fallback folder**. When the iPhone can't reach the Mac, it saves what you write to that folder. Once iCloud has synced the file to the Mac, it lands in the Review inbox.

## Notes and the Review inbox

**Notes.** Notes sent from the iPhone do not need a script line and skip review on an editable script. They file straight into Notes, pinned to their passage if you picked one (or unattached if that passage changed). On a read-only script, notes wait in the Review inbox instead.

**Review inbox.** Writing, dictation and scene suggestions arrive in the Review inbox linked to their passage, so nothing changes in the script until you review it. When something arrives, the Mac shows a message with a **Review** button, and the status bar counts what is waiting. The inbox sits at the top of the Phone panel until it is empty.

1. On the iPhone, pick a script line to write or dictate, or send a scene suggestion after the Mac's current scene or at the end of the script.
2. On the Mac, accept each item (Accept draft, Save to Cuts for review, or Accept scene) or remove it (Ignore draft or Discard inbox item).
3. If the attached passage changed, place the item at the cursor instead (Insert draft at cursor or Save to Cuts at cursor). If a scene suggestion's destination scene was removed, pick another scene from the list.
4. When the live link reconnects, the iPhone shows which items you accepted or discarded.

The Review inbox holds 100 items per script. When it is full, the iPhone says why and holds new items until you make room.

Items stay in the Review inbox until you accept or discard them, even after sharing stops.

The Cold Open iPhone app saves unfinished writing on the phone. If the app closes before you send, it reopens your text. If pairing ends while you write, copy your text before pairing again. With no Mac paired, tap the line under the note (**Activity**, or the number of notes waiting) to read and copy what the iPhone has saved.

Tools > Stop Phone Link ends a one-off pairing. Remembered iPhones stay connected; to remove one, choose Revoke beside it. The Connect through menu at the top of the panel chooses the path: Tailscale, or Home network (with its address and network name if the Mac has more than one).

## Limits worth knowing

- Opening another script ends a one-off link. A remembered iPhone resumes when its script is open again.
- The Safari page on home Wi-Fi is not encrypted. Use the iPhone app, or Tailscale, for anything private.
- Home Wi-Fi pairing needs a current Cold Open on both the Mac and the iPhone.
