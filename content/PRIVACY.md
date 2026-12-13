# Texpa Privacy Policy

*Effective date: 8 December 2026*

This policy explains how Texpa for Windows handles personal data. Texpa is
published by Robert Vava, trading as VavaLabs, in the United Kingdom
("VavaLabs", "we", "us"). VavaLabs is the controller for the limited personal
data described below. Contact: support@vavalabs.co.uk.

## Summary

- Your shortcuts, expansions, scripts and files stay on your device.
- Texpa has no accounts, analytics, advertising, tracking, or automatic crash
  or diagnostics upload.
- Texpa never sends your keystrokes, clipboard, or shortcut content to
  VavaLabs.
- Data leaves your device only when you check for updates, download an
  offline translation language pack, use the optional AI feature with your
  own provider key, buy a subscription through the Microsoft Store, or
  contact support.

## Data stored on your device

Texpa stores the following in your Windows user profile. It is never
transmitted to VavaLabs:

- your shortcut configuration: triggers, expansion text, groups, conditions,
  inline scripts and references to scripts or files;
- a backup of the last valid configuration, and recovery copies of damaged
  configurations;
- files and scripts you deliberately add to Texpa;
- approvals for scripts and files, protected with Windows Data Protection
  (DPAPI);
- AI settings, including your AI provider API key, protected with DPAPI;
- offline translation language packs you download;
- update state: release channel, a random installation identifier used only
  on your device to decide staged roll-outs, and downloaded update files;
- the local cache of the Settings window.

To read a key, Texpa observes your typing only to detect triggers. Typed
characters are held briefly in memory and are not stored or transmitted.
Texpa suppresses expansion in password and other sensitive fields.

Uninstalling Texpa keeps your shortcuts so that a reinstall does not lose
them. [Deleting your Texpa data](https://vavalabs.co.uk/texpa/delete-data/)
explains how to delete all local data.

## Data that leaves your device

### Update checks (direct-download version)

The version downloaded from our website checks for updates by making an HTTPS
request to vavalabs.co.uk. The request contains no identifier and no
shortcut content. As with any web request, our hosting provider, GitHub,
receives your IP address and basic request details and handles them under the
[GitHub Privacy Statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
VavaLabs does not receive these logs. The Microsoft Store version is updated
by the Microsoft Store instead.

### Offline translation language packs

Live translate runs entirely on your device. The first time you use a
language, Texpa downloads its language pack (Mozilla's translation model
files) over HTTPS from Mozilla's content delivery network or, if that fails,
from a copy hosted on GitHub. The request contains no identifier and none of
your text; the text you translate never leaves your device. As with any web
request, Mozilla or GitHub receives your IP address and basic request details
and handles them under the
[Mozilla Privacy Policy](https://www.mozilla.org/privacy/) or the
[GitHub Privacy Statement](https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
VavaLabs does not receive these logs. You can delete downloaded packs in
Texpa's settings.

### AI commands (optional, "Labs")

AI commands are off by default. If you enable them, enter your own OpenAI API
key and confirm the data-sharing notice, then each time you run an AI command
Texpa sends directly to OpenAI:

- the prompt you typed in the command; and
- text you explicitly selected, only if you armed selected-text sharing with
  its hotkey shortly before running the command.

The request goes from your device to OpenAI. It does not pass through
VavaLabs, and we cannot see it. OpenAI processes it under your agreement with
OpenAI and its [privacy policy](https://openai.com/policies/privacy-policy).
Texpa asks OpenAI not to store the request (`store: false`). Texpa keeps the
four most recent responses in memory only, and they are cleared when Texpa
exits. Texpa never captures your screen, documents or clipboard in the
background.

### Microsoft Store purchases

Subscriptions bought through the Microsoft Store are processed by Microsoft
under Microsoft's own terms and privacy statement. VavaLabs does not receive
your payment card details. Microsoft gives us aggregated sales and, where
applicable, tax reports. Texpa asks Windows locally whether your Microsoft
account holds an active Texpa Pro licence. It does not send that result to
VavaLabs.

### Support

If you contact us, we receive your email address and whatever you choose to
send us. Texpa can create a support file that you review and send yourself.
The file contains the app version, Windows version, settings states and
aggregate counts. It excludes shortcut content, personal file paths,
clipboard and keystroke data, scripts, files, AI prompts and responses, and
credentials. We keep support correspondence for as long as needed to resolve
your request, and for no more than 24 months after it is closed.

## Legal bases (UK GDPR)

- **Contract:** providing a subscription you bought, and support relating to
  it.
- **Legitimate interests:** answering support requests, and delivering
  secure updates and keeping server logs to protect the update service.

## Sharing

We do not sell personal data or share it for advertising. We use these
processors:

- Zoho Corporation (Zoho Mail, EU data centre) for support email;
- GitHub, Inc. (GitHub Pages and GitHub Releases) for the website, update
  files and the copy of the offline translation language packs;
- Microsoft, for Store distribution and payments, as an independent
  controller;
- Mozilla Corporation, which serves offline translation language packs from
  its content delivery network, as an independent controller.

Some processors may handle data outside the UK. Where they do, we rely on UK
adequacy regulations or the UK International Data Transfer Addendum.

## Your rights

You can ask us to access, correct, delete, restrict or port your personal
data, or object to our processing of it, by emailing support@vavalabs.co.uk. Data
stored only on your device is under your control, and you can delete it at
any time. You may also complain to the Information Commissioner's Office
(ico.org.uk).

## Children

Texpa is not directed at children under 13. We do not knowingly collect
their data.

## Changes

If a future version adds data processing, such as sync, accounts or a hosted
AI service, we will update this policy before that version ships and
highlight the change in the release notes.
