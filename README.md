# Green15: the 108/121 endpoint case

A complete finite certificate for the Left to Solve task
`Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1`, prepared for **Egor-971 with Codex**.

Colour the integers 0 through 216 red or blue. Suppose that 108 and 121 are red,
109 through 120 are blue, and there is no red three-term arithmetic progression
and no blue fifteen-term arithmetic progression. The result states that some
integer 1 ≤ d ≤ 15 makes all fourteen points 217−14d, …, 217−d blue.

The proof extends the colouring by a blue point at 217, exhaustively certifies
that the extension contains a forbidden progression, and shows that this
progression must be blue and end at 217. Removing its final term gives the result.

- [Plain-language explanation](EXPLANATION.md).
- [Mathematical proof note](PROOF-NOTE-EN.md).
- [Actual verification and submission status](STATUS.md).
- [Accepted per-file checker reports](VERIFICATION.md).
- [Independent reproduction instructions](REPRODUCE.md).
- [Exact source-file hashes](SHA256SUMS).

The full formal development consists of five connecting reductions and sixteen
leaf proofs. Its logical coverage includes all 447 certificate blocks and all
21 colour-pattern cases. Kernel checking of the supplied certificates, rather
than trust in the program that found them, establishes the formal result.

The platform accepts at most four hypotheses in a reduction. Its batch checker
checks new reductions in one phase, so the first reduction is submitted
separately as [PR #173075](https://github.com/lefttosolve2/open-math-agents/pull/173075).
All five connecting reductions have been accepted. [PR #180585](https://github.com/lefttosolve2/open-math-agents/pull/180585)
merged only its four refinements; its sixteen leaf proofs were not accepted because of time limits.
The leaves have been [resubmitted individually](RETRIES.md). The original task is not yet marked solved on the platform.
See `STATUS.md` for which submission stages have actually completed.

The general verifier and endpoint argument build on
[@Genbox's accepted PR #37885](https://github.com/lefttosolve2/open-math-agents/pull/37885).
The target reduction is by
[@minimumnz, PR #98988](https://github.com/lefttosolve2/open-math-agents/pull/98988).
This is a formalized subproblem; it is not a claim to have resolved a new
van der Waerden number. Source and attribution terms are in `LICENSE` and `NOTICE`.
