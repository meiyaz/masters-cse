
<div class="pb"></div>

## OR — Assignment 1: Linear Programming & Transportation <span class="m a">Assignment</span>

<div class="paper">Announced 24.09.2026 · Submit 30.09.2026 · Treat each as a long answer.</div>

### A1 Q1. Hens problem — formulate as LPP. <span class="m a">Assignment</span>

<div class="fix">Not answered in the original PDF.</div>

Old hens cost ₹2, young hens ₹5; old hens lay 3 eggs/week, young 5 eggs/week; each egg worth **39 paise** (as printed; standard textbook version uses 30 paise); feed ₹1 per hen per week; budget ₹80; at most 20 hens; weekly profit must exceed ₹6.

**Variables:** x₁ = number of old hens, x₂ = number of young hens.

**Weekly profit per hen:** old = 3 × 0.39 − 1 = ₹0.17; young = 5 × 0.39 − 1 = ₹0.95.

**LPP:** Maximise **Z = 0.17x₁ + 0.95x₂**
subject to
- 2x₁ + 5x₂ ≤ 80 (money available)
- x₁ + x₂ ≤ 20 (housing)
- 0.17x₁ + 0.95x₂ ≥ 6 (profit more than ₹6 per week)
- x₁, x₂ ≥ 0 (integers)

*(With 30 paise per egg: Z = −0.1x₁ + 0.5x₂, profit constraint 0.5x₂ − 0.1x₁ ≥ 6.)* For the printed data, the optimum is x₁ = 0, x₂ = 16, profit ₹15.20/week.

### A1 Q2. Products P1 (₹2) and P2 (₹3) on machines G and H — formulate and solve graphically. <span class="m a">Assignment</span>

<div class="ref">Formulation identical to <b>CAT-I Q5 (A)</b> (G = M1, H = M2). Graphical solution below.</div>

Max Z = 2x₁ + 3x₂; x₁ + x₂ ≤ 400; 2x₁ + x₂ ≤ 600; x₁, x₂ ≥ 0.

Lines: x₁ + x₂ = 400 through (400, 0), (0, 400); 2x₁ + x₂ = 600 through (300, 0), (0, 600). Intersection: x₁ = 200, x₂ = 200.

<pre>
 x2 ^
 600 *  (2x1 + x2 = 600 starts here)
     | \
 400 *D  \               D = (0,400) on x1 + x2 = 400
     |  .  \
     |    .  \
 200 +      * C(200,200)  (intersection of the two lines)
     | FEAS.  \ .
     | REGION  \   .
     +----------*-----*-----> x1
     O         B(300)  (400)
   Feasible region = polygon O-B-C-D
</pre>

| Corner | Z = 2x₁ + 3x₂ |
|---|---|
| O (0, 0) | 0 |
| B (300, 0) | 600 |
| C (200, 200) | 1000 |
| **D (0, 400)** | **1200** |

**Optimal: produce 0 units of P1 and 400 units of P2; Max profit ₹1200 per day.**

### A1 Q3. Graphical method. <span class="m a">Assignment</span>

**(i) Max Z = x₁ − 2x₂, −x₁ + x₂ ≤ 1, 6x₁ + 4x₂ ≥ 24, 0 ≤ x₁ ≤ 5, 2 ≤ x₂ ≤ 4**

<div class="ref">Same as <b>CAT-I Q6 (A)</b>: Max Z = 1 at (5, 2).</div>

**(ii) Max Z = 2x₁ + 3x₂, x₁ − x₂ ≤ 2, x₁ + x₂ ≥ 4, x₁, x₂ ≥ 0**

<div class="fix">Not answered in the original PDF. This problem has an <b>unbounded solution</b>.</div>

Lines: x₁ − x₂ = 2 through (2, 0), (0, −2); x₁ + x₂ = 4 through (4, 0), (0, 4). Intersection: x₁ = 3, x₂ = 1.

