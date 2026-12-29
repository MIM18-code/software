# Setup and AI providers

You can create projects, add scenes by hand, arrange a schedule and edit budgets without AI or extra downloads. Start with [the empty practice project](getting-started.md) if you have just installed Backlot.

You only set up the optional features you use. A warning about one missing tool does not stop the rest of Backlot from working.

## What each task needs

| Task | Required for this task | Required for the empty practice project? |
| --- | --- | --- |
| Manual scenes, scheduling, budgets, contacts and draft forms | Backlot | Yes |
| AI suggestions | A working local model, a ChatGPT connection with plan usage, or a supported API key | No |
| Script import, tagged FDX export and actor sides | Built into Backlot | No extra setup |
| Saving PDFs and issuing call sheets | Built into Backlot | No extra setup |
| Gorilla workbooks, budget XML and schedule XML | Separate budget-export tools not included in the current installer | No |
| In-app call-sheet email and receipt confirmations | An email service and a configured confirmation site | No |

Backlot includes script import, tagged FDX export, sides and PDF output. Gorilla workbooks and the budget and schedule XML files need separate tools. Without them, those buttons stay disabled. AI setup does not install those tools.

## Connect an agent

Open your project on the host Mac. Choose **File > Connect an Agent… > Copy MCP Setup** and paste the setup into a trusted client’s MCP settings. The agent can read and edit this project. You still approve messages to the crew in Backlot. The setup includes the command and project path. It leaves out credentials.

The Mac app includes a command you can run in Terminal with [Node.js](https://nodejs.org/en/download). Replace the project path with your own.

```sh
cli="/Applications/Backlot.app/Contents/Resources/app/bin/backlot"
project="$HOME/Documents/My Film/project.json"
"$cli" tools
"$cli" tools project_transact
printf '%s\n' '{"path":"/revision"}' | "$cli" call project_read --project "$project" --input - --json
```

`tools` lists the commands. Add a tool name to see its fields. Pass a JSON object with `--input file.json` or pipe it with `--input -`. The last example prints the saved revision. Use that number as `expectedRevision` in `project_transact`. If someone saved a newer revision, read the project again and review the change before retrying. A retry of the same transaction can return `replayed: true`.

Give `project_export` an absolute output path inside the project folder. To start a project or open a portable copy, use `project_create` or `project_open_zip` with the destination in the input. Omit `--project` for those two calls.

For `breakdown_import`, open the project in Backlot or run `"$cli" serve --project "$project"` in a second terminal, and keep it open until you apply the import. Check the preview, then send the same input again with `plan: false` and the returned `planToken`. If no project is open, a standalone call returns `previewOnly`. If you restart the service, edit the script, or change your import choices, run a new preview first. When you finish, stop the service with Ctrl-C.

For an MCP client, run `"$cli" mcp --project "$project"`. Open the project in the Backlot window first to review requests to contact the crew. Only someone at the host Mac can [approve them](projects-and-sending.md#review-a-crew-message).

## Choose whether you want AI

AI is optional. It helps with tasks such as suggested breakdown elements and synopses. You can dismiss its setup and continue editing the project.

| Choice | What you need | What happens to the project text you submit |
| --- | --- | --- |
| Run on this Mac | Ollama and a downloaded local model | The AI request stays on this Mac. |
| Your ChatGPT plan | Sign in and enable plan usage | The request goes to your selected ChatGPT connection under its plan limits. |
| Your own API key | A key from Anthropic, OpenAI or Google | The request goes to that provider and uses its separately billed API service. |

A Claude Pro or Max subscription is not a provider option. Your own Anthropic API key works, and Anthropic bills it separately.

Pick one provider. Backlot does not silently switch between your local model, plan or API billing. Responses name the provider and model that answered. Saved account connections and keys are kept on this Mac, outside the project file. Cloud requests use that provider's connection.

## Guided AI setup

Click the AI pill at the top, then Set up AI…. The sheet also appears when an AI assist needs setup.

![Backlot AI setup choices](images/ai-setup.png)

Backlot 0.7.0 beta 7 has no **Set up AI…** button. Update Backlot or follow the steps for that version below.

### Use your ChatGPT plan

1. Click Continue with ChatGPT. Complete the sign-in in the browser, then return to Backlot.
2. If asked, click Enable ChatGPT plan usage. Being signed in without plan usage is not enough to run an assist.
3. If already signed in, click Use ChatGPT. Choose an available model when prompted. Backlot can reuse an existing model choice if it is still available.
4. Wait for ChatGPT is ready, then click Done.

If the browser sign-in is canceled, return to the sheet and try Continue with ChatGPT again. If it still says it is waiting, click Cancel sign-in first. If the account offers no models, click Try again; if the list remains empty, close the sheet and continue without AI or choose another provider. Project editing does not depend on completing this sign-in.

### Run AI on this Mac

1. If the sheet shows Download Ollama, click it. Install and open the downloaded Ollama app, then return to Backlot. This button opens the download page; it does not perform the installation for you.
2. If the sheet shows Start Ollama, click it. If starting fails, open Ollama from Applications and return to the sheet.
3. Click Download (3.3 GB) when offered. This is an optional model download, separate from Backlot's installer. Stay online while it downloads.
4. Pause stops the current download request. Resume download keeps the downloaded model data. If the download fails, use Retry download after checking the connection and free disk space.
5. If a usable local model is already present while another provider is selected, click Use AI on this Mac.
6. Wait for AI on this Mac is ready, then click Done.

Closing the sheet leaves an active model download running. Not now closes the sheet without requiring you to finish setup. A pending Breakdown request retries after setup is saved successfully.

With AI on this Mac, Backlot can write a one-line synopsis in the background for each scene that has none (the "Write a synopsis for scenes that have none" box in AI settings). It does this only with Ollama on this Mac, never with a cloud provider. If you set the Ollama URL to another computer, background synopses are off, Set up AI does not offer AI on this Mac, and every assist you run sends the scene's script text to that computer, unencrypted if the URL starts with `http://`. To keep script text on this Mac, leave the Ollama URL at `127.0.0.1` or `localhost`.

## AI settings in Backlot 0.7.0 beta 7

Click the AI pill at the top. The settings list the providers directly.

- To skip AI, close settings and continue the practice project.
- For ChatGPT, choose Your ChatGPT plan and Continue with ChatGPT. Complete the browser sign-in, enable plan usage if requested, and choose an available model.
- For local AI, install and open Ollama separately, then install the model named in the settings and use Warm up now. This earlier build does not install Ollama for you. If you do not already know that setup, use the app without AI rather than changing unfamiliar settings to get through the first project.

## Email and confirmation links

In-app call-sheet email needs an email service and a configured confirmation site. You do not need either one to start using Backlot.

To send a sheet without that setup, save the issued PDF and attach it in your usual mail app. Backlot's distribution panel has no attachment-only email mode. See [Call sheets](call-sheets.md).

## Technical configuration reference

Technical configuration and the optional integration notes are included in the source archive on the [Backlot release page](https://github.com/MIM18-code/homebrew-backlot/releases/latest). They are not prerequisites for the practice project.
