# Texpa Privacy Policy

*Effective date: 17 December 2026*

This policy explains how Texpa for Windows and Texpa for Android handle
personal data. Texpa is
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
  contact support. On Android, Google's on-device translation library also
  sends Google limited diagnostics (see "Texpa for Android" below).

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

### AI features (optional, Windows)

AI features are off until you set them up. To use them, you choose a
provider, Google Gemini or OpenAI, enter your own API key for that provider,
and confirm the data-sharing notice. Then, each time you use Ask Texpa, a
one-click action, an AI shortcut or a `/chat:` command, Texpa sends directly
to the provider you chose:

- the prompt you typed or the action you clicked;
- text you selected, when you open Ask Texpa with text selected. To read
  the selection, Texpa briefly copies it to the clipboard and then restores
  what was there before. Ask Texpa shows this text before anything is sent,
  and you can remove it;
- the text of the box you are typing in, only if you turn on "Include the
  text box I'm typing in".

Context is limited to 12,000 characters. Texpa never reads password or other
sensitive fields for AI, and never captures your screen, documents or
clipboard in the background.

The request goes from your device to the provider. It does not pass through
VavaLabs, and we cannot see it. Texpa keeps the four most recent responses in
memory only, and they are cleared when Texpa exits.

**Google Gemini.** Google processes the request under the
[Gemini API Additional Terms of Service](https://ai.google.dev/gemini-api/terms)
and the [Google Privacy Policy](https://policies.google.com/privacy). On
Google's free tier, Google may use your prompts, context and responses to
improve its products, and human reviewers may read them. Don't send
sensitive or confidential information on the free tier. If you enable
billing on your Google AI Studio project, the paid-tier terms apply instead,
and Google does not use your requests to improve its products.

**OpenAI.** OpenAI processes the request under your agreement with OpenAI
and its [privacy policy](https://openai.com/policies/privacy-policy). Texpa
asks OpenAI not to store the request (`store: false`).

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

## Texpa for Android

Texpa for Android works as its own keyboard, or alongside your usual keyboard
through Android's Accessibility Service. It has no accounts, analytics,
advertising or tracking of its own. Your shortcuts and settings are stored in
the app's private storage on your phone. If Android backup is turned on,
Android may include them in your Google backup, which Google handles under
its own terms.

### Typing and the Accessibility Service

The Texpa keyboard processes your keystrokes on your phone to detect triggers
and insert expansions. If you turn on Texpa's Accessibility Service, Texpa
reads the text of the editable field you are typing in, with any keyboard,
so it can detect triggers and replace them with your snippets. Texpa asks for
your consent in the app before you turn the service on. Typed text is
processed in memory on your phone only. It is never stored, logged, or sent
to VavaLabs or anyone else. Password fields are always skipped. To insert a
snippet, Texpa may briefly place it on the clipboard and then restore what
was there before.

### Contacts (optional)

If you turn on contacts autofill and grant the Contacts permission, the
keyboard reads names, phone numbers, email addresses and postal addresses
from your phone's contacts only when you open its Contacts list in a phone,
email or address field. Contacts are read on your phone only. Texpa never
uploads, copies or saves them. You can withdraw the permission in Android
settings at any time.

### Translation and Save to Texpa

"Translate with Texpa" and the keyboard's Translate button translate text on
your phone using Google ML Kit. The text you translate never leaves your
phone. The first time you translate into a language, ML Kit downloads its
language pack (about 30 MB) from Google. ML Kit also sends Google limited
diagnostics and usage data: device and app information, a per-installation
identifier, performance metrics and error codes. This data does not include
the text you translate. Google handles it under the
[Google Privacy Policy](https://policies.google.com/privacy) as described in
[ML Kit's data disclosure](https://developers.google.com/ml-kit/android-data-disclosure).
"Save to Texpa" stores the text you selected as a new shortcut on your phone.

### Sync with Texpa for Windows (optional)

If you choose a sync file, Texpa reads and writes your shortcuts in that file
through Android's file picker. If the file is in a cloud storage service such
as OneDrive or Google Drive, that service stores and transfers it under its
own terms. The file never passes through VavaLabs.

### Google Play

Texpa for Android is distributed through Google Play. Google processes your
download and any payment under its own terms and privacy policy. Google gives
us aggregated install, crash and sales statistics, as it does for every app.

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
  its content delivery network, as an independent controller;
- Google, for Google Play distribution and for ML Kit language packs and
  diagnostics on Android, as an independent controller.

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

If a future version adds data processing, such as accounts or a hosted AI
service, we will update this policy before that version ships and
highlight the change in the release notes.
