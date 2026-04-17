# Structures And Style

This reference merges:

- the external `experiment-report` skill workflow
- the user's earlier report-generation preferences from chat
- the user's historical report corpus under `D:\wzb\report`

## Corpus Basis

The style profile was derived from the user's local report library, including:

- 12 `.docx` reports
- 5 `.pdf` reports
- 1 `.wps` report converted to temporary `.docx` for analysis

These files cover:

- Java and Python experiment reports
- sorting / percolation / shortest-path / text-index coursework
- course project and big assignment reports
- research-style coursework reports
- career development / planning reports

## Stable Structural Preferences

### 1. Formal cover information is common

When the task is a formal course or lab report, the user's reports often begin with:

- school name
- course or experiment title
- experiment name
- major / college / class
- name and student ID
- date
- teacher or group info when applicable

If the user asks for a polished final report, prefer including these cover fields.

### 2. Body logic is explicit and segmented

The user's reports usually separate:

- task or background
- requirements or principles
- implementation steps
- results
- analysis
- summary

Do not collapse these into one generic 鈥滆繃绋嬩笌缁撴灉鈥?section unless the template requires it.

### 3. Section numbering is important

Common patterns include:

- `涓€銆佷簩銆佷笁銆?..`
- `1. 2. 3.`
- `1.1 1.2 2.1 ...`

Use whichever numbering system best matches the user's template or the existing draft. Keep the hierarchy internally consistent.

## Default Outline Recommendations

### Software / programming experiment report

1. 瀹為獙鐩殑
2. 瀹為獙鐜
3. 瀹為獙鍘熺悊鎴栦换鍔¤姹?4. 瀹為獙姝ラ
5. 鍏抽敭浠ｇ爜璇存槑
6. 瀹為獙缁撴灉
7. 闂鍒嗘瀽
8. 瀹為獙鎬荤粨

### Course project / big assignment

1. 椤圭洰鑳屾櫙鎴栦换鍔¤姹?2. 闇€姹傚垎鏋?3. 璁捐鎬濊矾鎴栫郴缁熸灦鏋?4. 鏍稿績瀹炵幇
5. 杩愯缁撴灉
6. 闂涓庤В鍐虫柟妗?7. 鏀硅繘涓庡睍鏈?8. 鎬荤粨

### Research-style coursework report

1. 鎽樿
2. 鍏抽敭璇?3. 寮曡█ / 鐮旂┒鎰忎箟 / 鐮旂┒鐜扮姸
4. 浠诲姟瑕佹眰涓庢暟鎹潵婧?5. 鏂规鍒嗘瀽涓庢瘮杈?6. 瀹為獙杩囩▼ / 瀹炵幇璇存槑
7. 缁撴灉涓庡垎鏋?8. 缁撹 / 灞曟湜
9. 鍙傝€冩枃鐚?
### Planning / reflection report

1. 涓婚璇存槑
2. 涓汉鐜扮姸鍒嗘瀽
3. 鐩爣涓庡師鍥?4. 璺緞瑙勫垝
5. 椋庨櫓涓庝笉瓒?6. 鎬荤粨

## Language And Tone Profile

The user prefers:

- Chinese academic/student prose
- direct and concrete explanation
- fewer empty big words
- analysis that answers the assignment itself
- summaries that are concise, not overblown

### Preferred phrasing habits

- Explain 鈥滃仛浜嗕粈涔堚€?before 鈥滄湁浠€涔堟剰涔夆€?
- Write the experimental process in chronological or task order.
- In result sections, mention visible output, data, screenshots, or runtime effect.
- In analysis sections, tie observations back to requirements.
- In conclusion sections, mention gains and limitations together.

### Avoid

- exaggerated AI-style praise
- unsupported claims
- fabricated data, screenshots, or measurements
- long generic paragraphs with no assignment linkage
- formulaic meta-disclaimers such as 鈥滄湰鎶ュ憡鐩存帴渚濇嵁鈥︹€︽暣鐞嗏€?- self-referential wording such as 鈥滄墜鍐欑殑鈥?when 鈥滆嚜琛屽疄鐜扳€?or direct algorithm description is enough
- mechanical filler such as 鈥滀负浜嗛伩鍏嶈〃鏍艰繃瀹解€?in normal report prose unless layout itself is the topic


### Repeated Wording Objections

- Avoid process-accounting sentences in the main report body, such as saying an old K-means program was not directly modified, that a baseline file was merely retained for ablation, or that code was placed in a certain folder, unless the assignment explicitly requires process notes.
- Avoid incidental dependency or tool-name tails in normal report prose, such as mentioning python-docx at the end of an environment or package list, unless document generation or tooling itself is part of the experiment content.
- Avoid abstract method-slogan sentences in the main report body, such as saying the experiment focuses on clustering stability after the original structure is perturbed; instead, explain the concrete noise form, observed result, and what the comparison shows.
- Avoid report-editing or presentation-strategy narration in the main body, such as saying the report now deletes one display mode and switches to another in order to reflect results more directly; instead, describe the final experiment setup and the figures or metrics being shown.
- Avoid arbitrary English-Chinese code-switching in Chinese report prose; if a noise type or method name is not a fixed official dataset title, translate it into stable Chinese wording and keep the terminology consistent within the same section.
- Avoid process-judgment or preventive wording in the report body, such as saying one will no longer mistake feature differences for algorithm differences; instead, directly state the control variables, comparison setup, and observed result.
- Avoid organizational or cross-section commentary in the report body, such as saying one metric table is not used for the same purpose as a previous waveform table; instead, explain the meaning of the current table itself.
- Avoid vague dramatic wording such as saying a method becomes unstable; instead, describe the observable result directly, such as increased misclassification, reduced overlap, fragmented foreground, or lower metric values.
- Avoid casual colloquial verbs in result analysis, such as saying an algorithm grabs the main structure; prefer precise expressions like segmenting the main region, preserving the foreground area, or obtaining a more complete contour.
## Metric Annotation Format

- When the report needs metric notes, indicator explanations, figure annotations, or table footnotes for evaluation indices, prefer the format `?1???????English Name?: ??????`
- Write formula-based annotations as short, self-contained items rather than long prose paragraphs.
- After the formula, immediately explain the symbols in one sentence, such as `???TP...?FP...` and keep the meaning complete.
- Keep metric notes objective and definitional; do not mix in subjective judgment, result interpretation, or transition sentences in the same annotation item.
- For segmentation metrics such as Accuracy, IoU, and Dice, prefer the order: metric name, formula, then symbol definitions.

## How To Handle Code In Reports

- Summarize core logic in prose first.
- Mention function purpose, algorithm choice, or module division.
- Include code blocks only when they materially help understanding or the assignment expects them.
- If the report already has an appendix section, place long code there instead of bloating the main body.

## Results And Analysis Rules

### Results

Write:

- observable outputs
- successful features
- computed values
- experimental phenomena
- screenshot-confirmed behavior

### Analysis

Write:

- why the results appeared
- whether the result satisfies the experiment goal
- what tradeoffs or limitations remain
- what errors were encountered and how they were solved

Do not let 鈥滃垎鏋愨€?become a duplicate of 鈥滅粨鏋溾€?

## Reference And Appendix Habits

When appropriate, the user's reports often include:

- 鍙傝€冩枃鐚?- 闄勫綍
- 蹇冨緱浣撲細
- 灏忕粍鍒嗗伐璇存槑

Use these only when they fit the assignment or existing template.

