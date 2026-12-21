# tools/

Scripts that convert, generate, or verify content for this repo. Not published to the docs site — see `contribute/` for contributor-facing how-tos that reference these scripts (for example `contribute/how-to-update-crmscript-reference.mdx`).

## Folder layout

* **`migration/`** — one-time or bounded-rollout scripts used to convert content during the DocFx → Mintlify forklift. Dead weight after go-live: nothing here is expected to run again in normal operation, though a couple (`sync-title-h1.py`, `update-docs-navigation.ps1`) may still see occasional use until their rollout is fully wrapped up. Kept rather than deleted, as reference for any future large-scale conversion.
* **`ci/`** — scripts only ever invoked by a GitHub Actions workflow, not part of a contributor's manual workflow. Moving or renaming one of these requires updating the matching `.github/workflows/*.yml`.
* **`ci/lib/`** — shared helpers for the `ci/` guard/auto-fix scripts (#435): `markdown_masking.py` (fenced-code/inline-code/frontmatter/import-line masking, the `GENERATED_TREE_PREFIXES` constant), `repo_files.py` (`list_path_files`, `resolve_safe_path`, `file_path_to_url`), `diff_utils.py` (`get_added_line_numbers`), `page_history.py` (a changed page's base version across a `.md`/`.mdx` rename or move: `swap_md_extension`, `base_version_path`, `get_rename_sources`; #694). A new guard script needing one of these should import it rather than re-copying it. Has its own pytest suite (`test_*.py`), this repo's first Python tests.
* **Top level (`tools/`)** — shared utilities used long-term, by contributors and/or CI: encoding/BOM/nav/redirect verification, the CRMScript reference generator, benchmarking, and the footer/sitemap generators.
* **`benchmarks/`** — its own self-contained subfolder (setup, scripts, `lib/`, `results/`); see `benchmarks/README.md`.

## Tool inventory

| Tool | Folder | Purpose | Needed after go-live? |
|---|---|---|---|
| `add-metadata-component.ps1` | migration | Adds the `SOMetadata` component to matching pages, renames to `.mdx` | No |
| `add-sidebar-title.ps1` | migration | Adds a `sidebarTitle` to category/subcategory index pages | No |
| `add-timestamp.ps1` | migration | Adds `timestamp: true` to frontmatter | No |
| `convert-callouts.ps1` | migration | DocFx `[!NOTE]`-style callouts → Mintlify `<Note>`/etc. | No |
| `convert-details.ps1` | migration | HTML `<details>/<summary>` → `<Accordion>` | No |
| `convert-forms.ps1` | migration | SuperOffice form `<script>` tags → `<SOForm>` | No |
| `convert-heading-anchors.ps1` | migration | DocFx `<a id>` heading anchors → Mintlify `{#id}` syntax | No |
| `convert-landing-pages.ps1` | migration | DocFx YAML landing pages → Mintlify `CardGroup`/`Card` MDX | No |
| `convert-links.ps1` | migration | Strips `.md`/`.mdx` from links, adds `./` prefix | No |
| `convert-md-to-mdx.ps1` | migration | Renames `.md` → `.mdx` when JSX/imports are present | No |
| `convert-release-notes-to-updates.ps1` | migration | Converts release-notes pages into Mintlify `Update` components | No |
| `convert-snippets.ps1` | migration | DocFx `[!include]` → Mintlify snippet imports | No |
| `convert-tabs.ps1` | migration | DocFx tab syntax → Mintlify `<Tabs>/<Tab>` | No |
| `convert-toc-to-mintlify.ps1` | migration | `toc.yml` → Mintlify nav JSON | No — see Known issues below |
| `convert-videos.ps1` | migration | DocFx video embeds → Mintlify `<Frame>`/iframe | No |
| `fix-archive-providers-mdx.ps1` | migration | One-off patch for known bug patterns in generated archive-providers pages | No |
| `fix-generated-mdx-escaping.Tests.ps1` | migration | Pester regression suite for `fix-generated-mdx-escaping.ps1` (see #362); CI-enforced via `mdx-escaping-tests.yml` | Yes — guards against a repeat of #351/#360 |
| `inline-code.ps1` | migration | Inlines DocFx code-includes, deletes the include files | No |
| `inline-mermaid.ps1` | migration | Inlines mermaid diagram includes, deletes the include files | No |
| `migrate-folder.ps1` | migration | Orchestrates the full migration pipeline (15 steps) on a folder | No |
| `move-media-to-central.ps1` | migration | Centralizes per-folder `media/` into `media/loc/en/{topic}/` | No |
| `process-redirects.ps1` | migration | Deletes `redirect_url` files, updates `config/redirects.json` | No |
| `reformat-keywords.py` | migration | One-time reformat of `keywords:` frontmatter to a flow array | No — rollout complete |
| `remove-html-comments.ps1` | migration | Strips HTML comment lines | No |
| `rename-userflow-index.py` | migration | One-time rename of `index:` frontmatter to `userflow_index:` | No — rollout complete |
| `rename-version-property.py` | migration | One-time bulk rename of `version:` frontmatter to `so_version:` | No — rollout complete |
| `sanitize-markup.ps1` | migration | Broad markup cleanup (br tags, unicode, blank lines, `.md`→`.mdx`) | No |
| `sync-title-h1.py` | migration | Syncs frontmatter `title` from H1, removes redundant H1 | Not yet — rollout still in progress on 3 ADO-owned generator trees |
| `update-docs-navigation.ps1` | migration | Replaces one non-English language's nav tabs array from a TOC-derived JSON | Occasionally — per-language nav rebuilds |
| `update-rest-directories.ps1` | migration | Historical/one-off `docs.json` REST directory collapse | No — kept for reference only, see its own header |
| `add-database-enum-sidebar-titles.py` | ci | Auto-fixes: adds `sidebarTitle` to `en/database/tables/enums/` pages, commits back to the PR | Yes |
| `add-mdo-provider-sidebar-titles.py` | ci | Auto-fixes: adds a proper-case `title` and a short `sidebarTitle` to long `relationssearchlistprovider*` MDO-provider pages, commits back to the PR | Yes |
| `check-crmscript-drift.ps1` | ci | Regenerates CRMScript reference, fails the PR if it drifts from source | Yes |
| `fix-reserved-version-property.py` | ci | Auto-fixes: renames `version:` to `so_version:` in a changed file's frontmatter, commits back to the PR | Yes |
| `fix-webapi-bare-relative-links.py` | ci | Auto-fixes: rewrites bare-relative link destinations in `en/api/reference/webapi/` (generated by an external ADO pipeline) to root-relative paths, commits back to the PR — see #400 | Yes |
| `fix-docfx-see-cref.py` | ci | Auto-fixes: resolves dead DocFX `<see cref="T:...">` XML-doc references in `archive-providers`/`mdo-providers`/`webapi` to a real link, or falls back to plain text, commits back to the PR — see #407 | Yes |
| `check-landing-page-templates.py` | ci | Warns (never fails) if a `mode: "custom"` page mixes category-landing and subcategory template markup | Yes |
| `sync-recent-pages.py` | ci | Auto-fixes: regenerates the homepage New content list in `index.mdx` from the pages a PR adds under `en/`/`integrations/`, commits back to the PR; a new folder at any depth adds only its root page (#724); a `.md`/`.mdx` rename isn't a new page (#694); tests in `test_sync_recent_pages.py` — see #319 | Yes |
| `check-boost-changes.py` | ci | Warns (never fails) and comments on the PR when it adds or changes a `boost` value in page frontmatter, `docs.json` or `config/nav-*.json`; an unchanged page boost is skipped, also across a `.md`/`.mdx` rename (#691); tests in `test_check_boost_changes.py` | Yes |
| `check-md-components.py` | ci | Fails if a PR adds or changes a plain `.md` file that uses a Mintlify component (rename it to `.mdx`); checks the diff via `--base-ref`, a file list or `--path`; tests in `test_check_md_components.py` | Yes |
| `check-release-notes-api-structure.py` | ci | Warns (never fails) if a changed file sits in a subfolder under `release-notes/{major}/api/` | Yes |
| `check-snippet-labels.py` | ci | Fails the PR if a snippet label is non-numeric, outside its folder's reserved range (`snippet-label-ranges.json`) or duplicated, or if a page uses a snippet-range label; warns on a stale `next` — see #548/#552 | Yes |
| `check-index-relative-links.py` | ci | Warns (never fails) if a changed `index.md`/`index.mdx` page has a relative (`./`/`../`) link — see #375/#377/#378 | Yes |
| `check-no-new-docfx-see-cref.py` | ci | Fails the PR if it adds a new `<see cref="T:...">` DocFX XML-doc reference (added diff lines only, doesn't re-flag the 797 pre-existing files) — see #407 | Yes |
| `check-no-new-docfx-xref.py` | ci | Fails the PR if it adds a new DocFX `<xref:...>` or `<xref href="...">` cross-reference (added diff lines only) — catches both hand-authored edits and a content drop regenerating a page that reintroduces an already-fixed occurrence, see #312/#404 | Yes |
| `check-no-new-docfx-list.py` | ci | Fails the PR if it adds a new DocFX `<list type="table">`/`<list type="bullet">` block (added diff lines only, doesn't re-flag any pre-existing occurrence) — see #410 | Yes |
| `find-stale-generated-pages.py` | ci | Finds generated reference pages dropped from their tree's nav | Yes |
| `apply-wide-mode.py` | ci | Auto-fixes: applies `mode: "wide"` to a maintained list of overflowing reference pages, commits back to the PR | Yes |
| `apply-code-wrap.py` | ci | Auto-fixes: wraps fenced code blocks on a maintained list of pages in a `.wrap-code-samples` marker so long lines wrap instead of scrolling, commits back to the PR | Yes |
| `generate-openapi-nav.py` | ci | Regenerates `config/nav-restful-{agent,rest}-openapi.json` from the current `openapi/{agent,rest}/` listing, commits back to the PR | Yes — until #147 lands; the underlying directory-listing approach may be worth keeping as a standing drift check even after |
| `check-bom.ps1` | top level | Scans/optionally strips a UTF-8 BOM | Yes |
| `check-encoding.py` | top level | Flags invalid UTF-8 / mojibake across `.md`/`.mdx` | Yes |
| `check-image-references.py` | top level | Verifies every image reference resolves to a real file | Yes |
| `check-redirects-live.py` | top level | HTTP-checks every `config/redirects.json` entry against a live site | Yes |
| `check-vale-spelling-density.py` | top level | Flags per-file Vale spelling-density outliers (language-leakage proxy) | Yes |
| `compact-redirects.py` | top level | Collapses 1:1 redirects into wildcard rules where safe | Yes |
| `fix-encoding.ps1` | top level | Fixes UTF-8 mojibake in content files (actively used, e.g. issue #244) | Yes |
| `redact-screenshot.py` | top level | Covers personal or tenant data in a screenshot with a flat box or fictional text, crops, removes metadata, and verifies nothing original is left; tests in `test_redact_screenshot.py`; see #530 and `.claude/skills/redact-screenshot/` | Yes |
| `generate-crmscript-nav.ps1` | top level | Generates `config/nav-crmscript-ref.json` from reference MDX | Yes |
| `generate-footer.ps1` | top level | Generates `components/custom-mode-footer.mdx` from `docs.json` | Yes |
| `regenerate-crmscript-reference.ps1` | top level | One-command orchestration of the CRMScript regeneration + nav + verify | Yes |
| `sort-redirects.py` | top level | Stable-sorts `config/redirects.json` by `source` | Yes |
| `splice-nav-groups.py` | top level | Splices generated nav groups into `config/nav-<lang>.json` | Yes |
| `transform-crmscript.ps1` | top level | CRMScript YAML → Mintlify MDX reference pages | Yes |
| `triage-broken-links.py` | top level | Separates real `mint broken-links` breaks from known false positives | Yes |
| `verify-nav-paths.py` | top level | Verifies every nav page-path resolves to a real file | Yes |
| `build-learn-sitemaps.py` | top level | Regenerates the per-language Userflow userhelp sitemap pages | Yes |
| `convert-swagger-to-openapi.ps1` | top level | Swagger 2.0 → OpenAPI 3.x conversion, with a `-Files` mode and a known-missing-`$ref` fixup table for CI use | Yes — until #147 lands (see issue #297); moved out of `migration/` since it's now CI-invoked on every relevant PR, not one-time forklift cruft |
| `benchmarks/*` | benchmarks/ | Page-load, search-latency, and nav-responsiveness benchmarking | Yes — see `benchmarks/README.md` |

## Writing a new script or workflow

House rules for anything new added under `tools/` or `.github/workflows/` — distilled from real bugs found and fixed in this repo.

* **Never interpolate `${{ }}` directly into a `run:` step.** GitHub Actions substitutes the expression into the shell script's *source text* before bash parses it — an attacker-influenced value (a PR-diff filename, a branch name) can break out of its intended position and run arbitrary commands on the runner. Always route it through that step's own `env:` block and reference it as a shell variable instead:

  ```yaml
  # Wrong -- script-injection risk
  - run: python tools/ci/check-something.py ${{ steps.changed.outputs.all_changed_files }}

  # Correct
  - env:
      CHANGED_FILES: ${{ steps.changed.outputs.all_changed_files }}
    run: python tools/ci/check-something.py $CHANGED_FILES
  ```

  Two sibling guard workflows had exactly this bug (#428) after the same pattern was already fixed once for a third (#378) — a new blocking CI guard (`workflow-injection-guard.yml`, #429) now fails the build if this pattern reappears in any workflow, so this rule is enforced, not just documented.

* **A new workflow that commits and pushes back to a PR branch must join the shared concurrency group.** If it's not the only workflow that can trigger on the same paths, use `group: autofix-push-${{ github.ref }}` (not a workflow-scoped group name) with `cancel-in-progress: false`, so it queues behind a competing auto-fix's push instead of racing it or cancelling its work (#431). A workflow-scoped concurrency group only stops two runs of *itself* from racing — it does nothing for a *different* workflow pushing to the same ref.

* **Don't mix unrelated content domains in one script, guard, or workflow.** `database`, `openapi`, and similar distinct trees stay in their own script/workflow even if they'd otherwise share boilerplate — a shared *domain* like "generated API reference" (`mdo-providers`/`archive-providers`/`webapi`, which share a generation shape and lifecycle) is fine to combine, as `generated-reference-autofix.yml` does; a shared *mechanism* (both "commit and push," both "read frontmatter") is not a reason to combine otherwise-unrelated domains into one file.

* **Reuse the shared `tools/ci/lib/` helpers** (`markdown_masking.py`, `repo_files.py`, `diff_utils.py`) instead of copy-pasting masking/file-listing/diff logic into a new guard script — see the Python script conventions section below for the import pattern. Only extract a *new* shared helper when the same non-trivial logic is genuinely duplicated across 3+ scripts; a bespoke variant with its own extra filtering isn't a duplicate.

* **Case-sensitivity**: any `Test-Path`/file-existence check comparing a derived name against a real filename should assume a case-*sensitive* filesystem, even when developed on Windows. CI's Linux runners and the live (Linux-served) site are case-sensitive; this dev machine's filesystem is not, so a casing bug can pass every local check and only surface on a PR or in production.

* **Line length in comments/docstrings**: up to 120 characters is fine. Don't over-wrap prose into short, choppy lines just to stay near 80 — a comment that reads as 3 fragmented lines when it could be one clear one is worse, not more disciplined.

* **Advisory vs. blocking**: default a new guard to advisory (`::warning::` annotation, exit 0) — this repo's guard family is advisory-first by design. Reserve a blocking (non-zero exit) guard for a permanent-regression-class bug (something that would otherwise keep quietly reappearing on every regen) or a security gate; document the exception in `contribute/automated-tests.mdx` alongside the existing blocking exceptions (`office-format-download-guard`, `docfx-legacy-tags-guard`, `workflow-injection-guard`, `redirect-coverage-guard`) so the list of "why is this one different" stays in one place.

## PowerShell script conventions

Every `.ps1` script in this folder that writes file content directly (not via `git`) needs to produce byte-identical output regardless of which PowerShell edition runs it, because CI runs these scripts under `pwsh` on `ubuntu-latest`, while most local development on this repo happens under Windows PowerShell 5.1. The two differ in ways that don't show up until something actually runs cross-platform:

* **Read encoding**: `Get-Content` without an explicit `-Encoding UTF8` uses the system code page on Windows PowerShell 5.1, silently corrupting multi-byte characters (smart quotes, accented and non-Latin names). Always pass `-Encoding UTF8` explicitly.
* **Write encoding/BOM**: `Out-File -Encoding UTF8` adds a BOM on Windows PowerShell 5.1 but not on PowerShell Core. Write via `[System.IO.File]::WriteAllText($path, $content, (New-Object System.Text.UTF8Encoding($true)))` (or `$false` for no BOM) instead, so the BOM is explicit rather than version-dependent.
* **Line endings**: `[Environment]::NewLine` is `\r\n` on Windows, `\n` on Linux. Never use it (or `Out-File`'s own line-ending behavior) for content you're going to commit — hardcode the actual line ending the content is supposed to have (almost always `` `n `` — see below) directly in the script.

**Before hardcoding a line ending, check what's actually stored** — `git cat-file -p HEAD:<path> | xxd` (or `git hash-object <path>` compared against `git rev-parse HEAD:<path>`), never a plain file read or `git diff` on this machine. `core.autocrlf=true` is set locally, which round-trips every commit's line endings to LF in the object database and converts back to CRLF on checkout — so the working tree shows CRLF regardless of what's actually stored, and a plain read will lie to you. This repo's actual convention for generated content is **LF**, confirmed via the git blob, not CRLF as a plain file read on Windows would suggest.

Found and fixed the hard way, via a live CI failure, in [issue #189](https://github.com/SuperOfficeDocs/docs/issues/189): `transform-crmscript.ps1` and `generate-crmscript-nav.ps1` both hardcoded CRLF, reasoning from a Windows file read. The fix (both scripts now hardcode `` `n `` and an explicit BOM) is the template for any future script here.

**Path depth after the `migration`/`ci` split**: any script in a subfolder that computes its own repo root from `$PSScriptRoot` needs one extra `Split-Path -Parent` hop compared to a top-level script, and any call into a script that stayed at the top level (e.g. `check-bom.ps1`, `regenerate-crmscript-reference.ps1`) needs its relative path adjusted the same way. Get this wrong and the script silently operates on the wrong directory rather than erroring — verify with a dry run, not just a syntax check, after moving or copying a script between these folders.

### Running a Pester test suite locally

`fix-generated-mdx-escaping.Tests.ps1` (see #362) is the first Pester suite in this repo, written in Pester 5 syntax (`BeforeAll`, `-ForEach`, `Should -Be`) to match what GitHub's `ubuntu-latest` runner images ship for `pwsh` — the same interpreter `mdx-escaping-tests.yml` invokes in CI. Windows PowerShell 5.1's OS-bundled Pester (3.4.0) uses older, incompatible syntax and cannot run these tests, so local setup needs two one-time installs:

```powershell
winget install --id Microsoft.PowerShell -e --source winget
```

Then, in a **new** `pwsh` session (installing doesn't retroactively update an already-running Windows PowerShell 5.1 process):

```powershell
Install-Module Pester -MinimumVersion 5.0 -Force -SkipPublisherCheck -Scope CurrentUser
```

`-SkipPublisherCheck` is needed because the OS-bundled Pester 3.4.0 is signed by Microsoft, and a plain `Install-Module` refuses to shadow it without that flag; `-Scope CurrentUser` avoids an elevated prompt. After that, run any `*.Tests.ps1` file in this repo the same way CI does:

```powershell
pwsh -Command "Invoke-Pester -Path tools/migration/fix-generated-mdx-escaping.Tests.ps1 -CI"
```

`-CI` writes a `testResults.xml` report to the current directory (gitignored — see `.gitignore`) and sets a non-zero exit code on failure, matching the workflow's own invocation.

## Python script conventions

A guard/auto-fix script under `ci/` (or a shared top-level script) that reads or scans markdown/MDX content should import the shared helpers in `ci/lib/` (#435) rather than copying them — `markdown_masking.py` for fenced-code/inline-code/frontmatter/import-line masking, `repo_files.py` for listing tracked files or safely resolving a PR-diff-supplied path, `diff_utils.py` for recovering a PR's added-line numbers from `git diff`. Import it the same way the existing scripts do, since these aren't installed as a package:

```python
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools/ci/, or tools/ci/ from a top-level script
from lib.markdown_masking import mask_fenced_code, mask_inline_code_spans
```

Only extract a *new* shared helper if the same non-trivial logic (roughly: more than a handful of lines, or subtle/correctness-sensitive like the masking functions) is genuinely duplicated across 3 or more scripts — a bespoke variant with its own extra filtering (several `list_path_files` implementations in this repo have one) is not a duplicate, and force-fitting it into a shared function just to reduce line count usually costs more in indirection than it saves.

### Running the pytest suite locally

`tools/ci/lib/test_*.py` is the first pytest suite in this repo. Install once (`pip install pytest`), then run from the repo root:

```bash
pytest tools/ci/lib/ -v
```

A guard/auto-fix script itself is not unit-tested the same way — most operate directly against real repo content and are verified by comparing stdout before/after a change (see any recent `tools/ci/` PR's test plan for the pattern), the same reasoning `contribute/acceptance-testing.mdx` documents for this repo's broader manual/live-verification checks. The shared `ci/lib/` helpers get real unit tests instead, since they're small enough to cover with hand-built fixtures. A couple of tests deliberately still assert against this repo's own real content, for example that `docs.json` exists, since the whole point of a helper like `REPO_ROOT` resolution is that it targets the real repo.

## Verifying a regeneration is really clean

`git status`/`git diff` on this machine can be misleading for the reasons above. To confirm a regenerated file genuinely matches what's committed:

```sh
git hash-object path/to/file
git rev-parse HEAD:path/to/file
```

If those two hashes match, the file is byte-identical to `HEAD` — regardless of what the working-tree read or a stale `git status` cache might suggest.

## `find-stale-generated-pages.py` (issue #216)

Checks three content trees generated by a pipeline outside this repo (archive-providers, mdo-providers, database/tables) for pages that have dropped out of their tree's `nav-*.json` but are still sitting in the repo — see the script's own docstring and `contribute/automated-tests.mdx` ("Stale generated pages") for the mechanism.

* **Extending to a new tree**: add one entry to the `TREES` list at the top of the script (`folder` + matching `nav` file). Nothing else is tree-specific — file walking, nav parsing, and the `generated: true` guardrail all apply generically.
* **The `generated: true` guardrail is load-bearing, not decorative**: while building this check, `en/database/tables/index-by-id.mdx` turned up as "on disk, not in nav" — but it's real, linked-to content (`index.mdx` links to it directly), just missing from nav by omission. It carries `generated: true`, so a delete-blind version of this check would have flagged it as safe to remove. Fixed by adding it to `config/nav-database-tables.json` instead. Any future tree added here should expect the same kind of one-off nav gap to show up the first time the check runs against it — treat a fresh tree's first clean run as a real verification step, not a formality.
* **Report-only today, on purpose**: the GitHub Action runs the script without `--delete`, so it only fails the PR and lists what it found — `--delete` is available for local/manual cleanup now, and is the natural hook for a future auto-commit step once this check has proven reliable in practice. That's a deliberate follow-up, not an oversight.

## Destructive operations — why the `-Force`/recursive-delete pattern is safe here

Many `migration/` scripts use `-Force` and recursive `Remove-Item` (media cleanup, include-file deletion after inlining, empty-directory cleanup after redirects processing) with no dry-run and no backup, documented individually as "use git to revert if needed." That convention is safe specifically because these scripts only ever run against a git-tracked working tree with uncommitted changes still recoverable — it is **not** safe to wire any of them into anything more automated than a manual, one-at-a-time contributor invocation (a scheduled job, an auto-merge pipeline, or a batch runner) without adding an explicit dry-run/confirmation step first.

## Known issues

Findings from a review pass across this folder (2026-08), kept here rather than in an external, non-version-controlled location so they aren't lost:

* **`convert-toc-to-mintlify.ps1`** has three known, unresolved bugs: unresolved `../` path segments in some inputs, an infinite loop in its context-stack handling under certain nesting shapes, and 3+-level-deep nesting flattening incorrectly instead of preserving structure. No live content is currently affected (all existing `toc.yml` conversions already ran successfully before these were found), but don't reuse this script against a new, deeply-nested `toc.yml` without checking the output carefully.
* **`generate-footer.ps1`** reads `docs.json` with a plain `Get-Content -Raw | ConvertFrom-Json` — no explicit encoding. Currently harmless because footer link/social labels are ASCII-only, but will corrupt non-English text the day footer labels are localized. Fix at that point by applying this folder's standard `-Encoding UTF8` convention (see above).
* **`update-rest-directories.ps1`** is known-fragile (regex string-replace on `docs.json` instead of parse/mutate/serialize) and assumes it runs with the repo root as the working directory. Already executed and retired — see its own header for the full explanation. Not worth hardening a script that won't run again; don't reuse its approach for a new `docs.json` editing task.
* **Reviewed and accepted, no change made**: a conditional `shell=True` in `triage-broken-links.py` (fixed argument list, not attacker-influenced), a template-literal `execSync` call in `benchmarks/run-pageload-benchmark.mjs` (URL comes from checked-in JSON config, not external input), and static temp-file Node script executions in `convert-swagger-to-openapi.ps1` (script content is not dynamic, including the known-ref fixup added for issue #297 — file paths and the definition name are passed as `process.argv`, never spliced into the script text). None of these take attacker-controlled input, so no exploit shape exists today — flagged here so a future reviewer doesn't have to re-derive the same conclusion from scratch.
