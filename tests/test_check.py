import json

import pytest

from verify.check import bad_challenges, check_file, max_bad_naive

D17 = [1, 9, 13, 15, 16, 8, 4, 2]


def test_bad_challenges_known_witness():
    assert bad_challenges(17, D17, 4, 2, [10, 12, 1, 14, 0, 0, 0, 0], [0, 2, 3, 3, 0, 0, 0, 0]) \
        == [2, 5, 9, 10, 11, 14, 16]


@pytest.mark.parametrize("p,n,k,w,expected",
    [(7, 3, 1, 1, 3), (5, 4, 2, 1, 4), (5, 4, 1, 1, 2), (5, 4, 1, 2, 5),
     (5, 4, 2, 0, 1), (5, 4, 2, 2, 4), (5, 4, 2, 3, 4)])  # w = 0; plateau for w >= r - 1
def test_max_bad_naive(p, n, k, w, expected):
    assert max_bad_naive(p, n, k, w) == expected


def test_check_file_rejects_tampering(tmp_path):
    good = {"n": 8, "k": 4, "p": 17, "w": 2, "max_bad": 7, "domain": D17,
            "u0": [10, 12, 1, 14, 0, 0, 0, 0], "u1": [0, 2, 3, 3, 0, 0, 0, 0], "bad": [2, 5, 9, 10, 11, 14, 16]}
    f = tmp_path / "w.json"; f.write_text(json.dumps(good)); assert check_file(f) is True
    f.write_text(json.dumps({**good, "u0": [11, 12, 1, 14, 0, 0, 0, 0]})); assert check_file(f) is False
    f.write_text(json.dumps({**good, "domain": [1, 9, 13, 15, 16, 8, 4, 3]})); assert check_file(f) is False
