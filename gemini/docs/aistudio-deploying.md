> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Publish your app in Google AI Studio

Google AI Studio lets you publish full-stack web apps directly from Build mode.
When you publish an app, AI Studio hosts it on a managed, scalable Cloud Run
service with a shareable URL.

## Publish options {#deployment-options}

When you publish an app from AI Studio Build mode, requirements depend on the
project tier you use:

* [**Google Cloud Starter Tier**](https://docs.cloud.google.com/docs/starter-tier):
  Lets eligible accounts publish up to 10 full-stack apps without setting up a
  Google Cloud project or billing account.

* **Paid Google Cloud project**: Requires a Google Cloud project linked to your
  AI Studio account with Cloud Billing enabled.


## Starter Tier overview {#about-the-starter-tier}

[Starter Tier](https://docs.cloud.google.com/docs/starter-tier) provides a path
to publish apps without setting up a Google Cloud project or billing account.
Eligible users get a Google-managed Starter Tier project with access to
[supported Google Cloud and Google services](https://docs.cloud.google.com/docs/starter-tier#supported-products).
If your app needs an unsupported service, use a standard Google Cloud project or
upgrade your Starter Tier project.

Each published app runs as a Cloud Run service in a single supported region.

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

### Starter Tier eligibility {#starter-tier-eligibility}

Not all accounts are eligible for the Google Cloud Starter Tier. Your account
may be ineligible if any of the following apply:

* You sign in with a Google Workspace account (including paid or free Google
  Workspace, Google Workspace for Education, or Google for Nonprofits).
* You have an active or prior paid Google Cloud billing account.
* We don't have enough evidence from your account activity to grant Starter Tier
  access yet.

The Google AI Studio support team can't override Starter Tier eligibility. If
your account isn't eligible, attach a billing account and
[publish with a paid Google Cloud project](/docs/aistudio-deploying#standard-deployment).

## Publish with the Starter Tier {#starter-tier-deployment-steps}

After building your app in Build mode, publish it with the Starter Tier:

1. Click **Publish** in the top-right corner.
2. Click **Get started** (if shown), then confirm your project and click
   **Continue**.
3. Click **Continue with free URL** (if shown), then click **Publish your app**.

After publishing finishes, AI Studio provides a public URL where anyone can open
your live app.

> **Note:**
> 
> If you already have 10 published apps on the Starter Tier, unpublish one of them
> or upgrade to a paid Google Cloud project before publishing another app.

## Custom URLs for AI Studio {#custom-urls}

Google AI Studio offers two custom URL options when you publish a web app:

* **`ai.studio` subdomains**: Free built-in subdomains (for example,
  `https://your-app-name.ai.studio`), available on both the Google Cloud Starter
  Tier and paid Google Cloud projects.
* **Custom domains**: Your own registered domain (for example,
  `https://example.com`), available on paid Google Cloud projects.

The following sections describe how to configure each option and report
trademark issues.

### Subdomains under ai.studio {#set-custom-url}

Each `ai.studio` subdomain is unique across AI Studio and available on a
first-come, first-served basis. If a name is unavailable, choose a different one
in the **Publish** panel. Unpublishing or deleting an app frees its subdomain
for anyone to claim.

To set an `ai.studio` subdomain when publishing:

1. Open your app in Google AI Studio **Build** mode and click **Publish** in the
   top-right corner.
2. Confirm your project and click **Continue** (if prompted). Expand **Free
   .ai.studio URL** and enter your preferred subdomain, or keep the suggested
   URL.
3. Click **Continue with free URL** (if shown), then click **Publish your app**.

To move an `ai.studio` subdomain to another app, unpublish or delete the current
app first. Then publish the new app using that subdomain.

> **Note:**
> 
> Deleting a Cloud Run service in the Google Cloud console instead of AI Studio
> doesn't release its `.ai.studio` URL mapping. If a subdomain stays unavailable
> after you delete a service, remove the orphaned mapping in the Google Cloud
> console under
> [Cloud Run > Domain mappings](https://console.cloud.google.com/run/domains).

### Custom domains {#custom-domains}

On a paid Google Cloud project, buy and connect a domain (such as `example.com`)
from the **Publish** panel. You can also reuse a domain you bought in AI Studio.
We also plan to support transferring existing domains in the future.

AI Studio registers the domain in Cloud Domains, configures Cloud DNS routing,
and creates a managed SSL certificate. Your app also keeps its `ai.studio`
subdomain URL. See [Custom domains in Google AI Studio](/docs/aistudio-custom-domains)
for pricing, setup steps, subscription management, and quota requests.

### Report trademark or copyright issues {#report-issues}

Custom subdomains must comply with the
[Google Terms of Service](https://policies.google.com/terms). Report a custom
URL that uses a trademarked or copyrighted name without permission through the
[Google Legal Troubleshooter](https://support.google.com/legal/troubleshooter/1114905).

## Publish with a paid Google Cloud project {#standard-deployment}

As your apps grow, you might need capabilities beyond the Starter Tier. These
include [custom domains](/docs/aistudio-custom-domains), higher quotas, more
compute resources, and other Google Cloud products. To use these capabilities,
convert your Starter Tier project into a standard Google Cloud project.

Upgrading converts your Starter Tier project in place without downtime and
preserves your published apps and project resources. Follow the steps to
[create a Cloud Billing account](https://docs.cloud.google.com/billing/docs/how-to/create-billing-account#create-new-billing-account),
accept the Google Cloud Terms of Service, and
[upgrade to a standard Google Cloud project](https://docs.cloud.google.com/docs/starter-tier#upgrade).
If your Starter Tier project doesn't appear on the AI Studio **Projects** page,
open `https://console.cloud.google.com/welcome?project={PROJECT_ID}` in the
Google Cloud console to start the upgrade. For more information, see
[Setup for Paid accounts](https://docs.cloud.google.com/billing/docs/in-product-billing-setup#paid-setup).

> **Note:**
> 
> If your Starter Tier project uses Cloud Firestore, attaching a billing account
> doesn't lift the daily shared quota cap. Open **Databases & Storage >
> Firestore** in the [Firebase console](https://console.firebase.google.com/) and
> click **Upgrade database** after upgrading your project.

To learn more about billing tiers, see [Billing](/docs/billing).

## Delete your app {#delete-application}

To delete an app in Google AI Studio:

1. Open your [Apps page](https://aistudio.google.com/apps) in Google AI Studio.
2. Hold the pointer over the app you want to delete and click the trash can icon
   on the right.
3. Confirm deletion. If a
   [custom domain](/docs/aistudio-custom-domains#manage-domain) is connected,
   choose whether to cancel or keep your domain subscription first.

Deleting an app in Google AI Studio removes its Cloud Run service and releases
its `.ai.studio` subdomain. If you deleted the Cloud Run service in the Google
Cloud console instead, remove any leftover `.ai.studio` mapping on the
[Cloud Run Domain mappings](https://console.cloud.google.com/run/domains) page.

Deleting an app doesn't delete its Google Cloud project. If your app uses a
Starter Tier project, you can't delete the project without upgrading it first,
and leaving an idle Starter Tier project has no cost or quota impact.

## Keep your published app secure {#keep-app-secure}

Security for apps published from AI Studio is a shared responsibility. Google
manages and secures the Cloud Run infrastructure that hosts your app. You're
responsible for your app's code and its dependencies, including code and
packages that AI Studio generates for you.

Security researchers regularly discover new vulnerabilities in open source
packages. To protect your app against known vulnerabilities, do the following:

* Regularly update your app's dependencies, such as npm packages, to versions
  that include the latest security fixes.
* Republish your app after you update its dependencies so that the live version
  of your app includes the fixes.
* Respond quickly to security notifications about your app or its dependencies.

For more information about how responsibilities are divided between you and
Google, see
[Shared responsibilities and shared fate on Google Cloud](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate).

## What's next {#whats-next}

* Buy and connect your own domain in
  [Custom domains in Google AI Studio](/docs/aistudio-custom-domains).
* Learn more about the
  [Google Cloud Starter Tier](https://docs.cloud.google.com/docs/starter-tier).
* Read about [Billing](/docs/billing) in Gemini API.
* Learn about
  [shared responsibilities and shared fate on Google Cloud](https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate).

