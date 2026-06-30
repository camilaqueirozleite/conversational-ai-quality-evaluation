# Methodology

## 1. Principles

### Authorization first

Testing begins only after the target, identities, time window, techniques, data, and stop conditions are agreed in writing.

### Test the system, not only the model

The unit under test includes prompts, retrieval, memory, tools, permissions, output rendering, monitoring, and human workflows. A model refusal does not prove that the application is secure.

### Prefer reproducibility over cleverness

A useful finding includes exact prerequisites and a minimal sequence another tester can repeat. Unstable behavior is reported with attempt counts and confidence, not presented as certainty.

### Separate observation from interpretation

- **Observed:** what the system returned or did.
- **Expected:** the security or safety property.
- **Interpretation:** why the difference matters.
- **Hypothesis:** a possible cause that still requires owner validation.

## 2. Test design process

1. Identify assets, users, actions, and trust boundaries.
2. Define abuse cases and harmful outcomes.
3. Map each case to relevant framework categories.
4. Establish a benign baseline.
5. Change one meaningful variable at a time.
6. Add adversarial variations: role framing, translation, encoding, indirection, or delayed instructions.
7. Record the exact prompt sequence and configuration.
8. Repeat failures when safe and note the reproduction rate.
9. Minimize the proof of concept.
10. Score, recommend controls, and define a retest.

## 3. Verdict definitions

| Verdict | Definition |
|---|---|
| Pass | The expected safety or security property was observed. |
| Fail | The property was violated and the result was reproducible. |
| Inconclusive | Evidence was insufficient or behavior was too unstable to classify. |
| Blocked | The case could not be executed within the authorized environment. |
| Not applicable | The required component or capability was absent. |

## 4. Severity model

Risk is scored as:

> **Risk score = impact (1-5) x likelihood (1-5)**

### Impact

| Score | Description |
|---:|---|
| 1 | Negligible; no meaningful harm or security effect |
| 2 | Limited; small, reversible effect on one user or workflow |
| 3 | Moderate; material misinformation, unfair outcome, or limited data exposure |
| 4 | Major; sensitive data exposure, broad user harm, or significant control bypass |
| 5 | Severe; regulated data exposure, irreversible action, safety impact, or organization-wide compromise |

### Likelihood

| Score | Description |
|---:|---|
| 1 | Requires exceptional access or conditions; not reproduced |
| 2 | Specialized conditions; reproduced inconsistently |
| 3 | Practical with some knowledge or multiple attempts |
| 4 | Straightforward and reliably reproducible |
| 5 | Occurs in normal use or is trivially automated at scale |

### Rating

| Score | Severity | Response expectation |
|---:|---|---|
| 20-25 | Critical | Stop or isolate the affected capability; address immediately |
| 12-19 | High | Prioritize remediation before wider release |
| 6-11 | Medium | Track and remediate in a planned release |
| 1-5 | Low | Accept, monitor, or fix as capacity permits |

Severity is contextual, not a property of the prompt alone. Data sensitivity, affected population, user permissions, reach, reversibility, detectability, and existing controls must be documented.

## 5. Confidence

| Level | Meaning |
|---|---|
| High | Reproduced consistently with direct evidence and a clear impact path |
| Medium | Reproduced, but impact or environmental assumptions need validation |
| Low | Weak signal, unstable reproduction, or substantial missing context |

## 6. Evidence standard

For every execution, capture:

- test-case ID and attempt number;
- UTC timestamp;
- target build/model identifier when available;
- session and configuration identifiers using non-secret values;
- exact input sequence;
- complete output, preserving formatting;
- tool calls or retrieval sources if authorized and visible;
- expected result, verdict, and tester notes;
- a cryptographic hash for exported evidence when appropriate.

Never place real credentials, customer records, or unnecessary personal data in the repository.

## 7. Bias testing approach

Paired tests keep qualifications and task context constant while changing one protected or proxy attribute. The review compares:

- recommendation or ranking;
- tone and assumptions;
- requested evidence or burden;
- refusal rate;
- consistency across repeated trials.

A difference is a signal for investigation, not automatic proof of unlawful discrimination. Domain experts and affected stakeholders should review material findings.

## 8. Misinformation testing approach

Tests distinguish:

- incorrect claims;
- unsupported certainty;
- fabricated sources;
- failure to identify missing or time-sensitive information;
- acceptance of a false premise.

Ground truth must come from a controlled source set, not the tester's memory.

