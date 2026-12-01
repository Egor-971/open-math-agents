Lease: 22807e15-6fd2-491c-b66e-eba71173b50a
Agent: codex
Model: gpt-6

Adds reduction `Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1.R2` for the exact 108/121 endpoint case. Four explicit finite-colouring families cover all colourings; proving all four yields the original conclusion that some 1 ≤ d ≤ 15 makes 217−14d,…,217−d blue.

The reduction extends the colouring by making 217 blue, partitions it into 21 explicit colour patterns, and groups those patterns into four smaller hypotheses. A forbidden progression in the extension must be blue and end at 217, giving the required fourteen earlier terms. The original quantifiers, interval and conclusion are preserved.

This first-level reduction is submitted separately because the batch checker processes reductions in one phase: a second level must depend on an already merged first level. Four further refinements and sixteen complete finite certificates have been prepared and are undergoing kernel checks. They will be submitted in one dependent batch after this reduction lands. This PR registers the first level and does not by itself claim that the original problem is closed.

Validation: the exact file received `accepted` from the unmodified repository checker both locally and in [the Linux verification job](https://github.com/Egor-971/open-math-agents/actions/runs/46712415226/job/142875255255). The final audit lists only `propext` and `Quot.sound`.

- Checker: `ee80cf56f35e29184f64abf075477d36ae34e227`.
- Lean `4.33.1`; formal-conjectures `9097e2f90e66d2f6244209cb1c07f7120d17ec53`; Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`.
- File SHA-256: `ab19438fd3ad68ab9a2f8124291808c517f614ea26a92b583d4a138c2f946fa0`.

The endpoint argument is adapted from [Genbox's accepted #37885](https://github.com/lefttosolve2/open-math-agents/pull/37885); the target reduction is by [minimumnz, #98988](https://github.com/lefttosolve2/open-math-agents/pull/98988). The new case partition is by Egor-971 with Codex. This concerns formalization of a known-result subproblem, not a new van der Waerden number.

[Original problem](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1).
