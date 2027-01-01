# Provenance

## Selected repository icon direction

The experimental Rust ORM repository was retired on 2027-01-01. Its former icon approval and study records below are historical evidence, not an active asset or a design approval for its successor.

In October 2026 the maintainer supplied the [repository icon-system infographic](docs/studies/repository-icon-system-infographic.png) and directed that its cube-based Driver replace the previous Driver, with individual role icons generated from the same visual direction. The image is retained byte-for-byte as a visual reference. Numeric construction parameters live in [`tokens/geometry.json`](tokens/geometry.json); [`scripts/build.py`](scripts/build.py) reconstructs the family as original vector geometry and produces all checked-in SVGs.

The raster does not contain exact SVG paths or numerical stroke parameters. The generated vectors are an original reconstruction, not a pixel-exact extraction. The source image contains inconsistent language labels and presentation colors. Repository colors follow language tokens and the actual mapping: Drizzle is TypeScript, Benchmark is Neutral because it is multi-language, and Showcase is Neutral pending a stable implementation-language decision.

The prior **Connector Study / 02** Driver SVG and its parameters remain unchanged under [`provenance/connector-study-02/`](provenance/connector-study-02/). That study was previously selected and restored after an incorrect bootstrap polygon. It is now superseded by the maintainer's newer cube-based direction; it is preserved as historical evidence rather than silently overwritten.

The role glyphs were drawn with simple vector primitives. The Operator uses a generic six-spoke control dial, not a Kubernetes logo. No official CUBRID, language, or other third-party logo was copied into the symbols.

## Organization identity

