import pytest

from search.kernel import run_kernel
from verify.check import bad_challenges, max_bad_naive


@pytest.mark.parametrize("p,n,k,w", [(7, 3, 1, 1), (5, 4, 2, 1), (5, 4, 1, 1), (5, 4, 1, 2)])
def test_matches_naive(p, n, k, w):
    assert run_kernel("incidence", p, n, k, w)["max_bad"] == max_bad_naive(p, n, k, w)


@pytest.mark.parametrize("p,w,expected", [(17, 1, 2), (17, 2, 7), (17, 3, 17), (41, 1, 2), (41, 2, 6)])
def test_rs84(p, w, expected):
    res = run_kernel("incidence", p, 8, 4, w)
    assert res["max_bad"] == expected
    assert bad_challenges(p, res["domain"], 4, w, res["u0"], res["u1"]) == res["bad"]


@pytest.mark.parametrize("w", [1, 2])  # 120 T at w = 2
def test_wide_bitsets_match_lines_rs16_12(w):
    assert run_kernel("incidence", 17, 16, 12, w)["max_bad"] == run_kernel("lines", 17, 16, 12, w)["max_bad"]


@pytest.mark.parametrize("w", [1, 2])  # first case out of reach of method 1
def test_rs16_8_witness_verifies(w):
    res = run_kernel("incidence", 17, 16, 8, w)
    assert bad_challenges(17, res["domain"], 8, w, res["u0"], res["u1"]) == res["bad"]
    assert len(res["bad"]) == res["max_bad"] >= 2
