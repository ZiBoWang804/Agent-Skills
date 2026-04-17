# Template And Update Policy

## Template-Fit Workflow

When the user provides a template, follow this order:

1. identify the fixed headings, cover labels, and blank fields
2. draft the complete body content first
3. map the body to the exact heading order of the template
4. adapt field length to each location
5. only then perform actual file filling or layout edits

## Template Rules

- Preserve fixed heading names exactly.
- Preserve numbering already present in the template.
- If the template has a blank paragraph under a heading, write the content into the following blank area instead of renaming the heading.
- If only screenshots are available, return a clear “字段 -> 内容” mapping plus the final body.
- If automation is unavailable, state that honestly and still finish the body and mapping.

## Screenshot And Evidence Policy

- Treat screenshots as evidence of actual work.
- Use them to support 实验步骤, 实验结果, or 问题分析.
- Do not invent unseen interface details.
- Keep figure order consistent with the process order.

## Truthfulness Policy

- Do not fabricate exact results, data, screenshots, or timings.
- If the user wants a sample report, label assumptions clearly.
- If the user gave code but no output, describe the expected function conservatively and distinguish it from verified results.

## Future Update Policy

This skill should evolve with the user's accepted revisions.

When the user later modifies a generated report and that modification reflects a reusable preference, update this skill's references if local skill editing is allowed.

Treat these as update-worthy:

- a new preferred section order
- a repeated cover format
- a repeated title style
- a stable paragraph tone preference
- repeated objections to certain wording
- a repeated figure-caption pattern
- a preferred summary style
- a preferred docx typography/layout rule

Do not update the skill for one-off factual changes such as:

- course name
- experiment topic
- specific result numbers
- assignment-specific instructions

## How To Apply Accepted Revisions

1. compare the accepted revision with the current skill rules
2. decide whether it is one-off or reusable
3. if reusable, update the matching reference file
4. keep the rule concise and preference-focused
5. avoid duplicating the same preference in multiple files

## Integration With Earlier Chat Preferences

The user has repeatedly preferred report workflows that:

- produce a full Chinese report instead of fragments
- can continue into Word/docx output when needed
- avoid fabricated content
- stay close to assignment facts and actual code/results
- support later polishing and iterative refinement

Preserve those defaults unless the user explicitly changes them.
