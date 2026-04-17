---
name: report
description: Generate, refine, or template-fit Chinese academic reports in the user's preferred style. Use when the user asks for a report, experiment report, lab report, course report, assignment report, project report, summary report, research-style coursework report, or a Word/WPS/docx report to be drafted, polished, expanded, or filled from requirements, code, screenshots, data, results, templates, or prior drafts. Also use when the user wants later report revisions to become new default writing preferences for future report generation.
---

# Report

Generate Chinese university-style reports with the user's established structure, tone, and formatting preferences.

Prioritize factual consistency, complete section logic, and deliverable quality. Write the report body first, then adapt to the user's template or formatting target.

## Core Workflow

1. Identify report type first.
   - Classify into one of these broad modes:
   - Software or programming experiment report
   - Course assignment or project report
   - Research-style coursework report
   - Career/planning/reflection report
   - Template-fill or format-repair task
2. Gather only the missing facts that materially affect correctness.
   - Prefer continuing immediately if the user already provided the topic, task, code, results, screenshots, or required headings.
   - Do not block on optional metadata such as class, teacher, date, or cover fields unless the user explicitly wants a finished cover page.
3. Write the complete body before doing layout adaptation.
   - First draft the full Chinese report with proper headings and paragraph logic.
   - Then map the content into the user's template, docx, WPS, or fixed heading order.
4. Keep all claims tied to available evidence.
   - Use actual requirements, code, outputs, screenshots, figures, data, and conclusions when provided.
   - If real data is missing, do not invent exact measurements or screenshots.
   - If the user explicitly allows a sample version, label assumptions as 示例, 假设, or 样例内容.
5. Match the user's corpus style instead of generic AI prose.
   - Keep a student-academic tone.
   - Use concrete explanation, not empty praise or filler.
   - Make analysis sections answer the assignment requirements directly.
6. If a local template exists, preserve its headings and order exactly.
   - Adapt the finished content to the template structure after the body is complete.
   - If only screenshots of the template exist, output a clear field-to-content mapping.
7. If the output is a real docx deliverable, use layout-aware editing.
   - Prefer the doc workflow for `.docx` output when typography, spacing, tables, or image placement matter.
8. When the user later revises the report and the revision reflects a stable preference, update the skill references.
   - Treat accepted revisions to wording, structure, paragraph habits, cover format, headings, typography, or figure style as candidate long-term preferences.
   - When allowed to edit local skills, fold those stable preferences back into `references/update-policy.md` and the relevant style reference.

## Writing Rules

- Write in clear, natural Chinese suitable for Chinese university coursework.
- Default to complete paragraph prose, not bullet-heavy output, unless the template itself is list-shaped.
- Use explicit section headings and keep level hierarchy stable.
- Avoid generic AI phrases such as “收获颇丰”, “具有重要意义” unless followed by concrete explanation.
- In results sections, describe observable output, data, screenshots, experimental phenomena, or runtime behavior.
- In analysis sections, explain why the result occurred, whether it meets the task goal, and what limitations remain.
- In summary sections, keep the close-out concise and reflective, usually 1-2 short paragraphs.
- If code is involved, describe key logic, core functions, or implementation decisions instead of dumping long raw code blocks unless the assignment explicitly requires code appendices.
- If screenshots are provided, reference them near the relevant text with natural figure language such as “如图1所示”.
- If both Chinese and English abstracts are expected, keep them semantically aligned.
- Preserve user-provided names, course titles, student IDs, class info, and experiment names exactly.

## Default Structure Selection

Read [structures-and-style.md](references/structures-and-style.md) when selecting the outline.

Use these defaults unless the user or template requires another order:

- Software / programming experiment:
  - 实验目的
  - 实验环境
  - 实验原理或任务要求
  - 实验步骤 / 关键代码说明
  - 实验结果
  - 问题分析
  - 实验总结
- Course project / assignment:
  - 项目背景或任务要求
  - 需求分析
  - 设计思路或系统架构
  - 关键实现 / 核心代码说明
  - 运行结果或功能展示
  - 问题与解决方案
  - 总结与改进
- Research-style coursework report:
  - 摘要
  - 关键词
  - 引言 / 研究意义 / 研究现状
  - 任务要求与数据来源
  - 方法或方案分析
  - 实验过程 / 实现说明
  - 结果与分析
  - 总结 / 展望
  - 参考文献
- Reflection / planning report:
  - 目标或主题说明
  - 个人基础与环境分析
  - 现状评估
  - 路径规划 / 方案设计
  - 风险或不足
  - 总结

## User Style Profile

Read [structures-and-style.md](references/structures-and-style.md) and [layout-and-format.md](references/layout-and-format.md) before drafting.

The user's historical reports strongly prefer:

- Cover-page metadata when the task is formal coursework
- Chinese sectioned prose with stable numbered headings
- “要求/原理/步骤/结果/分析/总结” style logic
- Concrete explanation tied to actual assignments and outputs
- Code explanation embedded in prose, with appendices only when useful
- Results and analysis written separately instead of mixed together
- A practical student tone rather than journal-heavy abstraction

## Template and Docx Mode

Read [template-and-update-policy.md](references/template-and-update-policy.md) when the user provides a template or asks for a final formatted file.

- Finish the report body first.
- Then adapt to the exact field order, fixed headings, or blank sections in the template.
- Preserve template heading names exactly.
- If the template has fixed cover labels, fill them conservatively and do not rename labels.
- If direct docx formatting matters, use the doc workflow to inspect and preserve typography and spacing.

## Images, Figures, and Evidence

- Treat screenshots as evidence, not decoration.
- Map each screenshot to one of: 实验环境, 实验步骤, 实验结果, 问题分析.
- Add concise captions such as “图1 程序运行结果”.
- Reference images near the relevant paragraph.
- Do not invent unseen interface states or figure contents.

## Automatic Skill Evolution

Read [template-and-update-policy.md](references/template-and-update-policy.md) when the user asks for revisions or later says “以后按这个风格写”.

When a report iteration is accepted and the change looks reusable:

- Update the skill's preference references rather than treating it as a one-off change.
- Prefer updating stable rules about:
  - heading order
  - cover field order
  - wording habits
  - figure caption style
  - summary style
  - formatting defaults
- Do not overwrite prior rules unless the new preference is clearly intended as the new default.

## References

- Read [structures-and-style.md](references/structures-and-style.md) for the main outline and language profile.
- Read [layout-and-format.md](references/layout-and-format.md) for cover page, fonts, spacing, and docx-oriented formatting defaults.
- Read [template-and-update-policy.md](references/template-and-update-policy.md) for template fitting, screenshot placement, and future preference updates.
