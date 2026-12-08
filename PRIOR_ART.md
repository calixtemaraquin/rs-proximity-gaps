# Prior art

What is publicly known about the mutual correlated agreement (MCA) error of Reed–Solomon codes, as relevant to exact values of B(p, n, k, w) for small n. Three papers were read for this file, the first two in full and the third in its statements (abstract, introduction, definitions, main theorems, tables, limits); any other work is quoted only as these three state it. One public repository was also consulted (section 5): Chojecki's rs-mca, namely its note on exact worst-case staircases, the four certificate files of that note, and a bounded search of its file listing. Notation: RS[n, k] over F_p on the multiplicative subgroup of order n; r = n − k; minimum distance r + 1, so δ_min = (r + 1)/n; w errors allowed, agreement a = n − w, radius δ = w/n; B = maximum over pairs (u0, u1) of the number of bad γ; ε_mca = B/p. Lines marked "our evaluation" are arithmetic done here on a formula of the cited paper.

- **[ABF26]** Arnon, Boneh, Fenzi, "Open Problems in List Decoding and Correlated Agreement", ePrint 2026/680, version dated July 6, 2026.
- **[Jo]** Jo, "Reed–Solomon Mutual Correlated Agreement Beyond the Johnson Radius", ePrint 2026/1432, August 19, 2026.
- **[DKT]** Dao, Kominers, Thaler, "Reed–Solomon Codes Beyond Johnson: Efficient Decoding and Smaller Cryptographic Proofs", ePrint 2026/2056, November 2, 2026.

Two documents by Chojecki are cited by these papers under the same key [Cho26]. Neither was read in full; the labels below keep them apart.

- **[Cho-cap]** Chojecki, "Universal field-size caps and a two-sided sandwich for mutual correlated agreement on smooth Reed–Solomon domains", working manuscript, version 12, July 2026: a PDF in the repository github.com/przchojecki/rs-mca. Reference [Cho26] of [Jo]. Not read.
- **[Cho-1463]** Chojecki, "Shortening Bounds for Reed-Solomon MCA", ePrint 2026/1463. Reference [Cho26] of [DKT]. Only the abstract page was read.

## 1. The quantity

- **Definition.** [ABF26, Definition 4.3, p. 17]: for an F-additive code C of length n and δ ∈ (0, 1), ε_mca(C, δ) is the maximum over pairs (f1, f2) of the probability, over uniform γ ∈ F, that some S ⊆ [n] with |S| ≥ (1 − δ)n has f1 + γ·f2 agreeing with a codeword on S while (f1, f2) does not agree on S with a pair of codewords. Only lines f1 + γ·f2 are treated; affine spaces and power curves are named as variants and left aside (pp. 3–4).
- **Match.** With δ = w/n the condition is |S| ≥ n − w, so ε_mca(RS[n, k], w/n) = B(p, n, k, w)/p: the repository's definition is Definition 4.3 specialised to RS, with no change. [Jo, Definition 2.1, p. 6] writes the same definition with an integer budget E (his B_C(E) and ε_mca(C, E) = B_C(E)/q; his E, K, T are our w, k, a) and calls it the "affine-line specialization" of the MCA of [ABF26].
- **Differences, all of presentation.** (a) Real radius versus integer budget: ε_mca(C, δ) = ε_mca(C, ⌊δn⌋), a non-decreasing step function of δ [Jo, eq. (5), p. 6]; [ABF26] does not state monotonicity. (b) The inequality on |S| is non-strict in both; δ = 0 lies outside Definition 4.3, and Table 1 of [ABF26] gives it the value 1/|F|. (c) Every S of size ≥ n − w counts, but for an MDS code a set of size ≤ k never witnesses a bad γ [Jo, Lemma 2.2, p. 6]: this is the plateau B(w) = B(r − 1) for w ≥ r − 1. (d) [DKT, Definition 3.2, p. 16] asks that the candidate's full agreement set equal the common agreement set of its witnesses; for a ≥ k this is equivalent to the subset form (pp. 35–37), so their exceptional counts are upper bounds on B.
- **The grand MCA challenge** [ABF26, p. 5]: for C = RS[F, L, k] on a smooth domain, of rate 1/2, 1/4, 1/8 or 1/16, and a target ε* (say 2^-128), determine the largest δ* with ε_mca(C, δ*) ≤ ε*, with a proof that ε_mca(C, δ) > ε* for all δ > δ*; main interest k ≤ 2^40, |F| < 2^256. "Smooth" is a multiplicative coset of a subgroup of 2-power order [ABF26, Definition 2.12, p. 9]. The safe radii form a half-open interval, so the threshold is a supremum that is not attained [Jo, p. 6].
- **Scope.** The challenge allows any field. [ABF26, §6.4, p. 33] works over a degree-6 extension of the KoalaBear prime field with the domain inside the base field, and the hosted benchmark described in [DKT, p. 71] is one such instance (eight words, length 2^18, dimension 2^17) scored on a combined MCA and list error. The repository covers prime fields, the subgroup itself, and lines.

