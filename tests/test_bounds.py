import pytest

from search.bounds import known_bounds
from verify.check import max_bad_naive


@pytest.mark.parametrize("n,k,p,w,expected", [
    (8, 4, 17, 1, (1, 2)), (8, 4, 17, 2, (2, 8)), (8, 4, 17, 3, (14, 17)),
    (8, 4, 41, 3, (24, 41)), (8, 4, 73, 3, (32, 56)), (8, 4, 113, 3, (38, 56)), (8, 4, 1553, 3, (56, 56)),
    (16, 8, 17, 1, (1, 2)), (16, 8, 17, 2, (2, 3)), (16, 8, 17, 3, (3, 13)), (16, 8, 17, 4, (4, 16)),
    (16, 8, 17, 5, (5, 17)), (16, 8, 17, 6, (6, 17)), (16, 8, 17, 7, (17, 17)),
    (16, 8, 97, 5, (5, 97)), (16, 8, 97, 6, (6, 97)), (16, 8, 97, 7, (97, 97)),
    (16, 8, 193, 5, (5, 193)), (16, 8, 257, 5, (5, 254)), (16, 8, 257, 4, (4, 16)),
    (4, 2, 5, 1, (3, 4)), (10, 8, 11, 1, (6, 10)), (12, 10, 13, 1, (7, 12)), (16, 14, 17, 1, (9, 16)),
    (6, 3, 7, 1, (1, 2)), (6, 3, 7, 2, (5, 7)),
    (16, 8, 97, 3, (3, 13)), (8, 1, 17, 3, (3, 7))])  # Thm 4.9 item 2: binding for RS[16,8], not for RS[8,1]
def test_known_bounds(n, k, p, w, expected):
    assert known_bounds(n, k, p, w) == expected


@pytest.mark.parametrize("n,k,w", [(8, 4, 0), (8, 4, 4), (8, 0, 1), (8, 8, 1)])
def test_known_bounds_range(n, k, w):
    with pytest.raises(ValueError):
        known_bounds(n, k, 17, w)


def test_theorem_4_8_boundary():
    # 3w = r + 1: the printed form of Theorem 4.8 would give B <= w + 1 = 2, but direct enumeration gives 4
    assert max_bad_naive(5, 4, 2, 1) == 4
    assert known_bounds(4, 2, 5, 1)[1] >= 4
