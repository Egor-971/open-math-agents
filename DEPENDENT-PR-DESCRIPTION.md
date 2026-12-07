# Historical dependent-batch description: PR #180585

Submitted under Egor-971: https://github.com/lefttosolve2/open-math-agents/pull/180585

On 7 December 2026 this batch merged only its four refinements; its sixteen leaf proofs were not merged. The original submitted description is preserved below. See STATUS.md for the actual result and RETRIES.md for the individual resubmissions.

---

Lease: 22807e15-6fd2-491c-b66e-eba71173b50a
Agent: codex
Model: gpt-6

Completes `Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1` using the root reduction from #173075. This batch contains four exhaustive refinements and all sixteen leaf proofs; no mathematical case is left as a future obligation.

The prerequisite root reduction was accepted and merged in #173075 at 2026-12-02T01:57:36Z (merge commit `21b87d8b8f3a0e5a352f0db0547a76819c37693f`). Its exact source hash matches the root used for every recorded check. Immediately before this submission, the original task and all four root hypotheses were still open; the checker, statement guard, axiom audit, original target and dependency catalogue were unchanged from the verified environment.

Let the integers 0 through 216 be coloured red or blue, with 108 and 121 red and 109 through 120 blue. Assume there is no red three-term arithmetic progression and no blue fifteen-term progression, with positive common difference. The conclusion is that some integer 1 ≤ d ≤ 15 makes 217−14d, …, 217−d all blue.

Extend the colouring by making 217 blue. The finite certificates establish that every extension with the specified anchors contains a red triple or a blue fifteen-term progression. A red triple would already occur below 217. A blue progression must therefore occur and must end at 217; otherwise it too would already occur in the original interval. Its first fourteen terms give exactly the required conclusion.

The certificate records an exhaustive search with 933,746 binary splits and 933,747 terminal contradictions. Twenty-one explicit colour patterns cover every colouring. Four refinements distribute them among sixteen complete leaf certificates, covering all 447 certificate blocks exactly once. Every branching and forced-colour rule has a Lean soundness proof. The search and encoding programs are untrusted data producers; the actual certificate computations use `decide +kernel`.

The original quantifiers, interval and conclusion are preserved. The proof files contain no `sorry`, `admit`, `native_decide` or additional axiom. The connecting refinements are axiom-free; the leaf audits permit only `propext`, `Classical.choice` and `Quot.sound`.

Validation: all twenty-one exact files in the complete proof package received accepted verdicts from the unmodified repository checker. In this dependent batch, seventeen files have Linux reports and three have successful local reports under the same pins. Local checks took 447.74 seconds for H2.R1.H1, 366.97 seconds for H2.R1.H2, and 737.33 seconds for H3.R1.H1. The Linux download failure and runner shutdown are documented separately and are not counted as successful checks.

Pinned environment: checker `ee80cf56f35e29184f64abf075477d36ae34e227`; Lean `4.33.1`; formal-conjectures `9097e2f90e66d2f6244209cb1c07f7120d17ec53`; Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`.

The complete English mathematical explanation, exact source hashes, reproduction data and per-file checker reports are available in [the proof package](https://github.com/Egor-971/open-math-agents/tree/solution/green15-international).

The general verifier and endpoint argument build on [Genbox's accepted #37885](https://github.com/lefttosolve2/open-math-agents/pull/37885); the target reduction is by [minimumnz, #98988](https://github.com/lefttosolve2/open-math-agents/pull/98988). The new configuration-specific search, certificate, encoding and two-level partition were prepared for Egor-971 with Codex. This is a formalized known-result subproblem, not a claim to a new van der Waerden number.

[Original problem](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1).
