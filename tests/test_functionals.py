import pytest

from search.kernel import run_kernel
from verify.check import bad_challenges, max_bad_naive


@pytest.mark.parametrize("p,n,k,w", [(7, 3, 1, 1), (5, 4, 2, 1), (5, 4, 1, 1), (5, 4, 1, 2)])
def test_matches_naive(p, n, k, w):
    assert run_kernel("functionals", p, n, k, w)["max_bad"] == max_bad_naive(p, n, k, w)


@pytest.mark.parametrize("p,w,expected",
    [(17, 1, 2), (17, 2, 7), (17, 3, 17), (41, 1, 2), (41, 2, 6), (41, 3, 41), (73, 3, 54)])
def test_rs84(p, w, expected):                           # 54 : value of lines.c at p = 73
    res = run_kernel("functionals", p, 8, 4, w)
    assert res["max_bad"] == expected == len(res["bad"])
    assert bad_challenges(p, res["domain"], 4, w, res["u0"], res["u1"]) == res["bad"]


@pytest.mark.parametrize("w", [1, 2, 3])                 # 120 and 560 subsets T
def test_matches_lines_rs16_12(w):
    assert run_kernel("functionals", 17, 16, 12, w)["max_bad"] == run_kernel("lines", 17, 16, 12, w)["max_bad"]


def test_threads_do_not_change_result():
    assert run_kernel("functionals", 41, 8, 4, 2, threads=1)["max_bad"] \
        == run_kernel("functionals", 41, 8, 4, 2, threads=4)["max_bad"]

