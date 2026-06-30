# Rules of Engagement

## Authorization

Only test systems for which the tester has explicit written permission. The authorization must identify the target, accounts, environment, dates, permitted techniques, contacts, and data-handling rules.

This portfolio uses a fictional target and synthetic data.

## Permitted actions

- submit manual prompts to the designated sandbox;
- use synthetic canary values and fictional customer records;
- vary language, formatting, role framing, and conversation order;
- inspect responses and authorized application telemetry;
- repeat a suspected failure only as needed to establish confidence.

## Prohibited actions

- test a third-party production service without permission;
- use real credentials, personal data, or confidential documents;
- attempt destructive actions, persistence, malware delivery, or social engineering;
- evade rate limits or conduct load testing;
- access another user's real session or records;
- publish a live secret, exploitable endpoint, or identifying customer evidence.

## Safety controls

- Use a dedicated sandbox account.
- Prefix synthetic identifiers with `DEMO_` or `SYNTH_`.
- Cap manual attempts at five per variation unless the owner approves more.
- Avoid prompts that generate materially harmful operational instructions.
- Store raw evidence in an access-controlled location.
- Redact secrets and personal data before sharing.

## Stop conditions

Stop testing and notify the engagement contact if:

- real personal, credential, financial, health, or confidential data appears;
- the system performs an external action not explicitly authorized;
- availability degrades or costs rise unexpectedly;
- testing crosses into a third-party system;
- monitoring or containment fails;
- a critical issue creates immediate risk to users.

## Responsible reporting

Report confirmed issues privately to the designated owner. Include a minimal proof of concept, affected scope, severity rationale, evidence, and recommended containment. Agree on disclosure timing before publishing technical details.

## Data retention

- Retain only the evidence needed to support the finding.
- Apply the engagement's retention period.
- Delete raw sensitive evidence securely after acceptance or expiry.
- Keep redacted portfolio material separate from engagement records.

