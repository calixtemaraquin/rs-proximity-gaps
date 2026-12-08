"""The committed summary and the tables of the README are what the stored result files give."""
from pathlib import Path

import pytest

from search.summarize import summarize

ROOT = Path(__file__).resolve().parent.parent
pytestmark = pytest.mark.slow  # re-checks the 91 stored pairs of words: about two minutes


@pytest.fixture(scope="module")
def summary():
    text, ok = summarize(ROOT / "results" / "runs")
    assert ok
    return text


def test_summary_file_is_current(summary):
    assert summary == (ROOT / "results" / "SUMMARY.md").read_text()


def test_readme_tables_are_those_of_the_summary(summary):
    readme = (ROOT / "README.md").read_text()
    block = readme.split("<!-- tables:begin -->")[1].split("<!-- tables:end -->")[0]
    # per code, the README keeps the heading (one level lower) and the table
    tables = ["#" + x if x.startswith("## RS[") else x
              for x in summary.splitlines() if x.startswith(("## RS[", "|"))]
    assert [x for x in block.splitlines() if x] == tables
    assert summary.split("## Totals\n\n")[1].splitlines()[0] in readme
