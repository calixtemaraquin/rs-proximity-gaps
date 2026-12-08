import json

import pytest

from search.lines import bad_on_line, max_bad_lines
from search.rs import parity_check, subgroup, word_from_syndrome
from verify.check import bad_challenges, max_bad_naive


@pytest.mark.parametrize("p,n,k,w", [(7, 3, 1, 1), (5, 4, 2, 1), (5, 4, 1, 1), (5, 4, 1, 2)])
@pytest.mark.parametrize("symmetry", [True, False])
def test_matches_naive(p, n, k, w, symmetry):
    assert max_bad_lines(p, n, k, w, symmetry=symmetry)["max_bad"] == max_bad_naive(p, n, k, w)


@pytest.mark.parametrize("w,expected", [(1, 2), (2, 7), (3, 17)])
@pytest.mark.parametrize("symmetry", [True, False])
def test_rs84_p17(w, expected, symmetry):
    res = max_bad_lines(17, 8, 4, w, symmetry=symmetry)
    assert res["max_bad"] == expected
    assert bad_challenges(17, res["domain"], 4, w, res["u0"], res["u1"]) == res["bad"]
    assert len(res["bad"]) == expected


def test_result_format():
    res = max_bad_lines(5, 4, 1, 2)
    assert set(res) == {"n", "k", "p", "w", "method", "kernel", "exhaustive", "max_bad",
                        "domain", "u0", "u1", "bad", "lines"}
    assert (res["method"], res["kernel"], res["exhaustive"]) == ("lines", "numpy", True)
    assert res["domain"] == subgroup(5, 4) and res["lines"] > 0
    json.dumps(res)


def test_bad_on_line_known():
    assert bad_on_line(17, 8, 4, 2, (1, 0, 14, 2), (0, 1, 1, 15)) == [2, 5, 9, 10, 11, 14, 16]


def test_wide_bitsets_rs16_12():  # 120 subsets T: more than one 64-bit word
    res = max_bad_lines(17, 16, 12, 2)
    assert bad_challenges(17, res["domain"], 12, 2, res["u0"], res["u1"]) == res["bad"]
    assert len(res["bad"]) == res["max_bad"] >= 2


def test_bad_on_line_without_table_rs16_8():  # p^r = 17^8: no table possible
    H = parity_check(17, 16, 8)
    s0, d = (1, 0, 0, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0, 0, 0)
    u0, u1 = word_from_syndrome(17, H, s0), word_from_syndrome(17, H, d)
    assert bad_on_line(17, 16, 8, 3, s0, d) == bad_challenges(17, subgroup(17, 16), 8, 3, u0, u1)


@pytest.mark.parametrize("w", [0, 4, 5])
def test_budget_out_of_range(w):
    with pytest.raises(ValueError):
        max_bad_lines(17, 8, 4, w)
    with pytest.raises(ValueError):
        bad_on_line(17, 8, 4, w, (0,) * 4, (1, 0, 0, 0))


@pytest.mark.slow
@pytest.mark.parametrize("w,expected", [(1, 2), (2, 6), (3, 41)])
def test_rs84_p41(w, expected):
    assert max_bad_lines(41, 8, 4, w)["max_bad"] == expected
