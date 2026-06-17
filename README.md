# paper-note-claude

[中文](README.zh.md)

A [Claude Code](https://claude.ai/code) skill that turns any AI research paper PDF into a structured, deep reading note.

> Notes are written in Chinese by default.

## What it generates

Given a PDF, the skill produces a single Markdown file with 8 sections:

| # | Section | Description |
|---|---------|-------------|
| 1 | Core Info | Title, authors, venue, dataset, code repo, keywords |
| 2 | Abstract | Full Chinese translation of the abstract |
| 3 | Contributions | Itemized translation of the paper's contribution list |
| 4 | Research Problem | Problem statement, limitations of prior work, formal definitions |
| 5 | Method | Modeling overview + all equations with annotations |
| 6 | Experiments | Per-experiment breakdown: goal, setup, results, conclusion |
| 7 | Limitations & Future Work | From the paper + LLM-generated insights (clearly labeled) |
| 8 | References | Full reference list |

A hallucination check pass runs after generation: sections 1–6 and 8 are verified against the source text and corrected in place.

## Installation

```bash
npm install -g paper-note-claude
```

This also installs the required Python dependencies (`pymupdf`, `pymupdf4llm`) automatically.

**Prerequisites:** Python 3 and Node.js ≥ 14.

## Usage

Open any folder in Claude Code, then run:

```
/paper_note <path-to-pdf>
/paper_note <path-to-pdf> <output-directory>
```

The note is saved to `<pdf-dir>/note/<paper-title>/<paper-title>.md` by default.

## Local installation (without npm)

Copy the two files from the `commands/` folder directly into your Claude commands directory:

```
commands/paper_note.md       →  ~/.claude/commands/paper_note.md
commands/paper_note_step0.py →  ~/.claude/commands/paper_note_step0.py
```

Then install the Python dependencies manually:

```bash
pip install pymupdf pymupdf4llm
```

## Manual dependency install

If the auto-install fails:

```bash
pip install pymupdf pymupdf4llm
```