The infographic also depicts a separate three-color CUBRID Lab cube and wordmark. Numeric face colors, comparison candidates, wordmark text colors, and the scoped emblem and wordmark approvals are recorded in [`tokens/organization.json`](tokens/organization.json). The approved emblem and the approved wordmark lockups (horizontal and stacked, each with a dark-background variant) are generated under `dist/organization/`; two alternative mark candidates (`candidate-monochrome-cube.svg`, `candidate-hex-frame.svg`) remain candidates under `studies/organization/`. They are separate from the Driver and ORM role symbols and tracked in [issue #3](https://github.com/cubrid-lab/brand/issues/3). System font fallbacks are used for the text; no font file is bundled. The original emblem study remains available at [the pre-approval revision](https://github.com/cubrid-lab/brand/blob/572addda0f5403a455c27ec742eacd315f9ff929/studies/organization/mark.svg).

## Review state

This section is the history of approval decisions. The current status of each asset is in [`registry/repositories.json`](registry/repositories.json) and [`tokens/organization.json`](tokens/organization.json).

- Driver icon: the maintainer selected the cube-based direction, and its four variants are generated in `dist/icons/`.
- Python ORM, MCP, and Cookbook icons (`sqlalchemy-cubrid`, `cubrid-mcp-server`, `cubrid-cookbook-python`): explicitly approved by the maintainer on 2026-10-14 ([issue #6](https://github.com/cubrid-lab/brand/issues/6)) and generated in `dist/icons/`. This is a design approval only.
- Go Operator icon (`cubrid-kubernetes-operator`): selected for repository use by the maintainer on 2026-10-15 ([issue #6](https://github.com/cubrid-lab/brand/issues/6)) and generated in `dist/icons/`. The existing geometry and Go color token are unchanged. Legal review remains pending; no visual-asset license is offered.
- TypeScript, Go, and Rust ORM icons (`drizzle-cubrid`, `gorm-cubrid`, `sea-orm-cubrid`): explicitly approved by the maintainer on 2026-10-20 ([issue #6](https://github.com/cubrid-lab/brand/issues/6)) and generated in `dist/icons/` using the shared ORM role geometry and their respective language tokens. Legal review remains pending; no visual-asset license is offered.
- Benchmark and Showcase repository icons (`cubrid-benchmark`, `showcase`) and Docs and Community concept-surface icons (`docs`, `community`): explicitly approved by the maintainer on 2026-10-25 after reviewing the seam contact sheet [`docs/studies/glyph-seams-before-after.png`](docs/studies/glyph-seams-before-after.png) at commit [`9dcb65d`](https://github.com/cubrid-lab/brand/commit/9dcb65d19a2311a3593bcfc366fa091c2ad22e9f) ([issue #6](https://github.com/cubrid-lab/brand/issues/6)), and generated in `dist/icons/` with the reviewed geometry and the Neutral token. This is a symbol (design) approval only. The usage policy was decided by the maintainer on 2026-10-25 in [issue #19](https://github.com/cubrid-lab/brand/issues/19) and is recorded in [Repository icon use](BRAND_USAGE.md#repository-icon-use); similarity and trademark searches remain pending.
- Driver, ORM and MCP role redesign: on 2026-10-25 the maintainer (@yeongseon) reviewed the [family](docs/studies/role-redesign-30/family.png) and [contact](docs/studies/role-redesign-30/contact-sheet.png) sheets at [`1c344fb`](https://github.com/cubrid-lab/brand/commit/1c344fb283fc29284fb543a4e8f1109c620c1b17) and selected `driver-vertical-stack`, `orm-lateral-plates` and `mcp-router-hub` ([issue #30](https://github.com/cubrid-lab/brand/issues/30), [issue #23](https://github.com/cubrid-lab/brand/issues/23), [PR #37](https://github.com/cubrid-lab/brand/pull/37)). See [Driver, ORM and MCP role redesign](#driver-orm-and-mcp-role-redesign-issues-30-and-23).
- No role symbol is currently pending; `studies/icons/` is empty.
- Organization emblem: on 2026-10-15 the maintainer reviewed the three-color cube and answered “ㅇㅇ” (“yes”) to approval of both its design and organization-use rights. This authorizes its use as the CUBRID Lab organization avatar and profile mark only (issue #3). Deployment is verified separately from approval.
- Organization wordmark lockups: on 2026-10-25 the maintainer (@yeongseon) reviewed renders of `lockup-horizontal.svg` on a light background and `lockup-stacked.svg` on a dark background at [`5229cf4`](https://github.com/cubrid-lab/brand/commit/5229cf4387218f640636e8ba3ac208067bdc7fe6) and approved the horizontal and stacked lockup design, with the tagline “Open Source for a More Connected World”, as-is on light backgrounds, for CUBRID Lab's own organization use (issue #3). The same decision asked for dark-background variants because the fixed navy text nearly vanished on the dark render; `lockup-horizontal-dark.svg` and `lockup-stacked-dark.svg` keep the emblem, layout and font stack and change only the text colors (`#F0F6FC` and `#A8C1E8`, recorded in `tokens/organization.json`). Their renders and text contrast are in [`docs/studies/wordmark-lockups.md`](docs/studies/wordmark-lockups.md) for the maintainer's review on the pull request. This is a design and own-organization-use approval only: no license is offered, and it is not a confusing-similarity review, trademark search or legal clearance. Creator rights of the lockups have not been confirmed separately.
- Visual-asset redistribution license: not offered for now; all rights reserved (maintainer decision, 2026-10-25, [issue #19](https://github.com/cubrid-lab/brand/issues/19)).
- Creator rights of the repository icons: confirmed by the maintainer on 2026-10-25 (see [Creator rights](#creator-rights)).
- Confusing-similarity review, trademark searches, and legal clearance: pending.

## Changes and credits

The pull request and commit that carried out each change to a published asset. "Implemented by" is the author of the pull request. "AI-assisted" means that the commit has a `Co-Authored-By` line for an AI tool. The decisions, with their dates and reviewers, are in the sections of this file; a commit author is not evidence of creator rights, and none of this is a legal or trademark clearance.

| Change | Pull request | Commit | Implemented by | AI-assisted |
| --- | --- | --- | --- | --- |
| Connector Study / 02, the first Driver | [#2](https://github.com/cubrid-lab/brand/pull/2) | `ecf17e4` | @yeongseon | not recorded |
| Cube-based icon family and organization emblem study | [#5](https://github.com/cubrid-lab/brand/pull/5) | `aa62d38` | @yeongseon | not recorded |
| Python ORM, MCP and Cookbook icons published | [#7](https://github.com/cubrid-lab/brand/pull/7) | `94e2bf6` | @yeongseon | yes |
| Operator icon published | [#10](https://github.com/cubrid-lab/brand/pull/10) | `572addd` | @yeongseon | not recorded |
| Organization emblem published | [#11](https://github.com/cubrid-lab/brand/pull/11) | `7c60394` | @yeongseon | not recorded |
| TypeScript, Go and Rust ORM icons published | [#12](https://github.com/cubrid-lab/brand/pull/12) | `cc9c7b2` | @yeongseon | not recorded |
| Seam backing under the role marks | [#27](https://github.com/cubrid-lab/brand/pull/27) | `9dcb65d` | @yeongseon | yes |
| Cookbook mark redrawn as two filled pages | [#28](https://github.com/cubrid-lab/brand/pull/28) | `244a43a` | @yeongseon | yes |
| Benchmark, Showcase, Docs and Community icons published | [#29](https://github.com/cubrid-lab/brand/pull/29) | `2de5d23` | @yeongseon | yes |
| Docs and Showcase marks enlarged | [#34](https://github.com/cubrid-lab/brand/pull/34) | `bfb1871` | @yeongseon | yes |
| Wordmark lockups published | [#35](https://github.com/cubrid-lab/brand/pull/35) | `30f8507` | @yeongseon | yes |
| Driver, ORM and MCP role redesign | [#37](https://github.com/cubrid-lab/brand/pull/37) | `0e0391a` | @yeongseon | yes |
| Python Yellow with an ochre keyline | [#40](https://github.com/cubrid-lab/brand/pull/40) | `8aa81b7` | @yeongseon | yes |
| Cube silhouette for Driver and ORM | [#45](https://github.com/cubrid-lab/brand/pull/45) | `38b4646` | @yeongseon | not recorded |
| Python Yellow keyline follows the emblem | [#51](https://github.com/cubrid-lab/brand/pull/51) | `538bad3` | @yeongseon | yes |
| White marks on Python Yellow | [#55](https://github.com/cubrid-lab/brand/pull/55) | `3a385be` | @yeongseon | yes |
| Transparent Operator dial | [#60](https://github.com/cubrid-lab/brand/pull/60) | `c5df8c1` | @yeongseon | yes |
| Transparent MCP router | [#62](https://github.com/cubrid-lab/brand/pull/62) | `1a3837e` | @yeongseon | yes |
| Transparent Driver, ORM and Cookbook details | [#63](https://github.com/cubrid-lab/brand/pull/63) | `e55990a` | @yeongseon | yes |

**Cookbook mark:** pull request #28 replaced the approved open-book outline with two filled pages. The [review comment](https://github.com/cubrid-lab/brand/pull/28#issuecomment-6397327621) took the maintainer's request to merge the open brand pull requests on 2026-10-25 as the design approval. On 2026-10-27 the maintainer reviewed the mark itself and chose it without the text line ([issue #57](#driver-orm-and-cookbook-use-transparent-cutouts-issue-57)); that is the current icon.

## Creator rights

On 2026-10-25 the maintainer (@yeongseon) confirmed, for [issue #19](https://github.com/cubrid-lab/brand/issues/19), that the AI-assisted reconstruction of the repository icons is the maintainer's original work. The confirmation covers the role geometry in `src/` and the generated repository and concept-surface icons in `dist/icons/`, built from the maintainer-supplied infographic as described above. It does not cover the organization emblem or wordmark lockups (issue #3), and it is not a confusing-similarity review, trademark search, or legal clearance; those remain pending.

## Seam backing change (issue #23)

On 2026-10-25 the generator gained a cube-colored backing under each role mark, clipped to the cube silhouette, so marks no longer cross transparent seams ([issue #23](https://github.com/cubrid-lab/brand/issues/23); construction in [`docs/GEOMETRY.md`](docs/GEOMETRY.md)). Glyph paths, colors and review statuses are unchanged. Approved assets whose rendering changes: the four Driver variants (`pycubrid`, `cubrid-client`, `cubrid-go`, `cubrid-rs`), `cubrid-mcp-server`, `cubrid-cookbook-python` and `cubrid-kubernetes-operator`; pending candidates `cubrid-benchmark` and `community` also change. `showcase` and `docs` gain the same markup but render identically, and the ORM icons are untouched. This replacement of approved `dist/` geometry requires the maintainer's design review on the pull request before merge; it does not approve or promote anything. Consumer READMEs pin immutable revisions and keep their current artwork until updated in their own repositories. The before/after review sheet is [`docs/studies/glyph-seams-before-after.png`](docs/studies/glyph-seams-before-after.png).

## Small-size enlargement of Docs and Showcase (issue #21)

On 2026-10-25 the maintainer reviewed the small-size legibility study ([`docs/studies/small-size-legibility.md`](docs/studies/small-size-legibility.md), review sheet [`proposal-before-after.png`](docs/studies/small-size-legibility/proposal-before-after.png), study at commit [`c3f2936`](https://github.com/cubrid-lab/brand/commit/c3f2936)) and approved proposal P2: the Docs mark is enlarged ×1.25 and the Showcase mark ×1.3 about their own centers, exactly as rendered in the study ([issue #21](https://github.com/cubrid-lab/brand/issues/21)). `scripts/build.py` now draws these marks, and the changed approved assets are `docs` and `showcase` (`dist/icons/` and `src/`); position, color token and review status are unchanged. Proposal P1, a darker keyline under the Go and Rust marks, was declined because it darkens the Operator dial for a small gain. This is a design decision only; legal review remains pending and no visual-asset license is offered. Consumers that pin an earlier revision of these icons keep the previous artwork until they repin.

## Driver, ORM and MCP role redesign (issues #30 and #23)

On 2026-10-25 the maintainer (@yeongseon) reviewed [`docs/studies/role-redesign-30/family.png`](docs/studies/role-redesign-30/family.png) and [`contact-sheet.png`](docs/studies/role-redesign-30/contact-sheet.png), generated at [`1c344fb`](https://github.com/cubrid-lab/brand/commit/1c344fb283fc29284fb543a4e8f1109c620c1b17) on [PR #37](https://github.com/cubrid-lab/brand/pull/37). From the candidates in [`tokens/role-candidates.json`](https://github.com/cubrid-lab/brand/blob/acc2c5cf9cf0575c4207c9e59bfcaf2449160de1/tokens/role-candidates.json), the maintainer selected:

- **Driver:** `driver-vertical-stack`. This is the previous ORM layered geometry, reassigned to the Driver role ([issue #30](https://github.com/cubrid-lab/brand/issues/30)).
- **ORM:** `orm-lateral-plates`, the same stack turned on its side ([issue #30](https://github.com/cubrid-lab/brand/issues/30)).
- **MCP:** `mcp-router-hub`, the "3-Way Router" ([issue #23](https://github.com/cubrid-lab/brand/issues/23)). No vector source for the earlier candidate A was found, so this drawing is a reconstruction from its written description, and the maintainer approved the reconstruction itself.

`scripts/build.py` now draws these roles. The changed approved assets are:

- Driver: `pycubrid`, `cubrid-client`, `cubrid-go` and `cubrid-rs`.
- ORM: `sqlalchemy-cubrid`, `drizzle-cubrid`, `gorm-cubrid` and `sea-orm-cubrid`.
- MCP: `cubrid-mcp-server`.

In `dist/icons/` and in `src/driver.svg`, `src/orm.svg` and `src/mcp.svg`, each is generated in its unchanged language token. Language colors, the registry role mapping, review statuses, the organization emblem and lockups, and every other role are byte-identical.

The SVGs promoted then drew exactly what the reviewed candidates drew. `tests/test_role_candidates.py` checked this, and the Python, TypeScript and Go renders matched pixel for pixel at 16 to 128 px. The before/after sheet is [`docs/studies/role-redesign-30/promoted-before-after.png`](docs/studies/role-redesign-30/promoted-before-after.png). The sheets show all six reviewed candidates, including the unselected ones; their SVGs are [in the history](#candidate-drawings-of-issues-30-and-38-removed-issue-69).

This is a symbol design decision only. Creator rights, the all-rights-reserved status, and the pending similarity, trademark and legal reviews are unchanged. Consumers that pin an earlier revision keep the previous artwork until they repin in their own repositories.

AI assistance was used to reconstruct the SVGs and prepare this documentation. Publication in this repository is not a grant of rights to use the visual assets.

## Python Yellow with an ochre keyline (issue #38)

On 2026-10-25 the maintainer (@yeongseon) changed the Python language token from Python Blue `#3776AB` to Python Yellow `#FFD43B` ([issue #38](https://github.com/cubrid-lab/brand/issues/38)), superseding the issue #30 color decision, because Python Blue was too close to TypeScript blue and Go cyan. After reviewing [`docs/studies/python-yellow-38/family.png`](docs/studies/python-yellow-38/family.png) and [`checks.md`](docs/studies/python-yellow-38/checks.md) on [PR #40](https://github.com/cubrid-lab/brand/pull/40), the maintainer selected treatment `t3-ochre-keyline`: dark role marks `#40350F` and a 0.6-unit ochre keyline `#8C7520` outside every Python icon ([study](docs/studies/python-yellow-38.md); construction in [`docs/GEOMETRY.md`](docs/GEOMETRY.md#light-token-treatment-issue-38)).

`tokens/colors.json` now holds the new token and its treatment, and `scripts/build.py` applies it. The changed approved assets are `pycubrid`, `sqlalchemy-cubrid`, `cubrid-mcp-server` and `cubrid-cookbook-python` in `dist/icons/`. They drew exactly what the reviewed `t3-ochre-keyline` candidates drew: `tests/test_python_yellow_candidates.py` checked this, and the renders matched pixel for pixel at 16 to 128 px. The before/after sheet is [`docs/studies/python-yellow-38/promoted-before-after.png`](docs/studies/python-yellow-38/promoted-before-after.png). `src/`, the TypeScript, Go, Rust and Neutral icons, the reserved JavaScript token, the organization emblem and lockups, the registry and the role geometry are byte-identical. The Python SVGs then in `studies/roles/` followed the token; the issue #30 review sheets keep Python Blue as reviewed.

This is a design decision only. Creator rights, the all-rights-reserved status and the pending legal reviews are unchanged. Consumers that pin an earlier revision keep the Python Blue artwork until they repin in their own repositories.

## Driver/ORM cube restoration (issues #41 and #43)

On 2026-10-25 the maintainer requested that both shared role marks keep the recognizable CUBRID Lab **cube**, with the same three equal-thickness layers turned along different axes. The new Driver is divided top-to-bottom inside the cube; the new ORM is divided side-to-side inside the same cube. The #30 floating constructions and #38 Python Yellow experiments stay on their review sheets under `docs/studies/`; their SVGs are [in the history](#candidate-drawings-of-issues-30-and-38-removed-issue-69). The change is to role geometry only; the brand colors, organization emblem, registry and rights status remain separate and unchanged. Final SVG promotion remains subject to PR visual review.

## Python Yellow keyline follows the emblem silhouette (issue #50)

On 2026-10-27 the maintainer found that the four Python Yellow icons (`pycubrid`, `sqlalchemy-cubrid`, `cubrid-mcp-server`, `cubrid-cookbook-python`) did not keep the cube shape: the ochre keyline traced `cube_outline()`, which joins the faces across the seams, so the bottom vertex was cut flat and the side-corner seams were closed. The maintainer set the organization emblem as the baseline cube ([issue #50](https://github.com/cubrid-lab/brand/issues/50)).

The keyline now runs along each face's outer edges only and is clipped to the outside of the faces, so the seams stay open as they do in the emblem. Colors, keyline width, face geometry, role marks and the glyph clip are unchanged. Only those four `dist/icons/` files change; every other generated SVG, including the #38 and #30 study SVGs, the organization emblem and the lockups, is byte-identical. `tests/test_python_yellow_candidates.py` checked that every keyline segment is a single face's edge on the cube silhouette. The before/after sheet (light and dark backgrounds, emblem first) is [`docs/studies/keyline-emblem-50/before-after.png`](docs/studies/keyline-emblem-50/before-after.png). Consumers keep the previous artwork until they repin.

## Python Yellow uses the shared white marks (issue #54)

On 2026-10-27 the maintainer pointed out that the Go, Rust and TypeScript icons have white marks while the Python icons did not, and asked for one consistent treatment ([issue #54](https://github.com/cubrid-lab/brand/issues/54)). Shown two options (white marks with the ochre keyline kept, or white marks without a keyline), the maintainer chose white marks without a keyline.

`tokens/colors.json` no longer has a Python `treatments` entry, which retires the #38 `t3-ochre-keyline` selection and its #50 keyline adjustment. The four Python icons (`pycubrid`, `sqlalchemy-cubrid`, `cubrid-mcp-server`, `cubrid-cookbook-python`) in `dist/icons/` now equal the shared render with `color="#FFD43B"`, as `tests/test_python_yellow_candidates.py` checks. The selected role-candidate study SVGs for Python, then in `studies/roles/`, followed them. Every other `dist/` file is byte-identical, as are the #38 study SVGs.

The trade-off was accepted knowingly. White on the yellow faces is 1.39:1 at its lowest, and the bare yellow silhouette is 1.43:1 on white. Python is therefore recorded with Go and Rust as a reviewed language below 3:1 (`tests/test_legibility.py`). The before/after sheet, on light and dark backgrounds with the Go icon for reference, is [`docs/studies/python-white-marks-54/before-after.png`](docs/studies/python-white-marks-54/before-after.png). Consumers keep the previous artwork until they repin.

## Operator dial is transparent (issue #59)

On 2026-10-27 the maintainer approved a transparency-only preview of the existing Operator icon: the white six-spoke dial is knocked out to real alpha transparency, with no other change ([issue #59](https://github.com/cubrid-lab/brand/issues/59)).

`scripts/build.py` now draws the Operator cube inside a `<mask>` whose cutout is the unchanged dial paths, so the page shows through the rim, hub and spokes. Cube geometry, Go Cyan `#00ADD8`, face shading, seam backing and dial geometry are unchanged. Only `dist/icons/cubrid-kubernetes-operator.svg` and `src/operator.svg` change; every other generated SVG is byte-identical. The before/after sheet (16, 24, 48 and 128 px on white, dark and checkerboard) is [`docs/studies/operator-transparent-59/before-after.png`](docs/studies/operator-transparent-59/before-after.png). Consumers' commit-pinned references move in separate follow-up PRs after the maintainer approves the generated SVG.

The same day the maintainer asked for the dial's spokes to connect with the cube's diagonal seams. The whole dial moved up 0.55 units (hub `(12, 13.7)` to `(12, 13.15)`) without any change of size, spoke angle or line width, so the two upper spokes continue the top-to-side seams and the lower vertical spoke continues the center seam. Before/after: [`docs/studies/operator-transparent-59/before-after.png`](docs/studies/operator-transparent-59/before-after.png) and `connected.png` in the same folder (left: current main, middle: transparent only, right: connected).

The maintainer then asked that the diagonal spokes connect with the diagonal seam lines. The two upper diagonal spokes now run along the seam centerlines to the cube's outer corners (clipped by the silhouette), so the seam and the spoke are one line instead of a spoke tip sealed off by its backing. Comparison: [`docs/studies/operator-transparent-59/connected-seams.png`](docs/studies/operator-transparent-59/connected-seams.png) (left: dial moved only, right: spokes joined to the seams).

The lower vertical spoke now runs past the bottom edge and is cut by the cube silhouette, so it ends flat at the bottom instead of in a round cap ([`docs/studies/operator-transparent-59/flat-bottom.png`](docs/studies/operator-transparent-59/flat-bottom.png); left: round end, right: flat end).

## MCP router is transparent (issue #58)

On 2026-10-27 the maintainer reviewed mockups that replaced the MCP router with a plain cube and a single circular hole at the three-face junction, and rejected them because a lone circle does not say what the icon stands for ([issue #58](https://github.com/cubrid-lab/brand/issues/58)). The MCP icon keeps its three-way router (before/after: [`docs/studies/mcp-transparent-58/before-after.png`](docs/studies/mcp-transparent-58/before-after.png), left current, right transparent), and the maintainer asked that the router's white parts become transparent instead.

`scripts/build.py` now draws the MCP cube inside a `<mask>` whose cutout is the unchanged router paths (`KNOCKOUT_ROLES`, as for Operator in issue #59), so the hub, links and ports show the page behind them. Router geometry, Python Yellow `#FFD43B`, face shading and seam backing are unchanged. Only `dist/icons/cubrid-mcp-server.svg` and `src/mcp.svg` change; the role-candidate and Python Yellow study SVGs kept the white router. Consumers' commit-pinned references move in a separate follow-up PR.

## Driver, ORM and Cookbook use transparent cutouts (issue #57)

On 2026-10-27 the maintainer reviewed mockups of the layered Driver and ORM cubes and the Cookbook book as real transparency ([issue #57](https://github.com/cubrid-lab/brand/issues/57)). Driver and ORM were accepted with a gap width of 1.2 units, and the Cookbook was chosen without any interior text line. The maintainer then had the Driver and ORM treatment apply to every language rather than the Python icons alone, so the same role keeps the same shape.

`scripts/build.py` draws each of these cubes inside a `<mask>` whose cutout is the gaps (`cube_layers()`) or the two pages (`KNOCKOUT_ROLES`, `KNOCKOUT_MARKS`); `tokens/geometry.json` gains `layer_gap`. Colors, face shading and cube geometry are unchanged. The Driver and ORM icons of every language, the Cookbook icon and their `src/` templates change; MCP, Operator and all other generated SVGs are byte-identical. Before/after: [`docs/studies/transparent-icons-57/before-after.png`](docs/studies/transparent-icons-57/before-after.png) (top rows current, bottom rows new; white, dark and checkerboard backgrounds). Consumers' commit-pinned references move in separate follow-up PRs.

## Presentation decks may show the approved marks (issue #65)

On 2026-10-28 the maintainer asked to apply the new logos to the organization's conference presentation, whose deck runs offline and is exported to HTML, PDF and PPTX ([issue #65](https://github.com/cubrid-lab/brand/issues/65)). [BRAND_USAGE.md](BRAND_USAGE.md) decision 6 records the matching permission for decks published by the `cubrid-lab` organization: the approved icons, emblem and lockups as whole, unmodified images, with a byte-identical copy of the SVG in the deck's repository whose commit-pinned brand revision and SHA-256 are recorded. Nothing else changes: no license is offered, decisions 1 to 5 stand, and legal/trademark clearance stays pending.

## Candidate drawings of issues #30 and #38 removed (issue #69)

The generated candidate SVGs of the [role redesign](#driver-orm-and-mcp-role-redesign-issues-30-and-23) (12 files in `studies/roles/`) and of the [Python Yellow study](#python-yellow-with-an-ochre-keyline-issue-38) (16 files in `studies/python-yellow/`) are no longer kept on `main`, nor are their token files, their two review scripts and the code in `scripts/build.py` that drew them ([issue #69](https://github.com/cubrid-lab/brand/issues/69)). Both decisions are made, and no approved asset uses the candidates.

The evidence of the decisions is:

- the review sheets and measurements in [`docs/studies/role-redesign-30/`](docs/studies/role-redesign-30/contact-sheet.png) and [`docs/studies/python-yellow-38/`](docs/studies/python-yellow-38/family.png), unchanged;
- the revisions that the maintainer reviewed: [`1c344fb`](https://github.com/cubrid-lab/brand/tree/1c344fb283fc29284fb543a4e8f1109c620c1b17/studies/roles) for issue #30 and [`31adfc4`](https://github.com/cubrid-lab/brand/tree/31adfc43b48c3b5249774ca75a7247022472762c/studies/python-yellow) for issue #38;
- the last revision of `main` with the candidates, their tokens, scripts and tests: [`acc2c5c`](https://github.com/cubrid-lab/brand/tree/acc2c5cf9cf0575c4207c9e59bfcaf2449160de1).

Every file in `src/`, `dist/` and `studies/organization/` is byte-identical. The checks of the approved icons stay. The two organization mark candidates in `studies/organization/` also stay, because [Organization mark usage](docs/ORGANIZATION_MARK_USAGE.md) still compares them with the emblem.