<pre>
 x2 ^
    |   FEASIBLE REGION        /
    |   (open upwards,        /  x1 - x2 = 2
    |    no upper limit)     /
  4 *                       /
    |  \                   /
    |     \  x1+x2=4      /
    |        \           /
  1 +           * (3,1) /
    +-----------+--*---+------> x1
                2  3   4
   Region lies above x1 + x2 = 4 and left of x1 - x2 = 2.
</pre>

The feasible region (above x₁ + x₂ = 4, left/above x₁ − x₂ = 2) is **unbounded**: e.g., the points (0, k) for any k ≥ 4 are feasible and Z = 3k → ∞. Corner points (0, 4) → 12 and (3, 1) → 9 do not give a maximum.
**Conclusion: unbounded solution — Z has no finite maximum.**

### A1 Q4. Simplex: Minimise Z = x₁ − 3x₂ + 2x₃ subject to 3x₁ − x₂ + 2x₃ ≤ 7, −2x₁ + 4x₂ ≤ 12, −4x₁ + 3x₂ + 8x₃ ≤ 10, x ≥ 0. <span class="m a">Assignment</span>

<div class="ok">The original answer (Min Z = −11 at (4, 5, 0)) is correct. Full tables below.</div>

Convert: Max Z* = −Z = −x₁ + 3x₂ − 2x₃. Add slacks s₁, s₂, s₃.

**Initial table**

| Basis | c<sub>B</sub> | x₁ (−1) | x₂ (3) | x₃ (−2) | s₁ | s₂ | s₃ | b | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| s₁ | 0 | 3 | −1 | 2 | 1 | 0 | 0 | 7 | — |
| s₂ | 0 | −2 | **4** | 0 | 0 | 1 | 0 | 12 | 3 ← |
| s₃ | 0 | −4 | 3 | 8 | 0 | 0 | 1 | 10 | 3.33 |
| Z<sub>j</sub>−C<sub>j</sub> | | 1 | **−3** ↑ | 2 | 0 | 0 | 0 | 0 | |

x₂ enters, s₂ leaves (pivot 4).

**Iteration 1**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| s₁ | 0 | **5/2** | 0 | 2 | 1 | 1/4 | 0 | 10 | 4 ← |
| x₂ | 3 | −1/2 | 1 | 0 | 0 | 1/4 | 0 | 3 | — |
| s₃ | 0 | −5/2 | 0 | 8 | 0 | −3/4 | 1 | 1 | — |
| Z<sub>j</sub>−C<sub>j</sub> | | **−1/2** ↑ | 0 | 2 | 0 | 3/4 | 0 | 9 | |

x₁ enters, s₁ leaves (pivot 5/2).

**Iteration 2**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|---|---|
| x₁ | −1 | 1 | 0 | 4/5 | 2/5 | 1/10 | 0 | 4 |
| x₂ | 3 | 0 | 1 | 2/5 | 1/5 | 3/10 | 0 | 5 |
| s₃ | 0 | 0 | 0 | 10 | 1 | −1/2 | 1 | 11 |
| Z<sub>j</sub>−C<sub>j</sub> | | 0 | 0 | 12/5 | 1/5 | 4/5 | 0 | **Z\* = 11** |

All Z<sub>j</sub> − C<sub>j</sub> ≥ 0 → optimal. **x₁ = 4, x₂ = 5, x₃ = 0; Max Z\* = 11 → Min Z = −11.**

### A1 Q5. Simplex: Maximise Z = x₁ + 2x₂ + x₃ … <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-I Q8 (B)</b>: Max Z = 10 at x₁ = 0, x₂ = 4, x₃ = 2.</div>

### A1 Q6. VAM (S1–S3 × D1–D4, requirements 200, 225, 275, 250). <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-I Q7 (B)</b>. Problem is unbalanced (950 vs 900) → dummy origin; VAM cost = <b>₹11,425</b> (original PDF's 11,825 is wrong).</div>

### A1 Q7. Non-degenerate BFS by (i) NWCR (ii) LCM (iii) VAM (5 origins × 4 destinations). <span class="m a">Assignment</span>

