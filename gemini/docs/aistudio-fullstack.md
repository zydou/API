> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Develop full-stack apps in Google AI Studio

Google AI Studio now supports full-stack development, enabling you to build
applications that go beyond client-side prototypes. With a
server-side runtime, you can manage secrets, connect to external APIs, and build
real-time multiplayer experiences.

## Server-side runtime {#server-side}

Google AI Studio applications can now include a server-side component (Node.js).
This lets you:

- **Execute server-side logic**: Run code that shouldn't be exposed to the
  client.

- **Access npm packages**: The [Antigravity Agent](https://antigravity.google/docs/agent)
  can install and use packages from the vast npm ecosystem.

- **Handle secrets**: Securely use API keys and credentials.


### Use npm packages {#use-npm-packages}

You don't need to manually run `npm install`. Simply ask the Agent to add
functionality that requires a package, and it will handle the installation and
import.

**Example**: > "Use `axios` to fetch data from the external API."

## Manage secrets securely {#secrets}

With server-side code and secrets management, you can now build apps that
interact with the world.

### Gemini API key {#gemini-api-key}

When you create a new app that uses the Gemini API, AI Studio automatically
configures your `GEMINI_API_KEY` as a server-side secret — no manual setup
required. You can view this key in the **Secrets** panel in Settings. Your
app's Gemini API calls are made from server-side code using this key, so
it is never exposed in the browser.

### Third-party API keys {#third-party-keys}

For other services, you can add API keys manually:

- **Third-party APIs**: Connect to services like Stripe, SendGrid, or custom
  REST APIs.

- **Databases**: Connect to external databases (e.g., via Supabase, Firebase,
  or MongoDB Atlas) to persist data beyond the session.


When building real-world apps, you often need to connect to third-party services
(like Twilio, Slack, or databases) that require API keys. You can add keys
manually with the following steps:

1. **Add a secret**: Go to the **Settings** menu in Google AI Studio and look
   for the Secrets section.

2. **Store your key**: Add your API keys or secret tokens here.

3. **Access in code**: The Agent can write server-side code that accesses these
   secrets securely (typically via environment variables), ensuring they are
   never exposed to the client-side browser.


When needed, the agent will
also show a card in the chat prompting you to add keys whenever a new secret is
needed or when a key new key is detected in the project's env variables.

### Firebase integration for database & authentication {#firebase-integration}

Google AI Studio now makes it easy to add a database or authentication to your
app through a
[Firebase integration](https://firebase.google.com/docs/ai-assistance/ai-studio-integration).
The Antigravity Agent can provision and set up the following services for you
automatically:

- **Firestore database**: a flexible, scalable NoSQL cloud database to store
  and sync data for client- and server-side development.

- **Firebase Authentication**: allow your users to securely sign in to your
  application using "Sign in with Google" flows.


Simply ask the agent to "add a database to my app" or "set up Google Sign-in",
and it will handle the necessary configuration and code generation for you. When
building [Android apps](/docs/aistudio-android#firebase-integration), the
Firebase integration also provisions **Firebase AI Logic** and **Firebase App
Check** for secure client-side Gemini API calls.

Firebase lets you start for free, and optionally scale with a paid account
whenever you're ready for more quota or to use paid features. If your app uses a
Starter Tier project, review
[Starter Tier limitations](/docs/aistudio-fullstack#starter-tier-limitations)
for supported authentication methods, storage, IAM, and Firestore quota upgrade
steps.

## Google Workspace APIs {#workspace}

Google AI Studio lets you build apps that connect to Google Workspace APIs, so
your users can work with their real data: emails, spreadsheets, documents,
calendar events, and more, all within your app. You no longer need to set up a
Google Cloud project, configure OAuth, or manage your API manually.

### How it works {#workspace-how}

You can add a Workspace integration in two ways:

- **Describe it in the chat panel**: Just tell the agent what you want in the
  chat panel at the bottom. For example, *"Build an expense tracker that logs
  receipts to my Google Sheet"* or *"Create a dashboard that summarizes my
  unread Gmail messages."*
- **Select from the integrations panel**: Open the **Integrations** panel in
  the right-hand sidebar of Build mode and enable the Workspace app you want to
  connect.

When you add a Workspace app, AI Studio automatically:

1. Wires up the necessary Google API for your app.
2. Generates the server-side code to call the API.
3. Adds a secure "Sign in with Google" flow so end users of your app can
   authorize access to their own data.

### Supported apps {#workspace-apps}

The following Google Workspace apps are available:

| App | What you can build |
| --- | --- |
| Google Calendar | Read, create, and manage events and calendars |
| Google Chat | Read and interact with conversations and group spaces |
| Google Docs | Create, read, update, and format documents |
| Google Drive | Organize, search, and manage files and folders |
| Google Forms | Create surveys, update questions, and retrieve responses |
| Gmail | Read, send, and manage email content |
| Google Keep | Manage notes, lists, and attachments |
| Google Meet | Schedule and manage video calls |
| Contacts | Sync and manage contacts |
| Google Sheets | Read, write, and format spreadsheet data |
| Google Slides | Create and modify presentations |
| Google Tasks | Create, manage, and organize tasks |

### Authentication and permissions {#workspace-auth}

As the builder, you don't need to configure OAuth clients, manage credentials,
or set up a Google Cloud project. AI Studio handles all of this for you.

Apps with Workspace APIs integrated use "Sign in with Google" to authenticate
end users. When a user opens your app, they are prompted to sign in and grant
the specific permissions your app needs (for example, read-only access to their
calendar, or the ability to edit a spreadsheet). Your app only accesses the
data of the person using it. Each user authorizes access to their own account.

### Example prompts {#workspace-examples}

Here are a few ideas to get started with Workspace integrations:

- *"Build an app that reads my Google Calendar and drafts prep emails in
  Gmail for each meeting."*

- *"Create a tool that takes a Google Doc and generates a 5-slide summary
  presentation in Google Slides."*

- *"Make an expense tracker where I upload a receipt, Gemini extracts the
  details, and it logs a new row in my Google Sheet."*


### Set up OAuth {#oauth-setup}

One key use case for secrets management is to set up OAuth to connect to other
websites or apps. When your prompt includes instructions about connecting to a
3rd party app that requires OAuth authentication, the agent will provide
instructions on how to set up OAuth for that application. These instructions
will include the necessary callback URLs to configure your OAuth Application.
You can also find the callback URLs under **Integrations** in the Settings
panel.

## Build multiplayer experiences {#multiplayer}

The full-stack runtime enables real-time collaboration features.

- **Real-time state**: You can ask the Agent to build features like "a live
  chat," "a collaborative whiteboard," or "a multiplayer game."

- **Synced sessions**: The server manages the state, allowing multiple users
  to interact with the same application instance in real-time.


**Example prompt**: > "Make this a multiplayer game where players can see each
other's cursors."

### Tips for testing multiplayer apps {#testing-multiplayer}

You can test multiplayer mode in two ways before deploying your app.

1. Open your app in Google AI Studio Build mode in multiple tabs. When
   developing in Build mode, your app is in a dev container. Opening the
   app in multiple tabs will let you simulate multiple players using your app.

2. Share the app with others using the **Share** menu at the top right.
   then use the **Shared URL** from the **Integrations**
   tab of the **Share** menu to use the app with the players that you've shared
   your app with.


## Best practices {#best-practices}

- **Gemini API calls**: Your `GEMINI_API_KEY` is automatically configured as a
  server-side secret. Make Gemini API calls from your server-side code using
  this key. You can view it in the **Secrets** panel.

- **Secrets security**: Always use the Secrets manager for sensitive keys.
  Never hardcode them in your files.

- **Separation of concerns**: Keep your UI logic in the client-side framework
  (React/Angular) and your business logic/data handling on the server side.

- **Error handling**: Ensure your server-side code robustly handles errors
  from external API calls to prevent the app from crashing.


## Limitations {#limitations}

### Starter Tier limitations {#starter-tier-limitations}

Google manages your [Google Cloud Starter Tier](https://docs.cloud.google.com/docs/starter-tier)
project and enforces fixed limits until you
[upgrade in place](/docs/aistudio-deploying#standard-deployment) to a paid
Google Cloud project:

* **Published apps and scaling:** Publish up to 10 apps across your Starter Tier
  project. Each Cloud Run service runs at most 1 instance and scales to zero
  when idle.
* **Domains:** Apps use free `.ai.studio` subdomains. Custom domains require a
  paid Google Cloud project.
* **Storage and secrets:** Starter Tier doesn't include Firebase Storage or
  Secret Manager.
* **IAM and Google Cloud APIs:** You can't edit project IAM roles, create
  service accounts, or enable extra Google Cloud APIs (such as
  `iamcredentials.googleapis.com`). Because you can't grant IAM roles,
  server-side Firebase Admin SDK calls that require IAM permissions don't work.
* **Authentication providers:** Firebase Authentication supports Google Sign-In,
  email and password, and anonymous sign-in only. Phone/SMS and SAML sign-in
  require an upgrade.
* **Project deletion:** You can't delete a Starter Tier project without
  upgrading it first. Delete individual apps, services, or stored data instead.
  Idle Starter Tier projects cost nothing and don't count toward your personal
  Google Cloud project quota.
* **Upgrading in place:** Starter Tier projects don't appear on the AI Studio
  **Projects** page. To upgrade without downtime, open
  `https://console.cloud.google.com/welcome?project={PROJECT_ID}` with your
  project ID and attach a Cloud Billing account. If your project uses Firestore,
  also open **Databases & Storage > Firestore** in the
  [Firebase console](https://console.firebase.google.com/) and click **Upgrade
  database** to lift the daily shared quota cap.

## What's next {#whats-next}

- [Build apps in Google AI Studio](/docs/aistudio-build-mode)
- [Publish your app in Google AI Studio](/docs/aistudio-deploying)
- [App Gallery](https://aistudio.google.com/apps?source=showcase)

