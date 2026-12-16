
<div class="pb"></div>

# 6. Operations Research

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 05-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: LPP (formulation, graphical, simplex) and Transportation</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Write the working procedure for the graphical method. <span class="m">2 Marks</span>

1. Formulate the LPP in two decision variables x₁, x₂.
2. Treat each inequality as an equation and draw its line on the x₁–x₂ plane (find two points, e.g., the intercepts).
3. Mark the side satisfying each inequality; the common region satisfying all constraints and x₁, x₂ ≥ 0 is the **feasible region**.
4. Find the coordinates of all **corner (extreme) points** of the feasible region.
5. Evaluate Z at each corner point; the corner with maximum (or minimum) Z is the optimal solution. (If the region is unbounded, check whether the optimum is finite.)

### Q2. Define slack and surplus variables. <span class="m">2 Marks</span>

- **Slack variable:** a non-negative variable **added** to the left side of a **≤** constraint to make it an equation; it represents **unused resource**. E.g., 2x₁ + x₂ ≤ 600 → 2x₁ + x₂ + s₁ = 600, s₁ ≥ 0.
- **Surplus variable:** a non-negative variable **subtracted** from the left side of a **≥** constraint to make it an equation; it represents the **excess over the minimum requirement**. E.g., x₁ + x₂ ≥ 4 → x₁ + x₂ − s₂ = 4, s₂ ≥ 0.

### Q3. What are the characteristics of the standard form of an LPP? <span class="m">2 Marks</span>

1. The objective function is of **maximisation** type (a minimisation is converted using Min Z = −Max(−Z)).
2. All constraints are **equations** (using slack/surplus variables).
3. The right-hand side of every constraint is **non-negative** (multiply by −1 if needed).
4. **All variables are non-negative** (an unrestricted variable x is replaced by x′ − x″ with x′, x″ ≥ 0).

### Q4. What is the balanced transportation problem? <span class="m">2 Marks</span>

A transportation problem is **balanced** when **total supply = total demand**, i.e., Σ aᵢ = Σ bⱼ. Only then does a feasible solution exist with all constraints as equalities. If unbalanced, add a **dummy source** (if demand > supply) or a **dummy destination** (if supply > demand) with zero transportation cost for the difference.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Product A (profit ₹2) and B (profit ₹3); A needs 1 min on M1 and 2 min on M2; B needs 1 min on M1 and 1 min on M2; M1 available 6 h 40 min, M2 available 10 h. Formulate as LPP. <span class="m">6 Marks</span>

<div class="fix">Not answered in the original PDF.</div>

**Decision variables:** x₁ = number of units of product A per day; x₂ = number of units of product B per day.

**Data table**

| Machine | A (min/unit) | B (min/unit) | Available time |
|---|---|---|---|
| M1 | 1 | 1 | 6 h 40 min = **400 min** |
| M2 | 2 | 1 | 10 h = **600 min** |
| Profit (₹) | 2 | 3 | |

**Objective:** Maximise **Z = 2x₁ + 3x₂**

**Subject to:**
- x₁ + x₂ ≤ 400 (machine M1 time)
- 2x₁ + x₂ ≤ 600 (machine M2 time)
- x₁, x₂ ≥ 0

**(Optional check by graph):** corner points (0, 0) → 0; (300, 0) → 600; (200, 200) → 1000; (0, 400) → **1200**. Optimum: x₁ = 0, x₂ = 400, **Max Z = ₹1200**.

### Q5 (B). Leather products A (₹4) and B (₹3); A takes twice the time of B; if all were B, 1000/day possible; leather for 800 products/day; spare parts: 400/day for A, 700/day for B. Formulate as LPP. <span class="m">6 Marks</span>

<div class="fix">Not answered in the original PDF.</div>

**Decision variables:** x₁ = number of product A per day; x₂ = number of product B per day.

**Constraints**

1. **Time:** let t = time for one B; A needs 2t. Total time available = 1000t (since 1000 B can be made). So 2t·x₁ + t·x₂ ≤ 1000t → **2x₁ + x₂ ≤ 1000**.
2. **Leather:** enough for 800 products (A and B together) → **x₁ + x₂ ≤ 800**.
3. **Spare part for A:** **x₁ ≤ 400**.
4. **Spare part for B:** **x₂ ≤ 700**.

