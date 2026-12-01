"""Build a four-part mathematical case split of the saved, exhaustive search.

This program is an untrusted source generator. Each resulting reduction and
proof must pass the repository's independent Lean kernel check.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "green15-proof"
REPO = ROOT.parent / "open-math-agents"
TARGET = "Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1"
RID = TARGET + ".R2"
NS = "OMA.R_" + re.sub(r"[^A-Za-z0-9]", "_", RID)
PARENT = "OMA.R_Green14_W_3_15_R1_H2_R1_H3_R1_H4_R1.H1"
IMPORT = "OMAReductions.R_Green14_W_3_15_R1_H2_R1_H3_R1_H4_R1"
DATA = json.loads((ROOT / "partition.json").read_text())
TOP = {tuple(tuple(v) for v in x["path"]): x for x in
       map(json.loads, (ROOT / "top.jsonl").read_text().splitlines())}
BASE = (OLD / "base-fast.lean").read_text()
FORCES = """∃ (b : Bool) (a d : ℕ), 0 < d ∧ a + (if b then 2 else 14) * d < 218 ∧
      ∀ t : Fin 15, t.val ≤ (if b then 2 else 14) → c (a + t.val * d) = b"""


def path_prop(case):
    return "(" + " ∧ ".join(f"c {p} = {str(b).lower()}" for p, b in case["path"]) + ")"


def group_prop(group):
    return "(" + " ∨\n    ".join(path_prop(c) for c in group["cases"]) + ")"


def inject(index, size, value):
    assert 0 <= index < size
    result = value if index == size - 1 else f"Or.inl ({value})"
    for _ in range(index):
        result = f"Or.inr ({result})"
    return result


LEAVES = {}
for gi, group in enumerate(DATA["bins"]):
    for ci, case in enumerate(group["cases"]):
        LEAVES[tuple(tuple(v) for v in case["path"])] = (gi, ci)


def coverage_term(path=(), indent=4):
    if path in LEAVES:
        gi, ci = LEAVES[path]
        value = "⟨" + ", ".join("rfl" for _ in path) + "⟩"
        value = inject(ci, len(DATA["bins"][gi]["cases"]), value)
        return inject(gi, 4, value)
    p = TOP[path]["point"]
    pad = " " * indent
    no = coverage_term(path + ((p, False),), indent + 2)
    yes = coverage_term(path + ((p, True),), indent + 2)
    return (f"(match c {p} with\n"
            f"{pad}| false => {no}\n{pad}| true => {yes})")


def reduction():
    out = f"""import {IMPORT}
import Mathlib

/-!
Four exhaustive families of finite colour patterns for the 108/121 endpoint case.
All four families are supplied with proofs in the same submission. The partition
balances the saved search certificate so every part can be checked within the
ordinary per-file time limit. No claim is made to a new van der Waerden number.

Endpoint argument adapted from @Genbox, merged PR #37885.
Original target reduction: @minimumnz, merged PR #98988.
New case partition and certificates: @Egor-971 with Codex.
-/

namespace {NS}