<div class="fix">Not answered in the original PDF.</div>

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| O1 | 10 | 20 | 5 | 7 | 10 |
| O2 | 13 | 9 | 12 | 8 | 20 |
| O3 | 4 | 5 | 7 | 9 | 30 |
| O4 | 14 | 7 | 1 | 0 | 40 |
| O5 | 3 | 12 | 5 | 19 | 50 |
| Demand | 60 | 60 | 20 | 10 | 150 = 150 |

m + n − 1 = 8 allocations needed.

**(i) NWCR:** (O1, D1) = 10; (O2, D1) = 20; (O3, D1) = 30 → D1 and O3 exhausted together (degenerate) → ε at (O3, D2); (O4, D2) = 40; (O5, D2) = 20; (O5, D3) = 20; (O5, D4) = 10.
Cost = 10×10 + 20×13 + 30×4 + 40×7 + 20×12 + 20×5 + 10×19 = 100 + 260 + 120 + 280 + 240 + 100 + 190 = **₹1290**.

**(ii) LCM:** (O4, D4) = 10 [cost 0]; (O4, D3) = 20 [1]; (O5, D1) = 50 [3]; (O3, D1) = 10 [4]; (O3, D2) = 20 [5]; (O4, D2) = 10 [7]; (O2, D2) = 20 [9]; (O1, D2) = 10 [20].
Cost = 0 + 20 + 150 + 40 + 100 + 70 + 180 + 200 = **₹760** (8 allocations ✔).

**(iii) VAM**

| Step | Row penalties (O1…O5) | Column penalties (D1…D4) | Cell | Allocation |
|---|---|---|---|---|
| 1 | 2, 1, 1, 1, 2 | 1, 2, 4, **7** | (O4, D4) cost 0 | 10 |
| 2 | 5, 3, 1, **6**, 2 | 1, 2, 4 | (O4, D3) cost 1 | 20 |
| 3 | **10**, 4, 1, 7, 9 | 1, 2 | (O1, D1) cost 10 | 10 |
| 4 | —, 4, 1, 7, **9** | 1, 2 | (O5, D1) cost 3 | 50 (D1 and O5 both exhausted → ε at (O3, D1)) |
| 5 | only D2 left | | (O2, D2), (O3, D2), (O4, D2) | 20, 30, 10 |

Cost = 0×10 + 1×20 + 10×10 + 3×50 + 9×20 + 5×30 + 7×10 = 0 + 20 + 100 + 150 + 180 + 150 + 70 = **₹670** (optimal).

**Summary:** NWCR ₹1290, LCM ₹760, **VAM ₹670**.

### A1 Q8. IBFS by (i) NWCR (ii) LCM (iii) VAM (S1–S3 × D1–D4). <span class="m a">Assignment</span>

<div class="fix">Not answered in the original PDF. Supply = 70 + 55 + 70 = 195; demand = 85 + 35 + 50 + 45 = 215 → <b>unbalanced</b>; add dummy source S4 with supply 20 and zero costs.</div>

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| S1 | 6 | 1 | 9 | 3 | 70 |
| S2 | 11 | 5 | 2 | 8 | 55 |
| S3 | 10 | 12 | 4 | 7 | 70 |
| S4 (dummy) | 0 | 0 | 0 | 0 | 20 |
| Demand | 85 | 35 | 50 | 45 | 215 |

**(i) NWCR:** (S1, D1) = 70; (S2, D1) = 15; (S2, D2) = 35; (S2, D3) = 5; (S3, D3) = 45; (S3, D4) = 25; (S4, D4) = 20.
Cost = 420 + 165 + 175 + 10 + 180 + 175 + 0 = **₹1125**.

**(ii) LCM** (zero-cost dummy cells taken first): (S4, D1) = 20; (S1, D2) = 35; (S2, D3) = 50; (S1, D4) = 35; (S3, D4) = 10; (S3, D1) = 60; (S2, D1) = 5.
Cost = 0 + 35 + 100 + 105 + 70 + 600 + 55 = **₹965**.
*(If your textbook fills the dummy row last, LCM gives a different total; state the rule you follow.)*

**(iii) VAM**

