# Reflection

## Where AI Evaluation Tooling Helps

AI evaluation tools are useful for building regression datasets, measuring grounding quality, and monitoring changes after model or prompt updates.

They are particularly helpful for:

* Golden question evaluation
* Hallucination detection
* Drift monitoring
* Comparing different model versions

These tools provide useful signals and can help automate large-scale evaluations.

---

## Where AI Evaluation Tools Fall Short

AI evaluation tools cannot replace human judgment.

They often struggle with:

* Business context
* Security issues
* Access control violations
* Determining when the assistant should refuse to answer

In this exercise, the most critical risks were related to access boundaries and document lifecycle rules rather than answer wording.

---

## Tests Likely to Survive a Model Change

I expect the following tests to remain stable:

* Region boundaries
* Role boundaries
* Lifecycle filtering
* Documents endpoint behavior
* Citation existence

These tests validate business rules rather than specific wording.

---

## Tests Likely to Break

Exact response text is likely to change after:

* Prompt changes
* Model upgrades
* Retrieval improvements

For that reason, assertions should focus on key information and citations rather than exact strings.

---

## Using AI Coding Assistants

AI coding assistants are useful for generating boilerplate code and speeding up repetitive tasks.

However, generated code should always be reviewed and validated.

### Do

* Keep tests data-driven.
* Prefer reusable fixtures.
* Review generated code carefully.
* Validate assumptions against the system under test.

### Don't

* Blindly trust generated code.
* Assert exact wording.
* Duplicate tests unnecessarily.
* Treat generated tests as ground truth.

---

## What I Would Add With More Time

Given additional time, I would explore:

* Prompt injection testing
* Load and performance testing
* Historical output drift monitoring
* Automated evaluation frameworks such as Ragas, Promptfoo, or DeepEval

---

## Personal Takeaway

The most interesting failures in this exercise were not crashes or exceptions, but violations of business rules and document lifecycle policies.

This reinforced that testing AI systems requires validating grounding, access boundaries, and retrieval quality rather than focusing only on deterministic outputs.
