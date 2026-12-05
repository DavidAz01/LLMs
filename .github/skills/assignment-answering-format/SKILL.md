---
name: assignment-answering-format
description: Use when creating or revising homework notebooks that should follow the user's question-first, evidence-then-discussion format.
---

# Assignment Answering Format

Use this format when preparing assignment answers in Jupyter notebooks.

## Notebook structure

1. Start with a simple title block containing the course name, institution if known, semester, and student names and IDs exactly as provided. Never invent missing details.
2. Put the complete assignment question in one Question block. Preserve its wording and order, including all subquestions.
3. Write question text as normal Markdown, not as a blockquote.
4. End the Question block with a horizontal rule (`---`).
5. Start one Answer block after that rule. Include all answer parts in the same order as the questions.

## Answer flow

For each part:

1. Begin with a short introduction explaining the approach and what will be tested or calculated. Do not state a conclusion before presenting the supporting result. Avoid vague openings such as "This is possible."
2. Present any input text or data needed for the analysis.
3. Put executable work in a code cell. Begin every code cell with one concise `#` comment describing its purpose.
4. Follow result-producing code with a Markdown discussion subsection inside the corresponding answer part. Use a hierarchy such as `### Answer 1.2` followed by `#### Discussion 1.2`. Never use a bare part-number heading such as `### 1.2`, and do not give the discussion the same heading level as its answer. Report the observed results, interpret them, and state how they answer the question.

Use LaTeX for mathematical formulas. Keep prose clear and direct.

## Shared setup cell

Before the first solution code cell, add one setup code cell dedicated only to installation commands and imports:

- Pin package versions when reproducibility depends on them.
- Put all imports used throughout the notebook in this cell.
- Do not repeat imports in later solution cells.
- Start the setup cell with a one-line purpose comment, like every other code cell.

## Style

- Use the regular ASCII hyphen (`-`) only. Do not use en dashes or em dashes.
- Do not use Markdown blockquotes for the assignment text or answer prose.
- Keep the question, answer, code, and discussion visually distinct and in that order.
- Preserve user-provided student names and IDs when editing an existing cover page.

## Validation

- Confirm the notebook is valid JSON.
- Execute the setup and solution cells in order in the intended environment.
- Check the exact requirement, such as word counts, dimensions, or reported comparisons, rather than relying only on successful execution.
- Confirm each conclusion follows the corresponding code and reports its actual result.
