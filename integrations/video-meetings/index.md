---
uid: video-meeting-intro
title: Video Meetings for SuperOffice
description: Video Meetings for SuperOffice
keywords: ['video meeting', 'template variable']
author: SuperOffice Product and Engineering, digitaldiina
date: 12.15.2026
so_version: 12.8
content_type: concept
category: integration
topic: video meetings
deployment: online
platform: web
related:
  - /release-notes/integrations/video-meetings
language: en
redirect_from: /en/diary/video-meetings/index
userflow_index: true
---

import WarnEndOfLife from "./snippets/warn-end-of-life.mdx";

<WarnEndOfLife />

## Pre-requisites

* Use CRM Online

* You need a SuperOffice admin account during setup

* An account at the video provider

* To be able to send and receive email invitations to video meetings (to/from external users), you must have configured your email setup in SuperOffice CRM (user client) or use SuperOffice MailLink.

| Provider | Account user | Account for set-up |
|---|---|---|
| Zoom | Zoom Pro | SuperOffice admin |
| Webex Meetings (end of life May 31, 2027) | Webex account | SuperOffice admin |
| Microsoft Teams | MS365 business account | SuperOffice admin, MS365 admin account |
| Google Meet | Google account (Gmail or Google Workspace) | SuperOffice admin |
| Jitsi (end of life May 31, 2027) | | SuperOffice admin |

## Getting started

* [How to configure email invitations][4]
* [How to connect to the video provider][5]
* [How to create a video meeting][1]
* [How to join a video meeting][2]
* [How to disconnect a video provider][3]
* [How to disconnect a user][6]
* [Troubleshooting][7]

<a href="../../downloads/video-meetings-in-superoffice---quick-start-v2.pdf" download>Download our Quick Start Guide - Video Meetings in SuperOffice</a>

## New template variable for Video Meeting URL

\{burl\}

**New Meeting - example:**
![image99xdi.png -screenshot][img1]

The Video Meeting URL will be added to the **Location** field if it is left blank.

With SuperOffice Mail Link, the Video Meeting URL is added to the meeting text automatically ("Join meeting: ...").
With SuperOffice Inbox, you need to update the invitation template.

![imageloql6.png -screenshot][img2]

[1]: /integrations/video-meetings/howto/create
[2]: /integrations/video-meetings/howto/join
[3]: /integrations/video-meetings/howto/disconnect-provider
[4]: /integrations/video-meetings/howto/configure-email-invitations
[5]: /integrations/video-meetings/howto/connect-provider
[6]: /integrations/video-meetings/howto/disconnect-user
[7]: /integrations/video-meetings/troubleshooting

[img1]: /media/loc/en/integrations/video-meetings/image99xdi.png
[img2]: /media/loc/en/integrations/video-meetings/imageloql6.png
