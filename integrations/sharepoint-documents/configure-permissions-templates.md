---
uid: config-sharepoint-permissions-templates
title: How to set up SharePoint permissions for templates
description: How to set up the SharePoint permissions for templates
keywords: ['SharePoint', 'permission', 'security', 'access control', 'Microsoft Entra', 'domain group', 'ME-ID', 'AAD']
author: Martin Pavlas
date: 12.10.2026
so_version:
content_type: howto
category: integration
topic: SharePoint documents
deployment: online
platform: web
related:
  - /integrations/sharepoint-documents/configure-permissions-documents
  - /integrations/sharepoint-documents/permissions-app
  - /integrations/sharepoint-documents/permissions-in-sharepoint
language: en
redirect_from: /en/document/cloud/sharepoint-documents/configure-permissions-templates
userflow_index: true
---

We recommend that you create a separate SharePoint document library on your SuperOffice Document site for your templates.

## Permissions to the SharePoint document library for SuperOffice templates

People who will edit the templates should have Permission level edit. For instance, create a Microsoft Entra (formerly AAD) domain group named template-editors.

All other users of SuperOffice Online must have Permission level Read. This is necessary because they must read it when creating document.

All domain groups with access to the document library must be added to the template library.

If all users can edit templates you don't need to do anything, since you have already granted edit permissions on the site level.

## Step 1 - Select the SuperOffice template library {#step-1}

1. Navigate to the site where the template library resides.

2. Open **Site contents**, left menu in a SharePoint site.

    ![Site contents -screenshot][img1]

3. Choose your SuperOffice template library.

    ![Template library -screenshot][img2]

## Step 2 - Stop inheriting permissions {#step-2}

In order to control access to you SuperOffice document library, you must stop inheriting permissions. Stop inheriting also makes it possible to grant permissions.

1. In your SuperOffice document library - click on the cog-wheel and then **Library settings**.

    ![Library settings -screenshot][img3]

2. Click on **Permissions for this document library**.

    ![Permissions for this document library -screenshot][img4]

3. Choose **Stop Inheriting Permissions**.

    ![Stop Inheriting Permissions -screenshot][img5]

## Step 3a - Change permissions {#step-3a}

Follow these steps if the Microsoft Entra domain groups already exist. If the groups do not exist or you need to add a group that can edit, go to step 3b.

1. Select the groups.

2. Click on **Edit User Permissions**.

    ![Edit User Permissions -screenshot][img6]

3. In the next dialog, choose **Read** and press **OK**.

    ![Read -screenshot][img7]

## Step 3b - Grant permissions {#step-3b}

1. Click on **Grant Permissions**.

    ![Grant Permissions -screenshot][img8]

2. In **Invite people**.

    * Type in and add Microsoft Entra domain groups. Members of these groups will automatically get access.

    * Tick off **Share everything in this folder, even items with unique permissions**.

    * Tick off **Send an email invitation**. There will be a lot of emails that the users will wonder about.

        For normal users, not editors: Select a permission level **Read**.

        ![Invite people -screenshot][img9]

        For editors, members of your Template Editors: Select a permission level **Edit**.

        ![Invite people -screenshot][img10]

    * When your done adding groups, press **Share**.

## Step 4 - Review the site groups and owners {#step-4}

We recommend that you remove user permissions for the standard SharePoint groups Members and Visitors.

Site owners have access to all templates and documents on the site. To see who has owner access, check both:

* The owners of the site's Microsoft 365 group. They aren't shown as members of the SharePoint group &lt;*site name*&gt; Owners, but they have full control.
* The members of the SharePoint group &lt;*site name*&gt; Owners.

When the setup is complete, make sure that no personal user accounts are owners, only [dedicated site owner accounts](/integrations/sharepoint-documents/permissions-in-sharepoint#dedicated-account). See [SharePoint site owners](/integrations/sharepoint-documents/permissions-in-sharepoint#site-owners).

![Invite people -screenshot][img11]

[img1]: /media/loc/en/integrations/sharepoint-documents/01-templ-site.png
[img2]: /media/loc/en/integrations/sharepoint-documents/02-templ-library.png
[img3]: /media/loc/en/integrations/sharepoint-documents/03-templ-library-settings.png
[img4]: /media/loc/en/integrations/sharepoint-documents/04-templ-library-permissions.png
[img5]: /media/loc/en/integrations/sharepoint-documents/05-templ-inheriting.png
[img6]: /media/loc/en/integrations/sharepoint-documents/06-templ-groups.png
[img7]: /media/loc/en/integrations/sharepoint-documents/07-templ-read.png
[img8]: /media/loc/en/integrations/sharepoint-documents/08-templ-grant-permissions.png
[img9]: /media/loc/en/integrations/sharepoint-documents/09-templ-invite-people.png
[img10]: /media/loc/en/integrations/sharepoint-documents/10-templ-edit.png
[img11]: /media/loc/en/integrations/sharepoint-documents/11-templ-remove.png
