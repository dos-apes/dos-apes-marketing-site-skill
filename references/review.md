# Review or update an existing website

## Inspect the relevant journey

For a focused request, inspect the affected copy, section, and destinations necessary to assess it accurately. For a full review, start with the homepage, key offer or information pages, pricing when relevant, and the main contact, purchase, signup, or exploration path. Include trust and policy pages where they affect a claim or decision.

Inspect both the opening screen and the rest of each relevant page. Review navigation, copy, headings, buttons, imagery, forms, footer, and metadata. Follow the primary action far enough to understand what it offers without submitting a real transaction or message just to complete the audit. Use authorized test flows for delivery and submission checks.

View rendered desktop and phone layouts when tools permit it. Record the actual viewport sizes. A reasonable starting point is 1440 by 900 and 390 by 844; inspect additional widths when the layout or a reported problem warrants it. Check keyboard and reduced-motion behavior for relevant interactions. Do not mark unavailable inspection as a failed design.

Apply [shared checks](design-and-content.md). Compare claims with supplied authoritative information, and distinguish source code, deployed behavior, and older material. Record concrete evidence such as the current wording, a screenshot, an observed destination, or a source location.

Include [WCAG 2.1 and 2.2 AA checks](accessibility.md) in full reviews. For a focused edit, apply the relevant criteria to the changed journey and identify the limited scope. Use available automatic and manual methods, and provide criterion coverage with Passed, Failed, Not applicable, or Not tested status. Keep accessibility coverage separate from the general marketing assessment; untested criteria are not passes.

## Prioritize by visitor impact

Use priorities that explain what should happen first:

- **P0 — Blocking or materially misleading:** a broken primary journey, serious access barrier, or consequential mismatch between a claim and the available experience.
- **P1 — Important:** unclear purpose, confusing navigation, weak offer explanation, missing decision information, or a substantial responsive-layout problem.
- **P2 — Refinement:** useful improvements to rhythm, spacing, imagery, consistency, or polish once higher-impact issues are addressed.

Not every review needs an item in every priority. Consider impact, confidence, effort, and dependencies. Do not turn subjective preferences into urgent defects.

## Deliver findings people can act on

Lead with a short assessment and the most important next changes. For each meaningful finding, include:

| Field | What to provide |
| --- | --- |
| Location | Page, section, or journey |
| Evidence | What was actually observed |
| Effect | Why it matters to the visitor |
| Recommendation | A concrete change or complete replacement wording |
| Priority | P0, P1, or P2 with a brief reason |
| Confidence and checks | What supports the finding and what remains to verify |

Identify effective elements to **keep**. A compact assessment can mark relevant criteria as **works**, **needs improvement**, **not applicable**, or **not verified**. Use evidence for the judgment rather than invented numeric scores.

For copy changes, provide the current passage, replacement, and reason. If the replacement depends on an unknown fact, isolate that decision rather than filling it with a fabricated detail. For visual changes, name the element and intended effect; provide a mockup only when requested or useful to resolve a design decision.

For multiple sites, use consistent criteria, separate priorities, and an optional comparison table. Identify shared inconsistencies without forcing unrelated brands into one look or journey.

Finish with missing decisions and material inspection limits. A review is complete when the requested findings and usable replacements are delivered; it need not become a redesign project.

## Compare a visual change

Name the first thing that draws attention, what the visitor can do next, and the visible detail that led you there. If those disagree with the approved brief, identify the smallest change likely to resolve the mismatch. A recurring card style or familiar layout needs a visitor consequence before it becomes a finding.

When the user needs to choose, show the current section beside one or two labeled proposals at the same viewport and state. Hold approved copy and imagery constant when comparing layout. State the variable and the tradeoff. If rendering is unavailable, give an annotated description and label the alternatives as unrendered. A review may deliver a mockup without applying it to the site.

For example, a fictional repair shop wants visitors to request an estimate. Its phone capture shows two adjacent filled buttons, “View gallery” and “Request an estimate.” Keep both labels. Compare the current treatment with a filled estimate button and a plain gallery link. Ask which action now reads as primary and whether the gallery is still easy to find. Verify the actual destinations and focus states separately.

## Check a first impression

For a major concept choice or prelaunch review, use a fresh reviewer when independent review is in scope and available. Give them only the visitor-facing captures and any observed interactions they need. Withhold the maker's rationale, intended action and prior findings until they return their own reading. Ask what is offered, who it appears to serve, what they would do next and which visible clue supports each answer. A screenshot can suggest where a button goes. Record the destination as verified only after it has been inspected.

Inspect each supplied capture on its own before comparing versions. When captures disagree or one is unusable, name each file and what can actually be read in it. Attribute the finding to the usable file. If a capture is blank or illegible, record that limitation and use another capture of the same page if available. A product pictured on a different site cannot establish which controls appear on its own homepage. A blank saved image alone cannot establish a live rendering defect.

For a comparison of local screenshots, check each file before drawing conclusions. In the full package, run `python scripts/check_captures.py "before.png" "after.png"` from the skill directory when Python and Pillow are available. In a standalone-guide session with image tools, inspect each image and check its pixel range when possible. A single-color or fully transparent still provides no readable content. Varying pixels still require visual inspection. List skipped or unreadable inputs and base findings only on usable evidence.

A partial demo may illustrate only part of an offer. If the headline describes a later step that the capture omits, record the evidence gap. Check the approved product facts before suggesting narrower copy. If the claim is confirmed, showing the missing step may be the better fix.

Compare their reading with the approved brief, keep agreements as well as discrepancies, and retest a changed section under the same conditions. If working alone, identify this as a self-review. A reviewer’s preference alone does not justify a redesign.

If an existing browser audit or a user-supplied detector report is available, cite the page, viewport, state and evidence for any finding you retain. Recheck the flagged element in the visitor journey where possible. Keep unconfirmed flags and untested criteria identifiable.

For example, a user may bring an Impeccable detector finding, a Hallmark phone capture or a Jury measurement. Use the supplied evidence directly. A style warning is a lead to investigate. A single lab load time describes that run. Identify the conditions alongside the result and keep the underlying screenshot or measurement with the finding.

## When updates are requested

Translate the relevant findings into scoped edits using [build guidance](build.md). Preserve unrelated work, working routes, brand assets, and business rules. Verify the changed journey and distinguish local edits from deployed results. Do not repeat a full audit when a narrow implementation already has enough evidence.