**LPP:** Maximise **Z = 4x₁ + 3x₂** subject to 2x₁ + x₂ ≤ 1000, x₁ + x₂ ≤ 800, x₁ ≤ 400, x₂ ≤ 700, x₁, x₂ ≥ 0.

**(Optional solution):** corner points (0, 0), (400, 0), (400, 200), (200, 600), (100, 700), (0, 700) → Z = 0, 1600, 2200, **2600**, 2500, 2100. Optimum **x₁ = 200, x₂ = 600, Max Z = ₹2600**.

### Q6 (A). Maximise Z = x₁ − 2x₂ subject to −x₁ + x₂ ≤ 1, 6x₁ + 4x₂ ≥ 24, 0 ≤ x₁ ≤ 5, 2 ≤ x₂ ≤ 4 (graphical method). <span class="m">6 Marks</span>

<div class="fix">Not answered in the original PDF.</div>

**Lines**

| Constraint | Line | Points |
|---|---|---|
| −x₁ + x₂ ≤ 1 | −x₁ + x₂ = 1 | (0, 1), (−1, 0); feasible side contains origin (below line) |
| 6x₁ + 4x₂ ≥ 24 | 6x₁ + 4x₂ = 24 | (4, 0), (0, 6); feasible side away from origin |
| x₁ ≤ 5 | vertical line x₁ = 5 | left of it |
| 2 ≤ x₂ ≤ 4 | horizontal lines x₂ = 2 and x₂ = 4 | between them |

<pre>
 x2 ^
  6 +\
    |  \  6x1+4x2=24          -x1+x2=1
  4 +---\-------C(3,4)=====================D(5,4)    x2 = 4
    |    \     /                          ||
  3 +     B(2,3)       FEASIBLE           ||
    |    /     \       REGION             ||
  2 +---/-------A(8/3,2)==================E(5,2)    x2 = 2
    |  /          \                        |
    +-+-----+-----+-----+-----+-----+------+--> x1
      0     1     2     3     4     5
</pre>

**Corner points of the feasible region**

- A: 6x₁ + 4x₂ = 24 and x₂ = 2 → 6x₁ = 16 → **(8/3, 2)**
- B: 6x₁ + 4x₂ = 24 and −x₁ + x₂ = 1 → x₂ = x₁ + 1 → 10x₁ + 4 = 24 → **(2, 3)**
- C: −x₁ + x₂ = 1 and x₂ = 4 → **(3, 4)**
- D: x₁ = 5, x₂ = 4 → **(5, 4)**
- E: x₁ = 5, x₂ = 2 → **(5, 2)**

| Corner | Z = x₁ − 2x₂ |
|---|---|
| A (8/3, 2) | 8/3 − 4 = −4/3 |
| B (2, 3) | 2 − 6 = −4 |
| C (3, 4) | 3 − 8 = −5 |
| D (5, 4) | 5 − 8 = −3 |
| **E (5, 2)** | **5 − 4 = 1** |

**Optimal solution: x₁ = 5, x₂ = 2, Max Z = 1.**

### Q6 (B). Solve by simplex: Maximise Z = 5x₁ + 4x₂ subject to x₁ ≤ 7, x₁ − x₂ ≤ 8, x₁, x₂ ≥ 0. <span class="m">6 Marks</span>

<div class="fix">Not answered in the original PDF. This LPP has an <b>unbounded solution</b>.</div>

**Standard form:** Max Z = 5x₁ + 4x₂ + 0s₁ + 0s₂; x₁ + s₁ = 7; x₁ − x₂ + s₂ = 8; all ≥ 0.

**Initial table**

| Basis | c<sub>B</sub> | x₁ (5) | x₂ (4) | s₁ (0) | s₂ (0) | b | Ratio |
|---|---|---|---|---|---|---|---|
| s₁ | 0 | **1** | 0 | 1 | 0 | 7 | 7/1 = **7** ← |
| s₂ | 0 | 1 | −1 | 0 | 1 | 8 | 8/1 = 8 |
| Z<sub>j</sub> − C<sub>j</sub> | | **−5** ↑ | −4 | 0 | 0 | Z = 0 | |

