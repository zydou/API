> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Sync your AI Studio apps with GitHub

Sync your first app to GitHub — [Open in Build](https://ai.studio/build)

### What you need {#what-you-need}

* A Google AI Studio account
* A GitHub account (Free or Pro)
* An existing app or repository to sync

Developer Resources

[Building Managed Agents](/docs/agents) — ai.google.dev

[Gemini 3.7 Flash Developer Guide](/learn/gemini-3-7-flash-developer-guide) — ai.google.dev

You are no longer limited to one-time repository imports or one-way code exports. AI Studio now supports a **two-way sync with GitHub**: push changes you prompted in AI Studio directly to your repo, make edits locally in an IDE or with an agent like Antigravity, receive pull requests from teammates, and pull those changes back into AI Studio!

Syncing GitHub with your AI Studio app has these key benefits:

* **Takes care of Git:** AI Studio handles the active sync for you, no Git commands needed.
* **Full Flexibility:** You control which apps to integrate and connect to GitHub.
* **Generated commits:** Gemini analyzes your staged file diffs and writes structured Conventional Commit messages.
* **Advanced workflows**: Clone your repository and run tests, have teammates push changes, or add custom CI/CD in GitHub, then sync changes back into AI Studio.

[https://www.gstatic.com/cloud-cms/bcf88360fd0def359313d6b5ccb55184.mp4](https://www.gstatic.com/cloud-cms/bcf88360fd0def359313d6b5ccb55184.mp4)

> **Info:**
> 
> To sync GitHub to Google AI Studio, you need a GitHub account. If you don't have one, [sign up for a free GitHub account.](https://github.com/signup)

## Getting Started {#getting-started}

You can quickly get started with GitHub in one of two ways in AI Studio.

### 1. Import an existing GitHub repository {#import-an-existing-github-repository}

You can bring an existing GitHub project into Google AI Studio as a new app:

1. On the [AI Studio Build page](https://ai.studio/build), click the **+** button in the lower left of the prompt box, and select **Import from GitHub**.
2. Select a repository from your account, or paste a repository URL.
3. Click **Import repository**.
4. AI Studio analyzes your project's framework, imports the codebase, and builds the app.
5. Once the app is done being imported a banner will appear with a **Sync to GitHub** button, click it.
6. In the GitHub settings dialog choose the option to **Force push to `<repo-name>`** (Note: Force push is required as Google AI Studio most likely made changes to the code in order to make the compatible and build successfully in AI Studio)

Your existing repository is now an AI Studio app and successfully synced with GitHub. You can manage the sync in the top settings toolbar (⚙️), under the **GitHub** tab to push or pull changes.

[https://www.gstatic.com/cloud-cms/f6868d814a872b578cc4c0a5dbb270dc.mp4](https://www.gstatic.com/cloud-cms/f6868d814a872b578cc4c0a5dbb270dc.mp4)

### 2. Create a new repository from an AI Studio app {#create-a-new-repository-from-an-ai-studio-app}

If you have an existing AI Studio app you can easily create a new GitHub repository for it and begin syncing directly within AI Studio:

1. Open the app you want to link to a new GitHub repository.
2. In the top settings toolbar ( ⚙️), click the **GitHub** tab.
3. In the GitHub settings dialog select **Create new repository**
4. Enter a **Repository name** and an optional **Description**.
5. Choose the repository visibility: **Private** (recommended) or **Public**.
6. Click **Create GitHub repository**. AI Studio initializes the repository on the main branch, pushes your app's current files, and establishes the sync baseline.

## Sync: Pushing, Pulling, and Merging {#sync-pushing-pulling-and-merging}

AI Studio syncs the state between your app and GitHub. You can check the state In the **GitHub** tab of the settings sidebar at any time. This tab can show several different states, allows you to review files edited, see generated commit messages, etc.

Here are the different states of the GitHub sync:

1. **In Sync**: Local and remote versions are identical.
2. **AI Studio Changes Ready**: You've made changes in AI Studio; ready to push to GitHub.
3. **Remote Changes Ready**: New commits were pushed to GitHub; ready to pull into AI Studio.
4. **Both Changed**: Changes occurred concurrently in AI Studio and on GitHub; enters a diff view to resolve conflicts if needed.

![GitHub sync page showing changes ready to be pushed.](https://www.gstatic.com/cloud-cms/21e4da1b2b1836b297a395157c14878f.png)

## Unlocking new workflows {#unlocking-new-workflows}

There are several new workflows that are made much easier or were previously not possible that now are with GitHub sync in AI Studio:

* Build and commit directly to GitHub from AI Studio
* Develop with Antigravity locally, push code and continue work in AI Studio
* Pull latest code from GitHub and re-publish new version of app in two clicks

## Build, Sync, and Deploy your app in minutes {#build-sync-and-deploy-your-app-in-minutes}

Teams and individuals can much more effectively build with AI Studio now. Team members can collaborate on building a game within a shared repository. One team member could be using Antigravity CLI while the other uses AI Studio to build features.

With GitHub sync enabled, the team member using AI Studio can pull in their teammates changes made in Antigravity and committed to GitHub, and re-deploy a new version of the game live in less than a minute.

GitHub sync enables collaboration, more powerful workflows, and gives you the builder more control over your app code.

[https://www.gstatic.com/cloud-cms/15315f9f24538b42e595f146a4ca6efe.mp4](https://www.gstatic.com/cloud-cms/15315f9f24538b42e595f146a4ca6efe.mp4)

## Try it out today {#try-it-out-today}

GitHub sync is available today for all Google AI Studio users

1. Open any app in [Google AI Studio](/apps).
2. Click the **GitHub** tab in the top right settings toolbar to link an existing repository or create a new one.
3. Click **Pull Changes** or **Push Changes** anytime to keep your work in sync!

Give it a spin, and let us know what you build by tagging [@GoogleAIStudio on X](https://x.com/GoogleAIStudio) or sharing on the [Google AI Developer Forum](https://discuss.ai.google.dev/)!

Build, sync, and deploy with AI Studio and GitHub — Take advantage of two-way GitHub sync, automated commit messages, and collaborative workflows. — [Start building in AI Studio](/apps)

