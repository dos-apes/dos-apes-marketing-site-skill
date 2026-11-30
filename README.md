<img src="assets/dos-apes-coding-logo.png" alt="Dos Apes coding logo" width="640">

# Marketing Website Skill

A reusable skill by Dos Apes for reviewing public websites, improving existing pages, and building new sites. It covers copy, visual hierarchy, brand consistency, calls to action, responsive layout, purposeful motion, useful demonstrations, and practical verification.

Includes **WCAG 2.1 and 2.2 Level AA accessibility checks**, with Level A requirements, criterion-by-criterion coverage, and guidance for automatic and manual testing.

Use the skill with Claude, ChatGPT or Codex. Supply the audience, assets and approved facts for each project. For a visual review, you can request a comparison of two treatments of the same section. For a redesign, use the [brand brief](references/brand-brief.md) to carry approved decisions across pages.

## Choose your assistant

| Where you work | What to use |
| --- | --- |
| Claude | [Skill ZIP](https://github.com/dos-apes/dos-apes-marketing-site-skill/releases/latest/download/dos-apes-marketing-site-skill.zip), uploaded as a custom skill |
| Claude Code | Extract the same ZIP into a local skill folder |
| Codex | Extract the same skill folder into the site's `.agents/skills/` directory |
| ChatGPT chat | [Self-contained ChatGPT guide](https://github.com/dos-apes/dos-apes-marketing-site-skill/releases/latest/download/dos-apes-marketing-site-guide.txt), attached to the conversation |
| ChatGPT Project | Add the same guide as a project file and use the [project instructions](https://github.com/dos-apes/dos-apes-marketing-site-skill/releases/latest/download/dos-apes-marketing-site-project-instructions.txt) |

The ZIP includes the native skill and the standalone guide. Both use the same review workflow, brand brief and accessibility reference.

Use the release downloads for setup. GitHub's source-code ZIP includes repository maintenance files and is intended for editing the project.

## Install in Claude

In Claude's skill settings, use the custom-skill upload option to upload the ZIP and enable it. Keep the ZIP's single top-level `dos-apes-marketing-site-skill` folder intact. Custom skills require code execution to be enabled; availability may be controlled by your organization. Interface labels may vary.

## Install in Claude Code

Extract the ZIP and place the entire `dos-apes-marketing-site-skill` folder in either:

- `.claude/skills/` inside a project for use in that repository.
- `~/.claude/skills/` for use across your local projects.

The resulting path must end in `dos-apes-marketing-site-skill/SKILL.md`, with `references` beside it. Invoke `/dos-apes-marketing-site-skill` with your request, or let Claude select it for a relevant task. If a same-named skill already exists, compare it before replacing it.

## Install in Codex

Place the extracted folder at `.agents/skills/dos-apes-marketing-site-skill/` inside the project. Check that `SKILL.md` and `references/` are directly inside that folder. Ask Codex to use `$dos-apes-marketing-site-skill` to review a page or work from screenshots. Browser inspection and project edits depend on the tools available in the session. [Codex skills documentation](https://developers.openai.com/codex/skills)

## Use in ChatGPT

### One conversation

1. Download `dos-apes-marketing-site-guide.txt` using the link above.
2. Attach the text file to your ChatGPT conversation along with your brief, site address, screenshots, or project files.
3. Explicitly ask ChatGPT to follow the attached guide, then describe the outcome you want. For example:

```text
Use the attached Dos Apes Marketing Site Skill guide as the workflow for this task. Review the website and screenshots I supplied. Prioritize improvements and provide replacement copy where useful. Mark anything you cannot inspect as not verified. Review only; do not edit or publish anything.
```

If file upload is unavailable, paste the guide's text into the conversation. The guide includes all its supporting material; you do not need to upload each reference separately or use a slash command.

### Reuse in a Project

Create or open a ChatGPT Project, add the guide as a project file, and paste the instructions above the license notice in `dos-apes-marketing-site-project-instructions.txt` into the project's instructions. Keep related site materials in that Project and start the task there. Replace the guide file when you want to adopt a newer release.

File upload and Project availability depend on the account and workspace. The guide itself does not add tools. Browsing, visual inspection, repository edits, and publishing require suitable capabilities and authorization in the chat you are using. When those are unavailable, it supports review of supplied material, replacement copy, design specifications, and code handoffs, with inspection limits stated.

Eligible workspaces may also expose a native Skills upload. Check workspace settings and validate an uploaded skill with a sample task before sharing it. The standalone guide works independently of that feature. [ChatGPT Skills availability](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Use it

Provide whatever you have: a site address or screenshots, project files, audience, desired visitor action, approved facts, brand assets, and constraints. You do not need to fill out a long brief before starting.

**Review only**

```text
Use dos-apes-marketing-site-skill to review the website I supplied. Check desktop and phone layouts, copy, navigation, and the main visitor journey. Give me prioritized improvements and replacement copy where useful. Preserve what works. Do not edit or publish the site.
```

**Update an existing site**

```text
Use dos-apes-marketing-site-skill to implement the attached changes in this project. Keep the existing brand and business facts. Verify the affected pages on desktop and phone, and provide a local preview. Do not publish yet.
```

**Build a new site**

```text
Use dos-apes-marketing-site-skill to create a working responsive website from my brief and assets. Write the page copy, choose a clear structure, and implement navigation and the requested interactions. Use the existing project tools. Give me a preview and identify any missing content or integrations.
```

In ChatGPT, start the examples above with "Use the attached Dos Apes Marketing Site Skill guide" rather than assuming the skill is installed. You can also provide the self-contained guide to another assistant that accepts text instructions. Browser inspection, code editing, and publishing still require appropriate tools and access.

## Accessibility checks

The [accessibility workflow](references/accessibility.md) is included in both the Claude ZIP and the self-contained ChatGPT guide. It applies to full reviews and new builds, with relevant checks for scoped updates. You can also request an accessibility-only review.

- Covers both versions' Level A and AA criteria, including the six additional A/AA criteria in WCAG 2.2 and the updated handling of 2.1's parsing criterion.
- Guides available automated checks and manual keyboard, focus, contrast, zoom/reflow, screen-reader, form, and media testing.
- Reports criterion IDs, versions, evidence, priorities, fixes, and retest results, with **Passed**, **Failed**, **Not applicable**, or **Not tested** coverage.
- Identifies missing tools and unfinished human checks. A screenshot or passing scan does not prove complete WCAG conformance or legal ADA compliance. The skill provides review and remediation guidance, not certification.

```text
Use the Marketing Website Skill to review this site against WCAG 2.1 and 2.2 Level AA, including Level A. Record the pages and states checked. Map findings to criterion IDs and versions, prioritize fixes, and identify all untested criteria and manual checks still needed. Review only; do not edit or publish the site.
```

In ChatGPT, attach the guide and explicitly ask the assistant to use it. The skill does not install a scanner or provide browser, screen-reader, or repository access; checks depend on the session's capabilities.

**Already using an earlier version?** Replace/re-upload the Claude skill ZIP, or replace the guide and Project instructions in ChatGPT. Previously downloaded files do not update automatically.

## Package contents

```text
dos-apes-marketing-site-skill/
  SKILL.md
  README.md
  LICENSE
  assets/
    dos-apes-coding-logo.png
  chatgpt/
    dos-apes-marketing-site-guide.txt
    project-instructions.txt
  references/
    design-and-content.md
    brand-brief.md
    review.md
    build.md
    accessibility.md
  scripts/
    check_captures.py
```

The optional capture check reads local still images and reports their dimensions and whether the pixels vary. It uses Python and an existing Pillow installation. From the extracted skill folder, run `python scripts/check_captures.py "desktop.png" "phone.jpg"`. A status of `single_color` or `fully_transparent` identifies a capture with no readable page content. Multiple-frame files are labeled as unchecked. The standalone ChatGPT guide supports manual inspection when this script is unavailable.

Share the complete ZIP for both editions, or the standalone guide for ChatGPT use. The skill format, generated guide, internal links, portability, and archive integrity have been checked. Installation or execution in a recipient's Claude or ChatGPT account has not been independently verified.

## Updating the package

The shared source is `SKILL.md` and `references/`. Edit those files and the setup instructions here, then run:

```sh
python scripts/package.py
```

The script validates the skill, regenerates `chatgpt/dos-apes-marketing-site-guide.txt`, and creates three release downloads in `dist/`:

- `dos-apes-marketing-site-skill.zip`: the native skill, references, ChatGPT materials, license, and README logo.
- `dos-apes-marketing-site-guide.txt`: the self-contained ChatGPT guide.
- `dos-apes-marketing-site-project-instructions.txt`: short reusable Project instructions.

It uses only Python's standard library. The ZIP excludes repository history and maintenance scripts. Do not edit the generated guide directly; change the shared source and rebuild. Commit the regenerated guide with those changes, then attach all three downloads to the new release so the README's links stay valid.

For corrections or suggestions, [open an issue](https://github.com/dos-apes/dos-apes-marketing-site-skill/issues). Include the type of website and a minimal example; remove private client information before posting.

## License and your own copies

Copyright (c) 2026 Dos Apes. This project is available under the [MIT License](LICENSE).

You may use, copy, customize, and redistribute your own copies, including commercially. Keep the copyright and license notice with copies or substantial portions of this project. The ZIP contains the license, and the standalone ChatGPT downloads include it as well.

The visual-review guidance, brand brief and interaction recipes in this edition were written for Dos Apes. The research informed the design of these workflows. No third-party skill files, component code, models, photos or fonts were added. The existing project logo remains the only bundled image.

Optional review inputs include reports from [Impeccable](https://github.com/pbakaus/impeccable), rendered captures from [Hallmark](https://github.com/Nutlope/hallmark), and measurements from [Jury](https://github.com/juliobsz/skills). Supply the relevant evidence with your brief if you already use these tools.

When contributing third-party material, identify the exact upstream revision and file, record its license and copyright notice, check embedded assets and dependencies, and include the notices wherever the material ships, including in a standalone guide that reproduces it. For Apache-2.0 material include the license, preserve applicable notices and identify modifications. Keep restricted or uncertain material out of the distribution. A reference project's license covers only material it has rights to license.

This permission does not grant write access to the official Dos Apes repository. Changes there remain controlled by its authorized maintainers. You can suggest improvements through an issue or pull request; suggestions do not automatically change the official version.
