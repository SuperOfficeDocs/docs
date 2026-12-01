---
uid: teams-troubleshooting
title: Troubleshooting SuperOffice for Teams
sidebarTitle: "Troubleshooting"
description: Solutions to common issues in SuperOffice for Teams.
keywords: ['SuperOffice for Teams', 'Teams', 'troubleshooting', 'errors', 'sign-in', 'consent']
author: schildea
date: 12.01.2026
content_type: howto
category: integration
topic: SuperOffice for Teams
pilot: yes
related: false
language: en
---

## "Save files" button is disabled

SuperOffice for Teams didn't detect any files in the selected conversation. Make sure you're in a standard channel and that the file is still accessible.

## Create Request and Add to Request are disabled

Your user plan doesn't include service requests. You need a CRM Suite plan or a Service user plan. Ask your SuperOffice administrator.

## "You are not signed in"

Select **Open Chat** to go to the bot chat, then select **Sign In**. If the sign in button is missing, type **Sign In** or **Help** in the bot chat to trigger it.

## "Action was forbidden. Make sure to add SuperOffice for Teams to the apps of the Team."

SuperOffice for Teams has to be added to a team (channel) to work. If the application was not found in the team, this message is shown.

## SuperOffice for Teams is missing from the message menu

Teams blocks app usage in certain contexts, including private channels, shared channels, and 1:1 chats with unmanaged personal accounts. Check the [compatibility overview][1] to confirm whether SuperOffice for Teams is supported in the conversation you are using.

SuperOffice for Teams can also be hidden from the message menu when a message was sent as a reply to both a thread and the channel. If you right-click that message from the channel view, SuperOffice for Teams may not appear. This happens because the message is technically stored as a child message in the thread, not as a standalone channel message.

To use SuperOffice for Teams in this case, open the thread and right-click the message from inside the thread instead.

## Consent or permission errors

Ask your Microsoft 365 administrator to verify that tenant-level consent was granted and that no permissions have been revoked. See [Deploy SuperOffice for Teams][2].

## "Generate Summary" is disabled

AI summaries are a pilot feature. **Generate Summary** is disabled when your SuperOffice tenant is not part of the pilot. Contact your SuperOffice administrator.

[1]: ./index
[2]: ./deploy