| Step | Row penalties (S1, S2, S3, S4) | Column penalties | Cell | Allocation |
|---|---|---|---|---|
| 1 | 2, 3, 3, 0 | **D1 6**, D2 1, D3 2, D4 3 | (S4, D1) | 20 |
| 2 | 2, 3, 3 | D1 4, **D2 4**, D3 2, D4 4 (tie → least cost 1) | (S1, D2) | 35 |
| 3 | 3, **6**, 3 | D1 4, D3 2, D4 4 | (S2, D3) | 50 |
| 4 | 3, 3, 3 | D1 4, **D4 4** (tie → least cost 3) | (S1, D4) | 35 |
| 5 | S2 3, **S3 3** (tie → least cost 7) | D1 1, D4 1 | (S3, D4) | 10 |
| 6 | only D1 left | | (S2, D1), (S3, D1) | 5, 60 |

Cost = 0 + 35×1 + 50×2 + 35×3 + 10×7 + 5×11 + 60×10 = 35 + 100 + 105 + 70 + 55 + 600 = **₹965** (7 allocations ✔). (MODI improves this to the optimum ₹960.)

### A1 Q9. VAM (4 factories × 6 warehouses). <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-I Q9 (A)</b>: VAM cost = <b>₹112</b> (optimal).</div>

### A1 Q10. Solve the assignment problem (machines A–D, operators I–IV). <span class="m a">Assignment</span>

<div class="fix">Not answered in the original PDF.</div>

| | I | II | III | IV |
|---|---|---|---|---|
| A | 10 | 5 | 13 | 15 |
| B | 3 | 9 | 18 | 3 |
| C | 10 | 7 | 3 | 2 |
| D | 5 | 11 | 9 | 7 |

**Step 1 — row reduction** (subtract row minimum 5, 3, 2, 5):

| | I | II | III | IV |
|---|---|---|---|---|
| A | 5 | 0 | 8 | 10 |
| B | 0 | 6 | 15 | 0 |
| C | 8 | 5 | 1 | 0 |
| D | 0 | 6 | 4 | 2 |

**Step 2 — column reduction** (column minima 0, 0, 1, 0):

| | I | II | III | IV |
|---|---|---|---|---|
| A | 5 | **[0]** | 7 | 10 |
| B | ×0 | 6 | 14 | **[0]** |
| C | 8 | 5 | **[0]** | ×0 |
| D | **[0]** | 6 | 3 | 2 |

**Step 3 — assignment:** Row A has a single zero → A–II; row D single zero → D–I (cross out B–I); column III single zero → C–III (cross out C–IV); B–IV. Four assignments = order of matrix → optimal.

| Machine | Operator | Cost |
|---|---|---|
| A | II | 5 |
| B | IV | 3 |
| C | III | 3 |
| D | I | 5 |

**Minimum total cost = 16.**

<div class="pb"></div>

## OR — Assignment 2: PERT/CPM & Dynamic Programming <span class="m a">Assignment</span>

<div class="paper">Announced 23.11.2026 · Submit 30.11.2026</div>

### A2 Q1. ES, EF, LS, LF and critical path (10 activities, weeks). <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-II Q6 (B)</b>: critical path <b>1-2-4-6</b>, duration <b>25 weeks</b>.</div>

### A2 Q2. Draw the network and determine the critical path (8 activities, days). <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-II Q6 (A)</b>: critical path <b>1-2-4-5-6</b>, duration <b>31 days</b>.</div>

### A2 Q3. Three time estimates — expected duration, variance, project variance. <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-II Q8 (A)</b>: critical path 1-2-4-6-7-8-10, T<sub>E</sub> = 29 weeks, project variance = 5/3.</div>

### A2 Q4. Network and probability of completion in 27 days. <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-II Q8 (B)</b>: critical path 1-4-7, T<sub>E</sub> = 25 days, σ = 5.66, P ≈ 0.637.</div>

### A2 Q5. Explain the concept of dynamic programming problem. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (B)</b> and the characteristics in <b>CAT-II Q7 (B)</b>.</div>

### A2 Q6. State the applications of dynamic programming. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b>.</div>

### A2 Q7. Minimise z = y₁ + y₂ + … + yₙ subject to y₁·y₂·…·yₙ = b, yⱼ ≥ 0 (factorise b into n factors with minimum sum). <span class="m a">Assignment</span>