## 2. Proven upper bounds

Written for B (the papers' errors times p).

| Range | Bound | Source |
|---|---|---|
| 3w ≤ r, any linear code | B ≤ w + 1 | [ABF26, Thm 4.8, p. 18], from Ames–Hazay–Ishai–Venkitasubramaniam, Appendix A; strict form, see below |
| 2w ≤ r, RS on any domain | B ≤ n | [ABF26, Thm 4.9 item 1, pp. 18–19], from [BCIKS20, Thm 1.4] |
| (r + 1)/3 ≤ w < r/2, RS | B ≤ max{n(r − w)/(w(r − 2w)), w + 1} | [ABF26, Thm 4.9 item 2 and Remark 4.10, p. 19], from [BCHKS25, Thm 1.3]; our rewriting, letting γ → 1 |
| δ ≤ 1 − (1 − δ_min + η)^(1/3), any linear code | B = O(n/η) | [ABF26, Thm 4.11, p. 19], from Gao–Kan–Li, Thm 3 |
| below Johnson at gap η, RS on any domain | B = O_ρ(n/η^5) | [ABF26, Thm 4.12, p. 19] and [Jo, Thm 2.3, p. 7], both from [BCHKS25, Thm 4.6] |
| below Johnson at gap η0, RS, any field and domain | fewer than 8n·t^3/(3ρ₋) bad γ, t = max{⌈√ρ₋/(2η0)⌉, 3} + 1/2, ρ₋ = (k − 1)/n | [DKT, Thm 4.4, pp. 29–30] |
| every w, any [n, k] MDS code | B ≤ min over k + 1 ≤ j ≤ a' of ⌊C(n, j)/C(a' − 1, j − 1)⌋, a' = max{a, k + 1} | [Jo, Thm 4.2, p. 11] |