"""
    for gi, group in enumerate(DATA["bins"], 1):
        body = f"""∀ c : ℕ → Bool, c 108 = true → c 121 = true → c 217 = false →
    (∀ p : ℕ, 108 < p → p < 121 → c p = false) →
    {group_prop(group)} →
    {FORCES}"""
        assert len(body) < 2000
        out += f"/-- Finite colour-pattern family {gi}; every colouring in it has a forbidden progression. -/\ndef H{gi} : Prop :=\n  {body}\n\n"
    out += "private theorem colour_cases (c : ℕ → Bool) :\n  "
    out += " ∨\n  ".join(group_prop(g) for g in DATA["bins"])
    out += " := by\n  exact " + coverage_term() + "\n\n"
    bridge = BASE[BASE.index("private theorem endpoint_blocked_blue"):BASE.index("private theorem finish")]
    out += bridge
    out += f"""theorem main : H1 → H2 → H3 → H4 → {PARENT} := by
  exact fun h1 h2 h3 h4 r h108 h121 gap noRed noBlue =>
    let c : ℕ → Bool := fun i => if h : i < 217 then r ⟨i, h⟩ else false
    let agree : ∀ i : Fin 217, c i.val = r i := fun i => by simp [c, i.isLt]
    let hEnd : c 217 = false := by simp [c]
    let h108' : c 108 = true := (agree 108).trans h108
    let h121' : c 121 = true := (agree 121).trans h121
    let between : ∀ i : ℕ, 108 < i → i < 121 → c i = false :=
      fun i hl hu => (agree ⟨i, by omega⟩).trans (gap ⟨i, by omega⟩ hl hu)
    endpoint_blocked_blue r c agree hEnd noRed noBlue
      ((colour_cases c).elim
        (fun h => h1 c h108' h121' hEnd between h)
        (fun h => h.elim
          (fun h => h2 c h108' h121' hEnd between h)
          (fun h => h.elim
            (fun h => h3 c h108' h121' hEnd between h)
            (fun h => h4 c h108' h121' hEnd between h))))

end {NS}
"""
    # The registry's hypothesis extractor recognizes an unmodified theorem
    # declaration as the end of H4. Keep these helpers public in this namespace.
    out = out.replace("private theorem", "theorem")
    destination = REPO / "reductions" / (RID + ".lean")
    destination.write_text(out)
    (ROOT / "reduction.lean").write_text(out)
    print("Reduction:", len(out.encode()), "bytes")


def hypothesis(group):
    return f"""∀ c : ℕ → Bool, c 108 = true → c 121 = true → c 217 = false →
    (∀ p : ℕ, 108 < p → p < 121 → c p = false) →
    {group_prop(group)} → Forces c"""


def state_expr(case):
    expr = "initial"
    for p, red in case["path"]:
        expr = f"{'choose' if red else 'erase'} ({expr}) {p}"
    return expr


def case_bridge(case):
    j = case["id"]
    params = "\n".join(f"    (h{k} : c {p} = {str(b).lower()})"
                       for k, (p, b) in enumerate(case["path"]))
    compatibility = "starting"
    for k, (p, red) in enumerate(case["path"]):
        if red:
            compatibility = f"choose_compatible ({compatibility}) noRed ⟨by decide, h{k}⟩"
        else:
            compatibility = (f"erase_compatible ({compatibility}) "
                             f"(fun h => Bool.false_ne_true (h{k}.symm.trans h.2))")
    return f"""
private def case{j}Initial : State := {state_expr(case)}

private theorem case{j}_forces (complete : Closed case{j}Initial)
    (c : ℕ → Bool) (hAnchor : c 108 = true) (hRed : c 121 = true)
    (hEnd : c 217 = false) (hBlue : ∀ p : ℕ, 108 < p → p < 121 → c p = false)
{params} : Forces c := by
  exact force121 c hAnchor hRed hEnd hBlue
    (fun noRed noBlue starting => complete c noRed noBlue ({compatibility}))
"""


def group_bridge(group, gi):
    params = "\n".join(f"    (closed{c['id']} : Closed case{c['id']}Initial)" for c in group["cases"])

    def eliminate(index, value):
        case = group["cases"][index]
        projections = ["h" + ".2" * k + (".1" if k < len(case["path"]) - 1 else "")
                       for k in range(len(case["path"]))]
        leaf = f"case{case['id']}_forces closed{case['id']} c a r e b " + " ".join(projections)
        if index == len(group["cases"]) - 1:
            return f"(fun h => {leaf}) {value}"
        return (f"{value}.elim (fun h => {leaf}) "
                f"(fun rest => {eliminate(index + 1, 'rest')})")

    return f"""
private theorem group{gi}_suffices
{params} :
  {hypothesis(group)} := by
  exact fun c a r e b patterns => {eliminate(0, 'patterns')}