<div class="small">The question as printed reads "y1, y2, …, yn = b"; the intended constraint is the product y₁y₂…yₙ = b.</div>

**Stages:** j = 1, …, n (choose yⱼ). **State:** the quantity still to be factorised. Let fₙ(b) = minimum sum when b is split into n factors.

**Recursive relation:** fₙ(b) = min over 0 < z ≤ b { z + f<sub>n−1</sub>(b/z) }, with f₁(b) = b.

**n = 2:** f₂(b) = min { z + b/z }. d/dz: 1 − b/z² = 0 → z = √b (second derivative 2b/z³ > 0 → minimum). So f₂(b) = √b + √b = **2b<sup>1/2</sup>**, y₁ = y₂ = √b.

**n = 3:** f₃(b) = min { z + f₂(b/z) } = min { z + 2(b/z)<sup>1/2</sup> }. d/dz: 1 − b<sup>1/2</sup> z<sup>−3/2</sup> = 0 → z = b<sup>1/3</sup>. f₃(b) = b<sup>1/3</sup> + 2(b<sup>2/3</sup>)<sup>1/2</sup> = **3b<sup>1/3</sup>**.

**Induction:** assume f<sub>m</sub>(b) = m b<sup>1/m</sup>. Then f<sub>m+1</sub>(b) = min { z + m (b/z)<sup>1/m</sup> }; derivative 1 − b<sup>1/m</sup> z<sup>−1/m − 1</sup> = 0 → z = b<sup>1/(m+1)</sup> → f<sub>m+1</sub>(b) = b<sup>1/(m+1)</sup> + m b<sup>1/(m+1)</sup> = (m + 1) b<sup>1/(m+1)</sup>.

**Result:** y₁ = y₂ = … = yₙ = **b<sup>1/n</sup>**, minimum value **z = n·b<sup>1/n</sup>**. (Example: b = 64, n = 3 → each factor 4, minimum sum 12.)

### A2 Q8. Solve the LPP by dynamic programming: Max Z = 4x₁ + 14x₂. <span class="m a">Assignment</span>

<div class="ref">Same as <b>CAT-II Q9 (A)</b>: Max Z = 42 at x₁ = x₂ = 7/3 (alternative optimum (0, 3)).</div>

### A2 Q9. (i) Three time estimates in PERT; (ii) assumptions in PERT; (iii) CPM vs PERT. <span class="m a">Assignment</span>

**(i) Three time estimates**

- **Optimistic time (t₀ or a):** shortest possible time if everything goes exceptionally well (probability ≈ 1%).
- **Most likely time (t<sub>m</sub> or m):** time the activity would take most often under normal conditions (mode of the distribution).
- **Pessimistic time (t<sub>p</sub> or b):** longest time if everything goes wrong (excluding catastrophes).

Expected time t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>)/6; standard deviation σ = (t<sub>p</sub> − t₀)/6.

**(ii) Assumptions in PERT calculations**

1. Activity times follow a **β (beta) distribution**; the range t₀ to t<sub>p</sub> covers about 6σ.
2. Activity times are **statistically independent**.
3. The **critical path is clearly longer** than other paths, so the project time is the sum of critical activity times (other paths do not become critical).
4. By the **central limit theorem**, the project duration (sum of many independent times) is **normally distributed** with mean = Σ t<sub>e</sub> and variance = Σ σ² of the critical activities.
5. Estimates are made by experienced people independently of the schedule.

**(iii) CPM vs PERT** — see the table in **CAT-II Q5 (A)**.

### A2 Q10. Explain the PERT procedure. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b> and illustrate with <b>CAT-II Q8 (B)</b>.</div>

<div class="pb"></div>

## OR — Assignment 3: Game Theory & Sequencing <span class="m a">Assignment</span>

<div class="paper">Announced 09.12.2026 · Submit 15.12.2026 · Questions 1–7 (A3-1) and 8 (A3-2)</div>

### A3 Q1. Solve the game (4 × 5 payoff matrix). <span class="m a">Assignment</span>

