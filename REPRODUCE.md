# Reproducing the Green15 endpoint certificate

See `STATUS.md` for actual verification and submission status. The explanatory notes are in `EXPLANATION.md` and `PROOF-NOTE-EN.md`. `SHA256SUMS` identifies all twenty-one Lean files: five connecting reductions and sixteen complete leaf certificates.

## Exact environment

- Left to Solve checker: `ee80cf56f35e29184f64abf075477d36ae34e227`.
- formal-conjectures: `9097e2f90e66d2f6244209cb1c07f7120d17ec53`.
- Mathlib: `0df444a360eaa60ab8c11dca51a86af692955474`.
- Lean: `4.33.1`.

The root reduction was verified in [the earlier Linux run](https://github.com/Egor-971/open-math-agents/actions/runs/46712415226/job/142875255255). The other twenty files are checked in [the smaller-certificate run](https://github.com/Egor-971/open-math-agents/actions/runs/46726492051). These workflows use the unmodified repository checker, verify source-file hashes, and download the official Lean release with SHA-256 verification. See the per-file reports for actual verdicts; a workflow setup or download failure is not a Lean verdict. The file generator and search executables are not used by the Lean checker.

## Rebuild the twenty-one source files from saved certificate data

From this directory, run:

```sh
python3 reproduction/work/green15-partition/partition_cases.py
python3 reproduction/work/green15-subpartition/generate.py
```

The resulting files are in `reproduction/work/open-math-agents/{proofs,reductions}`. This procedure was executed on the supplied data; all twenty-one outputs matched `SHA256SUMS` exactly. The reconstruction also checked that the 21 explicit colour cases cover all 447 gates exactly once, including after the further division into sixteen leaf families. SHA-256 comparison verifies reproduction of data, not mathematical correctness; that requires the Lean check below.

## Independently check the Lean proofs

Check out the repository at the pinned checker commit. Copy the contents of the supplied `reductions/` and `proofs/` directories into the matching directories of that checkout. Install the pinned Lean toolchain using the official Lean instructions. The checker uses the pinned formal-conjectures and Mathlib dependencies recorded above; its ordinary dependency preparation requires network access.

Run the following from the repository checkout, with a POSIX-compatible environment, Bash 4 or newer and GNU `timeout` available:

```bash
set -euo pipefail
root='Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1.R2'
mkdir -p green15-verdicts
bash tools/check.sh "reductions/${root}.lean" green15-verdicts/root.json
for family in 1 2 3 4; do
  bash tools/check.sh "reductions/${root}.H${family}.R1.lean" \
    "green15-verdicts/refinement-${family}.json"
done
for family in 1 2 3 4; do
  for part in 1 2 3 4; do
    bash tools/check.sh "proofs/${root}.H${family}.R1.H${part}.lean" \
      "green15-verdicts/leaf-${family}-${part}.json"
  done
done
```

Keep all five reduction files present when checking the sixteen child proofs. The checker stages their dependency chain automatically. Each of the twenty-one files must receive an `accepted` verdict. Audit output must contain only permitted foundational axioms, with no `sorryAx` or other additional axiom. The four refinement reductions need no axioms; the root reduction uses `propext` and `Quot.sound`; the leaf proofs use only `propext`, `Classical.choice` and `Quot.sound`.

Run the commands sequentially unless sufficient CPU and memory are available. Each certificate has a 30-minute checking limit; simultaneous checks on a small computer can compete for resources and exceed that wall-clock limit. Checking all files may take several hours on one machine. Check the original mathematical statement separately when reviewing the meaning of the formalization; passing a proof checker alone does not establish that an arbitrary translation matches its prose.

## Search provenance

The supplied `reproduction/work/green15-partition/search.cpp` records the top of the original exhaustive search and produces its point-selection tape. `reproduction/work/green15-proof/replay.cpp` replays that tape and records candidate ranks and block boundaries. `encode_ranks.py` recodes ranks compactly. The raw point tape, unary rank tape and compact rank tape are included so that source generation does not require rerunning the large search.

For a complete search rerun, work inside `reproduction/`. Compile the C++ files with an optimizing C++17 compiler. Run the partition search with arguments `121 1700`; compare its `work/green15-partition/tape.bin` with the supplied `work/green15-proof/tape.bin`. The search writes `top.jsonl`. Run the replay with arguments `121 6000`, then run `work/green15-proof/encode_ranks.py`, followed by the partition and source generators above. The replay's 6,000-bit block limit produces the 447 blocks used here. The generators assert partition coverage and preserve a pre-existing identical partition rather than silently replacing a different one.

The provided search and replay were used during development. When assembling this package, both the saved-data source regeneration and the documented `121 6000` replay were independently rerun. The replay reproduced both saved output files byte for byte; its log is `reproduction/replay-check.log`. The complete search-to-checker sequence was not rerun merely to package it. Mathematical acceptance rests on the exact Lean files and their checker verdicts, not on the search process or this document.

## Attribution and licensing

The general verifier and endpoint argument derive from @Genbox's accepted PR #37885. The target reduction is by @minimumnz, PR #98988. The new configuration-specific search, encoding and two-level partition were prepared for Egor-971 with Codex. See the accompanying `LICENSE` and `NOTICE` for the upstream Apache-2.0 terms and attribution.