"""


def common_base():
    return BASE[:BASE.index("private theorem endpoint_blocked_blue")]


def bridges_test():
    out = common_base()
    for gi, group in enumerate(DATA["bins"], 1):
        out += "".join(case_bridge(c) for c in group["cases"])
        out += group_bridge(group, gi)
    out += "\nend OMA.W315Endpoint121\n"
    out += "\n".join(f"#print axioms OMA.W315Endpoint121.group{gi}_suffices" for gi in range(1, 5))
    # Public helper names allow the diagnostic axiom reports at the end.
    out = out.replace("private ", "")
    (ROOT / "bridges-test.lean").write_text(out)


def pack(bits):
    words = [hex(sum(b << j for j, b in enumerate(bits[i:i+1024])))
             for i in range(0, len(bits), 1024)]
    return "#[" + ",".join(words) + "]"


def proofs():
    tape = (OLD / "rank-tape.bin").read_bytes()
    gates = [line.split() for line in (OLD / "rank-gates.tsv").read_text().splitlines()]
    original = (OLD / "fast-certificate.lean").read_text()
    i = original.index("def instructions :")
    instructions = original[i:original.index("set_option maxHeartbeats 0 in", i)]
    cert = """
private structure Cert where
  start : Nat
  stop : Nat
  may : Nat
  red : Nat
  bits : Array Nat
  length : Nat
private abbrev OK (d : Cert) : Prop :=
  withSlice d.bits d.length (fromBoard d.may d.red) 64 0 ≠ 0
private def cert {d : Cert} (h : OK d) : Gate :=
  gateOfSlice d.start d.stop d.may d.red d.bits d.length h
"""
    for gi, group in enumerate(DATA["bins"], 1):
        out = common_base().replace("import " + IMPORT,
                                    "import OMAReductions.R_" + re.sub(r"[^A-Za-z0-9]", "_", RID), 1)
        out += "".join(case_bridge(c) for c in group["cases"])
        out += group_bridge(group, gi)
        out += cert
        for j in group["gates"]:
            a, z, may, red, _ = gates[j]
            a, z = int(a), int(z)
            out += f"\nset_option maxRecDepth 16000 in\nprivate theorem h{j} : OK ⟨{a},{z},{may},{red},{pack(tape[a:z-1])},{z-1-a}⟩ := by decide +kernel\n"
        out += "\n" + "".join(f"private def g{j} := cert h{j}\n" for j in group["gates"])
        out += "\nprivate def allGates : Array Gate := #[" + ",".join(f"g{j}" for j in group["gates"]) + "]\n"
        out += instructions
        for case in group["cases"]:
            j, a = case["id"], case["start_bit"]
            out += f"""
set_option maxHeartbeats 0 in
set_option maxRecDepth 16000 in
private theorem case{j}_checked : verifyWith topAction allGates case{j}Initial 192 {a} ≠ 0 := by
  decide +kernel

private theorem case{j}_closed : Closed case{j}Initial :=
  verifyWith_sound topAction allGates (actions_sound (sparseWord instructions 942) 1434773)
    192 case{j}Initial {a} case{j}_checked
"""
        out += "\nend OMA.W315Endpoint121\n\n"
        args = " ".join(f"OMA.W315Endpoint121.case{c['id']}_closed" for c in group["cases"])
        out += f"theorem OMA.solution : {NS}.H{gi} :=\n  OMA.W315Endpoint121.group{gi}_suffices {args}\n"
        out = out.replace("private ", "")
        out = re.sub(r"0x[0-9a-f]+", lambda m: hex(int(m[0], 16)), out)
        target = REPO / "proofs" / (RID + f".H{gi}.lean")
        target.write_text(out)
        (ROOT / f"group{gi}.lean").write_text(out)
        assert len(out.encode()) < 512 * 1024
        print(f"Group {gi}: {len(out.encode())} bytes; {len(group['gates'])} certified subtrees")


if __name__ == "__main__":
    (REPO / "proofs").mkdir(parents=True, exist_ok=True)
    (REPO / "reductions").mkdir(parents=True, exist_ok=True)
    reduction()
    bridges_test()
    proofs()