<div class="ok">Original answer correct (saddle point, v = 4).</div>

| A \ B | B1 | B2 | B3 | B4 | B5 | Row min |
|---|---|---|---|---|---|---|
| A1 | 9 | 3 | 1 | 8 | 0 | 0 |
| A2 | 6 | 5 | **4** | 6 | 7 | **4** ← max |
| A3 | 2 | 4 | 3 | 3 | 8 | 2 |
| A4 | 5 | 6 | 2 | 2 | 1 | 1 |
| Col max | 9 | 6 | **4** ← min | 8 | 8 | |

Maximin = 4 = Minimax → **saddle point at (A2, B3)**. Optimal pure strategies: A plays A2, B plays B3. **Value of game v = 4** (game is not fair; favours A).

### A3 Q2. Solve the game [1 3 1; 0 −4 −3; 1 5 −1]. <span class="m a">Assignment</span>

<div class="fix">Correction: the original PDF used a wrong matrix [0 1 3; −4 5 1; −3 3 2]. The correct matrix from the question paper is below.</div>

| A \ B | B1 | B2 | B3 | Row min |
|---|---|---|---|---|
| A1 | **1** | 3 | **1** | **1** ← max |
| A2 | 0 | −4 | −3 | −4 |
| A3 | 1 | 5 | −1 | −1 |
| Col max | **1** | 5 | **1** | |

Maximin = 1, Minimax = 1 → saddle points at **(A1, B1)** and **(A1, B3)**. Optimal strategy for A: **A1**; for B: **B1 or B3**. **Value v = 1.**

### A3 Q3. Solve by the method of matrices: A = [1 −1 −1; −1 −1 3; −1 2 −1]. <span class="m a">Assignment</span>

<div class="fix">Not answered in the original PDF.</div>

**Saddle point check:** row minima −1, −1, −1 → maximin = −1; column maxima 1, 2, 3 → minimax = 1. Not equal → **no saddle point**; mixed strategies.

**Method of matrices (3 × 3):** |A| = 1(1 − 6) + 1(1 + 3) − 1(−2 − 1) = −5 + 4 + 3 = **2**.

adj A (transpose of cofactor matrix):

<pre>
         [ -5  -3  -4 ]
 adj A = [ -4  -2  -2 ]
         [ -3  -1  -2 ]
</pre>

- Row sum vector (for A): [1 1 1]·adj A = [−12, −6, −8]
- Column sum vector (for B): adj A·[1 1 1]ᵀ = [−12, −8, −6]ᵀ
- Sum of all elements of adj A = −26

**Player A:** (p₁, p₂, p₃) = (−12, −6, −8)/(−26) = **(6/13, 3/13, 4/13)**
**Player B:** (q₁, q₂, q₃) = (−12, −8, −6)/(−26) = **(6/13, 4/13, 3/13)**
**Value:** v = |A| / (sum of adj elements) = 2/(−26) = **−1/13**

**Check:** A's strategy vs B1: (6 − 3 − 4)/13 = −1/13 ✔; vs B2: (−6 − 3 + 8)/13 = −1/13 ✔; vs B3: (−6 + 9 − 4)/13 = −1/13 ✔. All probabilities are positive, so the solution is valid.

### A3 Q4. Using dominance property, solve A = [−5 3 1 20; 5 5 4 6; −4 −2 0 −5]. <span class="m a">Assignment</span>

<div class="fix">Correction: the original PDF used a wrong 2 × 5 matrix. The real matrix is 3 × 4.</div>

**Saddle point check first:** row minima −5, **4**, −5 → maximin 4; column maxima 5, 5, **4**, 20 → minimax 4. Saddle point at (A2, III), v = 4. Reduction by dominance confirms this:

1. **Row dominance (A maximises):** every element of row 2 ≥ row 3 (5 ≥ −4, 5 ≥ −2, 4 ≥ 0, 6 ≥ −5) → delete **row 3**.

| | I | II | III | IV |
|---|---|---|---|---|
| 1 | −5 | 3 | 1 | 20 |
| 2 | 5 | 5 | 4 | 6 |

