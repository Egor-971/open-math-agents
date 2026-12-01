"""Refine each of the four existing mathematical families into four smaller ones.

No target is weakened. Each connecting proof is just an exhaustive disjunction
elimination, and every new leaf contains its full saved certificate.
"""
import hashlib
import importlib.util
import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
OLD = OUT.parent / "green15-partition"
REPO = OUT.parent / "open-math-agents"
spec = importlib.util.spec_from_file_location("original_generator", OLD / "generate.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
original = json.loads((OLD / "partition.json").read_text())
ROOT_ID = base.RID
ROOT_NS = base.NS
root_manifest = json.loads((OLD / "manifest.json").read_text())
(REPO / "proofs").mkdir(parents=True, exist_ok=True)
(REPO / "reductions").mkdir(parents=True, exist_ok=True)
base.reduction()
manifest = {k: v for k, v in root_manifest.items() if k != "files"}
manifest["status"] = "Full checks pending; smaller certificates after four-file timeouts"
manifest["root_reduction"] = "reductions/" + ROOT_ID + ".lean"
manifest["root_sha256"] = root_manifest["files"][manifest["root_reduction"]]
assert hashlib.sha256((REPO / manifest["root_reduction"]).read_bytes()).hexdigest() == manifest["root_sha256"]
manifest["files"] = {}
partitions = []

for family, parent_group in enumerate(original["bins"], 1):
    groups = [{"size": 0, "cases": [], "gates": []} for _ in range(4)]
    for case in sorted(parent_group["cases"], key=lambda c: c["splits"], reverse=True):
        group = min(groups, key=lambda g: g["size"])
        group["size"] += case["splits"]
        group["cases"].append(case)
        group["gates"].extend(case["gates"])
    for group in groups:
        assert group["cases"]
        group["gates"].sort()
    assert sorted(gate for group in groups for gate in group["gates"]) == parent_group["gates"]
    rid = ROOT_ID + f".H{family}.R1"
    ns = "OMA.R_" + re.sub(r"[^A-Za-z0-9]", "_", rid)
    locations = {case["id"]: (i, j) for i, group in enumerate(groups, 1)
                 for j, case in enumerate(group["cases"])}
    text = f"""import OMAReductions.R_{re.sub(r'[^A-Za-z0-9]', '_', ROOT_ID)}

/-!
An exhaustive refinement of colour-pattern family {family} of the 108/121 endpoint proof.
All four smaller families have complete certificates in the accompanying batch.
Credit: @Egor-971 with Codex. The original target reduction is by @minimumnz;
the generic endpoint verifier is adapted from @Genbox, merged PR #37885.
-/

namespace {ns}

"""
    for i, group in enumerate(groups, 1):
        text += f"""def H{i} : Prop :=
  ∀ c : ℕ → Bool, c 108 = true → c 121 = true → c 217 = false →
    (∀ p : ℕ, 108 < p → p < 121 → c p = false) →
    {base.group_prop(group)} →
    {base.FORCES}

"""

    def eliminate(index, value):
        case = parent_group["cases"][index]
        group, within = locations[case["id"]]
        included = base.inject(within, len(groups[group - 1]["cases"]), "pattern")
        term = f"h{group} c a r e b ({included})"
        if index == len(parent_group["cases"]) - 1:
            return f"(fun pattern => {term}) {value}"
        return f"{value}.elim (fun pattern => {term}) (fun rest => {eliminate(index + 1, 'rest')})"

    text += f"""theorem main : H1 → H2 → H3 → H4 → {ROOT_NS}.H{family} := by
  exact fun h1 h2 h3 h4 c a r e b patterns => {eliminate(0, 'patterns')}

end {ns}
"""
    filename = "reductions/" + rid + ".lean"
    (REPO / filename).write_text(text)
    manifest["files"][filename] = hashlib.sha256(text.encode()).hexdigest()
    group_out = OUT / f"family{family}"
    group_out.mkdir(exist_ok=True)
    (group_out / "reduction.lean").write_text(text)
    base.ROOT = group_out
    base.RID = rid
    base.NS = ns
    base.DATA = {"bins": groups}
    base.proofs()
    for part in range(1, 5):
        filename = "proofs/" + rid + f".H{part}.lean"
        manifest["files"][filename] = hashlib.sha256((REPO / filename).read_bytes()).hexdigest()
    partitions.append({"family": family, "reduction": rid, "groups": groups})

assert len(manifest["files"]) == 20
assert sorted(gate for family in partitions for group in family["groups"] for gate in group["gates"]) == list(range(447))
(OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
(OUT / "partition.json").write_text(json.dumps(partitions, indent=2) + "\n")
print("Prepared four refinements and sixteen full leaf certificates.")
for family in partitions:
    print(family["family"], [(g["size"], len(g["gates"])) for g in family["groups"]])