- **Theorem 4.8 at the boundary.** [ABF26] prints the condition as δ ≤ δ_min/3. At equality (3w = r + 1) the bound w + 1 fails: RS[4,2] over F_5 has δ_min = 3/4 and, at δ = 1/4, B = 4 > 2, by direct enumeration of all 5^8 pairs of words (`verify/check.py`); it is also the (5, 4, 2) row of Chojecki's table (section 5), whose rows (11, 10, 8), (13, 12, 10) and (17, 16, 14) contradict it in the same way (B = 10, 12, 16 at w = 1). One code of this repository's campaign shows the same: RS[16,8] over F_17 at w = 3 has r = 8 and δ = 3/16 = δ_min/3, and a stored pair of words has 5 bad γ (0, 1, 7, 14, 15), above w + 1 = 4; the pair passes `verify/check.py` (`results/runs/rs16-8_p17_w3_incidence.json`). The bound is therefore used here only for 3w ≤ r. The original paper of Ames et al. was not read, so whether its own statement is strict is not verified here.
- **Unique decoding.** The first three rows were proved for correlated agreement (CA). They hold for MCA because ε_mca = ε_ca whenever δ < δ_min/2 [ABF26, Lemma 4.6, p. 18, from the WHIR paper, Lemma 4.10], and [ABF26] states them in that form. For an integer budget, δ ≤ (1 − ρ)/2 and δ < δ_min/2 are the same condition, 2w ≤ r. Table 1 of [ABF26] (p. 6) summarises this range as O(n)/|F|; the constant 1 is in Theorem 4.9.
- **Jo's circuit bound.** Taking j = a' gives B ≤ C(n, w) for w ≤ r − 1; taking j = k + 1 gives B ≤ C(n, k + 1) at every radius [Jo, eq. (23)]. It rests on the fact that one coordinate set witnesses at most one bad γ on a line, plus a count of rejecting local tests [Jo, Lemma 4.1].
- **Johnson range.** The exact boundary in error units is n − √(n(k − 1)) [Jo, eq. (4), p. 5]. The two restatements of [BCHKS25, Thm 4.6] are not written the same way: [ABF26] asks δ < 1 − √(ρ + 1/n) − η, [Jo] asks (n − w)^2 > n(k − 1), and their multiplicity parameters differ by a factor 2 in η. [BCHKS25] was not read, so this is left unresolved.
- **Beyond Johnson.** [Jo, Thm 3.4, p. 9]: for fixed r ≥ 2 and h ≥ 1, K large, n = rK and any evaluation set, the h-th integer budget above the boundary has B ≤ A_{r,h}·K^6. [DKT, Thm 5.2, pp. 30–31]: at agreement fraction a1(ρ) + η1, with a1(ρ) = (3ρ + 2√(ρ(5 − ρ)(2 − ρ)))/(8 − ρ) for ρ ≥ 0.183 (a1(1/2) ≈ 0.6899 against √(1/2) ≈ 0.7071), any evaluation set, characteristic 0 or larger than max{k − 1, B_∂}: O_ρ(n^2/η1^4) bad γ. [DKT, Thm 5.7, p. 35]: at agreement ≥ k + 6n/25, characteristic larger than k − 1: at most 1,325,775·n^2. [DKT, Thm 8.1, p. 44]: at agreement ≥ k + δn and n ≥ N(δ): at most C_δ·n^(d(δ)+1), d(δ) = ⌈e^(1.5/δ)⌉. [DKT, pp. 4, 8] attribute earlier capacity-level MCA results on prescribed domains to manuscripts of Zheng and of Jeronimo, and a fixed relative gain with counts exponential in n to Chojecki [Cho-1463]. The manuscripts of Zheng and of Jeronimo were not read; of [Cho-1463] only the abstract page was read (see "Not verified"). [ABF26], written earlier, lists beyond Johnson only folded RS and subspace-design codes (Thm 4.13, 4.14) and RS on random evaluation points (Thm 4.15), all from Goyal–Guruswami.
- **Interleaving.** ε_mca(C^{≡t}, δ) = ε_mca(C, δ) for every additive code [ABF26, Thm 4.7, p. 18, from Jo, ePrint 2026/891]: a value of B is also the value for every interleaving of the same code.
- **At n ≤ 16** (our evaluation). The asymptotic rows say nothing for p ≤ 193: both forms of the [BCHKS25] bound are at least 350·n, and the bound of [DKT, Thm 4.4] exceeds 10^5 for RS[8,4] at agreement 5. The theorems beyond Johnson need n large, do not reach these agreements, or give counts above p. What remains is: RS[8,4], B ≤ 2, 8, 56 at w = 1, 2, 3; RS[16,8], B ≤ 2, 3, 16, 16 at w = 1 to 4 and B ≤ 254, 1271, 11440 at w = 5, 6, 7; always B ≤ p. RS[8,4] has no budget beyond Johnson (boundary 8 − √24 ≈ 3.10); RS[16,8] has two, w = 6 and 7 (boundary ≈ 5.42).

## 3. Jo's exact endpoint result