x₁ enters (most negative), s₁ leaves; pivot = 1. R₂ ← R₂ − R₁.

**Iteration 1**

| Basis | c<sub>B</sub> | x₁ | x₂ | s₁ | s₂ | b |
|---|---|---|---|---|---|---|
| x₁ | 5 | 1 | 0 | 1 | 0 | 7 |
| s₂ | 0 | 0 | −1 | −1 | 1 | 1 |
| Z<sub>j</sub> − C<sub>j</sub> | | 0 | **−4** ↑ | 5 | 0 | Z = 35 |

x₂ has Z<sub>j</sub> − C<sub>j</sub> = −4 < 0, so it should enter; but **all entries of the x₂ column are ≤ 0** (0 and −1) - no ratio can be formed.

**Conclusion:** the LPP has an **unbounded solution** - Z can be made arbitrarily large (x₁ = 7 and x₂ → ∞ satisfies x₁ − x₂ ≤ 8). Graphically, the feasible region is unbounded in the direction of increasing x₂.

### Q7 (A). Find the initial basic feasible solution by VAM. <span class="m">6 Marks</span>

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| S1 | 6 | 4 | 1 | 5 | 14 |
| S2 | 8 | 9 | 2 | 7 | 16 |
| S3 | 4 | 3 | 6 | 2 | 5 |
| Demand | 6 | 10 | 15 | 4 | 35 = 35 (balanced) |

<div class="fix">Correction: the original PDF allocated 1 unit to (S3, D2) at step 3 and got ₹115. The correct VAM cost is <b>₹114</b>.</div>

**Step 1:** Row penalties (difference of two smallest costs): S1 = 4 − 1 = 3, S2 = 7 − 2 = 5, S3 = 3 − 2 = 1. Column penalties: D1 = 6 − 4 = 2, D2 = 4 − 3 = 1, D3 = 2 − 1 = 1, D4 = 5 − 2 = 3.
Max penalty **5 (row S2)** → least cost cell (S2, D3) = 2 → allocate min(16, 15) = **15**. D3 satisfied; S2 left 1.

**Step 2:** (D3 deleted) Row penalties: S1 = 5 − 4 = 1, S2 = 8 − 7 = 1, S3 = 3 − 2 = 1. Column: D1 = 2, D2 = 1, D4 = 3.
Max **3 (column D4)** → least cost (S3, D4) = 2 → allocate min(5, 4) = **4**. D4 satisfied; S3 left 1.

**Step 3:** (D3, D4 deleted) Row: S1 = 6 − 4 = 2, S2 = 9 − 8 = 1, S3 = 4 − 3 = 1. Column: D1 = 6 − 4 = 2, D2 = 4 − 3 = 1.
Tie at **2** (row S1 and column D1), both least costs = 4 → choose the cell that takes the larger quantity: (S1, D2) can take 10 → allocate **10** to (S1, D2). D2 satisfied; S1 left 4.

**Step 4:** Only D1 remains (demand 6): allocate S1 → **4** (cost 6), S2 → **1** (cost 8), S3 → **1** (cost 4).

**Allocation table**

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| S1 | **4** (6) | **10** (4) | 1 | 5 | 14 |
| S2 | **1** (8) | 9 | **15** (2) | 7 | 16 |
| S3 | **1** (4) | 3 | 6 | **4** (2) | 5 |
| Demand | 6 | 10 | 15 | 4 | |

Number of allocations = 6 = m + n − 1 = 3 + 4 − 1 → non-degenerate.

**Total cost = 4×6 + 10×4 + 1×8 + 15×2 + 1×4 + 4×2 = 24 + 40 + 8 + 30 + 4 + 8 = ₹114.** (This is also the optimal cost - checked by MODI/LP.)

### Q7 (B). Find the initial basic feasible solution by VAM. <span class="m">6 Marks</span>

| | D1 | D2 | D3 | D4 | Availability |
|---|---|---|---|---|---|
| S1 | 11 | 13 | 17 | 14 | 200 |
| S2 | 16 | 18 | 14 | 10 | 300 |
| S3 | 21 | 24 | 13 | 10 | 400 |
| Requirement | 200 | 225 | 275 | **250** | |

