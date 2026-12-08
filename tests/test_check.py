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


GOOD = {"n": 8, "k": 4, "p": 17, "w": 2, "max_bad": 7, "domain": D17,
        "u0": [10, 12, 1, 14, 0, 0, 0, 0], "u1": [0, 2, 3, 3, 0, 0, 0, 0], "bad": [2, 5, 9, 10, 11, 14, 16]}


@pytest.mark.parametrize("change", [
    {"u0": [11, 12, 1, 14, 0, 0, 0, 0]}, {"domain": [1, 9, 13, 15, 16, 8, 4, 3]},
    {"bad": [2, 5, 9, 10, 11, 14]}, {"bad": [2, 5, 9, 10, 11, 14, 15]},       # changed bad
    {"max_bad": 6}, {"max_bad": 8},                                           # changed max_bad
    {"u0": [10, 12, 1, 14, 0, 0, 0]}, {"u1": [0, 2, 3, 3, 0, 0, 0, 0, 0]},    # wrong word length
    {"domain": [1, 9, 13, 15, -1, 8, 4, 2]},                                  # domain entry out of range (-1 = 16)
    {"domain": [18, 9, 13, 15, 16, 8, 4, 2]},                                 # domain entry shifted by p
    {"domain": [1, 9, 13, 15, 16, 8, 4, 4]}, {"domain": [1.0, 9, 13, 15, 16, 8, 4, 2]},
    {"u0": [27, 12, 1, 14, 0, 0, 0, 0]}, {"u1": [0, 2, 3, -14, 0, 0, 0, 0]},  # word entry shifted by p
    {"u0": [10.0, 12, 1, 14, 0, 0, 0, 0]}, {"u1": [False, 2, 3, 3, 0, 0, 0, 0]},
    {"p": 17.0}])
def test_check_file_rejects(tmp_path, change):
    f = tmp_path / "w.json"
    f.write_text(json.dumps(GOOD)); assert check_file(f) is True
    f.write_text(json.dumps({**GOOD, **change})); assert check_file(f) is False


@pytest.mark.parametrize("key", sorted(GOOD))
def test_check_file_rejects_missing_key(tmp_path, key):
    f = tmp_path / "w.json"
    f.write_text(json.dumps({x: v for x, v in GOOD.items() if x != key})); assert check_file(f) is False


def test_check_file_rejects_composite_modulus(tmp_path):
    # Z/9 is not a field; 1 and 8 are distinct square roots of 1 there and the arithmetic goes through
    d = {"n": 2, "k": 1, "p": 9, "w": 0, "max_bad": 0, "domain": [1, 8], "u0": [0, 0], "u1": [0, 0], "bad": []}
    f = tmp_path / "w.json"
    f.write_text(json.dumps(d)); assert check_file(f) is False
    f.write_text(json.dumps({**d, "p": 7, "domain": [1, 6]})); assert check_file(f) is True
