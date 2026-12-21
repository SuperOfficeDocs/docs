---
name: redact-screenshot
description: Check a screenshot for personal or tenant data before it is published, and cover what must go with tools/redact-screenshot.py. Use when adding or reviewing a screenshot in this repo, when a screenshot shows names, email addresses, phone numbers, tenant or company names, IDs or hostnames, or when asked to redact, blur, hide or anonymize something in an image.
---

Screenshots in this repo are published on a public site. They must not show personal data. The contributor rule is in `contribute/style-guide/index.md` ("Screenshots and personal data"). This skill is the workflow.

## 1. Decide: retake or redact

* **Real customer data** (a customer's database, documents, contacts or employees): stop. Don't open, crop or redact the image. Ask the contributor to retake it on demo data, such as the docs test tenant. Don't describe the data in the PR or issue, only its type.
* **Our own or internal data** (SuperOffice employees' names, test-tenant emails, tenant IDs, internal test content): prefer a retake on demo data, because the page then follows one fictional example. Redact only when a retake isn't possible or the contributor can't do it in time.
* **Screens we can't retake on demo data** (Microsoft or partner consent screens, Entra admin center, partner portals): redact.

Demo data that is already fine: the docs test tenant's fictional companies and contacts, and the tenant owner's first name in a greeting.

## 2. Find what must go

Look at the whole image at full size: title bars, tooltips, grid rows, avatars, tab names, URLs and the user menu. Flag each item by type only (name, email, phone, company, tenant ID, hostname, credential). Don't repeat the values in chat, commits, PRs or issues.

Custom test content in the UI (extra web-panel tabs, custom objects under **Agents** in the Navigator) is not personal data, but crop it or ask for a retake too.

## 3. Redact

Run everything from the repo root. The script needs Pillow (`python3 -m pip install Pillow`) and works on Windows and macOS.

1. Get coordinates from a grid copy. Never guess from the image as you see it: Retina screenshots are twice the size on disk.

   ```bash
   python tools/redact-screenshot.py <image> --grid
   ```

2. Outline the planned boxes and look at the preview. Start each box where the text starts, and include the full height of the letters.

   ```bash
   python tools/redact-screenshot.py <image> --box x1,y1,x2,y2 --replace x1,y1,x2,y2 "user@example.com" --preview
   ```

3. Apply. The original is backed up to the system temp folder, outside the repo.

   ```bash
   python tools/redact-screenshot.py <image> --box x1,y1,x2,y2 --replace x1,y1,x2,y2 "user@example.com"
   ```

House style:

* **Flat box** (`--box`): the default fill is the house light grey (`#DCDCDC`). Use `--fill auto` to match the background around the box instead, for example inside a coloured field.
* **Fictional text** (`--replace`): when the field must still look filled in. Use `user@example.com` for email addresses, `Contoso` for tenants and companies, and `SuperOffice` for the app name in consent screens. Use names of people from the docs test tenant's demo data.
* **Never blur or pixelate.** Short text such as an email or ID can often be read back.
* `--crop x1,y1,x2,y2` removes chrome that isn't needed. `--quantize` makes a large PNG smaller.

## 4. Verify

The script checks that every redacted region contains only the box or the fictional text, and that no metadata is left besides the colour profile and DPI. It exits with 1 if not.

That doesn't cover what the boxes missed. Open the result at full size and check the whole image again against the list in step 2: partial letters at a box edge are the usual miss. Show the result to the user before `git add`.

A reviewer can re-check a committed file:

```bash
python tools/redact-screenshot.py <image> --check --box x1,y1,x2,y2
```

## 5. In the PR

Say that screenshots were redacted and how (flat box or fictional text), without the original values. The original stays in the PR's commit history if it was pushed before the redaction, so redact before the first push.
