# Formalizer — Deterministic Event Extraction over Dependency Parsing

Formalizer extracts structured event chains (action + agent) from raw text using spaCy and deterministic rules.

---

## 🌐 Visual Documentation

Full interactive documentation and project showcase:

👉 [https://YOUR_USERNAME.github.io/formalizer/](https://YOUR_USERNAME.github.io/formalizer/)

---

## 🚀 Features

- **Event Extraction:** Captures structured data in format: **action + agent**.
- **Deterministic Logic:** Subject inheritance across complex verb chains without "guessing".
- **Automatic Classification:**
  - `NARRATIVE` — Event-driven text (high verb density).
  - `DECLARATIVE` — Statements and axioms (low verb density, classification only).
- **Batch Processing:** High-speed processing of multiple files via CLI.
- **Structured Output:**
  - Individual JSON files for downstream tasks.
  - Summary report (`report_summary.csv`) for quick analysis.

---

## 📂 Project Structure

```text
formalizer/
├── formalizer_v11.py   # Extraction engine & logic
├── cli.py              # CLI interface & reporting
├── evaluator.py        # Accuracy evaluation tool
├── requirements.txt    # Project dependencies
├── README.md           # Documentation
├── docs/               # GitHub Pages web-showcase
│   └── index.html      # Visual documentation
├── input/              # Source .txt files
└── output/             # Generated JSON & CSV reports