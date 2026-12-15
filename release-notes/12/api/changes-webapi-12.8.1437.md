---
title: Agent API changes in 12.8
description: Agent API release notes for SuperOffice 12.8
date: 12.15.2026
so_version: 12.8.1437
content_type: release-note
category: api
---

# API changes

Compared versions: v12.7.1513 to v12.8.1437.

## Web API

The following represent changes to the SuperOffice.WebApi assembly.

### Assembly: SuperOffice.WebApi

### New Types

* `SuperOffice.WebApi.Data.Selection_GetBoardViewSettingsForSelectionAndGuiNameRequest`
* `SuperOffice.WebApi.Data.Selection_GetSelectionForPreviewRequest`
* `SuperOffice.WebApi.Data.SelectionForPreview`

### Modified Types

#### SuperOffice.WebApi.Agents.ISelectionAgent is Modified

* New items
  * Method `GetBoardViewSettingsForSelectionAndGuiNameAsync(Int32, Int32, String, RequestOptions)`
  * Method `GetSelectionForPreviewAsync(String, RequestOptions)`

#### SuperOffice.WebApi.Agents.SelectionAgent is Modified

* New items
  * Method `GetBoardViewSettingsForSelectionAndGuiNameAsync(Int32, Int32, String, RequestOptions)`
  * Method `GetSelectionForPreviewAsync(String, RequestOptions)`

#### SuperOffice.WebApi.Data.AppointmentInfo is Modified

* New items
  * Property `IsTicketLinked`

#### SuperOffice.WebApi.Data.BoardViewSettingsBase is Modified

* New items
  * Property `GuiName`

#### SuperOffice.WebApi.Data.NewsFeedItem is Modified

* New items
  * Property `AgentOwnerId`

#### SuperOffice.WebApi.Data.SoSystemInfoCarrier is Modified

* New items
  * Property `IsTestEnvironment`

#### SuperOffice.WebApi.Data.TicketPriorityEntity is Modified

* New items
  * Property `DeadlineWarning`

#### SuperOffice.WebApi.Data.TicketPriorityFlags is Modified

* New items
  * Field `HideDeadlinePassed`
  * Field `WarnBeforeDeadline`

#### SuperOffice.WebApi.Data.UserPreferenceStrings is Modified

* Modified items

##### SuperOffice.WebApi.Data.UserPreferenceStrings.Associates is Modified

* Modified items
  * Field `.AssociatesFirstLoginSession`
* New items
  * Field `.AssociatesOnboardingWizardCompleted`

##### SuperOffice.WebApi.Data.UserPreferenceStrings.Mail is Modified

* New items
  * Field `.MailUseLocalEmailAppForArchivedEmails`

##### SuperOffice.WebApi.Data.UserPreferenceStrings.StandardStartupScreenOptions is Modified

* New items
  * Field `.StandardStartupScreenOptionsStartPage`

## Web API Authorization

The following represent changes to the SuperOffice.WebApi.Authorization assembly.
