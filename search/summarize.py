"""Re-verify every result file and write the certified summary (results/SUMMARY.md)."""
import argparse
import json
import sys
from collections import Counter, defaultdict
from math import comb
from pathlib import Path

from search.bounds import known_bounds
from search.campaign import CELLS, KEYS
from verify.check import check_file

EXHAUSTIVE_METHODS = ("lines", "functionals", "incidence")
INT_KEYS = ("n", "k", "p", "w", "max_bad")


def _load(path):
    """Return (result, None) or (None, reason)."""
    try:
        d = json.loads(path.read_text())
    except (OSError, ValueError) as e:
        return None, f"unreadable ({type(e).__name__})"
    if not isinstance(d, dict):
        return None, "not a JSON object"
    missing = [k for k in KEYS if k not in d]
    if missing:
        return None, "missing keys: " + ", ".join(missing)
    if any(type(d[k]) is not int for k in INT_KEYS) or not isinstance(d["method"], str):
        return None, "bad field types"
    if any(d[k] < 0 for k in INT_KEYS):
        return None, "negative integer"
    n, k, w = d["n"], d["k"], d["w"]
    if not (1 <= k < n and 1 <= w <= n - k - 1 and d["p"] >= 2):
        return None, "parameters out of range"
    if path.name != f"rs{n}-{k}_p{d['p']}_w{w}_{d['method']}.json":
        return None, "file name does not match its content"
    if d["method"] == "lower" and d["exhaustive"] is True:
        return None, "lower result claims to be exhaustive"
    if not isinstance(d["exhaustive"], bool):  # reported and rejected for every method name
        return None, "exhaustive flag is not a JSON boolean"
    d["exhaustive"] = d["exhaustive"] and d["method"] in EXHAUSTIVE_METHODS
    return d, None


def _witness_ok(path):
    try:
        return bool(check_file(path))
    except Exception:
        return False


def _cell_status(results):
    exh = [r for r in results if r["exhaustive"]]
    low = [r for r in results if not r["exhaustive"]]
    flags = []
    if not results:
        return "not computed", None, flags
    if exh:
        vals = {r["max_bad"] for r in exh}
        value = max(vals)
        if len(vals) > 1 or any(r["max_bad"] > min(vals) for r in low):
            flags.append("MISMATCH")
        base = "exact" if len({r["method"] for r in exh}) >= 2 else "exact (1 program)"
        return base, value, flags
    return "≥", max(r["max_bad"] for r in low), flags