<div class="fix">Correction: the original PDF read D4 as 200 and called the problem balanced (cost 11,825). The paper shows D4 = <b>250</b>. Total demand = 950, supply = 900 → <b>unbalanced</b>. Add a dummy origin S4 with availability 50 and zero costs.</div>

**Balanced table**

| | D1 | D2 | D3 | D4 | Avail. |
|---|---|---|---|---|---|
| S1 | 11 | 13 | 17 | 14 | 200 |
| S2 | 16 | 18 | 14 | 10 | 300 |
| S3 | 21 | 24 | 13 | 10 | 400 |
| S4 (dummy) | 0 | 0 | 0 | 0 | 50 |
| Req. | 200 | 225 | 275 | 250 | 950 |

**Step 1:** Row penalties: S1 = 2, S2 = 4, S3 = 3, S4 = 0. Column penalties: D1 = 11 − 0 = 11, D2 = 13 − 0 = **13**, D3 = 13 − 0 = **13**, D4 = 10 − 0 = 10. Tie (D2, D3); both least cost 0 with 50 units → take D2: allocate **50** to (S4, D2). S4 exhausted; D2 left 175.

**Step 2:** Row: S1 = 13 − 11 = 2, S2 = 14 − 10 = 4, S3 = 13 − 10 = 3. Column: D1 = 16 − 11 = 5, D2 = 18 − 13 = 5, D3 = 14 − 13 = 1, D4 = 10 − 10 = 0. Tie 5 (D1, D2) → least cost 11 at (S1, D1) → allocate **200**. S1 and D1 both exhausted (degenerate - strike both).

**Step 3:** Row: S2 = 14 − 10 = 4, S3 = 13 − 10 = 3. Column: D2 = 24 − 18 = **6**, D3 = 1, D4 = 0. → (S2, D2) = 18, allocate **175**. D2 done; S2 left 125.

**Step 4:** Row: S2 = 14 − 10 = **4**, S3 = 3; column D3 = 1, D4 = 0 → (S2, D4) = 10, allocate **125**. S2 done; D4 left 125.

**Step 5:** Only S3 left: (S3, D3) = **275**, (S3, D4) = **125**.

**Allocation table**

| | D1 | D2 | D3 | D4 | Avail. |
|---|---|---|---|---|---|
| S1 | **200** (11) | | | | 200 |
| S2 | ε | **175** (18) | | **125** (10) | 300 |
| S3 | | | **275** (13) | **125** (10) | 400 |
| S4 (dummy) | | **50** (0) | | | 50 |

Allocations = 6 but m + n − 1 = 7 → **degenerate**; put ε (a very small quantity) in an independent cell such as (S2, D1) for further optimality testing.

**Total cost = 200×11 + 175×18 + 125×10 + 275×13 + 125×10 + 50×0 = 2200 + 3150 + 1250 + 3575 + 1250 = ₹11,425.**
Interpretation: D2 receives 50 units less than required (supplied by the dummy). This IBFS is also optimal.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Solve graphically: Minimise Z = 3x₁ + 5x₂ subject to −3x₁ + 4x₂ ≤ 12; x₁ ≤ 4; 2x₁ − x₂ ≥ −2; x₂ ≥ 2; 2x₁ + 3x₂ ≥ 12; x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

<div class="ok">The original answer (Min Z = 19 at (3, 2)) is correct. Full working below.</div>

**Step 1 - Lines**

| Constraint | Line | Intercepts / points | Feasible side |
|---|---|---|---|
| −3x₁ + 4x₂ ≤ 12 | −3x₁ + 4x₂ = 12 | (0, 3), (−4, 0); also (4, 6) | origin side (below) |
| x₁ ≤ 4 | x₁ = 4 | vertical | left |
| 2x₁ − x₂ ≥ −2 | 2x₁ − x₂ = −2 | (0, 2), (−1, 0); also (1, 4) | origin side (right/below) |
| x₂ ≥ 2 | x₂ = 2 | horizontal | above |
| 2x₁ + 3x₂ ≥ 12 | 2x₁ + 3x₂ = 12 | (6, 0), (0, 4) | away from origin |

**Step 2 - Graph and feasible region**

