  Interactive Google API Credentials Setup Guide    body { font-family: 'Inter', sans-serif; background-color: #f8fafc; /\* slate-50 \*/ } .step-card { background-color: white; border-radius: 0.75rem; border: 1px solid #e2e8f0; /\* slate-200 \*/ box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1); transition: all 0.3s ease-in-out; } .step-number { background-color: #3b82f6; /\* blue-500 \*/ color: white; width: 2.5rem; height: 2.5rem; border-radius: 9999px; display: flex; align-items: center; justify-content: center; font-weight: 600; font-size: 1.125rem; flex-shrink: 0; } .custom-checkbox:checked { background-color: #3b82f6; border-color: #3b82f6; } .custom-checkbox:checked::after { content: '✔'; color: white; display: block; text-align: center; font-size: 0.8rem; line-height: 1.25rem; } code { background-color: #f1f5f9; /\* slate-100 \*/ color: #1e293b; /\* slate-800 \*/ padding: 0.2rem 0.4rem; border-radius: 0.25rem; font-family: monospace; } .code-block { background-color: #1e293b; /\* slate-800 \*/ color: #e2e8f0; /\* slate-200 \*/ padding: 1rem; border-radius: 0.5rem; position: relative; } .copy-btn { position: absolute; top: 0.75rem; right: 0.75rem; background-color: #475569; /\* slate-600 \*/ color: white; border: none; padding: 0.25rem 0.75rem; border-radius: 0.375rem; font-size: 0.875rem; cursor: pointer; transition: background-color 0.2s; } .copy-btn:hover { background-color: #64748b; /\* slate-500 \*/ }

🔐 Google API Credentials Setup
===============================

An interactive guide to creating and storing your web app credentials.

1

Create or Select Your Google Cloud Project
------------------------------------------

First, you'll need a Google Cloud project to manage your application. This project will house all your APIs, credentials, and settings.

*    Navigate to the [Google Cloud Console](https://console.cloud.google.com/).
*    In the top menu, click the project dropdown. If you have an existing project, select it. If not, click **"New Project"** and follow the prompts to create one. Be sure to give it a descriptive name.

2

Configure the OAuth Consent Screen
----------------------------------

The OAuth consent screen is what users will see when they are asked to authorize your application to access their data.

*    From the console's navigation menu, go to **"APIs & Services"** > **"OAuth consent screen"**.
*    Choose **"External"** as the user type, then click **"Create"**.
*    Fill in the required information: **App name**, **User support email**, and **Developer contact information**.
*    Click **"Save and continue"** through the next sections. You can configure scopes and test users later if needed.
*    On the "Summary" page, review the information and click **"Back to dashboard"**.

3

Create Web Application Credentials
----------------------------------

Now you will generate the specific client ID and client secret that your web application will use to authenticate with Google's APIs.

*    From the console's navigation menu, go to **"APIs & Services"** > **"Credentials"**.
*    Click on **"+ CREATE CREDENTIALS"** and select **"OAuth client ID"**.
*    For the "Application type", choose **"Web application"**.
*    Under "Authorized JavaScript origins", add the URL where your app runs locally. In our case: `http://localhost:8000`
*    Under "Authorized redirect URIs", add the callback URL. In our case: `http://localhost:8000/api/v1/auth/google`
*    Click **"Create"** and save the **Client ID** and **Client Secret** shown in the popup.

4

Set Credentials as Environment Variables
----------------------------------------

For security, you should never hard-code credentials in your code. Store them as environment variables on your computer. This prevents them from being accidentally exposed in your version control history.

### On macOS or Linux

To make these variables permanent, add the \`export\` lines to your shell's startup file (e.g., `~/.zshrc` or `~/.bashrc`).

Copy

export GOOGLE\_CREDENTIALS\_SUMMARIES\_WEBSITE\_CLIENT\_ID="YOUR\_CLIENT\_ID"
export GOOGLE\_CREDENTIALS\_SUMMARIES\_WEBSITE\_CLIENT\_SECRET="YOUR\_CLIENT\_SECRET"

### On Windows

Use the Command Prompt or PowerShell to set your environment variables permanently using the `setx` command. You must restart your terminal for these changes to take effect.

Copy

setx GOOGLE\_CREDENTIALS\_SUMMARIES\_WEBSITE\_CLIENT\_ID "YOUR\_CLIENT\_ID"
setx GOOGLE\_CREDENTIALS\_SUMMARIES\_WEBSITE\_CLIENT\_SECRET "YOUR\_CLIENT\_SECRET"

function copyToClipboard(button, elementId) { const textToCopy = document.getElementById(elementId).innerText; navigator.clipboard.writeText(textToCopy).then(() => { button.textContent = 'Copied!'; setTimeout(() => { button.textContent = 'Copy'; }, 2000); }).catch(err => { console.error('Failed to copy text: ', err); }); }