def summarize(runs_dir):
    runs_dir = Path(runs_dir)
    problems = []
    cells = defaultdict(list)  # (n, k, p, w) -> [(path, result)]
    for path in sorted(runs_dir.glob("*.json")):
        d, err = _load(path)
        if err:
            problems.append(f"{path.name}: {err}")
        else:
            cells[(d["n"], d["k"], d["p"], d["w"])].append((path, d))
    order = []  # codes in table order, then extras
    for c in CELLS:
        if (c[1], c[2]) not in order:
            order.append((c[1], c[2]))
    for nk in sorted({key[:2] for key in cells} - set(order)):
        order.append(nk)
    keys = sorted({(c[1], c[2], c[3], c[4]) for c in CELLS} | set(cells))

    bounds = {}
    info = {}  # key -> (base, value, flags, methods)
    for key in keys:
        n, k, p, w = key
        files = cells.get(key, [])
        base, value, flags = _cell_status([d for _, d in files])
        if any(not _witness_ok(path) for path, _ in files):
            flags.append("BAD WITNESS")
        lo, hi = bounds[key] = known_bounds(n, k, p, w)
        ctrl = any(d["max_bad"] > hi or (d["exhaustive"] and d["max_bad"] < lo) for _, d in files)
        info[key] = [base, value, flags, sorted({d["method"] for _, d in files}), ctrl]
    # for w1 < w2 (same n, k, p) every value at w1 must be <= the exact value at w2
    for k1, k2 in ((a, b) for a in keys for b in keys if a[:3] == b[:3] and a[3] < b[3]):
        if (info[k2][0].startswith("exact") and "MISMATCH" not in info[k2][2]
                and info[k1][1] is not None and info[k1][1] > info[k2][1]):
            info[k1][4] = info[k2][4] = True
    flags_of, entry, stat = {}, {}, {}
    for key, (base, value, flags, methods, ctrl) in info.items():
        fl = flags + (["CONTROL FAILED"] if ctrl else [])
        flags_of[key] = fl
        if base == "not computed":
            text, st = base, base
        elif base == "≥":
            text, st = f"≥ {value}", "≥ B"
        elif base == "exact" and fl:  # a flagged cell is never shown as plain exact
            text, st = str(value), ""
        else:
            text, st = f"{value} ({base})", base
        lo, hi = bounds[key]
        entry[key] = " ".join([text, f"[={hi}]" if lo == hi else f"[{lo}..{hi}]"] + fl)
        stat[key] = " ".join(([st] if st else []) + fl)
    ok = not problems and not any(flags_of.values())

    out = ["# Exact maximal number of bad challenges B(p, n, k, w)", ""]
    totals = Counter()
    for n, k in order:
        r = n - k
        ps = sorted({key[2] for key in keys if key[:2] == (n, k)})
        ws = sorted({key[3] for key in keys if key[:2] == (n, k)})
        out += [f"## RS[{n}, {k}]", "", "| w | C(n, w) | unique decoding | " + " | ".join(f"p = {p}" for p in ps) + " |",
                "|---|---|---|" + "---|" * len(ps)]
        for w in ws:
            row = [entry.get((n, k, p, w), "-") for p in ps]
            out.append(f"| {w} | {comb(n, w)} | {'yes' if 2 * w < r + 1 else ''} | " + " | ".join(row) + " |")
        out.append("")
        notes, below, fixed = [], [], []
        for key in keys:
            if key[:2] != (n, k):
                continue
            lo, hi = bounds[key]
            cell = f"p = {key[2]}, w = {key[3]}"
            if info[key][0].startswith("exact") and not flags_of[key] and info[key][1] < hi:
                below.append(cell)
            if lo == hi:
                fixed.append(cell)
            totals[stat[key]] += 1
            if stat[key] != "exact":
                notes.append(f"- p = {key[2]}, w = {key[3]}: {entry[key]}; methods: "
                             + (", ".join(info[key][3]) or "none"))
        if below:
            out += ["Exhaustive values strictly below the proved upper bound `hi`; they rest on the exhaustive search, "
                    "the other exhaustive values being fixed by the stored witness and the cited upper bound: "
                    + "; ".join(below), ""]
        if fixed:
            out += ["Cells determined by a theorem (lo = hi): " + "; ".join(fixed), ""]
        out += (["Cells that are not plain `exact`:", ""] + notes + [""]) if notes else []
    out += ["## Totals", "", "; ".join(f"{s}: {c}" for s, c in sorted(totals.items())), ""]
    if not ok:
        out += ["## Problems", ""]
        out += [f"- {p}" for p in problems]
        out += [f"- RS[{k[0]}, {k[1]}] p = {k[2]} w = {k[3]}: {' '.join(fl)}"
                for k, fl in sorted(flags_of.items()) if fl]
        out.append("")
    out += ["## Legend", "",
            "- `[lo..hi]`: interval proved in the literature (`search/bounds.py`, `PRIOR_ART.md`); `[=v]` when a theorem fixes the value.",
            "- `exact`: at least two separately written exhaustive programs agree, every witness passes the independent checker and the controls pass; `lines` and `functionals` are two programs for the same method (the same family of lines, counted differently), `incidence` is the other method.",
            "- `exact (1 program)`: a single exhaustive program; not independently confirmed.",
            "- `≥ B`: only non-exhaustive searches; B is a lower bound.",
            "- `MISMATCH`: exhaustive results disagree, or a lower bound exceeds an exhaustive value.",
            "- `BAD WITNESS`: a stored witness fails the independent check.",
            "- `CONTROL FAILED`: an exhaustive value outside the proved interval, a lower bound above it, or a value at a smaller w above an exact value at a larger w.",
            "- `not computed`: no result file.",
            "- unique decoding: rows with 2w < n - k + 1.", ""]
    return "\n".join(out), ok


def main(argv=None):
    ap = argparse.ArgumentParser(prog="search.summarize")
    ap.add_argument("--runs", default="results/runs")
    ap.add_argument("--out", default="results/SUMMARY.md")
    a = ap.parse_args(argv)
    if not Path(a.runs).is_dir():
        ap.error(f"--runs: no such directory: {a.runs}")  # exit code 2, message on stderr, nothing written
    text, ok = summarize(a.runs)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(text)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
