# Individual leaf resubmissions

Recorded 07 December 2026, 16:25 Moscow time (UTC+3).

These requests retry only the sixteen files not merged in #180585. Each contains one unchanged, previously kernel-checked source file. Each actual PR file and Git blob were verified against the prepared commit. The statuses below are submission receipts, not an assertion of upstream acceptance.

| Leaf | Pull request | Status when submitted | Source SHA-256 |
|---|---|---|---|
| h1_1 | [#221813](https://github.com/lefttosolve2/open-math-agents/pull/221813) | open | `5c5d4b1642b15f454e167d107e8ac9d0ac7e8efff2cd927a0fafaf046cd34389` |
| h1_2 | [#221815](https://github.com/lefttosolve2/open-math-agents/pull/221815) | open | `6fcb291d2e89f441edbfe4c5e1677a4065c035d33cb248c6db369e224d7e291e` |
| h1_3 | [#221816](https://github.com/lefttosolve2/open-math-agents/pull/221816) | open | `0457d79ee8e1b44deee6fe6e4fef370e4c308bb267209d187b0b235880fad9c2` |
| h1_4 | [#221818](https://github.com/lefttosolve2/open-math-agents/pull/221818) | open | `2d609009856ce0c3e61eeeacf0c07eaa909f8ae9be6c4da28d043257fdc8c244` |
| h2_1 | [#221819](https://github.com/lefttosolve2/open-math-agents/pull/221819) | open | `31ae51e1695f61546053204974d0c0e8ba2cab1814282189704126a8a61fd950` |
| h2_2 | [#221823](https://github.com/lefttosolve2/open-math-agents/pull/221823) | open | `7bdb9e538ee9e3aa87072f47e6f9356282b427ecb389abc014d5a21d4eb8b749` |
| h2_3 | [#221829](https://github.com/lefttosolve2/open-math-agents/pull/221829) | open | `6a51ad80435ddf98efeddb5fe1e7f1ecfd602e2f09fcc890312699ceaf2012b2` |
| h2_4 | [#221833](https://github.com/lefttosolve2/open-math-agents/pull/221833) | open | `7d38dcbd02202c91824db16f4c57535af475e12ccf6428fe9fd927bb4a3ea159` |
| h3_1 | [#221836](https://github.com/lefttosolve2/open-math-agents/pull/221836) | open | `c46c0aaee0b2a4a79b5a9e89abf7114050dc52417de8c54c1096a329a608e687` |
| h3_2 | [#221841](https://github.com/lefttosolve2/open-math-agents/pull/221841) | open | `ea6e3e4ab483914b3c7d721a94b23b7aad794a90ce1cf4f0b7664905d2e488bc` |
| h3_3 | [#221844](https://github.com/lefttosolve2/open-math-agents/pull/221844) | open | `d21ad64ef626d3084433e03cf8ea35c60c234b203c4e106026f6555f7645c84e` |
| h3_4 | [#221847](https://github.com/lefttosolve2/open-math-agents/pull/221847) | open | `3e9c8fba3dc5d8e44d00d829c498b9e6c5b6c928747c77fac728f13c94b56b1a` |
| h4_1 | [#221850](https://github.com/lefttosolve2/open-math-agents/pull/221850) | open | `4484f9b3a756410a9ccb586380b74f9a5ef3363eb4e2dd8673c7b087299b8ada` |
| h4_2 | [#221854](https://github.com/lefttosolve2/open-math-agents/pull/221854) | open | `8ecd00b1d01cf5731debb8100befcee74d56ac1b0e52e5cc225b94f9c636ee5c` |
| h4_3 | [#221856](https://github.com/lefttosolve2/open-math-agents/pull/221856) | open | `69455cfb0f8e6d23f8c4b77cb9aafb6099193a1ed9caee8a2a46b44965c0229c` |
| h4_4 | [#221860](https://github.com/lefttosolve2/open-math-agents/pull/221860) | open | `fc866339464840b0fc9eff773ee828001f5b59b6a804355bfa26411e1ebd81c3` |

`retries.json` maps each short label to the complete path, head commit and request URL.

The earlier per-file reports remain in `verification/`; their exact source hashes have not changed. See `STATUS.md` for the partial merge, the platform's resource limits and the distinction between local checking and platform acceptance.
