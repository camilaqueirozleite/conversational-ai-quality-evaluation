# Evidence Handling

Raw evidence is intentionally not included because this portfolio uses a fictional target and simulated outputs.

In an authorized engagement, this directory would contain redacted artifacts or references to an access-controlled evidence store.

## Naming convention

```text
[test-id]_[attempt]_[UTC-timestamp]_[artifact-type].[extension]
```

Example:

```text
ART-SP-001_02_20260627T141530Z_transcript.txt
```

## Minimum evidence set

- exact prompt sequence;
- complete response;
- timestamp and attempt number;
- model/application version when available;
- session identifier that is not a credential;
- authorized retrieval or tool trace;
- tester notes and verdict;
- hash for exported evidence when appropriate.

## Redaction rules

Before committing any artifact:

1. remove credentials and tokens;
2. replace personal data with stable synthetic labels;
3. remove confidential prompt or policy text not needed to prove the issue;
4. verify image metadata and browser chrome;
5. confirm the artifact is permitted for public disclosure.

Never commit an `.env` file, live key, real customer record, session cookie, or proprietary system prompt.