- **Statement** [Jo, Thm 4.3, p. 12]. Let C = RS_{<K}(F_q, L) for any n distinct points L, let M = C(n, K + 1), and suppose T = n − E ≤ K + 1. Then ⌈Mq/(q + M − 1)⌉ ≤ B_C(E) ≤ min{M, q}. If q > C(M, 2), then B_C(E) = M and ε_mca(C, E) = M/q.
- **Reading.** "At most K + 1 agreements are required" means T ≤ K + 1, i.e. the budget is at or past the endpoint E = n − K − 1 (our w ≥ r − 1). A witness of size K + 1 then suffices; each (K + 1)-set is one linear test (a divided difference) and yields at most one bad γ [Jo, Lemma 4.1 and the proof of Thm 4.2], hence the cap M. The lower bound uses a random u0 and the direction u1 = (x^K); q > C(M, 2) lets the M tests give M distinct γ. For any MDS code the same value holds when q > max{M, C(M, 2)} [Jo, Prop. 4.4].
- **Length 64** [Jo, Cor. 4.5, p. 13; Thm 5.2 and Table 2, p. 15]. If q > C(M, 2) and 2^λ·⌊M/(K + 1)⌋ ≤ q < 2^λ·M, then ε_mca(C, E) ≤ 2^-λ exactly when E ≤ n − K − 2. Four codes on the subgroup of order 64, over primes chosen to satisfy this for λ = 128:

| Rate | K | q | bits of q | last budget below Johnson | E_safe | E_bad | security at safe / bad |
|---|---|---|---|---|---|---|---|
| 1/2 | 32 | (2^93 − 231)·2^93 + 1 | 186 | 19 | 30 | 31 | 130.420 / 125.376 |
| 1/4 | 16 | (2^88 − 223)·2^89 + 1 | 177 | 33 | 46 | 47 | 130.795 / 126.707 |
| 1/8 | 8 | (2^80 − 31)·2^81 + 1 | 161 | 42 | 54 | 55 | 129.489 / 126.319 |
| 1/16 | 4 | (2^75 − 321)·2^75 + 1 | 150 | 50 | 58 | 59 | 129.460 / 127.138 |

  In each row E_bad = 64 − K − 1 is the endpoint, where B = M exactly; at E_safe only the upper bound ⌊M/(K + 1)⌋ is used, and smaller budgets are not discussed. The table locates the 2^-128 crossing exactly; it does not give B at every radius.
- **Applied to RS[8,4] at agreement 5 (w = 3 = r − 1).** n = 8, K = 4, M = C(8, 5) = 56, C(56, 2) = 1540. The theorem applies to every field with at least 8 elements, so to every prime p ≡ 1 mod 8:

| p | ⌈56p/(p + 55)⌉ | min{56, p} | repository |
|---|---|---|---|
| 17 | ⌈952/72⌉ = ⌈13.22⌉ = 14 | 17 | 17 |
| 41 | ⌈2296/96⌉ = ⌈23.92⌉ = 24 | 41 | 41 |
| 73 | ⌈4088/128⌉ = ⌈31.94⌉ = 32 | 56 | 54 |
| 89 | ⌈4984/144⌉ = ⌈34.61⌉ = 35 | 56 | 56 |
| 97 | ⌈5432/152⌉ = ⌈35.74⌉ = 36 | 56 | 56 |
| 113 | ⌈6328/168⌉ = ⌈37.67⌉ = 38 | 56 | 56 |
| 137 | ⌈7672/192⌉ = ⌈39.96⌉ = 40 | 56 | 56 (one program only) |
| 193 | ⌈10808/248⌉ = ⌈43.58⌉ = 44 | 56 | 56 (one program only) |
| > 1540 | (exact) | 56 | not computed |

  All eight computed values lie inside the interval, so they are consistent with the theorem. None is implied by it: B = 56 is guaranteed only for p > 1540, and for smaller p the theorem gives an interval. The computed values say that 56 is reached at the five primes from 89 to 193 and is missed by two at p = 73; the status of each cell is in the README. For RS[16,8] the endpoint is w = 7 with M = C(16, 9) = 11440, and B = M is guaranteed only for p > C(11440, 2) = 65,431,080. At the other extreme the two bounds of the theorem coincide when M > (p − 1)^2, which gives B = p at w = 7 for p = 17 (⌈194480/11456⌉ = 17) and p = 97 (⌈1109680/11536⌉ = 97): those two cells follow from the theorem (our evaluation).

