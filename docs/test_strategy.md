# Test Strategy and Prioritization

## Overview

The Knowledge Assistant is a Retrieval-Augmented Generation (RAG) system whose behavior depends on:

* User region
* User role
* Document lifecycle state
* Retrieval quality
* Citation correctness

Since the combination space is large, exhaustive testing is impractical. Therefore, testing was prioritized based on business risk and likelihood of failure.

---

# Risk-Based Prioritization

## High-Risk Areas (P0)

### Unauthorized Content Exposure

The most critical risk is exposing information that should not be visible.

Examples include:

* Draft documents
* In Review documents
* Retired documents

These failures may result in users receiving incorrect or unapproved information.

### Region and Role Boundaries

Access rules are fundamental to the product.

Examples:

* Employee accessing Engineering documents.
* Finance content exposed to other roles.
* Region-specific policies leaking across regions.

### Citation Accuracy

Answers should be traceable to the correct source documents.

Incorrect citations reduce trust and make answers difficult to validate.

---

## Medium-Risk Areas (P1)

### Hallucinated or Unsupported Answers

The assistant may provide information that is not grounded in any source document.

### Retrieval Failures

Documents that are visible to a user may not be retrievable by the assistant.

### Inconsistency Between UI and API

The documents panel and query endpoint should remain consistent.

---

## Low-Risk Areas (P2)

* Styling
* Layout
* Minor UI issues

These areas have lower business impact and were deprioritized.

---

# Layered Testing Approach

## API Layer

API tests validate:

* Region access rules
* Role access rules
* Lifecycle filtering
* Citation behavior
* Documents endpoint behavior

API tests are preferred because they are:

* Faster
* More stable
* Easier to maintain

---

## UI Layer

UI automation focuses on:

* Answer rendering
* Citation visibility
* Document panel behavior

Business rules are validated primarily through the API layer to avoid unnecessary UI duplication.

---

# Golden Question Suite

A data-driven golden dataset was created to validate:

* Positive scenarios
* Access restrictions
* Lifecycle exclusions
* Refusal behavior

Assertions intentionally avoid exact wording and instead focus on:

* Presence of key information
* Citations
* Access behavior

This improves resilience against prompt or model changes.

---

# AI-Specific Failure Modes Considered

The following AI-specific risks were considered:

* Hallucinations
* Citation drift
* Retrieval failures
* Role leakage
* Region leakage
* Exposure of Draft, In Review, or Retired content
* Prompt injection attempts

---

# Areas Not Fully Covered

Due to time constraints, the following were not explored extensively:

* Performance and load testing
* Accessibility testing
* Browser compatibility
* Long conversational history
* Historical output drift

These areas would be addressed in future iterations.
