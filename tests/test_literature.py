"""Exact values published for toy codes (PRIOR_ART.md, section 5): the kernels must reproduce them."""
import pytest

from search.bounds import known_bounds
from search.kernel import run_kernel

CASES = [(5, 4, 2, 1, 4), (7, 6, 3, 1, 2), (7, 6, 3, 2, 7), (11, 10, 8, 1, 10), (13, 12, 10, 1, 12),
         (17, 16, 14, 1, 16), (11, 10, 6, 1, 2), (11, 10, 6, 2, 9), (11, 10, 6, 3, 11), (13, 12, 8, 1, 2),
         (13, 12, 8, 2, 12), (13, 12, 8, 3, 13), (17, 16, 12, 1, 2), (17, 16, 12, 2, 15), (17, 16, 12, 3, 17),
         (19, 18, 14, 1, 2), (19, 18, 14, 2, 18), (19, 18, 14, 3, 19), (23, 22, 18, 1, 2), (23, 22, 18, 2, 21),
         (23, 22, 18, 3, 23)]


@pytest.mark.parametrize("p,n,k,w,value", CASES)
def test_published_value(p, n, k, w, value):
    lo, hi = known_bounds(n, k, p, w)
    assert lo <= value <= hi
    methods = ["functionals", "lines"] + (["incidence"] if w <= 2 else [])  # incidence at w = 3 takes hours
    for m in methods:
        assert run_kernel(m, p, n, k, w, threads=2)["max_bad"] == value, m