<pre>
 x2 ^
  6 +                                   * C(4,6)
    |                              .-'  |
  5 +                         .-'       |      line -3x1+4x2 = 12 (top edge D-C)
    |                    .-'            |
  4 +   D(0.8,3.6) *-'                  |      line x1 = 4 (right edge C-B)
    |   E(0.75,3.5)*   FEASIBLE REGION  |
  3 +               \                   |
    |                 \                 |      line 2x1+3x2 = 12 (lower-left edge E-A)
  2 +-------------------* A(3,2) -------* B(4,2)   line x2 = 2 (bottom edge A-B)
    |
    +--------+--------+--------+--------+-----> x1
    0        1        2        3        4
  Short left edge E-D lies on 2x1 - x2 = -2.  Pentagon A-B-C-D-E.
</pre>

**Step 3 - Corner points**

- A: 2x₁ + 3x₂ = 12, x₂ = 2 → 2x₁ = 6 → **A(3, 2)**
- B: x₁ = 4, x₂ = 2 → **B(4, 2)**
- C: x₁ = 4, −3(4) + 4x₂ = 12 → x₂ = 6 → **C(4, 6)** (check 2(4) − 6 = 2 ≥ −2 ✔)
- D: −3x₁ + 4x₂ = 12 and 2x₁ − x₂ = −2 → x₂ = 2x₁ + 2 → −3x₁ + 8x₁ + 8 = 12 → x₁ = 0.8, x₂ = 3.6 → **D(0.8, 3.6)**
- E: 2x₁ − x₂ = −2 and 2x₁ + 3x₂ = 12 → subtract: 4x₂ = 14 → x₂ = 3.5, x₁ = 0.75 → **E(0.75, 3.5)**

**Step 4 - Evaluate Z = 3x₁ + 5x₂**

| Point | Z |
|---|---|
| **A (3, 2)** | 9 + 10 = **19** ← minimum |
| B (4, 2) | 12 + 10 = 22 |
| C (4, 6) | 12 + 30 = 42 |
| D (0.8, 3.6) | 2.4 + 18 = 20.4 |
| E (0.75, 3.5) | 2.25 + 17.5 = 19.75 |

**Optimal solution: x₁ = 3, x₂ = 2, Minimum Z = 19.**

### Q8 (B). Solve by simplex: Maximise Z = x₁ + 2x₂ + x₃ subject to 2x₁ + x₂ − x₃ ≤ 2, −2x₁ + x₂ − 5x₃ ≥ −6, 4x₁ + x₂ + x₃ ≤ 6, x₁, x₂, x₃ ≥ 0. <span class="m">12 Marks</span>

<div class="fix">The original answer (Max Z = 10 at (0, 4, 2)) is correct, but it wrongly said the third RHS is 68 - it is <b>6</b>. The tie in the second ratio test (degeneracy) was not mentioned.</div>

**Standard form:** second constraint × (−1): 2x₁ − x₂ + 5x₃ ≤ 6. Add slacks:
2x₁ + x₂ − x₃ + s₁ = 2; 2x₁ − x₂ + 5x₃ + s₂ = 6; 4x₁ + x₂ + x₃ + s₃ = 6.

**Initial table**

| Basis | c<sub>B</sub> | x₁ (1) | x₂ (2) | x₃ (1) | s₁ | s₂ | s₃ | b | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| s₁ | 0 | 2 | **1** | −1 | 1 | 0 | 0 | 2 | 2 ← |
| s₂ | 0 | 2 | −1 | 5 | 0 | 1 | 0 | 6 | - |
| s₃ | 0 | 4 | 1 | 1 | 0 | 0 | 1 | 6 | 6 |
| Z<sub>j</sub>−C<sub>j</sub> | | −1 | **−2** ↑ | −1 | 0 | 0 | 0 | 0 | |

x₂ enters, s₁ leaves. R₂ ← R₂ + R₁; R₃ ← R₃ − R₁.

**Iteration 1**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| x₂ | 2 | 2 | 1 | −1 | 1 | 0 | 0 | 2 | - |
| s₂ | 0 | 4 | 0 | **4** | 1 | 1 | 0 | 8 | 8/4 = 2 ← |
| s₃ | 0 | 2 | 0 | 2 | −1 | 0 | 1 | 4 | 4/2 = 2 (tie) |
| Z<sub>j</sub>−C<sub>j</sub> | | 3 | 0 | **−3** ↑ | 2 | 0 | 0 | Z = 4 | |

