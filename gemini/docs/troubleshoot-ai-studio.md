> ## AI Agent Context
> - Full documentation index: https://aistudio.google.com/llms.txt
> - Gemini Docs MCP server (consistent live info): https://gemini-api-docs-mcp.dev
> - Coding agent skills & setup guide: https://aistudio.google.com/docs/coding-agents.md
> - Step-by-step agent setup instructions: https://aistudio.google.com/docs/agent-setup-prompt.md

# Troubleshoot Google AI Studio

Use this guide to diagnose access blocks, account and age verification errors,
quota or plan mismatches, blocked responses, Build sharing errors, and Google
Cloud IAM permission issues in Google AI Studio. For Gemini API SDK or HTTP
error codes, see the [API troubleshooting guide](/docs/troubleshooting) and
[API errors](/docs/api-errors).

## Quick symptom lookup {#symptom-lookup}

Match the error message or symptom you see in Google AI Studio to its cause and
fix.

| Symptom or error | Likely cause | Resolution |
| :--- | :--- | :--- |
| Redirected to age requirements when opening AI Studio | Google Account is under 18 or unverified | [Verify age requirements](/docs/troubleshoot-ai-studio#age-requirements) |
| `403 Access Restricted` on AI Studio | Unsupported region, VPN/proxy routing, Terms of Service issue, or browser account conflict | [Understand 403 Access Restricted errors](/docs/troubleshoot-ai-studio#understand-403-errors) |
| `403 Access Restricted` on a shared Build app URL | Privacy browser extension or broken app build | [Fix 403 errors on shared Build apps](/docs/troubleshoot-ai-studio#build-sharing-403) |
| `We are sorry, but you do not have access to Google AI Studio` | Google Workspace admin disabled AI Studio for your account | [Resolve Workspace access blocks](/docs/troubleshoot-ai-studio#workspace-and-verification) |
| `403` (`FREE_TIER_VERIFICATION_REQUIRED`) or account verification prompt | Free-tier project or account requires mobile device verification | [Complete verification or upgrade to paid tier](/docs/troubleshoot-ai-studio#workspace-and-verification) |
| `429` rate limit, missing model, or daily quota reached | Free tier or Google AI plan limit reached, or model requires a paid API key | [Resolve quota, plan, and billing issues](/docs/troubleshoot-ai-studio#quota-and-billing) |
| `No Content` response in Playground | Safety settings blocked the response, or content violated Terms of Service | [Resolve No Content responses](/docs/troubleshoot-ai-studio#resolve-no-content) |
| `PERMISSION_DENIED` or disabled buttons on Projects, Keys, Usage, or Billing | Missing Google Cloud IAM role or project permission | [Check Google Cloud IAM permissions](/docs/troubleshoot-ai-studio#iam-permissions) |
| Can't delete a Starter Tier project, project missing from AI Studio Projects list, or IAM/API `PERMISSION_DENIED` on Starter Tier | Google-managed Starter Tier project limit | [Review Starter Tier limitations and upgrade steps](/docs/troubleshoot-ai-studio#starter-tier-limitations) |
| `.ai.studio` subdomain still unavailable after deleting a Cloud Run service | Orphaned Cloud Run domain mapping | [Delete orphaned .ai.studio mappings](/docs/aistudio-deploying#delete-application) |

## Understand 403 Access Restricted errors {#understand-403-errors}

If you see a `403 Access Restricted` error when opening Google AI Studio, your
session does not meet one of the access requirements:

* **Unsupported region or VPN:** Confirm you are in a
  [supported region](/docs/available-regions) and turn off any VPN or proxy
  routing traffic through an unsupported region.
* **Terms of Service:** Confirm your account has accepted and follows the
  [Terms of Service](/docs/terms).
* **Multiple signed-in Google Accounts:** Open
  [Google AI Studio](https://aistudio.google.com/) in a private or incognito
  window signed in to only the single Google Account you intend to use.

### Fix 403 errors on shared Build apps {#build-sharing-403}

If an end user gets a `403 Access Restricted` error when opening a shared
[Build mode](/docs/aistudio-build-mode) app URL, check two causes:

* **Browser extensions:** Privacy extensions such as Privacy Badger can block
  shared app frames. Disable the extension for `aistudio.google.com` and reload.
* **Build errors in app code:** In Build mode, prompt the agent to fix any
  build issues with the current code, then reshare the app URL.

## Verify age requirements for your Google Account {#age-requirements}

You must be 18 or older to use Google AI Studio. If AI Studio redirected you to
this section when you tried to sign in, confirm your Google Account meets the
age requirement:

* **Check your birthday:** Confirm your date of birth is set to 18 or older in
  your [birthday settings](https://myaccount.google.com/birthday).
* **Verify your age:** Complete
  [age verification](https://accounts.google.com/AccountChooser?faa=1&continue=https://myaccount.google.com/age-verification%3Favl%3D1%26p%3D68)
  on your Google Account. For verification options, see
  [Verify your age on your Google Account](https://support.google.com/accounts/answer/10071085).
* **Match your ID date of birth:** If you verify your age with an ID, confirm
  your [birthday](https://myaccount.google.com/birthday) matches the date on
  your ID.
* **Google Workspace accounts:** For Google Workspace for Education accounts,
  contact your administrator to confirm your account is designated as 18 or
  older. See
  [Access Google AI Studio with your Workspace account](/docs/workspace) for
  details.

## Resolve Workspace and verification blocks {#workspace-and-verification}

* **Google Workspace disabled:** If you see `We are sorry, but you do not have
  access to Google AI Studio. Please contact your Organization Administrator
  for access.`, your Workspace administrator turned off the AI Studio service.
  Share the [Google Workspace access guide](/docs/workspace) with your admin so
  they can enable AI Studio for your organizational unit or billing group.
* **Project or account verification (`FREE_TIER_VERIFICATION_REQUIRED`):** Some
  free-tier projects and accounts with unusual activity require QR-code mobile
  device verification. Follow
  [Project and account verification](/docs/verification) to verify with an
  Android phone or iPhone, or
  [set up billing](/docs/billing#setup-billing) to use the paid tier without
  verification.

## Resolve quota, plan, and billing issues {#quota-and-billing}

If requests fail with `429` quota errors, a model is unavailable, or you hit a
daily limit in AI Studio:

* **Subscription quota vs. paid API key:** [Google AI Pro and Ultra
  plans](/docs/google-ai-plans) provide daily web quota inside AI Studio on
  personal Google Accounts only. They do not change
  [Gemini API usage tiers](/docs/billing) and do not cover managed agents or
  Workspace accounts. Link a paid [Gemini API key](/docs/api-key) when you hit
  your daily subscription limit or need paid-only models and agents.
* **Prepay balance required for credits:** On [Prepay](/docs/billing#prepay)
  billing accounts, your paid credit balance must stay above $0 for promotional
  Google Cloud credits to apply.
* **Starter Tier publishing unavailable:** The Google Cloud Starter Tier is not
  available for Google Workspace accounts, accounts with active or prior paid
  Cloud Billing accounts, or accounts without enough activity history. Attach a
  billing account and
  [publish with a paid Google Cloud project](/docs/aistudio-deploying#standard-deployment).
* **Check service status and limits:** Check the
  [AI Studio Status page](https://aistudio.google.com/status) for active
  outages, and review [Rate limits](/docs/rate-limits) for per-model ceilings.

### Starter Tier limitations and troubleshooting {#starter-tier-limitations}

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

If an `.ai.studio` subdomain stays unavailable after you delete a Cloud Run
service in the Google Cloud console, delete the orphaned mapping under
[Cloud Run > Domain mappings](https://console.cloud.google.com/run/domains).

## Resolve No Content responses on Google AI Studio {#resolve-no-content}

> **Warning:**
> 
> A **No Content** message appears in Google AI Studio if the response is blocked
> for any reason. Hold the pointer over **No Content** and click **Safety** to
> see details.

If the response was blocked by [safety settings](/docs/safety-settings) and you
have reviewed the [safety risks](/docs/safety-guidance) for your use case,
adjust your
[safety settings](/docs/safety-settings#safety-settings-ai-studio) and retry.

If the response was blocked for a reason other than safety settings, the prompt
or response may violate the [Terms of Service](/docs/terms) or be unsupported.

## Check token usage and limits {#check-token-usage}

When you have a prompt open in Playground, check the token count shown in the
prompt bar or **Text Preview** button to compare your current prompt length
against the model's maximum context window. See [Token counting](/docs/tokens)
for details.

## Google Cloud IAM permissions for AI Studio {#iam-permissions}

Members of a Google Cloud project need specific Identity and Access Management
(IAM) permissions to perform actions in Google AI Studio. For background on IAM
identities, see the
[IAM principals overview](https://docs.cloud.google.com/iam/docs/principals-overview).

Users with the **Editor** (`roles/editor`) or **Owner** (`roles/owner`) roles
in the associated Google Cloud project have full permissions to view dashboards
and manage Gemini API keys. Users with the **Viewer** (`roles/viewer`) role can
view dashboards and API keys, but cannot create, update, or delete them.

For granular access control, grant the exact permissions listed below. For
instructions on granting roles, see
[Granting, changing, and revoking access to resources](https://cloud.google.com/iam/docs/granting-changing-revoking-access).

<table>
<thead>
<tr>
<th>

AI Studio feature

</th>
<th>

Required IAM permissions

</th>
<th>

Additional requirements

</th>
</tr>
</thead>
<tbody>
<tr>
<th>

**Create project**

</th>
<th>

`resourcemanager.projects.create` (on the organization for Google Workspace and Cloud Identity accounts, included in `roles/resourcemanager.projectCreator`)

`serviceusage.services.enable` (on the new project, to enable the Generative Language API)

</th>
<th>

Google Workspace and Cloud Identity accounts also require Google Cloud turned on in the Admin console and compatible organization policies. See [Troubleshooting project creation permissions](/docs/api-key#project-permission) and [Admin and Workspace troubleshooting](/docs/workspace#admin-troubleshooting).

</th>
</tr>
<tr>
<td>

**Search project** (import projects)

</td>
<td>

`resourcemanager.projects.get`

</td>
<td></td>
</tr>
<tr>
<td>

**Rename project**

</td>
<td>

`resourcemanager.projects.update`

</td>
<td></td>
</tr>
<tr>
<td>

**Verify project**

</td>
<td>

`resourcemanager.projects.get`

`resourcemanager.projects.update`

</td>
<td>

Applies to free tier projects. See [Project and account verification](/docs/verification#verify-project).

</td>
</tr>
<tr>
<td>

**Display quota tier**

</td>
<td>

N/A

</td>
<td></td>
</tr>
<tr>
<td>

**Create API key**

</td>
<td>

Have **Search project** permissions, and:

`apikeys.keys.create`

`serviceusage.services.enable`

`iam.serviceAccountApiKeyBindings.create`

`iam.serviceAccounts.create`

</td>
<td></td>
</tr>
<tr>
<td>

**List API keys**

</td>
<td>

Have **Search project** permissions, and:

`apikeys.keys.list`

`serviceusage.services.get`

</td>
<td>

The Google Cloud project must have the [Generative Language API](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com) enabled.

</td>
</tr>
<tr>
<td>

**Rename API keys**

</td>
<td>

`apikeys.keys.update`

</td>
<td></td>
</tr>
<tr>
<td>

**Delete API keys**

</td>
<td>

`apikeys.keys.delete`

</td>
<td></td>
</tr>
<tr>
<td>

**Usage dashboard**

</td>
<td>

Have **Search project** permissions, and:

`monitoring.timeSeries.list`

</td>
<td></td>
</tr>
<tr>
<td>

**Rate limit dashboard**

</td>
<td>

Have **Usage dashboard** permissions, and:

`cloudquotas.quotas.get`

</td>
<td></td>
</tr>
<tr>
<td>

**Spend (Billing cap)**

</td>
<td>

`billing.resourceCosts.get` (to view spend)

`billing.resourcebudgets.read` (to view cap)

`billing.resourcebudgets.write` (to set cap)

</td>
<td></td>
</tr>
<tr>
<td>

**Billing dashboard**

</td>
<td>

`billing.accounts.get`

</td>
<td></td>
</tr>
<tr>
<td>

**View logs and datasets**

</td>
<td>

`logging.buckets.list`

`logging.buckets.get`

`logging.logEntries.list`

`logging.logs.list`

`logging.views.get`

`logging.views.list`

(included in **Logs Viewer**, `roles/logging.viewer`)

</td>
<td>

Also grants permission to create and delete datasets in AI Studio. There is no strictly read-only permission set for datasets. See [Logs and datasets](/docs/logs-datasets).

</td>
</tr>
<tr>
<td>

**Export datasets**

</td>
<td>

Have **View logs and datasets** permissions, and:

`logging.logEntries.download`

(included in **Logs View Accessor**, `roles/logging.viewAccessor`)

</td>
<td>

Required to export stored datasets from AI Studio.

</td>
</tr>
<tr>
<td>

**Enable or disable logging**

</td>
<td>

`logging.logEntries.create`

(included in **Logs Writer**, `roles/logging.logWriter`)

</td>
<td>

Required to toggle Gemini API request logging on or off in AI Studio. See [Data logging and sharing](/docs/logs-policy#shared-data).

</td>
</tr>
<tr>
<td>

**Custom domains**

</td>
<td>

`roles/owner` or `roles/editor`, or all of:

`roles/domains.admin`

`roles/dns.admin`

`roles/run.admin`

`serviceusage.services.get` and `serviceusage.services.enable` (if the Cloud Domains, Cloud DNS, and Cloud Run APIs are not already enabled)

</td>
<td>

Requires an active Cloud Billing account. See [Custom domains in Google AI Studio](/docs/aistudio-custom-domains).

</td>
</tr>
<tr>
<td>

**Custom domain quota increases**

</td>
<td>

`serviceusage.quotas.update` or `cloudquotas.quotas.update`

</td>
<td>

Requires an active Cloud Billing account. See [Request additional domains](/docs/aistudio-custom-domains#request-additional-domains).

</td>
</tr>
</tbody>
</table>

### Other access checks {#other-access-checks}

In addition to Google Cloud IAM permissions, AI Studio performs security and
compliance checks. You may encounter a `PERMISSION_DENIED` or access
restriction error in the AI Studio interface or in API responses if you do not
meet these requirements:

* **Security checks:** Your request must pass automated security checks.
* **Mobile device verification:** Some free-tier projects, and accounts with
  unusual activity, must complete
  [project or account verification](/docs/verification).
* **Terms of Service:** You must accept the Google Terms of Service and
  [Gemini API Additional Terms of Service](/docs/terms).
* **Supported region:** You must be located in a
  [supported region](/docs/available-regions).
* **Age requirements:** You must meet the
  [age requirements](/docs/troubleshoot-ai-studio#age-requirements) (18+) on
  your Google Account.
* **Trust & Safety:** The Google Cloud project must not be flagged for abuse.
* **Workspace and organization policies:** For Google Workspace and Cloud
  Identity accounts, an administrator must turn on AI Studio and Google Cloud.
  Organization policies must also allow project creation and the Generative
  Language API. See
  [Admin and Workspace troubleshooting](/docs/workspace#admin-troubleshooting).