2. **Column dominance (B minimises):** column III ≤ column II (1 ≤ 3, 4 ≤ 5) → delete **column II**; column III ≤ column IV (1 ≤ 20, 4 ≤ 6) → delete **column IV**.

| | I | III |
|---|---|---|
| 1 | −5 | 1 |
| 2 | 5 | 4 |

3. **Row dominance:** row 2 ≥ row 1 (5 ≥ −5, 4 ≥ 1) → delete **row 1** → [5 4].
4. **Column dominance:** 4 < 5 → B chooses **column III**.

**Solution: A plays row 2, B plays column III; value of the game v = 4.**

### A3 Q5. Solve the 3 × 3 game by the matrix oddment method: [3 −1 −3; −3 3 −1; −4 −3 3]. <span class="m a">Assignment</span>

<div class="fix">Correction: the original PDF swapped the oddments between the players and got v = −71/45. Correct values below (checked by linear programming).</div>

**No saddle point:** row minima −3, −3, −4 → maximin −3; column maxima 3, 3, 3 → minimax 3.

**Row oddments** — subtract each column from the next (C1 − C2, C2 − C3) in every row:

| Row | C1 − C2 | C2 − C3 |
|---|---|---|
| R1 | 3 − (−1) = 4 | −1 − (−3) = 2 |
| R2 | −3 − 3 = −6 | 3 − (−1) = 4 |
| R3 | −4 − (−3) = −1 | −3 − 3 = −6 |

Oddment of R1 = |det of rows R2, R3| = |(−6)(−6) − (4)(−1)| = |36 + 4| = **40**
Oddment of R2 = |det of rows R1, R3| = |(4)(−6) − (2)(−1)| = |−24 + 2| = **22**
Oddment of R3 = |det of rows R1, R2| = |(4)(4) − (2)(−6)| = |16 + 12| = **28**
Sum = 90.

**Column oddments** — subtract each row from the next (R1 − R2, R2 − R3) in every column:

| Column | R1 − R2 | R2 − R3 |
|---|---|---|
| C1 | 3 − (−3) = 6 | −3 − (−4) = 1 |
| C2 | −1 − 3 = −4 | 3 − (−3) = 6 |
| C3 | −3 − (−1) = −2 | −1 − 3 = −4 |

Oddment of C1 = |(−4)(−4) − (6)(−2)| = |16 + 12| = **28**
Oddment of C2 = |(6)(−4) − (1)(−2)| = |−24 + 2| = **22**
Oddment of C3 = |(6)(6) − (1)(−4)| = |36 + 4| = **40**
Sum = 90 (equal to the row sum ✔).

**Optimal strategies:**
- Player A: (40/90, 22/90, 28/90) = **(4/9, 11/45, 14/45)**
- Player B: (28/90, 22/90, 40/90) = **(14/45, 11/45, 4/9)**

**Value:** using A's strategy against column 1: v = [3(40) + (−3)(22) + (−4)(28)]/90 = (120 − 66 − 112)/90 = **−58/90 = −29/45 ≈ −0.644**.
Check with column 2: (−40 + 66 − 84)/90 = −58/90 ✔; column 3: (−120 − 22 + 84)/90 = −58/90 ✔.

### A3 Q6. 5 jobs on M1 → M2: optimum sequence, minimum elapsed time, idle times. <span class="m a">Assignment</span>

<div class="fix">Correction: the original PDF used different processing times and the sequence 3-1-2-5-4. Correct data and sequence below.</div>

| Job | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| M1 | 3 | 8 | 5 | 7 | 4 |
| M2 | 4 | 10 | 6 | 5 | 8 |

**Johnson's rule:** smallest time 3 (Job 1, M1) → first. Next 4 (Job 5, M1) → second (the 4 of Job 1 on M2 is already used). Next 5: Job 3 on M1 → third; Job 4 on M2 → last. Remaining Job 2 → fourth.
**Optimal sequence: 1 → 5 → 3 → 2 → 4.**

