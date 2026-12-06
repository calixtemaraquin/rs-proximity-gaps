from search.rs import subgroup, parity_check, syndrome, word_from_syndrome


def test_subgroup():
    assert subgroup(17, 8) == [1, 9, 13, 15, 16, 8, 4, 2]
    assert subgroup(41, 8) == [1, 27, 32, 3, 40, 14, 9, 38]


def test_parity_check_kills_code():  # monomials x^t, t < 4, on RS[8,4], p = 17
    H = parity_check(17, 8, 4)
    for t in range(4):
        assert syndrome(17, H, [pow(x, t, 17) for x in subgroup(17, 8)]) == (0, 0, 0, 0)


def test_word_from_syndrome_roundtrip():
    H = parity_check(17, 8, 4)
    for s in [(1, 0, 14, 2), (0, 1, 1, 15), (0, 0, 0, 0)]:
        u = word_from_syndrome(17, H, s)
        assert syndrome(17, H, u) == s and u[4:] == [0, 0, 0, 0]
