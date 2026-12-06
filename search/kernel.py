"""Compile and run the C kernels (search/{name}.c) and turn their output into the common result format."""
import json
import subprocess
import time
from pathlib import Path

from search.lines import _check_budget, bad_on_line
from search.rs import parity_check, subgroup, word_from_syndrome

ROOT = Path(__file__).resolve().parent.parent


def _build(name):
    src, exe = ROOT / "search" / f"{name}.c", ROOT / "build" / name
    if not exe.exists() or exe.stat().st_mtime < src.stat().st_mtime:
        exe.parent.mkdir(exist_ok=True)
        subprocess.run(["gcc", "-O3", "-march=native", "-fopenmp", str(src), "-o", str(exe)], check=True)
    return exe


def run_kernel(name, p, n, k, w, threads=None):
    _check_budget(n, k, w)
    exe = _build(name)
    t0 = time.perf_counter()
    proc = subprocess.run([str(exe), *map(str, (p, n, k, w, threads or 0))], capture_output=True, text=True)
    seconds = time.perf_counter() - t0
    if proc.returncode:
        raise RuntimeError(f"{name} kernel failed ({proc.returncode}): {proc.stderr.strip()}")
    out = json.loads(proc.stdout.strip().splitlines()[-1])
    H = parity_check(p, n, k)
    bad = bad_on_line(p, n, k, w, out["s0"], out["d"])
    if len(bad) != out["max_bad"]:
        raise RuntimeError(f"kernel counts {out['max_bad']} bad challenges, recount finds {len(bad)}")
    return {"n": n, "k": k, "p": p, "w": w, "method": name, "kernel": "c", "exhaustive": True,
            "max_bad": out["max_bad"], "domain": subgroup(p, n),
            "u0": [int(x) for x in word_from_syndrome(p, H, out["s0"])],
            "u1": [int(x) for x in word_from_syndrome(p, H, out["d"])],
            "bad": bad, "lines": out["lines"], "seconds": seconds}