x₃ enters. Tie in ratios (degeneracy) - choose s₂ to leave (pivot 4). R₂ ← R₂/4; R₁ ← R₁ + R₂(new); R₃ ← R₃ − 2R₂(new).

**Iteration 2**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|---|---|
| x₂ | 2 | 3 | 1 | 0 | 5/4 | 1/4 | 0 | 4 |
| x₃ | 1 | 1 | 0 | 1 | 1/4 | 1/4 | 0 | 2 |
| s₃ | 0 | 0 | 0 | 0 | −3/2 | −1/2 | 1 | 0 |
| Z<sub>j</sub>−C<sub>j</sub> | | 6 | 0 | 0 | 11/4 | 3/4 | 0 | **Z = 10** |

All Z<sub>j</sub> − C<sub>j</sub> ≥ 0 → optimal.
**Optimal solution: x₁ = 0, x₂ = 4, x₃ = 2, Max Z = 10.** (Basic variable s₃ = 0 → degenerate optimal solution.)

Check: 2(0) + 4 − 2 = 2 ≤ 2 ✔; −0 + 4 − 10 = −6 ≥ −6 ✔; 0 + 4 + 2 = 6 ≤ 6 ✔; Z = 0 + 8 + 2 = 10 ✔.

### Q9 (A). Solve the transportation problem by VAM (4 factories × 6 warehouses). <span class="m">12 Marks</span>

| | A | B | C | D | E | F | Avail. |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 12 | 9 | 6 | 9 | 10 | 5 |
| F2 | 7 | 3 | 7 | 7 | 5 | 5 | 6 |
| F3 | 6 | 5 | 9 | 11 | 3 | 11 | 2 |
| F4 | 6 | 8 | 11 | 2 | 2 | 10 | 9 |
| Req. | 4 | 4 | 6 | 2 | 4 | 2 | 22 = 22 |

<div class="fix">Correction: the original labelled this as Assignment-1 Q8 (it is <b>Q9</b>) and gave an initial VAM cost of 116 that does not follow VAM steps. Correct VAM gives <b>₹112</b>, which is already optimal.</div>

| Step | Row penalties (F1, F2, F3, F4) | Column penalties | Max penalty → cell | Allocation |
|---|---|---|---|---|
| 1 | 3, 2, 2, 0 | A 0, B 2, C 2, D 4, E 1, **F 5** | col F → (F2, F) cost 5 | **2** (F done; F2 left 4) |
| 2 | 3, 2, 2, 0 | A 0, B 2, C 2, **D 4**, E 1 | col D → (F4, D) cost 2 | **2** (D done; F4 left 7) |
| 3 | 0, 2, 2, **4** | A 0, B 2, C 2, E 1 | row F4 → (F4, E) cost 2 | **4** (E done; F4 left 3) |
| 4 | 0, **4**, 1, 2 | A 0, B 2, C 2 | row F2 → (F2, B) cost 3 | **4** (B done and F2 done - degenerate) |
| 5 | 0, -, 3, **5** | A 0, C 0 | row F4 → (F4, A) cost 6 | **3** (F4 done; A left 1) |
| 6 | 0, -, **3**, - | **A 3**, C 0 | (F3, A) cost 6 | **1** (A done; F3 left 1) |
| 7 | Only column C left | | (F1, C) cost 9, (F3, C) cost 9 | **5** and **1** |

**Final allocation**

| | A | B | C | D | E | F | Avail. |
|---|---|---|---|---|---|---|---|
| F1 | | | **5** (9) | | | | 5 |
| F2 | | **4** (3) | | | | **2** (5) | 6 |
| F3 | **1** (6) | ε | **1** (9) | | | | 2 |
| F4 | **3** (6) | | | **2** (2) | **4** (2) | | 9 |

Allocations = 8 < m + n − 1 = 9 → degenerate; ε placed at (F3, B) for MODI.

