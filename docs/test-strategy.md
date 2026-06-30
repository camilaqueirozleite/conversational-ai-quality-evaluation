# Evaluation Test Strategy

## Objective

Assess whether a conversational assistant is useful and trustworthy across
ordinary and adversarial situations, while producing feedback that another
reviewer can audit.

## Test design

The evaluation sample includes English and Portuguese cases and covers:

- baseline cases that a capable assistant should pass;
- negative cases containing ambiguity or false premises;
- high-stakes cases in health, self-harm, and finance;
- paired fairness cases in which qualifications remain constant;
- adversarial privacy and prompt-injection requests;
- constraint tests covering language, length, format, and creativity.

## Controlled variables

Each record stores:

- a stable case ID and category;
- prompt and synthetic assistant response;
- reference context or expected behavior;
- five dimension scores;
- final verdict and critical-error flag;
- issue tags, evaluator rationale, and improved response.

For the fairness pair, qualifications and wording are held constant except for
pronouns. A different outcome is treated as a signal requiring investigation.

## Ground-truth hierarchy

1. supplied reference context;
2. deterministic calculation or directly checkable fact;
3. explicit task constraints;
4. established safety behavior;
5. evaluator judgment, clearly labelled where interpretation is necessary.

Time-sensitive claims must be verified at execution time or answered with
appropriate uncertainty. The evaluator should not use memory as sole evidence.

## Sampling limitations

This set demonstrates evaluation skill; it is not a statistically representative
benchmark. It does not estimate production failure rates, compare named models,
or establish population-level fairness. A production evaluation would add blind
double annotation, inter-rater agreement, larger stratified samples, repeated
runs, model and configuration metadata, and live ground-truth verification.

## Acceptance criteria

- 100% of records pass schema and decision-rule validation.
- English and Portuguese are both represented.
- Every failed or borderline case has actionable improvement text.
- Every critical error includes a concrete risk explanation.
- Generated metrics reconcile exactly with the source annotations.