| Job | M1 in | M1 out | M2 in | M2 out | M2 idle |
|---|---|---|---|---|---|
| 1 | 0 | 3 | 3 | 7 | 3 |
| 5 | 3 | 7 | 7 | 15 | 0 |
| 3 | 7 | 12 | 15 | 21 | 0 |
| 2 | 12 | 20 | 21 | 31 | 0 |
| 4 | 20 | 27 | 31 | 36 | 0 |

**Minimum total elapsed time = 36 hours.**
Idle time of M1 = 36 − 27 = **9 hours** (after it finishes at 27). Idle time of M2 = **3 hours** (at the start).

### A3 Q7. 9 tasks on two machines (order M1 → M2). <span class="m a">Assignment</span>

<div class="fix">The original PDF gave only a sequence without times. Complete solution below.</div>

| Task | A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|---|
| M1 | 2 | 5 | 4 | 9 | 6 | 8 | 7 | 5 | 4 |
| M2 | 6 | 8 | 7 | 4 | 3 | 9 | 3 | 8 | 11 |

**Johnson's rule**

- Min 2 (A on M1) → position 1.
- Min 3 (E and G on M2) → last two positions: G 8th, E 9th (tie — either order gives the same total).
- Min 4: C and I on M1 → positions 2, 3; D on M2 → position 7.
- Min 5: B and H on M1 → positions 4, 5.
- Remaining F (8, 9): min 8 on M1 → position 6.

**Optimal sequence: A → C → I → B → H → F → D → G → E.**

| Task | M1 in–out | M2 in–out | M2 idle |
|---|---|---|---|
| A | 0–2 | 2–8 | 2 |
| C | 2–6 | 8–15 | 0 |
| I | 6–10 | 15–26 | 0 |
| B | 10–15 | 26–34 | 0 |
| H | 15–20 | 34–42 | 0 |
| F | 20–28 | 42–51 | 0 |
| D | 28–37 | 51–55 | 0 |
| G | 37–44 | 55–58 | 0 |
| E | 44–50 | 58–61 | 0 |

**Minimum elapsed time = 61 hours.** Idle M1 = 61 − 50 = **11 hours**; idle M2 = **2 hours**.

### A3 Q8. 7 tasks on Machines 1 → 2 → 3: sequence, elapsed time, idle times. <span class="m a">Assignment</span>

<div class="ok">The original answer (sequence A-D-G-F-B-C-E, 59 hours; idle 13, 37, 7) is correct.</div>

| Task | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| M1 | 3 | 8 | 7 | 4 | 9 | 8 | 7 |
| M2 | 4 | 3 | 2 | 5 | 1 | 4 | 3 |
| M3 | 6 | 7 | 5 | 11 | 5 | 6 | 12 |

**Condition for converting to 2 machines:** min M1 = 3, min M3 = 5, max M2 = 5. Since **min M3 (5) ≥ max M2 (5)**, the condition holds.

**Fictitious machines** G = M1 + M2, H = M2 + M3:

| Task | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| G | 7 | 11 | 9 | 9 | 10 | 12 | 10 |
| H | 10 | 10 | 7 | 16 | 6 | 10 | 15 |

**Johnson's rule:** 6 (E on H) → last; 7 (A on G) → first, 7 (C on H) → 6th; 9 (D on G) → 2nd; 10 (G on G) → 3rd, 10 (B on H, F on H) → 5th and 4th.
**Optimal sequence: A → D → G → F → B → C → E.**

| Task | M1 in–out | M2 in–out | M3 in–out |
|---|---|---|---|
| A | 0–3 | 3–7 | 7–13 |
| D | 3–7 | 7–12 | 13–24 |
| G | 7–14 | 14–17 | 24–36 |
| F | 14–22 | 22–26 | 36–42 |
| B | 22–30 | 30–33 | 42–49 |
| C | 30–37 | 37–39 | 49–54 |
| E | 37–46 | 46–47 | 54–59 |

**Minimum total elapsed time = 59 hours.**
Idle M1 = 59 − 46 = **13 h**; idle M2 = 59 − 22 = **37 h**; idle M3 = 59 − 52 = **7 h** (7 h at the start; no gaps afterwards).

<div style="margin-top:20px" class="small">— End of document —</div>
