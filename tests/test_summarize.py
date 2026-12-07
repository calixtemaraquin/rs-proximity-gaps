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
    v = json.loads((runs / "rs16-8_p17_w4_lower.json").read_text())["max_bad"]
    text, ok = summarize(runs)
    assert ok and f"≥ {v} [4..16]" in text


def test_interval_shown(runs):
    text, ok = summarize(runs)
    assert ok and "7 (exact) [2..8]" in text and "not computed [1..2]" in text
    assert "Exact cells not determined by the cited theorems: p = 17, w = 2" in text


def test_interval_determined_by_theorem(tmp_path):
    text, _ = summarize(tmp_path)
    assert "not computed [=" in text and "Cells determined by a theorem" in text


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


def test_lower_above_hi_fails(runs):
    tamper(runs / "rs16-8_p17_w4_lower.json", max_bad=17)
    text, ok = summarize(runs)
    assert not ok and "CONTROL FAILED" in text


def test_exhaustive_below_lo_fails(runs):
    for f in runs.glob("rs8-4_p17_w2_*.json"):
        tamper(f, max_bad=1)
    text, ok = summarize(runs)
    assert not ok and "CONTROL FAILED" in text


def test_monotonicity_violated(runs):
    # a w = 3 exhaustive file with a value (5) below the exact value 7 at w = 2 breaks monotonicity
    base_w3 = {"n": 8, "k": 4, "p": 17, "w": 3}
    d = json.loads((runs / "rs8-4_p17_w2_lines.json").read_text())
    d.update(base_w3, method="lines", max_bad=5)
    (runs / "rs8-4_p17_w3_lines.json").write_text(json.dumps(d))
    text, ok = summarize(runs)
    assert not ok and "CONTROL FAILED" in text


def test_exhaustive_flag_not_boolean(runs):
    for m in ("lines", "functionals"):
        (runs / f"rs8-4_p17_w2_{m}.json").unlink()
    tamper(runs / "rs8-4_p17_w2_incidence.json", exhaustive=1)
    text, ok = summarize(runs)
    assert not ok and "not a JSON boolean" in text and "7 (exact" not in text


def test_three_exhaustive_one_disagrees(runs):
    tamper(runs / "rs8-4_p17_w2_lines.json", max_bad=5)
    text, ok = summarize(runs)
    assert not ok and "MISMATCH" in text


@pytest.mark.parametrize("change", [{"max_bad": "7"}, {"max_bad": -1}, {"k": 8}, {"w": 4}, {"w": 0}, {"n": -8}])
def test_malformed_values_go_to_problems(runs, change):
    tamper(runs / "rs8-4_p17_w2_lines.json", **change)
    text, ok = summarize(runs)
    assert not ok and "Problems" in text and "rs8-4_p17_w2_lines.json" in text


def test_filename_mismatch(runs):
    (runs / "rs8-4_p17_w2_lines.json").rename(runs / "rs8-4_p17_w1_lines.json")
    text, ok = summarize(runs)
    assert not ok and "rs8-4_p17_w1_lines.json: file name" in text


def test_lower_claiming_exhaustive(runs):
    tamper(runs / "rs16-8_p17_w4_lower.json", exhaustive=True)
    text, ok = summarize(runs)
    assert not ok and "claims to be exhaustive" in text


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
