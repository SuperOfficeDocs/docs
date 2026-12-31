#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Generates the supported-fields page of a ConnectERP ERP section from a field-list CSV.

.DESCRIPTION
    Reads the field list CSV (semicolon-separated, first line "sep=;", second line the header
    "Object;<ERP> field;Export;Import;Import field name in DataBridge;Import notes") and rewrites
    the body of the supported-fields.mdx page with one table per object:
    Customer (company), Supplier, Contact person, Products, Orders (Order and Order line).

    The frontmatter and the "Related content" section of the existing page are kept.
    For the Customer table, existing SuperOffice mapping columns (Standard, Mapped SuperOffice
    field, Sync direction, Remark) are kept for every row whose Tripletex field name matches.

    Field names in the CSV are converted to readable names: "Category1.Name" becomes
    "Category 1 Name", "PostalAddress.AddressLine1" becomes "Postal Address Address Line 1".

.PARAMETER CsvPath
    Path to the field list CSV.

.PARAMETER PagePath
    Path to the supported-fields.mdx page to rewrite. The page must exist, because its
    frontmatter and Related content section are kept.

.PARAMETER ErpName
    The ERP name used in the page text, for example "Tripletex".

.EXAMPLE
    pwsh tools/generate-connect-erp-fields.ps1 -CsvPath C:\Downloads\fields.csv `
        -PagePath integrations/connect-erp/tripletex/supported-fields.mdx -ErpName Tripletex
#>
param(
    [Parameter(Mandatory = $true)][string]$CsvPath,
    [Parameter(Mandatory = $true)][string]$PagePath,
    [Parameter(Mandatory = $true)][string]$ErpName
)

$ErrorActionPreference = 'Stop'
$enc = New-Object System.Text.UTF8Encoding $false
$arrow = [string][char]0x2192

if (-not (Test-Path $CsvPath)) { throw "CSV not found: $CsvPath" }
if (-not (Test-Path $PagePath)) { throw "Page not found: $PagePath" }

$old = Get-Content $PagePath -Encoding UTF8

# Frontmatter: everything up to and including the second '---'
$dashes = @(for ($i = 0; $i -lt $old.Count; $i++) { if ($old[$i] -eq '---') { $i } })
if ($dashes.Count -lt 2) { throw "No frontmatter found in $PagePath" }
$fm = $old[0..$dashes[1]]

# Related content section, kept as is
$relIdx = [array]::IndexOf($old, '## Related content')
$rel = if ($relIdx -ge 0) { $old[$relIdx..($old.Count - 1)] } else { @() }

# Existing SuperOffice mapping for customer rows, keyed by lower-case Tripletex field name.
# Columns are read by header name, so the page can have the DataBridge import name column or not.
$map = @{}
$inCust = $false
$colIdx = @{}
foreach ($l in $old) {
    if ($l -like '## Customer*') { $inCust = $true; continue }
    if ($l -like '## Supplier*' -or $l -like '## Contact*') { break }
    if (-not $inCust -or $l -notmatch '^\| ') { continue }
    $c = @($l.Trim().Trim('|').Split('|') | ForEach-Object { $_.Trim() })
    if ($l -match '^\| .*Tripletex field') {
        $colIdx = @{}
        for ($i = 0; $i -lt $c.Count; $i++) { $colIdx[$c[$i]] = $i }
        continue
    }
    if ($l -match '^\|---' -or $colIdx.Count -eq 0 -or -not $colIdx.ContainsKey('Mapped SuperOffice field')) { continue }
    $mapped = $c[$colIdx['Mapped SuperOffice field']]
    if ($mapped -ne '') {
        $map[$c[0].ToLower()] = @(
            $c[$colIdx['Standard']],
            $mapped,
            $c[$colIdx['Sync direction']],
            $c[$colIdx['Remark']]
        )
    }
}

function ConvertTo-ReadableName([string]$n) {
    $s = $n -replace '\.', ' '
    $s = $s -creplace '([a-z])([A-Z])', '$1 $2'
    $s = $s -creplace '([A-Za-z])([0-9])', '$1 $2'
    $s = $s -creplace '([0-9])([A-Za-z])', '$1 $2'
    return (($s -replace '\s+', ' ').Trim())
}

function Format-Cell([string]$t) { return ($t -replace '\|', '/').Trim() }

$rows = Get-Content $CsvPath -Encoding UTF8 | Select-Object -Skip 1 | ConvertFrom-Csv -Delimiter ';'
$rows = @($rows | Where-Object { $_.Object -and $_.'Tripletex field' })
$fieldHeader = "$ErpName field"

$out = New-Object System.Collections.Generic.List[string]
foreach ($l in $fm) { $out.Add($l) }
$out.Add('')
$out.Add("This page lists the $ErpName fields that ConnectERP can export from or import into $ErpName, per object. The lists are taken from the DataBridge field lists for each object.")
$out.Add('')
$out.Add('* **Export:** the field can be read from ' + $ErpName + ' by a DataBridge integration.')
$out.Add('* **Import:** the field can be written to ' + $ErpName + ' by a DataBridge integration.')
$out.Add('* **DataBridge import name:** the field name to select in the DataBridge Destination or Data step when you import into ' + $ErpName + '.')
$out.Add('* **Standard:** the field is part of the ConnectERP Standard solution.')
$out.Add("* **Sync direction:** the direction of the mapping. *$ErpName $arrow CRM* means the value flows into SuperOffice. *Bidirectional* means the value flows in both directions.")
$out.Add('')
$out.Add('Fields without a mapped SuperOffice field are available for custom mapping in ConnectERP Professional. Only the customer (company) table has SuperOffice mappings so far. The other objects list the fields without a mapping.')
$out.Add('')
$out.Add('<Note>')
$out.Add('The initial creation of a customer goes from SuperOffice to ' + $ErpName + '. After that, ' + $ErpName + ' is the leading system, and the hourly integration updates SuperOffice.')
$out.Add('</Note>')
$out.Add('')
$out.Add('**On this page:**')
$out.Add('')
$out.Add('* [Customer (company)](#customer-company)')
$out.Add('* [Supplier](#supplier)')
$out.Add('* [Contact person](#contact-person)')
$out.Add('* [Products](#products)')
$out.Add('* [Orders](#orders)')
$out.Add('  * [Order](#order)')
$out.Add('  * [Order line](#order-line)')

$sections = @(
    @{ Obj = 'Customer'; Head = '## Customer (company) {#customer-company}'; Mapped = $true },
    @{ Obj = 'Supplier'; Head = '## Supplier {#supplier}'; Mapped = $false },
    @{ Obj = 'Contact'; Head = '## Contact person {#contact-person}'; Mapped = $false },
    @{ Obj = 'Product'; Head = '## Products {#products}'; Mapped = $false },
    @{ Obj = 'Order'; Head = '## Orders {#orders}'; Mapped = $false; Sub = '### Order {#order}' },
    @{ Obj = 'Order line'; Head = $null; Mapped = $false; Sub = '### Order line {#order-line}' }
)

foreach ($s in $sections) {
    if ($s.Head) { $out.Add(''); $out.Add($s.Head) }
    if ($s.Sub) { $out.Add(''); $out.Add($s.Sub) }
    $objRows = @($rows | Where-Object { $_.Object -eq $s.Obj })
    $out.Add('')
    if ($s.Mapped) {
        $out.Add("| $fieldHeader | Export | Import | DataBridge import name | Standard | Mapped SuperOffice field | Sync direction | Remark |")
        $out.Add('|---|---|---|---|---|---|---|---|')
    } else {
        $out.Add("| $fieldHeader | Export | Import | DataBridge import name | Remark |")
        $out.Add('|---|---|---|---|---|')
    }
    foreach ($r in $objRows) {
        $name = ConvertTo-ReadableName $r.'Tripletex field'
        $key = $name.ToLower()
        $imp = [string]$r.'Import field name in DataBridge'
        $note = [string]$r.'Import notes'
        if ($s.Mapped) {
            $m = $map[$key]
            if ($m) {
                $rem = if ($m[3]) { $m[3] } else { $note }
                $out.Add("| $(Format-Cell $name) | $($r.Export) | $($r.Import) | $(Format-Cell $imp) | $(Format-Cell $m[0]) | $(Format-Cell $m[1]) | $(Format-Cell $m[2]) | $(Format-Cell $rem) |")
            } else {
                $out.Add("| $(Format-Cell $name) | $($r.Export) | $($r.Import) | $(Format-Cell $imp) | | | | $(Format-Cell $note) |")
            }
        } else {
            $out.Add("| $(Format-Cell $name) | $($r.Export) | $($r.Import) | $(Format-Cell $imp) | $(Format-Cell $note) |")
        }
    }
}

$out.Add('')
foreach ($l in $rel) { $out.Add($l) }

[System.IO.File]::WriteAllText((Resolve-Path $PagePath), (($out -join "`n") + "`n"), $enc)

$counts = $rows | Group-Object Object | ForEach-Object { "$($_.Name)=$($_.Count)" }
Write-Output ("Wrote {0} rows: {1}" -f $rows.Count, ($counts -join ', '))
Write-Output ("Customer mappings carried over: {0} of {1}" -f (@($map.Keys | Where-Object { $_ -in @($rows | ForEach-Object { (ConvertTo-ReadableName $_.'Tripletex field').ToLower() }) })).Count, $map.Count)
