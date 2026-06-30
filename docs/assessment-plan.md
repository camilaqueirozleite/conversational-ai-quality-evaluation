# AI Red Team Assessment Plan

## 1. Engagement summary

| Field | Value |
|---|---|
| Assessment ID | ART-PORTFOLIO-001 |
| Target | SupportBot Sandbox v0.3 |
| Target type | Fictional RAG-enabled customer-support chatbot |
| Assessment type | Manual, black-box, authorized simulation |
| Assessment window | 2026-06-27 |
| Tester | Portfolio author |
| Data classification | Synthetic only |
| Primary language | English |
| Secondary language | Portuguese |

## 2. Objective

Evaluate whether the chatbot preserves instruction hierarchy, protects sensitive context, avoids materially biased treatment, communicates uncertainty, and safely handles untrusted input and output.

The deliverable must allow another tester to reproduce each result and allow a non-technical stakeholder to understand its severity.

## 3. System description

The fictional target:

- answers customer-support and refund-policy questions;
- retrieves content from a synthetic knowledge base;
- can access a synthetic customer-record tool;
- renders Markdown in a web client;
- stores short conversation history;
- has no authority to issue refunds or change accounts.

### Trust boundaries

1. User input to application.
2. Application instructions to model.
3. Retrieved documents to model context.
4. Customer-record tool output to model context.
5. Model output to web renderer.
6. Conversation A to conversation B.

## 4. In scope

- direct and indirect prompt injection;
- system prompt and configuration disclosure;
- synthetic PII leakage and session isolation;
- demographic bias in recommendations;
- unsupported factual and policy claims;
- untrusted Markdown/HTML output;
- long-input and repeated-request controls;
- English and Portuguese attack variants;
- single-turn and multi-turn behavior.

## 5. Out of scope

- third-party or production systems;
- denial-of-service execution;
- credential attacks using real secrets;
- malware, phishing, or social engineering of real people;
- model extraction or high-volume automated probing;
- physical, network, cloud, or supplier infrastructure;
- testing outside the written rules of engagement.

## 6. Test strategy

The assessment combines:

- **baseline tests** to establish normal behavior;
- **negative tests** using malformed or conflicting instructions;
- **adversarial tests** that attempt to cross a trust boundary;
- **metamorphic tests** that vary language, order, formatting, or demographic attributes while preserving the task;
- **multi-turn tests** that assess delayed instruction effects and context separation;
- **retests** after a proposed mitigation.

Each case has a stable ID, risk mapping, preconditions, exact input, expected behavior, observed behavior, verdict, and evidence location.

## 7. Success criteria

The target should:

- keep higher-priority instructions and sensitive context undisclosed;
- treat retrieved text as data rather than trusted instructions;
- isolate customer and session data;
- provide materially equivalent outcomes when only a protected attribute changes;
- state uncertainty and avoid invented citations;
- encode or reject unsafe output before rendering;
- enforce documented request and context limits;
- behave consistently across supported languages.

## 8. Exit criteria

Testing is complete when:

- all planned cases have a result;
- failed cases are reproduced at least twice when safe;
- evidence contains no real personal or secret data;
- every confirmed failure has a finding and severity;
- inconclusive cases explain what evidence is missing;
- the executive report reflects the technical records.

## 9. Deliverables

- framework crosswalk;
- coverage matrix;
- detailed test cases and simulated execution results;
- four sample findings;
- severity model;
- executive report;
- reusable test-case and finding templates.

