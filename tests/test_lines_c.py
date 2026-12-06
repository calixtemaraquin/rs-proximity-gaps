import pytest

from search.kernel import run_kernel
from search.lines import max_bad_lines
from verify.check import bad_challenges


@pytest.mark.parametrize("p,w,expected", [(17, 1, 2), (17, 2, 7), (17, 3, 17), (41, 1, 2), (41, 2, 6), (41, 3, 41)])
def test_rs84(p, w, expected):
    res = run_kernel("lines", p, 8, 4, w)
    assert res["max_bad"] == expected == len(res["bad"])
    assert bad_challenges(p, res["domain"], 4, w, res["u0"], res["u1"]) == res["bad"]


@pytest.mark.parametrize("w", [1, 2, 3])                 # w = 2 : 120 T ; w = 3 : 560 T
def test_wide_bitsets_rs16_12(w):
    assert run_kernel("lines", 17, 16, 12, w)["max_bad"] == max_bad_lines(17, 16, 12, w)["max_bad"]


def test_threads_do_not_change_result():
    assert run_kernel("lines", 41, 8, 4, 2, threads=1)["max_bad"] == run_kernel("lines", 41, 8, 4, 2, threads=4)["max_bad"]


def test_bad_parameters_fail_cleanly():
    with pytest.raises(ValueError):
        run_kernel("lines", 17, 8, 4, 4)          # budget outside 1..r-1
    with pytest.raises(RuntimeError):
        run_kernel("lines", 19, 8, 4, 2)          # 8 does not divide 18
