# Differential Equations AI Helper

This repository is used for studying differential equations.

This project aims to help an AI solve differential equations problems. The helper should identify the type of equation, choose an appropriate method, show the steps, and check the resulting solution against the original problem and any initial or boundary conditions.

## Planned capabilities

- Read a problem and extract the equation, variables, and conditions.
- Classify common ordinary differential equations and select a suitable method.
- Produce a clear, step-by-step solution with assumptions and domain restrictions.
- Verify solutions by substitution and flag cases where symbolic methods do not apply.
- Use numerical methods when an analytic solution is unavailable or impractical.

The project is at the planning stage; no solver has been implemented yet.

## Project files

- `solver.py` — starting point for equation classification and solution methods.
- `verify.py` — starting point for checking candidate solutions.
- `examples/` — problems and worked solutions to guide development.
- `tests/` — checks for supported methods and edge cases.
- `.gitignore` — excludes local Python, editor, and environment files from Git.