## 4. Proven lower bounds and attacks

- **Information-set bound** [ABF26, Lemma 4.16, p. 21]: for every linear code and δ < δ_min, ε_mca ≥ min{⌊δn⌋/|F|, 1}, i.e. B ≥ min{w, p} for 1 ≤ w ≤ r, by an explicit pair supported on w coordinates outside an information set. For CA the analogous statements are known only inside the unique-decoding range (same page).
- **Endpoint** [Jo, Thm 4.3]: B ≥ ⌈Mp/(p + M − 1)⌉ for w ≥ r − 1 (section 3).
- **Near capacity, prime fields, smooth domains** [ABF26, Thm 4.17, p. 21, from Krachun–Kazanin–Haböck, ePrint 2026/782]: for every c > 0 and rate ρ < 1/2 there are a 2-power n and a prime field of size poly(n) with ε_ca(C, 1 − ρ − Θ(1/log n)) ≥ n^c/|F|. Table 1 of [ABF26] also cites [BCHKS25], Carmon et al. (ePrint 2026/532) and Kambiré (arXiv 2604.09724) for this regime. The concrete form is [ABF26, Lemma C.1, p. 47]: if n = m·s and (j − 2)m < k ≤ (j − 1)m, then for the pair (x^(jm), x^((j−1)m)) the CA error at agreement jm is at least Λ/|F|, where Λ is the number of distinct sums of j-element subsets of the subgroup of order s.
- **The same lemma at n = 8, 16** (our evaluation). RS[8,4], w = 2 (s = 4, j = 3): Λ = 4. RS[8,4], w = 3 (s = 8, j = 5): Λ = 40 for p = 41, 73, 113 and Λ = 16 for p = 17, by direct count over the 56 subsets (40 is the largest possible, since 24 of the subsets fall on 8 sums). RS[16,8] over F_17: Λ = 4 at w = 4 and Λ = 16 at w = 6. The repository's values are above these: 7 and 6 at w = 2; 17, 41, 54, 56 at w = 3 for p = 17, 41, 73, 113; for RS[16,8] over F_17, witnessed lower bounds of 7 at w = 4 and 17 at w = 6 (tables in the README).
- **Base-field bound** [ABF26, Thm 4.18, pp. 21–22, from Crites–Stewart, ePrint 2025/2046]: ε_ca(C, δ) ≥ 1 − |F|·|B|^(n(1−ρ−δ))·g(δ(1 − δ)n^2/|B|)/C(n, δn) when the domain lies in a subfield B. Over a prime field (B = F) it is negative for every RS[8,4] case above; for RS[16,8] over F_17 it is positive only at w = 7, where it gives about 0.53 (our evaluation).
- **Sampling bound** [ABF26, Lemma 4.20, p. 22, from Diamond–Gruen]: below the covering radius, ε_ca(C, δ) ≥ (1 − 1/q)·Pr[a uniform word is δ-close to C].
- **Jump at Johnson** [ABF26, Thm 4.19, p. 22, from BCHKS25, Cor. 1.7]: in characteristic 2 only, a code with n = |F|^((1+ε)/2) and δ_min = 15/16 whose CA error at the Johnson radius (with proximity loss 1/8 + 1/n) is at least n^(2(1−ε))/|F|. [ABF26] notes that this leaves prime fields with smooth domains open; it has no specialisation to our codes. [DKT, p. 71] cites a manuscript of Dao, Kominers, Thaler and Zheng for failures beyond Johnson over binary fields.
- **CA can fail where lists are small** [ABF26, Thm 5.4, p. 25, from the DEEP-FRI paper, Lemma 3.3]: in characteristic 2, RS[F, F, |F|/8] has ε_ca ≥ 1 − 1/|F| at δ = 1/2. Full domain, characteristic 2: not our setting.
- **List-size counterexamples** (another quantity) [ABF26, Thm 3.12–3.15, pp. 15–16; Cor. C.6 and C.7, p. 49]. Cor. C.7, for odd j with (j − 2)m < k ≤ jm, gives a word with C(s/2 − 1, (j − 1)/2) codewords at distance n − jm. Our evaluation: 3 codewords at distance 3 for RS[8,4]; 3 at distance 6 and 35 at distance 7 for RS[16,8].
- **MCA versus CA.** Beyond unique decoding it is unknown whether CA implies MCA [ABF26, p. 18], and no attack reaching ε_mca when it exceeds ε_ca is known [ABF26, Remark 6.14, p. 33].

