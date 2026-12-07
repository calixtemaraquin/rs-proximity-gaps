import json

import pytest

from search.lower import best_line
from verify.check import bad_challenges


@pytest.mark.parametrize("w", [1, 2, 3])
def test_rs8_4_witness(w):
    res = best_line(17, 8, 4, w, seconds=3, seed=0)
    assert 2 <= res["max_bad"] <= (2, 7, 17)[w - 1]
    assert res["exhaustive"] is False and res["method"] == "lower" and res["kernel"] == "numpy"
    assert bad_challenges(17, res["domain"], 4, w, res["u0"], res["u1"]) == res["bad"]
    assert len(res["bad"]) == res["max_bad"]


def test_rs16_8_smoke():  # the real use case: no exhaustive search exists here
    res = best_line(17, 16, 8, 4, seconds=3, seed=0)
    assert res["max_bad"] >= 2 and res["exhaustive"] is False and res["method"] == "lower"
    assert bad_challenges(17, res["domain"], 8, 4, res["u0"], res["u1"]) == res["bad"]
    assert len(res["bad"]) == res["max_bad"]


def test_result_dumps_and_budget():
    res = best_line(17, 8, 4, 2, seconds=1, seed=1)
    json.dumps(res)
    assert res["seconds"] < 10 and res["lines"] >= 1


@pytest.mark.parametrize("w", [0, 4])
def test_budget_out_of_range(w):
    with pytest.raises(ValueError):
        best_line(17, 8, 4, w, seconds=1, seed=0)
