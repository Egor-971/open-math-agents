"""Reconstruct the exact mathematical partition from untrusted search data."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "green15-proof"
rows = [json.loads(s) for s in (ROOT / "top.jsonl").read_text().splitlines()]
nodes = {tuple(tuple(v) for v in x["path"]): x for x in rows}
frontier = [((), nodes[()]["stop"])]
cutoff = 85000
while max(n for _, n in frontier) > cutoff:
    index = max(range(len(frontier)), key=lambda i: frontier[i][1])
    path, _ = frontier.pop(index)
    node = nodes[path]
    frontier.extend([(path + ((node["point"], True),), node["left"]),
                     (path + ((node["point"], False),), node["right"])])

bins = [{"size": 0, "cases": [], "gates": []} for _ in range(4)]
for path, size in sorted(frontier, key=lambda x: x[1], reverse=True):
    group = min(bins, key=lambda x: x["size"])
    group["size"] += size
    node = nodes[path]
    group["cases"].append({"path": [list(x) for x in path], "splits": size,
                           "start": node["start"], "stop": node["stop"]})

tape = (OLD / "rank-tape.bin").read_bytes()
offsets = [0] + [i + 1 for i, bit in enumerate(tape) if bit == 0]
assert len(offsets) == nodes[()]["stop"] + 1
gates = [line.split() for line in (OLD / "rank-gates.tsv").read_text().splitlines()]
assigned = []
index = 0
for group in bins:
    for case in group["cases"]:
        case.update(id=index, start_bit=offsets[case["start"]], stop_bit=offsets[case["stop"]])
        index += 1
        case["gates"] = [i for i, (start, stop, *_) in enumerate(gates)
                         if case["start_bit"] <= int(start) and int(stop) - 1 <= case["stop_bit"]]
        group["gates"].extend(case["gates"])
        assigned.extend(case["gates"])
    group["gates"].sort()
assert sorted(assigned) == list(range(len(gates)))
assert sum(g["size"] for g in bins) + len(frontier) - 1 == nodes[()]["stop"]
result = {"bins": bins, "cutoff": cutoff, "source_splits": nodes[()]["stop"]}
destination = ROOT / "partition.json"
if destination.exists():
    assert json.loads(destination.read_text()) == result, "Saved partition differs; nothing overwritten"
else:
    destination.write_text(json.dumps(result, indent=2) + "\n")
print(f"Reconstructed {len(frontier)} cases in four families; {len(gates)} gates covered exactly once.")
