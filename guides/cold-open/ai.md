# Ask and AI setup

Cold Open can answer questions about your script, proofread as you write and suggest how to finish a sentence. You choose whether to apply suggestions from Ask, proofreading and sentence completion.

If you choose a cloud provider, Dictate, Format Draft, Auto-format and iPhone dictation use it by default. To keep formatting on your Mac, choose Settings > AI > Format with > **Only a model on this Mac**.

Auto-format is off by default. When you turn it on, Cold Open sends incoming text to the selected formatter and applies the result automatically. Opening the Phone panel formats plain iPhone dictation and scene suggestions. You review them in the inbox before adding them to the script.

## Choose a provider

Open Settings > AI (Cold Open > Settings…, `⌘,`):

| Provider | What it is | What it costs |
| --- | --- | --- |
| AI on this Mac (Ollama) | Runs on this Mac. Nothing leaves it. | Free. Cold Open can install Ollama and a writing model for you; an existing Ollama installation also works. |
| Sign in with ChatGPT | Uses your own ChatGPT plan through OpenAI's Sign in with ChatGPT for open-source apps | Your plan's limits |
| Anthropic (Claude) | Your own API key | Billed per use by Anthropic |
| OpenAI (API key) | Your own API key | Billed per use by OpenAI |
| Google (Gemini) | Your own API key | Billed per use by Google |

## Guided setup

Choose Tools > Set Up AI…, or Set up AI… in Settings > AI. This sheet also opens when an AI request needs a local model that is not ready.

![The guided AI setup sheet](images/ai-setup.png)

- **Sign in with ChatGPT** opens your browser. If you’re already signed in, choose **Use ChatGPT**. Eligible requests count toward your plan once you enable plan usage.
- **Set up local AI** installs or starts Ollama and downloads a writing model if needed. Allow about 4 GB. If Ollama is already running, choose **Download writing model** or **Use AI on this Mac**.
- **Add an API key in Settings…** opens Settings > AI. Choose your provider and enter your key there.

Choose **Done** when the provider is ready. Ask and breakdown suggestions retry the pending request automatically.

Closing setup leaves a download running. **Pause** keeps completed files. Choose **Resume model download** to continue.

To change the local model or server address, open Settings > AI > Advanced. **Test connection** checks whether the provider responds. Individual requests can still fail or hit your plan’s usage limit.

![AI settings](images/settings-ai.png)

## Ask about the script

Tools > Ask About the Script opens the Ask panel. It searches the text and looks up scenes and characters as it needs them. A note under each answer shows what it used. Quick prompts handle common jobs: Notes on this scene, Summarize this scene, and Find continuity issues (needs ChatGPT or an API key).

Tools > Notes on This Scene, Tools > Summarize This Scene, and Tools > Find Continuity Issues run those checks directly from the menu.

## Proofreading

The Proofread panel (View > Right Sidebar > Proofread) checks as you write and only suggests. Nothing changes until you accept.

Its checks, each switchable in Settings > Spelling & SmartType: character names, script structure, punctuation, spacing, repeated words, capitals and spelling. Tools > Check Scene with AI and Check Script with AI run a full pass on demand; Tools > Next Proofreading Suggestion (`⌘;`) walks the results. With AI on this Mac, that pass looks for typos only, because small local models report continuity problems that aren't there. ChatGPT or an API key also checks continuity.

## Sentence completion

Off by default. In Settings > AI choose Off, When I press `⌘Return`, or When I pause while typing. With the keyboard mode, Edit > Complete Sentence (`⌘Return`) suggests the rest of the sentence.

## Production questions from Backlot

In Settings > AI, set **Backlot project**:

1. Click **Choose…**.
2. Select your Backlot project folder (or the `project.json` file inside it).

Ask then answers production questions with that project's data. Neither app changes anything in the other's files for this.

## Connect another AI app on your Mac

For a saved file, you can [inspect the script and preview edits in Terminal](exports.md#inspect-or-edit-a-saved-script). That works without sharing a live window.

An AI app that accepts local MCP servers can work with the script in one Cold Open window. You can use this separately from Settings > AI.

1. Open the script, then choose **Tools > AI Apps…**. Expand **Connect an AI app**.
2. Click **Copy settings**. Add the Cold Open entry to the other app’s MCP settings. Keep any servers already listed there. If the app takes the command and arguments separately, use the path shown under `command` and the argument `mcp`. If you installed Cold Open with Homebrew and the other app can find it on your path, you can also use `cold-open` as the command.
3. Click **Share this script**. In the other app, ask for the scene list. Cold Open asks before releasing any text. Click **Allow** only if you just started the request.
4. Try “Find the first mention of the ferry and show me the line.” You can also ask the app to suggest a replacement. Review the original and suggested wording in Cold Open. **Apply edit** changes one paragraph. **Dismiss** leaves it alone. If a co-writer changed the line in the meantime, ask for a fresh suggestion.
5. Try “Move the two dock scenes together before the first car scene.” Check the scene order and destination in **Suggested scene move**. If the move changes an act’s length, you’ll see the current and projected page counts. Choose **Move scenes** to apply the move or **Dismiss** to leave the script alone. If the draft changed, dismiss the suggestion and ask again.
6. Click **Stop sharing** in the panel when finished. Closing the window or switching scripts also ends the connection. Click the sharing message at the bottom of the window to get back to the panel.

For a scene move, the app uses the scene IDs from `cold_open_outline` and calls `cold_open_propose_scene_move` with `sceneIds`, `beforeSceneId` and a reason. Use `null` for the end of the script. The reply `awaiting_writer` means the writer still has to decide. Scene moves require an unnumbered, unlocked draft. With Track Changes on, a move you approve is marked **Suggested via AI Apps** and shows your name as the approver.

An approved app can read unsaved screenplay text and may send it to its own provider. The connection omits the title page, notes, omitted scenes and planning material. It has no commands to open, save, export or delete files. Cold Open starts with sharing off.

## Where your script goes

Cold Open’s built-in AI features send script text to the provider you choose in **Settings > AI**. Setting up a provider counts as permission, so Cold Open doesn't ask again for each feature. If you run Ollama on this Mac, your text stays there. Cold Open doesn't send script notes for casting help, sentence completion, card summaries, or breakdown suggestions. The Ask panel shows the active provider in its header and the model under each answer.

## Video walkthrough

[AI setup options](videos/ai-setup.mp4) · [Captions](videos/ai-setup.srt). See [video notes and draft narration](videos/index.md).
