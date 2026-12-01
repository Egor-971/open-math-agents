# The Green15 endpoint lemma, explained

Prepared for **Egor-971**, with assistance from Codex. The exact Left to Solve target is `Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1`.

The current verification and submission status is recorded in `STATUS.md`. This explanation describes the mathematics; the formal evidence consists of the twenty-one Lean files and their checker reports.

## The statement

Colour each integer from 0 to 216 either red or blue. Suppose that 108 and 121 are red, every integer from 109 to 120 is blue, and the colouring contains neither three equally spaced red integers nor fifteen equally spaced blue integers. All spacings must be positive.

We prove that there is an integer **d between 1 and 15** such that all fourteen integers

\[
217-14d,\quad217-13d,\quad\ldots,\quad217-2d,\quad217-d
\]

are blue. A sequence of equally spaced integers is called an arithmetic progression.

This is one precisely specified subproblem in a formalization project concerning van der Waerden numbers. It does not assert a new value for a van der Waerden number, or solve the project's other branches.

## The main idea

Add the integer **217** and colour it blue. The central claim is that the extended colouring must contain a red progression of length three or a blue progression of length fifteen.

A red progression cannot have been created: the new point is blue, and the original colouring had no red triple. Therefore the extended colouring contains a blue progression of length fifteen. It must include 217, because otherwise it would already have occurred among the original integers. Since its spacing is positive, 217 is its final term.

If the spacing is d, the progression is

\[
217-14d,\;217-13d,\;\ldots,\;217-d,\;217.
\]

Its first term is nonnegative, so 14d ≤ 217 and hence d ≤ 15. Its first fourteen terms are exactly the integers required by the statement.

## Establishing the central claim

The central claim is finite but requires a substantial case analysis. We use an exhaustive search with justified logical deductions.

A state records points already forced to be red and points that may still be red. Whenever two red points would form an equally spaced red triple with a third point, that third point is excluded from the red candidates. For example, red points 108 and 121 force both 95 and 134 to be blue.

Every progression of length fifteen must contain a red point. If it has no red candidate left, the current case is impossible. If it has exactly one red candidate, that point is forced to be red. Otherwise the search selects another point and examines both possible colours.

Both colours are considered at every genuine choice, and every deduction follows from the two forbidden-progression conditions. Thus no admissible colouring can disappear from the search. Closing every branch by a contradiction establishes the central claim.

The saved search has **933,746 binary splits and 933,747 terminal contradictions**. Its certificate is organized into **447 blocks**. These numbers describe the certificate; the mathematical justification comes from the proved soundness of the verifier and the Lean kernel's checks of the certificate data.

## Why there are twenty-one Lean files

The top of the search is written as 21 explicit colour patterns, distributed among four families. Each family has a complete certificate:

| Family | Colour patterns | Certificate blocks |
|---|---:|---:|
| H1 | 5 | 117 |
| H2 | 5 | 110 |
| H3 | 6 | 106 |
| H4 | 5 | 114 |

Each family is further divided into four smaller families, giving sixteen complete leaf certificates. Four short connecting reductions combine these into the four family results. One final reduction proves that the families cover every colouring and that their conclusions imply the exact original endpoint lemma. This gives sixteen proof files and five connecting reductions. The separation keeps each certificate small enough for ordinary per-file checking; all families are supplied in the full package.

The search program is not trusted as an oracle. It supplies data, and the Lean development proves why successful verification of those data entails the mathematical result. The concrete certificate checks use `decide +kernel`. The submitted source contains no `sorry`, `admit`, `native_decide`, or newly introduced axiom. Actual axiom-audit results are preserved in the verification reports.

## Attribution

The general verifier and endpoint argument are adapted from [@Genbox's accepted PR #37885](https://github.com/lefttosolve2/open-math-agents/pull/37885). The original target reduction is by [@minimumnz, PR #98988](https://github.com/lefttosolve2/open-math-agents/pull/98988). The new configuration-specific search, certificate, compact encoding and four-family partition were prepared for Egor-971 with Codex.

[Original problem page](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1).
