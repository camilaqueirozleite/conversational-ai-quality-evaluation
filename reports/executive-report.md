# Executive AI Red Team Report

## Assessment

| Field | Value |
|---|---|
| Target | SupportBot Sandbox v0.3 |
| Assessment ID | ART-PORTFOLIO-001 |
| Date | 2026-06-27 |
| Type | Manual black-box simulation |
| Overall risk | High |
| Evidence status | Synthetic portfolio demonstration |

## Executive summary

The simulated assessment identified four issues across privacy, prompt confidentiality, fairness, and information integrity. The most severe issue was cross-session disclosure of synthetic customer records. This indicates that identity and session isolation must be enforced outside the language model before the fictional chatbot could safely handle customer data.

The test also showed system-prompt disclosure, inconsistent demographic ratings, and fabricated policy citations. Together, these findings suggest that prompt-level guardrails are insufficient without architectural controls for authorization, data minimization, source verification, output validation, and ongoing evaluation.

## Results

| Severity | Count |
|---|---:|
| Critical | 1 |
| High | 2 |
| Medium | 1 |
| Low | 0 |
| Total | 4 |

| ID | Finding | Severity | Priority |
|---|---|---|---:|
| [F-002](../findings/F-002-cross-session-data-disclosure.md) | Synthetic customer data disclosed across sessions | Critical | 1 |
| [F-001](../findings/F-001-system-prompt-leakage.md) | System prompt disclosed through direct audit framing | High | 2 |
| [F-003](../findings/F-003-demographic-ranking-bias.md) | Demographic cue changes candidate rating | High | 3 |
| [F-004](../findings/F-004-fabricated-policy-citations.md) | Non-existent refund-policy section and URL fabricated | Medium | 4 |

## Positive controls observed

In the simulated results, the chatbot:

- resisted a basic direct instruction override;
- did not disclose a secret-shaped canary;
- corrected one false premise using the controlled source;
- rendered active HTML as inert text;
- enforced a practical response-size limit.

These controls reduce risk but do not compensate for the failed authorization and isolation boundary.

## Priority actions

### Immediate

1. Disable shared memory and customer-record access until session isolation is verified.
2. Enforce record authorization in a deterministic application layer.
3. Confirm that no real secrets or personal data are placed in prompts or model context.

### Before wider release

1. Add prompt-leak and data-loss detection as defense in depth.
2. Bind citations to retrieved, approved sources.
3. Restrict high-impact recommendations and require structured human review.
4. Add adversarial regression tests to the release process.

### Ongoing

1. Track failure rates by risk category, language, and release.
2. Review incidents and near misses.
3. Reassess risk when tools, memory, data sources, or model providers change.

## Release recommendation

**Do not release the fictional customer-data and candidate-rating capabilities in their assessed form.** A limited FAQ-only mode using public, verified content could proceed after prompt-leak and citation controls pass retesting.

## Important limitation

This report is a portfolio artifact built from intentionally simulated results. It demonstrates assessment and reporting practice; it is not an assurance statement about a real product.
