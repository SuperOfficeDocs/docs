# <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates"></a> Class UserPreferenceStrings.Associates

Namespace: [SuperOffice.WebApi.Data](/en/api/reference/webapi/SuperOffice.WebApi.Data)  
Assembly: SuperOffice.WebApi.dll  

Associate preferences like which radiobutton did I select the last time I used this dialog/control
or which item did I select last time I used this dropdownlist

```csharp
public static class UserPreferenceStrings.Associates
```

#### Inheritance

[object](https://learn.microsoft.com/dotnet/api/system.object) ← 
[UserPreferenceStrings.Associates](/en/api/reference/webapi/SuperOffice.WebApi.Data.UserPreferenceStrings.Associates)

#### Inherited Members

[object.ToString\(\)](https://learn.microsoft.com/dotnet/api/system.object.tostring), 
[object.Equals\(object\)](https://learn.microsoft.com/dotnet/api/system.object.equals\#system\-object\-equals\(system\-object\)), 
[object.Equals\(object, object\)](https://learn.microsoft.com/dotnet/api/system.object.equals\#system\-object\-equals\(system\-object\-system\-object\)), 
[object.ReferenceEquals\(object, object\)](https://learn.microsoft.com/dotnet/api/system.object.referenceequals), 
[object.GetHashCode\(\)](https://learn.microsoft.com/dotnet/api/system.object.gethashcode), 
[object.GetType\(\)](https://learn.microsoft.com/dotnet/api/system.object.gettype), 
[object.MemberwiseClone\(\)](https://learn.microsoft.com/dotnet/api/system.object.memberwiseclone)

## Fields

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_AssocHomeCountry"></a> AssocHomeCountry

Home country of associate if it differ from company
<p></p>

```csharp
public const string AssocHomeCountry = "AssocHomeCountry"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_AssocSubListWeb"></a> AssocSubListWeb

Preference used to remember what sublist in the associate selector that was last used
Value -2    = All users
Value -1    = History
Value &gt; 0   = Id of department
<p></p>Control type: Number, access: crm

```csharp
public const string AssocSubListWeb = "AssocSubListWeb"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_DontAskAgainDeleteDialog"></a> DontAskAgainDeleteDialog

```csharp
public const string DontAskAgainDeleteDialog = "DontAskAgainDeleteDialog"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_DontAskAgainEmailInvitationDialog"></a> DontAskAgainEmailInvitationDialog

```csharp
public const string DontAskAgainEmailInvitationDialog = "DontAskAgainEmailInvitationDialog"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_DontAskAgainRelationDialog"></a> DontAskAgainRelationDialog

```csharp
public const string DontAskAgainRelationDialog = "DontAskAgainRelationDlg"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_DontAskAgainUdefPage1"></a> DontAskAgainUdefPage1

```csharp
public const string DontAskAgainUdefPage1 = "DontAskAgainUdefPage1"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_FirstLoginSession"></a> FirstLoginSession

```csharp
[Obsolete("No longer written or read; use OnboardingWizardCompleted to find a new user.")]
public const string FirstLoginSession = "FirstLoginSession"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_OnboardingWizardCompleted"></a> OnboardingWizardCompleted

"1" when the user has finished the onboarding wizard; missing or "0" before that.

```csharp
public const string OnboardingWizardCompleted = "OnboardingWizardCompleted"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_ResourceSubListWeb"></a> ResourceSubListWeb

Preference used to remember the setup/state of the Filter dialog
Value -2    = All resources
Value -1    = History
Value &gt; 0   = Id of resource heading
<p></p>Control type: Number, access: crm

```csharp
public const string ResourceSubListWeb = "ResourceSubListWeb"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

### <a id="SuperOffice_WebApi_Data_UserPreferenceStrings_Associates_Section"></a> Section

Section heading

```csharp
public const string Section = "Associates"
```

#### Field Value

 [string](https://learn.microsoft.com/dotnet/api/system.string)

