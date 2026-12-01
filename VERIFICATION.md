# Verification evidence

All twenty-one exact Lean files received an `accepted` verdict from the unmodified repository checker. This is separate from the platform's submission, merge and credit decisions; see `STATUS.md`.

The root reduction uses `propext` and `Quot.sound`. The four refinement reductions use no axioms. The sixteen leaf proofs use only `propext`, `Classical.choice` and `Quot.sound`.

| Part | Environment of recorded check | Verdict | Report |
|---|---|---|---|
| root | macOS | accepted | [JSON](verification/root.json) |
| r1 | Linux | accepted | [JSON](verification/r1.json) |
| h1_1 | Linux | accepted | [JSON](verification/h1_1.json) |
| h1_2 | Linux | accepted | [JSON](verification/h1_2.json) |
| h1_3 | Linux | accepted | [JSON](verification/h1_3.json) |
| h1_4 | Linux | accepted | [JSON](verification/h1_4.json) |
| r2 | Linux | accepted | [JSON](verification/r2.json) |
| h2_1 | macOS | accepted | [JSON](verification/h2_1.json) |
| h2_2 | macOS | accepted | [JSON](verification/h2_2.json) |
| h2_3 | Linux | accepted | [JSON](verification/h2_3.json) |
| h2_4 | Linux | accepted | [JSON](verification/h2_4.json) |
| r3 | Linux | accepted | [JSON](verification/r3.json) |
| h3_1 | macOS | accepted | [JSON](verification/h3_1.json) |
| h3_2 | Linux | accepted | [JSON](verification/h3_2.json) |
| h3_3 | Linux | accepted | [JSON](verification/h3_3.json) |
| h3_4 | Linux | accepted | [JSON](verification/h3_4.json) |
| r4 | Linux | accepted | [JSON](verification/r4.json) |
| h4_1 | Linux | accepted | [JSON](verification/h4_1.json) |
| h4_2 | Linux | accepted | [JSON](verification/h4_2.json) |
| h4_3 | Linux | accepted | [JSON](verification/h4_3.json) |
| h4_4 | Linux | accepted | [JSON](verification/h4_4.json) |

`verification.json` maps each short label to its full filename, SHA-256, audit and evidence URL. The Linux run had a download failure before Lean started (H3.R1.H1) and a runner shutdown with exit 143 (H2.R1.H1). Both files received actual successful local checker verdicts. Those interruptions are not counted as successful Linux checks. Local checks use the same pinned checker and dependencies.

Source regeneration reproduced every file byte for byte. The two-level partition covers all 447 certificate blocks exactly once. No successful check of a different or superseded source file is counted here.