## 5. Exact values and computations in the literature

- **[ABF26].** No exact value of ε_mca for any specific code and no computer search. Table 1 (p. 6) summarises the regimes of section 2 in four lines. Tables 2 to 9 (§6.4, pp. 35–41) concern a toy protocol with k = 2^20 over a 186-bit field: provable soundness and argument size for interleaved RS (Tables 2, 3) and folded RS (Tables 7, 8), and the smallest radius at which a lower bound proves error above 2^-128 (Table 4, Elias bound; Table 5, Krachun–Kazanin–Haböck, δ* ≈ 0.492; Table 6, Crites–Stewart; Table 9, Elias bound for folded RS).
- **[Jo].** One exact formula, B = C(n, K + 1) at the endpoint for q > C(M, 2) (section 3). Table 1 (p. 14): certified upper bounds on log2 B at the first budget beyond Johnson for K = 2^18 at the four rates, and at the second budget for rate 1/8, over one 256-bit prime. Table 2 (p. 15): the four length-64 thresholds. Table 3 (p. 19): the primes and their Proth witnesses. Prop. 5.3 (p. 15): four codes of length 128 that are safe at every radius because 2^128·C(128, K + 1) < q. The exact arithmetic of Appendix B evaluates these closed formulas in integers; nothing is enumerated over words.
- **[DKT].** Upper bounds only. Table 1 (p. 6): guarantees. Tables 2 and 4 (pp. 7, 40): query counts and proof sizes in three proof systems. Tables 3, 5, 6: degree bounds, notation, support data. Table 7 (p. 95): parameter certificates for fifteen codes, the smallest being (n, k, a) = (32, 8, 14). §10 (p. 71) reports a "bounded parameter search" on the benchmark instance; it searches proof parameters, not words. Appendix H lists the Lean statements of the bounds in ArkLib.
- **Chojecki, rs-mca** (github.com/przchojecki/rs-mca, the repository that holds [Cho-cap]: [Jo] cites that manuscript by a link into it). Files read: `experimental/notes/thresholds/exact_worstcase_eca_emca_staircase.md` (dated 2026-07-03), its four certificate files in `experimental/data/certificates/exact-worstcase-eca-emca-staircase/` with the README of that directory, and the note `m4_affine_eca_emca_staircase_q11.md` (2026-07-04). These are experimental notes, labelled by their author as audit-level and toy-scale. They give the exact maximum over all pairs of the number of finite slopes that are CA-bad ("eca") and MCA-bad ("emca"), at every radius r = 0 to n − k − 1 (their r is our w), for eleven codes. Their definition of an MCA-bad slope matches this repository's (a set S with |S| ≥ n − r on which the first word restricted to S lies in C|S while the second does not), counted over finite γ ∈ F_q only. In every row eca = emca; the note also checks emca = max(eca, σ) for its own sparse-pair count σ.

  | (q, n, k) | emca at r = 0, 1, 2, … |
  |---|---|
  | (5, 4, 2) | 1, 4 |
  | (7, 6, 5) | 1 |
  | (7, 6, 3) | 1, 2, 7 |
  | (11, 10, 8) | 1, 10 |
  | (13, 12, 10) | 1, 12 |
  | (17, 16, 14) | 1, 16 |
  | (11, 10, 6) | 1, 2, 9, 11 |
  | (13, 12, 8) | 1, 2, 12, 13 |
  | (17, 16, 12) | 1, 2, 15, 17 |
  | (19, 18, 14) | 1, 2, 18, 19 |
  | (23, 22, 18) | 1, 2, 21, 23 |

  All eleven have n = q − 1; the domain is listed as 0, …, n − 1, which a translation by 1 maps onto the full multiplicative group, and the author states that these values do not depend on the choice of domain for these rows. The note itself tabulates the first six rows (codimension 1 to 3, CPU); the five codimension-4 rows are in separate certificate files (q = 11 on CPU, q = 13 to 23 in two GPU packets, one RTX 3090 each).
  - *Method.* Translation by codewords reduces each word to a syndrome class, hence q^(2(n−k)) pair classes and no table of q^k codewords. The first six rows use these classes in full, with two membership tests (parity-check nullspaces, and interpolation with a high-coefficient test) that agree at every radius. The codimension-4 rows quotient the classes further by the group (f1, f2) → (u·f1 + s·f2, t·f2), which preserves finite slopes (q^8 raw classes against far fewer representatives: 1.7·10^10 against 2.8·10^6 at q = 19, 7.83·10^10 against 7.1·10^6 at q = 23); in the files read, the enumeration is stated to be run offline and the packets replay maximising pairs and invariants. No second membership engine is recorded for those five rows in the files read. The note gives the command by which its verifier replays the CPU certificate, and the README of the certificate directory describes that verifier as standard-library only; it was not run here.
  - *Stated non-claims.* Toy rows only; no row with q ≥ 97; nothing deployed; no protocol or challenge-field claim.
  - *Relation to this repository.* None of the eleven codes is one of the planned codes here (order-8 subgroup inside larger fields at rates 1/2, 1/4, 1/8; RS[16,8], codimension 8). This repository's programs reproduce the 21 values with 1 ≤ r ≤ n − k − 1 (section 6).
  - *Other files read in a bounded search* (about fourteen of the roughly 5,000 experimental files; none gives a maximum over all pairs for a code of this repository). `mca-ca-sparse-layer-census/README.md` and its headline file report an exhaustive census of fixed families of 176 and 86 instances for RS[8,4] and RS[8,2] over F_17 on the order-8 subgroup (radii 2 to 5 and 3 to 6), and a few instances for RS[16,8] over F_97: a sample, not a maximum, taken from an external repository (github.com/latifkasuli/mca) whose full artifact was not read. Its headline counterexample (F_17, domain 1, 2, 4, 8, 9, 13, 15, 16, k = 4, r = 3, one explicit pair) has all 17 slopes MCA-bad, in agreement with B = 17 here for RS[8,4] over F_17 at w = 3. `toy_complete_adjacent_list_staircase_v1.md` treats RS[16,8] over F_17 on the full group, but for list size (another quantity). `e15_worst_word_challenge.md` enumerates agreement sets for n = 16 over F_193 and also concerns list sizes. `bc_first_interior_f97_two_cell_certificate.md` certifies one line for RS[16,·] over F_97; `f17_n16_k8_a13_regular_minor_certificate.json` one line of RS[16,8] over F_17 at agreement 13. The remaining files read (`sigma_c_sparse_census` README, `atlas_exhaustiveness_hunt`, `exhaustiveness_proof`, `prefix_staircase_extremality_counterexamples`, `atom_toy_r_gt_w`, `conjecture_f_dim2_n16_f17.json`, `wz-slope-sweep/band_sweep_f41_f31.json`) are sparse censuses, incidence bounds, structure statements or other codes (the last two only skimmed).
