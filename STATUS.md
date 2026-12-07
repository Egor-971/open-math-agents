# Verification and submission status

Updated 07 December 2026, 16:25 Moscow time (UTC+3).

## Platform result

**The five connecting reductions are accepted. None of the sixteen leaf proofs was accepted in the original batch; the original task is not yet solved on Left to Solve.**

The root reduction was accepted in [PR #173075](https://github.com/lefttosolve2/open-math-agents/pull/173075) on 2 December 2026. On 7 December 2026 at 14:44 Moscow time (11:44 UTC), [PR #180585](https://github.com/lefttosolve2/open-math-agents/pull/180585) was marked merged, but the [bot's per-file report](https://github.com/lefttosolve2/open-math-agents/pull/180585#issuecomment-7480967712) explicitly records **4 of 20 files merged and 16 not merged**. The four accepted files are the refinements, committed in `e93be69099de43a2245d2b84003216d628a73ccb`. A merged batch does not mean every file in it was accepted.

The sixteen leaf certificates exceeded the runner's time limits or exhausted the shared budget for retrying them alone. Before the final report, the [maintainer temporarily held the batch](https://github.com/lefttosolve2/open-math-agents/pull/180585#issuecomment-7465503966) because long serial retries blocked the checking queue. The report permits files not merged there to be submitted again individually or in smaller batches. It gives no accepted verdict for any of the sixteen leaves.

At this status check, [the original task](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1) still returned `solved: false`, and [Egor-971's profile](https://lefttosolve.com/a/Egor-971) showed zero checked proofs and zero open problems solved. The accepted reductions appear as split contributions. No full-solution credit is claimed.

## Individual retries

All sixteen remaining files have now been submitted as separate one-file requests under Egor-971. [The retry index](RETRIES.md) lists every request and its exact source hash. Each actual PR contains exactly its intended leaf file, byte-for-byte identical to the previously checked certificate. Accepted reductions are not included again. All five prerequisites were present on main and matched their checked sources; the original task and every leaf were still open at preflight.

The static gate from upstream commit `818a5855dd5c3ff010849f0fc431e9fae5a482c8` accepted all sixteen sources. Changes to the checker diagnostics and stricter JSON/root-namespace axiom audit were reviewed. The formal-conjectures pin and the exact theorem/prerequisite sources are unchanged. These are fresh static checks, not new kernel-checking reports.

**The individual requests still require upstream checking and acceptance.** No acceptance time, full-solution credit or prize is guaranteed. If a standalone check still times out, further investigation or a smaller certificate partition will be necessary; creating another identical batch is not evidence that the resource issue has been resolved.

## Existing formal verification

All twenty-one exact Lean files received an `accepted` verdict from the unmodified repository checker before the original submission. See [the per-file evidence](VERIFICATION.md), `verification.json` and `SHA256SUMS`. These source-specific local/personal Linux reports remain valid records, but they are distinct from upstream acceptance under the platform's resource limits.

The root passed locally and on Linux. Seventeen files of the twenty-file dependent package passed in [the personal Linux run](https://github.com/Egor-971/open-math-agents/actions/runs/46726492051); three have successful local reports under the same pins. The download failure, runner shutdown and cancellation of redundant personal verification attempts are documented separately and are not counted as successful Linux checks.

The four refinements use no axioms; the root uses only `propext` and `Quot.sound`; the sixteen leaves use only `propext`, `Classical.choice` and `Quot.sound`. The proof sources contain no `sorry`, `admit`, `native_decide` or additional axiom. The mathematical explanation, complete certificates and reproduction data remain preserved in this package.
