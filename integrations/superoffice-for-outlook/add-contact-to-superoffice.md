---
uid: sofo-add-contact
title: Select or add a contact
description: Check which SuperOffice contact an email's sender is matched to, choose the correct one, or add a new contact.
keywords: ['SuperOffice for Outlook', 'Outlook', 'email', 'add contact', 'select contact', 'SOFO']
author: Erik Lebiko, digitaldiina, schildea
date: 11.30.2026
version_sofo: 6.4.14
content_type: howto
category: integration
topic: SuperOffice for Outlook
audience: person
audience_tooltip: SuperOffice CRM
related:
  - /release-notes/integrations/sofo
language: en
userflow_index: true
redirect_from:
  - /en/email/superoffice-for-outlook/learn/add-contact-to-superoffice
  - /da/email/superoffice-for-outlook/learn/add-contact-to-superoffice
  - /de/email/superoffice-for-outlook/learn/add-contact-to-superoffice
  - /nl/email/superoffice-for-outlook/learn/add-contact-to-superoffice
  - /no/email/superoffice-for-outlook/learn/add-contact-to-superoffice
  - /sv/email/superoffice-for-outlook/learn/add-contact-to-superoffice
---

When you open an email, SuperOffice for Outlook looks up the sender in SuperOffice and shows the result at the top of the sidebar. Check it before you choose an action. The contact you match here fills **Contact or Company** in every action, so you don't have to search for it in each form.

## Check the contact at the top of the sidebar {#match-first}

What you see depends on what SuperOffice finds:

* **The contact's name and company:** The sender is matched. Choose your action.
* **Select contact:** Several contacts in SuperOffice share the email address. Click **Select contact** and choose the correct one.
* **Click to add new contact:** The sender is not in SuperOffice. [Add them as a new contact][2]. SuperOffice AI can [suggest the details][4] for you.

![Main panel with the Select contact button for several matching contacts, and the Click to add new contact link for an unknown contact -screenshot][img3]

If you choose an action without matching the contact, **Contact or Company** stays empty until you select a contact in the form.

## Add a new contact {#add}

1. At the top of the sidebar, select **Click to add new contact**.

    ![SuperOffice for Outlook, unknown contact -screenshot][img2]

1. Choose one of these options:

    * **Add email to an existing contact:** Select a contact from the **This contact could be** list to link the email address to that contact.
    * **Add contact to an existing company:** Select a company from the **Or add contact to company** list.
    * **Create a new company and contact:** Use this if the company isn't in SuperOffice yet.

1. Fill in the required fields and click **Save**.

![SuperOffice for Outlook, save contact -screenshot][img1]

## Use suggested details {#suggestions}

When you add a person from an email, SuperOffice AI can look through the email and suggest details for the form, such as title, mobile number, company, and department. This AI feature is included in the [Core plan][3] and up.

1. Open the form with the steps in [Add a new contact][2].

    **Looking for details to suggest…** shows at the top of the form while SuperOffice AI reads the email.

    ![SuperOffice for Outlook, add new company and contact while details are suggested -screenshot][img4]

1. Keep working in the form. Details you type while you wait are kept.

1. If SuperOffice AI finds details, it fills in the fields and a note asks you to verify them. Check the details, correct anything that is wrong, and click **Save**.

    ![SuperOffice for Outlook, add new company and contact with suggested details and the verify note -screenshot][img5]

If SuperOffice AI cannot find details in the email, the message disappears and the fields stay empty. Enter the details yourself.

Suggestions are based on the signature in the email. They work for the sender and for the people you sent or copied the email to (To and Cc) when their signature is in the email or its quoted replies. This works in incoming email and in Sent Items. Suggestions are not available while you write an email.

## Add a contact from the People tab {#people-tab}

You can also add contacts from the **People** tab in the SuperOffice sidebar.

The **People** tab displays all contacts mentioned in the email. If the sender or recipient is unknown to SuperOffice, you will be prompted to add them as a new contact.

1. Open the **People** tab.

1. Select **Click to add new contact** for the contact you would like to add.

1. Choose whether to:

    * Save the contact to an existing company, or
    * Create a new company and contact.

The form suggests details here as well. See [Use suggested details][4].

[2]: #add
[3]: https://www.superoffice.com/pricing/
[4]: #suggestions

[img1]: /media/loc/en/integrations/superoffice-for-outlook/outlook-add-contact.png
[img2]: /media/loc/en/integrations/superoffice-for-outlook/outlook-unknown-contact.png
[img3]: /media/loc/en/integrations/superoffice-for-outlook/outlook-contact-match-actions.png
[img4]: /media/loc/en/integrations/superoffice-for-outlook/outlook-add-contact-ai-suggestions.png
[img5]: /media/loc/en/integrations/superoffice-for-outlook/outlook-add-contact-ai-suggestions-filled.png
