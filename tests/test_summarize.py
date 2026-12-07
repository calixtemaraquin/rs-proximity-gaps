import json
import shutil

import pytest

from search.campaign import CELLS, run_cell
from search.summarize import main, summarize


@pytest.fixture(scope="module")
def base(tmp_path_factory):
    d = tmp_path_factory.mktemp("base")
    for name in ("lines", "functionals", "incidence"):
        run_cell((1, 8, 4, 17, 2, name, "laptop"), d)
    run_cell((4, 16, 8, 17, 4, "lower", "laptop"), d, lower_seconds=2)
    return d


@pytest.fixture
def runs(base, tmp_path):
    d = tmp_path / "runs"
    shutil.copytree(base, d)
    return d


def tamper(path, **changes):
    data = json.loads(path.read_text())
    data.update(changes)
    path.write_text(json.dumps(data))
    return data


def test_empty_dir_all_not_computed(tmp_path):
    text, ok = summarize(tmp_path)
    n_cells = len({(c[1], c[2], c[3], c[4]) for c in CELLS})
    assert ok and f"not computed: {n_cells}" in text and "7 (exact" not in text


def test_two_methods_exact(runs):
    text, ok = summarize(runs)
    assert ok and "7 (exact)" in text


def test_mismatch(runs):
    tamper(runs / "rs8-4_p17_w2_functionals.json", max_bad=6)
    text, ok = summarize(runs)
    assert not ok and "MISMATCH" in text


def test_bad_witness(runs):
    p = runs / "rs8-4_p17_w2_lines.json"
    d = json.loads(p.read_text())
    d["u0"][0] = (d["u0"][0] + 1) % 17
    p.write_text(json.dumps(d))
    text, ok = summarize(runs)
    assert not ok and "BAD WITNESS" in text and "7 (exact)" not in text


def test_single_lower_is_lower_bound(runs):
    text, ok = summarize(runs)
    assert ok and "≥ " in text


def test_lower_above_exhaustive_is_mismatch(runs):
    for m in ("lines", "functionals"):
        (runs / f"rs8-4_p17_w2_{m}.json").unlink()
    (runs / "rs8-4_p17_w2_incidence.json").rename(runs / "x.json")
    d = tamper(runs / "x.json", method="lower", exhaustive=False, max_bad=7)
    inc = dict(d, method="incidence", exhaustive=True, max_bad=6)
    (runs / "rs8-4_p17_w2_incidence.json").write_text(json.dumps(inc))
    text, ok = summarize(runs)
    assert not ok and "MISMATCH" in text


def test_one_method(runs):
    (runs / "rs8-4_p17_w2_lines.json").unlink()
    (runs / "rs8-4_p17_w2_functionals.json").unlink()
    text, ok = summarize(runs)
    assert ok and "7 (exact (1 method))" in text


def test_control_failed(runs):
    for f in runs.glob("rs8-4_p17_w2_*.json"):
        tamper(f, max_bad=9)
    text, ok = summarize(runs)
    assert not ok and "CONTROL FAILED" in text


def test_garbage_file(runs):
    (runs / "junk.json").write_text("{not json")
    (runs / "short.json").write_text('{"n": 8}')
    text, ok = summarize(runs)
    assert not ok and "Problems" in text and "junk.json" in text and "short.json" in text


def test_deterministic(runs):
    assert summarize(runs) == summarize(runs)


def test_cli_writes_file_and_exit_code(runs, tmp_path):
    out = tmp_path / "out" / "SUMMARY.md"
    assert main(["--runs", str(runs), "--out", str(out)]) == 0 and out.exists()
    (runs / "junk.json").write_text("x")
    assert main(["--runs", str(runs), "--out", str(out)]) == 1
    assert "Problems" in out.read_text()