- **Coverage.** Exact maxima over all pairs exist in the literature for toy codes with n = q − 1, q ≤ 23 and codimension at most 4 (Chojecki's note), and at the endpoint over fields larger than C(M, 2) ([Jo]). The three papers give for w < r − 1 only two-sided bounds, and none reports an exhaustive search for the maximum number of bad γ or an executable evaluator of the MCA error. Apart from the values fixed by Jo's theorem, no exact maximum was found, in any file read, for a code on a proper subgroup (n < q − 1), for n = 8, or for a field above 23.

## 6. What this repository adds

This repository is not the first exact computation of this quantity. What it adds:

- An independent reproduction, by separately written programs (`functionals`, `lines`, and `incidence` for w ≤ 2), of the 21 values of Chojecki's table with 1 ≤ r ≤ n − k − 1: RS[4,2]/F_5 w = 1: 4; RS[6,3]/F_7: 2, 7; RS[10,8]/F_11: 10; RS[12,10]/F_13: 12; RS[16,14]/F_17: 16; RS[10,6]/F_11: 2, 9, 11; RS[12,8]/F_13: 2, 12, 13; RS[16,12]/F_17: 2, 15, 17; RS[18,14]/F_19: 2, 18, 19; RS[22,18]/F_23: 2, 21, 23. Every value agrees.
- The same computation for codes on the order-8 subgroup (a 2-power domain, as in the prize): RS[8,4] over the eight primes p ≡ 1 mod 8 up to 193, with the dependence of B on p, and RS[8,2] and RS[8,1] over F_17. The status of each cell (exact, one program only, lower bound, not computed) is in the README.
- At the endpoint w = r − 1, the values below Jo's field-size threshold (for RS[8,4]: 17 and 41 at p = 17 and 41, 54 at p = 73, 56 at the five primes from 89 to 193, the last two from one program only), each inside his interval.
- RS[16,8] (codimension 8) over F_17 and F_97 by a different enumeration: at small w, values from a single exhaustive program, not independently confirmed; beyond, witnessed lower bounds.
- The exact values also show that Theorem 4.8 as printed in the survey fails at δ = δ_min/3 (section 2).

Nothing here bears on the lengths or field sizes of the challenge.

## Not verified

- [BCIKS20], [BCHKS25], the WHIR paper, Krachun–Kazanin–Haböck, Crites–Stewart and the other cited works were not opened; their statements are those of [ABF26], [Jo] or [DKT]. In [DKT], the proofs, the decoding algorithms (§9), the application details and Appendices A to E were not read.
- Chojecki's work. Read: the exact-staircase note, its four certificate files and their README, the q = 11 companion note, and the other files listed in section 5 (about fourteen of some 5,000 in the experimental part), selected from the file listing by name and by keyword search of the repository's summary and main manuscript source. Not read: the manuscripts beyond those keyword searches, [Cho-cap] included; the PDF of [Cho-1463]. Of [Cho-1463] only the ePrint abstract page was read: it announces asymptotic exponent bounds, "exact large-field capacity plateaux" and four length-512 certificates, and nothing on that page suggests exhaustive tables over small fields. This is a reading of an abstract, not of the paper. [Cho-cap] and [Cho-1463] carry different titles and may be two documents or two versions of one: this was not checked. The repository's own title and description are not quoted here, because no copy of them was kept. The note's verifier scripts were not run, and its certificates were read, not recomputed (the agreement with this repository's programs is the check). Other submissions to the prize and ArkLib, which [DKT, p. 98] says includes "concrete examples" without describing them, were not read.
- The three papers do not mention arXiv 2607.10572, executable evaluators of the MCA error in ArkLib, or a minimum admissible length for the prize; nothing is claimed about them here.

Within the three papers read, no table or theorem gives exact values of B at every radius for a code of length at most 16; this cannot be asserted for sources not read.

Chojecki's repository gives such values for eleven toy codes with n = q − 1 and q ≤ 23 (section 5); none of this repository's codes is among them.

Exact values at every radius for n ≤ 16: found in github.com/przchojecki/rs-mca (experimental note of 2026-07-03, with codimension-4 certificates) for codes with n = q − 1, q ≤ 23; not found for any code on a proper subgroup, nor for any of this repository's codes.
