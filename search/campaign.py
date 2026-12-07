"""Resumable campaign: run the table cells one by one, one result file per cell."""
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

from search.kernel import run_kernel
from search.lower import best_line

KEYS = ("n", "k", "p", "w", "method", "kernel", "exhaustive", "max_bad", "domain", "u0", "u1", "bad",
        "lines", "seconds")


def _build_cells():
    cells = []  # (table, n, k, p, w, method, host)
    P1 = (17, 41, 73, 89, 97, 113, 137, 193)
    for p in P1:
        for w in (1, 2, 3):
            cells.append((1, 8, 4, p, w, "functionals", "laptop"))
            if p <= 113:
                cells.append((1, 8, 4, p, w, "lines", "laptop"))
            elif p == 137 or w == 3:
                cells.append((1, 8, 4, p, w, "lines", "ryzen"))
            if w <= 2 or p == 17:
                cells.append((1, 8, 4, p, w, "incidence", "laptop"))
    for w in range(1, 6):
        cells += [(2, 8, 2, 17, w, "functionals", "laptop"), (2, 8, 2, 17, w, "lines", "laptop")]
    cells += [(2, 8, 2, 17, w, "incidence", "laptop") for w in (1, 2, 3)]
    cells += [(3, 8, 1, 17, w, "incidence", "laptop") for w in (1, 2, 3)]
    cells += [(3, 8, 1, 17, 4, "incidence", "ryzen")]
    cells += [(3, 8, 1, 17, w, "lower", "laptop") for w in (5, 6)]
    cells += [(4, 16, 8, 17, w, "incidence", "laptop") for w in (1, 2, 3)]
    cells += [(4, 16, 8, 17, w, "lower", "laptop") for w in (4, 5, 6, 7)]
    cells += [(4, 16, 8, 97, w, "incidence", "laptop") for w in (1, 2)]
    cells += [(4, 16, 8, 97, w, "lower", "laptop") for w in (3, 4, 5, 6, 7)]
    # cheap first; within a table the slow `lines` cells come last
    return sorted(cells, key=lambda c: (c[0], c[5] == "lines", c[3], c[4], c[5]))


CELLS = _build_cells()


def cell_name(cell):
    _, n, k, p, w, method, _ = cell
    return f"rs{n}-{k}_p{p}_w{w}_{method}"


def _valid(path, cell):
    _, n, k, p, w, method, _ = cell
    try:
        d = json.loads(path.read_text())
        return all(key in d for key in KEYS) and (d["n"], d["k"], d["p"], d["w"], d["method"]) == (n, k, p, w, method)
    except (OSError, ValueError, TypeError):
        return False


def run_cell(cell, out_dir, threads=None, lower_seconds=600):
    _, n, k, p, w, method, _ = cell
    out_dir = Path(out_dir)
    path = out_dir / f"{cell_name(cell)}.json"
    if _valid(path, cell):
        return path
    if method == "lower":
        res = best_line(p, n, k, w, seconds=lower_seconds, seed=0)
    else:
        res = run_kernel(method, p, n, k, w, threads)
    out_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, suffix=".tmp")
    try:
        with os.fdopen(fd, "w") as f:
            json.dump({key: res[key] for key in KEYS}, f, indent=2)
            f.write("\n")
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(prog="search.campaign")
    ap.add_argument("--host", choices=("laptop", "ryzen"))
    ap.add_argument("--only")
    ap.add_argument("--out-dir", default="results/runs")
    ap.add_argument("--threads", type=int)
    ap.add_argument("--lower-seconds", type=int, default=600)
    a = ap.parse_args(argv)
    cells = CELLS
    if a.only:
        names = a.only.split(",")
        unknown = sorted(set(names) - {cell_name(c) for c in CELLS})
        if unknown:
            print("unknown cell(s): " + ", ".join(unknown), file=sys.stderr)
            return 2
        cells = [c for c in cells if cell_name(c) in names]
    elif not a.host:
        print("--host is required without --only", file=sys.stderr)
        return 2
    if a.host:
        cells = [c for c in cells if c[6] == a.host]
    failed = 0
    for c in cells:
        name = cell_name(c)
        path = Path(a.out_dir) / f"{name}.json"
        try:
            skipped = _valid(path, c)
            run_cell(c, a.out_dir, a.threads, a.lower_seconds)
            d = json.loads(path.read_text())
            print(f"{name} {'skipped' if skipped else 'done'} max_bad={d['max_bad']} seconds={d['seconds']:.2f}",
                  flush=True)
        except Exception as e:  # keep going: one failing cell must not stop the campaign
            failed += 1
            print(f"{name} FAILED {type(e).__name__}: {e}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