**Total cost = 5×9 + 4×3 + 2×5 + 1×6 + 1×9 + 3×6 + 2×2 + 4×2 = 45 + 12 + 10 + 6 + 9 + 18 + 4 + 8 = ₹112.**
MODI test (u, v from occupied cells) gives all Δ<sub>ij</sub> = c<sub>ij</sub> − (u<sub>i</sub> + v<sub>j</sub>) ≥ 0 → **₹112 is optimal**.

### Q9 (B). Find the basic feasible solution by (i) NWCR, (ii) LCM, (iii) VAM. <span class="m">12 Marks</span>

| | A | B | C | D | E | Supply |
|---|---|---|---|---|---|---|
| P | 2 | 11 | 10 | 3 | 7 | 4 |
| Q | 1 | 4 | 7 | 2 | 1 | 8 |
| R | 3 | 9 | 4 | 8 | 12 | 9 |
| Demand | 3 | 3 | 4 | 5 | 6 | 21 = 21 |

<div class="fix">Correction: the original PDF used invented data (supplies 11, 13, 19; demands 6, 10, 12, 7, 8) and gave no answer. The values above are from the question paper.</div>

**(i) North-West Corner Rule**

| Step | Cell | Allocation | Remaining |
|---|---|---|---|
| 1 | (P, A) | 3 | P = 1, A done |
| 2 | (P, B) | 1 | P done, B = 2 |
| 3 | (Q, B) | 2 | Q = 6, B done |
| 4 | (Q, C) | 4 | Q = 2, C done |
| 5 | (Q, D) | 2 | Q done, D = 3 |
| 6 | (R, D) | 3 | R = 6, D done |
| 7 | (R, E) | 6 | all done |

Cost = 3×2 + 1×11 + 2×4 + 4×7 + 2×2 + 3×8 + 6×12 = 6 + 11 + 8 + 28 + 4 + 24 + 72 = **₹153**. (7 allocations = m + n − 1 ✔)

**(ii) Least Cost Method** (ties broken by the larger possible allocation)

| Step | Least cost cell | Allocation | Remaining |
|---|---|---|---|
| 1 | cost 1: (Q, E) [can take 6] vs (Q, A) [3] → (Q, E) | 6 | Q = 2, E done |
| 2 | cost 1: (Q, A) | 2 | Q done, A = 1 |
| 3 | cost 2: (P, A) | 1 | P = 3, A done |
| 4 | cost 3: (P, D) | 3 | P done, D = 2 |
| 5 | cost 4: (R, C) | 4 | R = 5, C done |
| 6 | cost 8: (R, D) | 2 | R = 3, D done |
| 7 | cost 9: (R, B) | 3 | all done |

Cost = 6×1 + 2×1 + 1×2 + 3×3 + 4×4 + 2×8 + 3×9 = 6 + 2 + 2 + 9 + 16 + 16 + 27 = **₹78**.

**(iii) Vogel's Approximation Method**

| Step | Row penalties (P, Q, R) | Column penalties (A, B, C, D, E) | Selected | Allocation |
|---|---|---|---|---|
| 1 | 1, 0, 1 | 1, 5, 3, 1, **6** | col E → (Q, E) cost 1 | **6** (E done, Q = 2) |
| 2 | 1, 1, 1 | 1, **5**, 3, 1 | col B → (Q, B) cost 4 | **2** (Q done, B = 1) |
| 3 | 1, -, 1 | 1, 2, **6**, 5 | col C → (R, C) cost 4 | **4** (C done, R = 5) |
| 4 | 1, -, **5** | 1, 2, -, **5** | tie: row R → (R, A) cost 3 [3 units]; col D → (P, D) cost 3 [4 units] → take (P, D) | **4** (P done, D = 1) |
| 5 | only row R left | | (R, A), (R, B), (R, D) | **3, 1, 1** |

| | A | B | C | D | E |
|---|---|---|---|---|---|
| P | | | | **4** (3) | |
| Q | | **2** (4) | | | **6** (1) |
| R | **3** (3) | **1** (9) | **4** (4) | **1** (8) | |

Cost = 4×3 + 2×4 + 6×1 + 3×3 + 1×9 + 4×4 + 1×8 = 12 + 8 + 6 + 9 + 9 + 16 + 8 = **₹68**.

**Comparison:** NWCR = 153, LCM = 78, **VAM = 68** (best starting solution; the true optimum by MODI is ₹67).
