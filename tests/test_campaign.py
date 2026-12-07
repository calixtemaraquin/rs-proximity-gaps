import json
import os

from search import campaign
from search.campaign import CELLS, cell_name, main, run_cell

CELL = (0, 8, 4, 17, 2, "lines", "laptop")
KEYS = {"n", "k", "p", "w", "method", "kernel", "exhaustive", "max_bad", "domain", "u0", "u1", "bad",
        "lines", "seconds"}


def test_cells_layout():
    assert len(CELLS) == 96 and len(set(CELLS)) == 96
    assert sum(c[6] == "ryzen" for c in CELLS) == 5
    assert all(1 <= c[4] <= c[1] - c[2] - 1 for c in CELLS)
    assert len({cell_name(c) for c in CELLS}) == 96
    assert cell_name(CELL) == "rs8-4_p17_w2_lines"
    t1 = [c for c in CELLS if c[0] == 1]
    assert len(t1) == 63
    first_lines = next(i for i, c in enumerate(CELLS) if c[0] == 1 and c[5] == "lines")
    assert all(c[5] == "lines" for c in CELLS[first_lines:] if c[0] == 1)


def test_run_cell_writes_skips_and_repairs(tmp_path):
    path = run_cell(CELL, tmp_path / "sub")
    data = json.loads(path.read_text())
    assert set(data) == KEYS and data["max_bad"] == 7 and data["method"] == "lines"
    assert [p.name for p in path.parent.iterdir()] == ["rs8-4_p17_w2_lines.json"]
    os.utime(path, (1, 1))
    run_cell(CELL, tmp_path / "sub")
    assert path.stat().st_mtime == 1
    path.write_text('{"n": 8')
    run_cell(CELL, tmp_path / "sub")
    assert json.loads(path.read_text())["max_bad"] == 7
    data["w"] = 1  # wrong cell
    path.write_text(json.dumps(data))
    run_cell(CELL, tmp_path / "sub")
    assert json.loads(path.read_text())["w"] == 2


def test_run_lower_cell(tmp_path):
    path = run_cell((4, 16, 8, 17, 4, "lower", "laptop"), tmp_path, lower_seconds=2)
    assert json.loads(path.read_text())["exhaustive"] is False


def test_main_only(tmp_path, capsys):
    assert main(["--only", "rs8-4_p17_w1_functionals", "--out-dir", str(tmp_path)]) == 0
    assert (tmp_path / "rs8-4_p17_w1_functionals.json").exists()
    assert "done" in capsys.readouterr().out
    assert main(["--only", "rs8-4_p17_w1_functionals", "--out-dir", str(tmp_path)]) == 0
    assert "skipped" in capsys.readouterr().out


def test_main_unknown_name_runs_nothing(tmp_path):
    assert main(["--only", "rs8-4_p17_w1_functionals,nope", "--out-dir", str(tmp_path)]) != 0
    assert list(tmp_path.iterdir()) == []


def test_main_failure_continues(tmp_path, monkeypatch, capsys):
    real = campaign.run_kernel

    def flaky(name, p, n, k, w, threads=None):
        if name == "functionals":
            raise RuntimeError("boom")
        return real(name, p, n, k, w, threads)

    monkeypatch.setattr(campaign, "run_kernel", flaky)
    names = "rs8-4_p17_w1_functionals,rs8-4_p17_w1_incidence"
    assert main(["--only", names, "--out-dir", str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "boom" in out and (tmp_path / "rs8-4_p17_w1_incidence.json").exists()
