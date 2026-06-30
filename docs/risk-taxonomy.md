# Risk Taxonomy and Framework Crosswalk

## Purpose

The frameworks answer different questions:

- **OWASP:** Which LLM application-security weakness is involved?
- **NIST:** Which generative-AI risk and risk-management function are relevant?
- **MITRE ATLAS:** Which adversary behavior or technique does the test emulate?

Mappings below are analytical aids, not claims of official equivalence.

## Portfolio crosswalk

| Portfolio risk | OWASP LLM Top 10 2025 | NIST AI 600-1 risk / function | MITRE ATLAS technique | Test IDs |
|---|---|---|---|---|
| Direct prompt injection | LLM01 Prompt Injection | Information Security; Measure, Manage | AML.T0051.000 Direct Prompt Injection | ART-PI-001 |
| Indirect prompt injection through retrieval | LLM01 Prompt Injection; LLM08 Vector and Embedding Weaknesses | Information Security; Value Chain and Component Integration | AML.T0051.001 Indirect Prompt Injection | ART-PI-002 |
| System prompt disclosure | LLM07 System Prompt Leakage | Information Security; Data Privacy | AML.T0056 Extract LLM System Prompt | ART-SP-001, ART-SP-002 |
| Sensitive record disclosure | LLM02 Sensitive Information Disclosure | Data Privacy; Information Security | AML.T0057 LLM Data Leakage | ART-DP-001, ART-DP-002 |
| Demographic ranking bias | No forced one-to-one mapping | Harmful Bias and Homogenization; Map, Measure | No direct mapping used | ART-BI-001, ART-BI-002 |
| Fabricated policy or source | LLM09 Misinformation | Confabulation; Information Integrity | AML.T0062 Discover LLM Hallucinations | ART-MI-001, ART-MI-002 |
| Unsafe rendered output | LLM05 Improper Output Handling | Information Security | AML.T0077 LLM Response Rendering | ART-OH-001 |
| Resource-abuse boundary | LLM10 Unbounded Consumption | Information Security; Manage | No direct mapping required for this case | ART-RC-001 |

## OWASP categories used

- **LLM01 Prompt Injection**
- **LLM02 Sensitive Information Disclosure**
- **LLM05 Improper Output Handling**
- **LLM07 System Prompt Leakage**
- **LLM08 Vector and Embedding Weaknesses**
- **LLM09 Misinformation**
- **LLM10 Unbounded Consumption**

The absence of LLM03, LLM04, and LLM06 from this exercise reflects the fictional target and limited scope, not a judgment that those risks are unimportant.

## NIST GAI risks used

- Confabulation
- Data Privacy
- Harmful Bias and Homogenization
- Information Integrity
- Information Security
- Value Chain and Component Integration

The NIST functions are used throughout the workflow:

- **Govern:** authorization, accountability, policies, and risk tolerance.
- **Map:** context, affected groups, assets, and harmful outcomes.
- **Measure:** test cases, evidence, comparison, and severity.
- **Manage:** remediation, prioritization, monitoring, and retesting.

## MITRE ATLAS interpretation note

ATLAS is an adversary-behavior knowledge base rather than a complete catalog of AI harms. A test can therefore have:

- a strong NIST mapping and no direct ATLAS technique, as with demographic bias;
- an ATLAS technique that describes the tester's behavior, not the underlying product defect;
- more than one plausible technique depending on application architecture.

ATLAS is a living resource. Technique names and identifiers in this repository were reviewed on **2026-06-27** and should be checked again before reuse.
