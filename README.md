# Knowledge Assistant QA Assignment

## Overview

This repository contains my submission for the QA Engineer take-home assignment.

The goal was to evaluate the Knowledge Assistant from both the API and UI layers, identify defects, and build a maintainable regression suite driven by a golden dataset.

---

# Repository Structure

```text
knowledge-assistant-qa
│
├── api_tests
│   ├── conftest.py
│   ├── test_query_api.py
│   └── test_documents_api.py
│
├── ui_tests
│   ├── test_answer_rendering.py
│   ├── test_documents_panel.py
│   └── test_citations.py
│
├── data
│   └── golden_questions.json
│
├── docs
│   ├── test_strategy.md
│   ├── defects.md
│   ├── reflection.md
│   └── future_improvements.md
│
├── .github
│   └── workflows
│       └── test.yml
│
├── requirements.txt
├── pytest.ini
└── README.md
```

---

# Layered Testing Approach

| Rule                | Layer |
| ------------------- | ----- |
| Region access       | API   |
| Role access         | API   |
| Lifecycle filtering | API   |
| Citation behavior   | API   |
| Rendering           | UI    |
| Page loading        | UI    |

The principle followed was to verify each rule at the cheapest layer that provides sufficient confidence.

---

# Golden Dataset

The suite is driven by:

```text
data/golden_questions.json
```

which contains:

* Positive scenarios
* Access control scenarios
* Lifecycle scenarios
* Refusal scenarios

Assertions intentionally avoid exact response matching where possible.

---

# Installation

## Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Playwright Browsers

```bash
playwright install
```

---

# Running Tests

Run everything:

```bash
pytest
```

Run API tests:

```bash
pytest api_tests -v
```

Run UI tests:

```bash
pytest ui_tests -v
```

---

# Assumptions

* The application was treated as a black box.
* Assertions avoid exact wording where possible.
* Most business rules are validated at the API layer.
* UI automation was intentionally kept lightweight.

---

# Future Improvements

* Prompt injection testing
* Load testing
* Historical drift detection
* DeepEval
* Promptfoo
* Ragas

---

# Target Application

https://main-knowledge-assistant.newpage.workers.dev/
