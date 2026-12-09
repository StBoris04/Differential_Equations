# Differential Equations AI Helper

This repository is used for studying differential equations.

This project aims to help an AI solve differential equations problems. The helper should identify the type of equation, choose an appropriate method, show the steps, and check the resulting solution against the original problem and any initial or boundary conditions.

## Answer requirements

These requirements define the human-facing output of an AI-generated solution.
For AI method selection, procedures, domain constraints, and verification rules,
see the [AI method specification](examples/midterm2_fall2026/methods.md).
For Chapter 8 series problems, use the [series and Frobenius reference](references/chapter8/README.md).
For Laplace problems, use the [AI transform and properties reference](references/laplace_transforms.md)
for formula lookup, assumptions, matching rules, and verification.

Every answer must include a detailed, step-by-step explanation of the work. Do
not provide only a final formula or numerical answer. Each solution should:

1. Define the variables and state their units; explicitly note when units are
   not specified rather than inventing them.
2. State the mathematical problem. For modeling problems, translate the given
   information into the appropriate differential equation. For transforms or
   independence questions, state the supplied transform or functions instead.
3. State all initial or boundary conditions, or note that none are supplied.
4. Identify and explain the solution method being used.
5. Show the algebra, integration, and application of the conditions in order.
6. Clearly label each final answer with **THIS IS THE ANSWER:** followed by
   the answer, including units, applicable domain restrictions, and any
   requested rounding. Put this label and answer on their own line or in a
   separate paragraph so they stand out from the derivation. For multipart
   problems, label each part's answer separately. Use this format:

   **THIS IS THE ANSWER:** [Answer]

   Replace `[Answer]` with the actual result; do not print the placeholder.
7. Verify the result by substitution or another appropriate check.
8. When relevant, distinguish an unrounded mathematical result from an answer
   produced using coefficients that a homework system required to be rounded.

## Planned capabilities

- Read a problem and extract the equation, variables, and conditions.
- Classify common ordinary differential equations and select a suitable method.
- Produce a clear, step-by-step solution with assumptions and domain restrictions.
- Verify solutions by substitution and flag cases where symbolic methods do not apply.
- Use numerical methods when an analytic solution is unavailable or impractical.

The project is at the planning stage; no solver has been implemented yet.

## Project files

- [Chapter 8 series and Frobenius reference](references/chapter8/README.md) — course materials, method guidance, and convergence cautions.
- [Laplace transform reference](references/laplace_transforms.md) — eight
  transform pairs and nine properties transcribed for AI use, with conditions
  and a corrected convergence restriction.
- [Fall 2026 Midterm 2 review](examples/midterm2_fall2026/README.md) — all 21
  problems solved step by step, with original PDF and verification references.
- [AI method specification](examples/midterm2_fall2026/methods.md) — structured
  procedures for the review's equation types and inverse transforms.
- `solver.py` — starting point for equation classification and solution methods.
- `verify.py` — starting point for checking candidate solutions.
- `examples/` — problems and worked solutions to guide development.
- `tests/` — checks for supported methods and edge cases.
- `.gitignore` — excludes local Python, editor, and environment files from Git.
