<div class="pb"></div>

## OR - Semester Exam Question Paper - Max. Marks 100

<div class="paper">M.E. Degree Examinations, Jan 2026 · 45125B01 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. What do you mean by Linear Programming? <span class="m">2 Marks</span>

**Linear programming** is a method to find the best (maximum or minimum) value of a **linear objective function** subject to **linear constraints** (equalities or inequalities) and non-negative decision variables, e.g. Max Z = c<sup>T</sup>x, Ax ≤ b, x ≥ 0.

### Q2. What is an unbalanced transportation problem? <span class="m">2 Marks</span>

A transportation problem where **total supply ≠ total demand**. It is balanced by adding a **dummy row** (if demand > supply) or **dummy column** (if supply > demand) with zero costs.

### Q3. What is critical path? <span class="m">2 Marks</span>

The **longest path** from the start to the end event of a project network. Its activities have **zero total float**; any delay in them delays the whole project. Its length is the minimum project duration.

### Q4. State principle of optimality. <span class="m">2 Marks</span>

(Bellman) **An optimal policy has the property that, whatever the initial state and decision, the remaining decisions must form an optimal policy for the state resulting from the first decision.**

### Q5. Define pay-off matrix in a game. <span class="m">2 Marks</span>

A table giving the **gain of player A** (loss of player B) for every pair of strategies: rows = A's strategies, columns = B's strategies, entry a<sub>ij</sub> = payoff to A when A plays i and B plays j (two-person zero-sum game).

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Solve graphically: Max Z = 3x₁ + 2x₂ subject to −2x₁ + x₂ ≤ 1, x₁ ≤ 2, x₁ + x₂ ≤ 3, x₁, x₂ ≥ 0. <span class="m">6 Marks</span>

**Lines:**

- L1: −2x₁ + x₂ = 1 → (0, 1), (1, 3)
- L2: x₁ = 2
- L3: x₁ + x₂ = 3 → (0, 3), (3, 0)

```plot
lp([(-2,1,1,'<=','−2x₁ + x₂ = 1'),(1,0,2,'<=','x₁ = 2'),(1,1,3,'<=','x₁ + x₂ = 3'),(1,0,0,'>=','x₁ = 0'),(0,1,0,'>=','x₂ = 0')],(-0.2,3.5),(-0.2,3.5),
   pts=[(0,0,'(0, 0)'),(2,0,'(2, 0)'),(2,1,'(2, 1)'),(2/3,7/3,'(2/3, 7/3)'),(0,1,'(0, 1)')],opt=(2,1))
```

**Corner points:** L1 ∩ L3: x₂ = 1 + 2x₁, x₁ + 1 + 2x₁ = 3 → x₁ = 2/3, x₂ = 7/3. L2 ∩ L3: (2, 1).

| Corner | Z = 3x₁ + 2x₂ |
|---|---|
| (0, 0) | 0 |
| (2, 0) | 6 |
| **(2, 1)** | **8** |
| (2/3, 7/3) | 6.67 |
| (0, 1) | 2 |

**Max Z = 8 at x₁ = 2, x₂ = 1.**

### Q6 (B). Express the LP problem in standard form: Max Z = 3x₁ + 2x₂ + 5x₃ subject to 2x₁ − 3x₂ ≤ 3, x₁ + 2x₂ + 3x₃ ≥ 5, 3x₁ + 2x₃ ≤ 2, x₁, x₂ ≥ 0. <span class="m">6 Marks</span>

**Rules for standard form:**

1. Objective as maximisation.
2. All constraints as **equations** with non-negative right-hand sides.
3. ≤ constraint: **add a slack** variable; ≥ constraint: **subtract a surplus** variable.
4. All variables ≥ 0: an **unrestricted** variable is replaced by the difference of two non-negative variables.

**Here:** only x₁, x₂ ≥ 0 are given, so **x₃ is unrestricted**: put x₃ = x₃′ − x₃″ with x₃′, x₃″ ≥ 0.

**Standard form:**

Max Z = 3x₁ + 2x₂ + 5x₃′ − 5x₃″ + 0s₁ + 0s₂ + 0s₃

subject to

- 2x₁ − 3x₂ + s₁ = 3
- x₁ + 2x₂ + 3x₃′ − 3x₃″ − s₂ = 5
- 3x₁ + 2x₃′ − 2x₃″ + s₃ = 2
- x₁, x₂, x₃′, x₃″, s₁, s₂, s₃ ≥ 0

(s₁, s₃ are slack variables; s₂ is a surplus variable.)

### Q7 (A). A laptop company has to transport laptops from Bangalore, Hyderabad and Mumbai to Chennai, Madurai and Salem. Using least cost method, find a basic feasible solution. <span class="m">6 Marks</span>

| | Chennai | Madurai | Salem | Supply |
|---|---|---|---|---|
| Bangalore | 4 | 5 | 1 | 40 |
| Hyderabad | 3 | 4 | 3 | 60 |
| Mumbai | 6 | 2 | 8 | 70 |
| Demand | 70 | 40 | 60 | 170 |

Total supply = total demand = 170 → balanced.

**Steps (pick the lowest-cost cell, allocate as much as possible, cross out the satisfied row or column):**

| Step | Cell (cost) | Allocation | Remaining |
|---|---|---|---|
| 1 | (Bangalore, Salem) 1 | 40 | Bangalore done; Salem needs 20 |
| 2 | (Mumbai, Madurai) 2 | 40 | Madurai done; Mumbai has 30 |
| 3 | (Hyderabad, Chennai) 3 | 60 | Hyderabad done; Chennai needs 10 (tie with (Hyderabad, Salem) 3 broken by the larger allocation) |
| 4 | (Mumbai, Chennai) 6 | 10 | Chennai done; Mumbai has 20 |
| 5 | (Mumbai, Salem) 8 | 20 | all done |

| | Chennai | Madurai | Salem |
|---|---|---|---|
| Bangalore | | | 40 (1) |
| Hyderabad | 60 (3) | | |
| Mumbai | 10 (6) | 40 (2) | 20 (8) |

Allocations = 5 = m + n − 1 → non-degenerate.

**Cost = 40×1 + 40×2 + 60×3 + 10×6 + 20×8 = 40 + 80 + 180 + 60 + 160 = ₹520.**

### Q7 (B). Find an initial basic feasible solution by Vogel's approximation method. <span class="m">6 Marks</span>

| | W1 | W2 | W3 | W4 | Supply |
|---|---|---|---|---|---|
| F1 | 19 | 30 | 50 | 10 | 7 |
| F2 | 70 | 30 | 40 | 60 | 9 |
| F3 | 40 | 8 | 70 | 20 | 18 |
| Demand | 5 | 8 | 7 | 14 | 34 |

**Procedure:** for each row and column the **penalty** = difference of its two lowest costs; pick the largest penalty; allocate as much as possible to its lowest-cost cell; cross out the satisfied row or column; recompute penalties.

| Step | Largest penalty | Cell (cost) | Allocation |
|---|---|---|---|
| 1 | column W2 (30 − 8 = 22) | F3W2 (8) | 8 |
| 2 | row F1 (19 − 10 = 9, after W2 out) | F1W1 (19) | 5 |
| 3 | row F3 (40 − 20 = 20) | F3W4 (20) | 10 |
| 4 | column W4 | F1W4 (10) | 2 |
| 5 | remaining | F2W4 (60) | 2 |
| 6 | remaining | F2W3 (40) | 7 |

Allocations = 6 = m + n − 1 → non-degenerate.

**Cost = 8×8 + 5×19 + 10×20 + 2×10 + 2×60 + 7×40 = 64 + 95 + 200 + 20 + 120 + 280 = 779.**

### Q8 (A). Draw the network: A (-), B (A), C (A), D (-), E (D), F (B, C, E), G (F), H (E), I (G, H). <span class="m">6 Marks</span>

**Rules:** each activity is an arrow between two events; events numbered so tail < head; no two activities with the same start and end events (use **dummies**); no loops.

| Activity | Events |
|---|---|
| A | 1-2 |
| D | 1-3 |
| B | 2-4 |
| C | 2-5 |
| dummy | 5-4 |
| E | 3-6 |
| dummy | 6-4 |
| F | 4-7 |
| G | 7-8 |
| H | 6-8 |
| I | 8-9 |

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A"]; 1->3[label="D"]; 2->4[label="B"]; 2->5[label="C"]; 5->4[label="dummy",style=dashed]; 3->6[label="E"]; 6->4[label="dummy",style=dashed]; 4->7[label="F"]; 7->8[label="G"]; 6->8[label="H"]; 8->9[label="I"];
```

**Dummies:** 5-4 shows that F also depends on C, and 6-4 shows that F also depends on E, while H depends only on E.

### Q8 (B). Draw the network: A, C, D start together; E > B, C; F, G > D; H, I > E, F; J > I, G; K > H; B > A. <span class="m">6 Marks</span>

| Activity | Events |
|---|---|
| A | 1-2 |
| C | 1-3 |
| D | 1-4 |
| B | 2-3 |
| E | 3-5 |
| F | 4-5 |
| G | 4-6 |
| H | 5-7 |
| I | 5-6 |
| J | 6-8 |
| K | 7-8 |

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A"]; 1->3[label="C"]; 1->4[label="D"]; 2->3[label="B"]; 3->5[label="E"]; 4->5[label="F"]; 4->6[label="G"]; 5->7[label="H"]; 5->6[label="I"]; 6->8[label="J"]; 7->8[label="K"];
```

No dummy activities are needed: every pair of events is joined by at most one activity and all dependencies are shown directly.

### Q9 (A). Write the dynamic programming algorithm. <span class="m">6 Marks</span>

Dynamic programming (DP) solves a **multistage decision problem** by breaking it into **stages**, solving one stage at a time and using the **principle of optimality**.

**Terms:**

- **Stage n** - a point of decision.
- **State sₙ** - information needed at that stage (e.g. resource left).
- **Decision xₙ** - choice at the stage.
- **Return** rₙ(sₙ, xₙ) and **transformation** sₙ₋₁ = t(sₙ, xₙ).

**Algorithm (backward recursion):**

1. Identify the stages, states and decision variables.
2. Write the **recursive equation**: fₙ(sₙ) = optimum over xₙ of [ rₙ(sₙ, xₙ) + fₙ₋₁(sₙ₋₁) ], with f₀ = 0.
3. Solve the **last stage** first for all possible states.
4. Move back one stage at a time, using the stored results.
5. At the first stage, the given initial state gives the optimal value.
6. **Trace forward** through the stored decisions to get the optimal policy.

**Features:** no standard form - each problem gets its own recursion; reduces an n-variable problem to n one-variable problems; used for shortest route, allocation, inventory, LPP.

### Q9 (B). State the applications of dynamic programming. <span class="m">6 Marks</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b>.</div>

### Q10 (A). Determine the mixed strategies and value of the game with pay-off matrix [5 1; 3 4]. <span class="m">6 Marks</span>

| A \ B | B1 | B2 | Row min |
|---|---|---|---|
| A1 | 5 | 1 | 1 |
| A2 | 3 | 4 | 3 |
| Col max | 5 | 4 | |

Maximin = 3, minimax = 4 → **no saddle point**; use mixed strategies (2 × 2 formula).

With a = 5, b = 1, c = 3, d = 4 and a + d − b − c = 9 − 4 = 5:

- p (A plays A1) = (d − c)/5 = (4 − 3)/5 = **1/5**; A2 = 4/5.
- q (B plays B1) = (d − b)/5 = (4 − 1)/5 = **3/5**; B2 = 2/5.
- **v = (ad − bc)/5 = (20 − 3)/5 = 17/5 = 3.4.**

**Check:** A1 against B's mix: 5(3/5) + 1(2/5) = 17/5 ✓.

### Q10 (B). Use the principle of dominance to reduce and solve the game [1 6 2; 6 2 7; 5 1 6]. <span class="m">6 Marks</span>

Maximin = max(1, 2, 1) = 2, minimax = min(6, 6, 7) = 6 → no saddle point.

**Dominance:**

1. Row 2 (6, 2, 7) ≥ row 3 (5, 1, 6) in every column → **delete row 3**.
2. For B (who minimises), column 3 (2, 7) ≥ column 1 (1, 6) → **delete column 3**.

**Reduced game:**

| | B1 | B2 |
|---|---|---|
| A1 | 1 | 6 |
| A2 | 6 | 2 |

a + d − b − c = 3 − 12 = −9.

- p(A1) = (d − c)/(−9) = (2 − 6)/(−9) = **4/9**; A2 = **5/9**.
- q(B1) = (d − b)/(−9) = (2 − 6)/(−9) = **4/9**; B2 = **5/9**.
- **v = (ad − bc)/(−9) = (2 − 36)/(−9) = 34/9 ≈ 3.78.**

**Optimal:** A = (4/9, 5/9, 0), B = (4/9, 5/9, 0), v = 34/9.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). Solve by simplex method: Max Z = 2x₁ + 4x₂ subject to 2x₁ + 3x₂ ≤ 48, x₁ + 3x₂ ≤ 42, x₁ + x₂ ≤ 21, x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

Add slacks s₁, s₂, s₃; initial basis (s₁, s₂, s₃), all x = 0, Z = 0.

**Table 0:** most negative Zⱼ − Cⱼ is −4 → **x₂ enters**; minimum ratio row is s₂ → **s₂ leaves**.

**Table 1** (after pivot on s₂ row):

| Basis | x₁ | x₂ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|
| x₂ | 1/3 | 1 | 0 | 1/3 | 0 | 14 |
| s₁ | 1 | 0 | 1 | −1 | 0 | 6 |
| s₃ | 2/3 | 0 | 0 | −1/3 | 1 | 7 |
| Z | −2/3 | 0 | 0 | 4/3 | 0 | 56 |

x₁ has −2/3 → **x₁ enters**. Ratios: 14/(1/3) = 42, 6/1 = **6**, 7/(2/3) = 10.5 → **s₁ leaves**.

**Table 2:**

| Basis | x₁ | x₂ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|
| x₁ | 1 | 0 | 1 | −1 | 0 | 6 |
| x₂ | 0 | 1 | −1/3 | 2/3 | 0 | 12 |
| s₃ | 0 | 0 | −2/3 | 1/3 | 1 | 3 |
| Z | 0 | 0 | 2/3 | 2/3 | 0 | 60 |

All Zⱼ − Cⱼ ≥ 0 → **optimal**.

**x₁ = 6, x₂ = 12, Max Z = 2(6) + 4(12) = 60.**

### Q11 (B). Solve by dual simplex method: Min Z = 2x₁ + x₂ subject to 3x₁ + x₂ ≥ 3, 4x₁ + 3x₂ ≥ 6, x₁ + 2x₂ ≥ 3, x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

Max Z′ = −2x₁ − x₂. Multiply constraints by −1 and add slacks:

- −3x₁ − x₂ + s₁ = −3
- −4x₁ − 3x₂ + s₂ = −6
- −x₁ − 2x₂ + s₃ = −3

**Table 0** (optimal but infeasible):

| Basis | x₁ | x₂ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|
| s₁ | −3 | −1 | 1 | 0 | 0 | −3 |
| s₂ | −4 | −3 | 0 | 1 | 0 | −6 |
| s₃ | −1 | −2 | 0 | 0 | 1 | −3 |
| Z′ | 2 | 1 | 0 | 0 | 0 | 0 |

Most negative b: **s₂ leaves**. Ratios |Zⱼ/a₂ⱼ|: x₁ 2/4 = 0.5, x₂ 1/3 = 0.33 → **x₂ enters**.

**Table 1:**

| Basis | x₁ | x₂ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|
| x₂ | 4/3 | 1 | 0 | −1/3 | 0 | 2 |
| s₁ | −5/3 | 0 | 1 | −1/3 | 0 | −1 |
| s₃ | 5/3 | 0 | 0 | −2/3 | 1 | 1 |
| Z′ | 2/3 | 0 | 0 | 1/3 | 0 | −2 |

s₁ is negative → **s₁ leaves**. Ratios: x₁ (2/3)/(5/3) = **0.4**, s₂ (1/3)/(1/3) = 1 → **x₁ enters**.

**Table 2:**

| Basis | x₁ | x₂ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|
| x₁ | 1 | 0 | −3/5 | 1/5 | 0 | 3/5 |
| x₂ | 0 | 1 | 4/5 | −3/5 | 0 | 6/5 |
| s₃ | 0 | 0 | 1 | −1 | 1 | 0 |
| Z′ | 0 | 0 | 2/5 | 1/5 | 0 | −12/5 |

All b ≥ 0 → **optimal and feasible** (s₃ = 0: degenerate).

**x₁ = 3/5, x₂ = 6/5, Min Z = 2(3/5) + 6/5 = 12/5 = 2.4.**

### Q12 (A). Find the optimal solution by MODI method. <span class="m">12 Marks</span>

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| F1 | 1 | 2 | 1 | 4 | 30 |
| F2 | 3 | 3 | 2 | 1 | 50 |
| F3 | 4 | 2 | 5 | 9 | 20 |
| Demand | 20 | 40 | 30 | 10 | 100 |

**Step 1 - initial solution by VAM:**

| Cell | Allocation |
|---|---|
| F1D1 | 20 |
| F1D3 | 10 |
| F2D2 | 20 |
| F2D3 | 20 |
| F2D4 | 10 |
| F3D2 | 20 |

6 allocations = m + n − 1 = 3 + 4 − 1 → non-degenerate. **Initial cost = 180.**

**Step 2 - find uᵢ, vⱼ** from cᵢⱼ = uᵢ + vⱼ for occupied cells, taking u₁ = 0:

- u = (0, 1, 0)
- v = (1, 2, 1, 0)

**Step 3 - opportunity cost of empty cells** Δᵢⱼ = cᵢⱼ − (uᵢ + vⱼ):

| Empty cell | Δ |
|---|---|
| (1, 2) | 0 |
| (1, 4) | 4 |
| (2, 1) | 1 |
| (3, 1) | 3 |
| (3, 3) | 4 |
| (3, 4) | 9 |

**Step 4:** all Δ ≥ 0 → the solution is **optimal**.

**Minimum transportation cost = 180.** Since Δ₁₂ = 0, an **alternative optimal solution** exists (same cost) by bringing cell (1, 2) into the basis.

### Q12 (B). Solve the assignment problem. <span class="m">12 Marks</span>

| Person | J1 | J2 | J3 | J4 | J5 |
|---|---|---|---|---|---|
| A | 6 | 5 | 8 | 11 | 16 |
| B | 1 | 13 | 16 | 1 | 10 |
| C | 16 | 11 | 8 | 8 | 8 |
| D | 9 | 14 | 12 | 10 | 10 |
| E | 10 | 13 | 11 | 8 | 16 |

**Hungarian method:**

1. **Row reduction:** subtract each row's minimum from that row.
2. **Column reduction:** subtract each column's minimum from that column.
3. **Cover all zeros** with the minimum number of lines; if lines = 5 → optimal; otherwise
4. subtract the smallest uncovered element from all uncovered elements and add it at line intersections; repeat step 3.
5. **Make assignments:** a row or column with a single zero gets assigned; cross other zeros in that row/column.

**Optimal assignment:**

| Person | Job |
|---|---|
| A | J2 (5) |
| B | J1 (1) |
| C | J3 (8) |
| D | J5 (10) |
| E | J4 (8) |

**Minimum total cost = 5 + 1 + 8 + 10 + 8 = 32** (sum of the original costs of these cells). The optimum is unique.

### Q13 (A). Calculate ES, EF, LS and LF of each activity and determine the critical path: 0-1 (3), 1-2 (8), 1-3 (12), 2-4 (6), 2-5 (3), 3-4 (3), 3-6 (8), 4-7 (5), 5-7 (3), 6-7 (8). <span class="m">12 Marks</span>

**Forward pass** Eⱼ = max(Eᵢ + t); **backward pass** Lᵢ = min(Lⱼ − t):

| Event | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| E | 0 | 3 | 11 | 15 | 18 | 14 | 23 | 31 |
| L | 0 | 3 | 20 | 15 | 26 | 28 | 23 | 31 |

ES = Eᵢ, EF = ES + t, LF = Lⱼ, LS = LF − t, TF = LS − ES.

| Activity | t | ES | EF | LS | LF | TF |
|---|---|---|---|---|---|---|
| 0-1 | 3 | 0 | 3 | 0 | 3 | 0 |
| 1-2 | 8 | 3 | 11 | 12 | 20 | 9 |
| 1-3 | 12 | 3 | 15 | 3 | 15 | 0 |
| 2-4 | 6 | 11 | 17 | 20 | 26 | 9 |
| 2-5 | 3 | 11 | 14 | 25 | 28 | 14 |
| 3-4 | 3 | 15 | 18 | 23 | 26 | 8 |
| 3-6 | 8 | 15 | 23 | 15 | 23 | 0 |
| 4-7 | 5 | 18 | 23 | 26 | 31 | 8 |
| 5-7 | 3 | 14 | 17 | 28 | 31 | 14 |
| 6-7 | 8 | 23 | 31 | 23 | 31 | 0 |

**Critical path: 0 → 1 → 3 → 6 → 7 (TF = 0); project duration = 31.**

### Q13 (B). Construct the network, compute the total, free and independent float of each activity and find the critical path and project duration: 1-2 (8), 1-3 (7), 1-5 (12), 2-3 (4), 2-4 (10), 3-4 (3), 3-5 (5), 3-6 (10), 4-6 (7), 5-6 (4). <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-II Q6 (B)</b>. Add the free and independent floats below.</div>

**Formulas:**

- Total float TF = Lⱼ − Eᵢ − t
- Free float FF = Eⱼ − Eᵢ − t
- Independent float IF = Eⱼ − Lᵢ − t (taken as 0 if negative)

| Activity | TF | FF | IF |
|---|---|---|---|
| 1-2 | 0 | 0 | 0 |
| 1-3 | 8 | 5 | 5 |
| 1-5 | 9 | 5 | 5 |
| 2-3 | 3 | 0 | 0 |
| 2-4 | 0 | 0 | 0 |
| 3-4 | 3 | 3 | 0 |
| 3-5 | 4 | 0 | 0 |
| 3-6 | 3 | 3 | 0 |
| 4-6 | 0 | 0 | 0 |
| 5-6 | 4 | 4 | 0 |

**Critical path: 1 → 2 → 4 → 6, duration = 25** (activities with TF = 0).

### Q14 (A). Solve by dynamic programming: Max Z = 8x₁ + 7x₂ subject to 2x₁ + x₂ ≤ 8, 5x₁ + 2x₂ ≤ 15, x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

**Stages:** stage 1 decides x₂, stage 2 decides x₁. **States:** the resources left in each constraint.

**Stage 1** (given x₁): f₁ = max 7x₂ with x₂ ≤ 8 − 2x₁ and x₂ ≤ (15 − 5x₁)/2.

x₂* = min(8 − 2x₁, (15 − 5x₁)/2).

Compare: (15 − 5x₁)/2 ≤ 8 − 2x₁ ⇔ 15 − 5x₁ ≤ 16 − 4x₁ ⇔ x₁ ≥ −1, true for all x₁ ≥ 0, so **x₂* = (15 − 5x₁)/2**.

**Stage 2:** f₂ = max over 0 ≤ x₁ ≤ 3 of [8x₁ + 7(15 − 5x₁)/2] = max [52.5 − 9.5x₁].

This decreases with x₁ → **x₁ = 0**.

**Solution:** x₁ = 0, x₂ = 7.5, **Max Z = 52.5**.

Check: 2(0) + 7.5 = 7.5 ≤ 8 ✓; 5(0) + 2(7.5) = 15 ≤ 15 ✓.

### Q14 (B). Solve by dynamic programming: Max Z = x₁ + 9x₂ subject to 2x₁ + x₂ ≤ 25, x₂ ≤ 11, x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

**Stage 1** (decide x₁ for a given x₂): f₁ = max x₁ with 2x₁ ≤ 25 − x₂ → **x₁* = (25 − x₂)/2**.

**Stage 2:** f₂ = max over 0 ≤ x₂ ≤ 11 of [9x₂ + (25 − x₂)/2] = max [12.5 + 8.5x₂].

This increases with x₂ → **x₂ = 11**, then x₁ = (25 − 11)/2 = 7.

**Solution:** x₁ = 7, x₂ = 11, **Max Z = 7 + 99 = 106**.

Check: 2(7) + 11 = 25 ✓; x₂ = 11 ✓.

### Q15 (A). Solve the game by graphical method: A1 (6, 4, 3), A2 (2, 4, 8). <span class="m">12 Marks</span>

| A \ B | B1 | B2 | B3 | Row min |
|---|---|---|---|---|
| A1 | 6 | 4 | 3 | 3 |
| A2 | 2 | 4 | 8 | 2 |
| Col max | 6 | 4 | 8 | |

Maximin = 3, minimax = 4 → **no saddle point**; value lies between 3 and 4. A 2 × n game → **graphical method**.

Let A play A1 with p, A2 with 1 − p. B's expected payoffs:

- B1: 6p + 2(1 − p) = 2 + 4p
- B2: 4p + 4(1 − p) = **4** (constant)
- B3: 3p + 8(1 − p) = 8 − 5p

A maximises the **lower envelope** min(2 + 4p, 4, 8 − 5p).

```plot
p=np.linspace(0,1,100);ax.plot(p,2+4*p,label='B1: 2 + 4p');ax.plot(p,4+0*p,label='B2: 4');ax.plot(p,8-5*p,label='B3: 8 − 5p')
lo=np.minimum.reduce([2+4*p,4+0*p,8-5*p]);ax.plot(p,lo,color='k',lw=3,alpha=0.35,label='lower envelope')
ax.axvspan(0.5,0.8,color='#c6f6d5',alpha=0.5);ax.text(0.52,4.25,'v = 4 for 1/2 ≤ p ≤ 4/5',fontsize=9)
ax.set_xticks([0,0.5,0.8,1]);ax.set_xticklabels(['0','1/2','4/5','1']);ax.set_xlabel('p = P(A plays A1)');ax.set_ylabel('Expected payoff');ax.legend(frameon=False,fontsize=8,loc='upper left')
```

- 2 + 4p ≥ 4 ⇔ p ≥ 1/2
- 8 − 5p ≥ 4 ⇔ p ≤ 4/5

For **1/2 ≤ p ≤ 4/5** the envelope equals 4, its maximum.

**Solution:**

- **Value v = 4.**
- B plays **B2 only** (pure strategy).
- A can use any p(A1) in **[1/2, 4/5]**, e.g. (1/2, 1/2).

### Q15 (B). Solve the game by graphical method: A1 (6, 5), A2 (3, 6), A3 (8, 4). <span class="m">12 Marks</span>

| A \ B | B1 | B2 | Row min |
|---|---|---|---|
| A1 | 6 | 5 | 5 |
| A2 | 3 | 6 | 3 |
| A3 | 8 | 4 | 4 |
| Col max | 8 | 6 | |

Maximin = 5, minimax = 6 → **no saddle point**. An m × 2 game → **graphical method for B**.

Let B play B1 with q, B2 with 1 − q. A's expected payoffs:

- A1: 6q + 5(1 − q) = 5 + q
- A2: 3q + 6(1 − q) = 6 − 3q
- A3: 8q + 4(1 − q) = 4 + 4q

B minimises the **upper envelope** max(5 + q, 6 − 3q, 4 + 4q).

```plot
q=np.linspace(0,1,100);ax.plot(q,5+q,label='A1: 5 + q');ax.plot(q,6-3*q,label='A2: 6 − 3q');ax.plot(q,4+4*q,label='A3: 4 + 4q')
up=np.maximum.reduce([5+q,6-3*q,4+4*q]);ax.plot(q,up,color='k',lw=3,alpha=0.35,label='upper envelope')
ax.plot(0.25,5.25,'*',color='#c53030',ms=13);ax.annotate('minimum: q = 1/4, v = 21/4',(0.25,5.25),xytext=(0.32,3.6),arrowprops=dict(arrowstyle='->'),fontsize=9)
ax.set_xticks([0,0.25,1]);ax.set_xticklabels(['0','1/4','1']);ax.set_xlabel('q = P(B plays B1)');ax.set_ylabel('Expected payoff');ax.legend(frameon=False,fontsize=8,loc='upper left')
```

- A1 = A2: 5 + q = 6 − 3q → q = 1/4, payoff 5.25.
- A3 at q = 1/4: 4 + 1 = 5 < 5.25, so A3 is below the envelope there.

**Lowest point of the upper envelope:** q = 1/4, value 21/4.

Reduced 2 × 2 game with A1, A2:

| | B1 | B2 |
|---|---|---|
| A1 | 6 | 5 |
| A2 | 3 | 6 |

a + d − b − c = 12 − 8 = 4.

- p(A1) = (6 − 3)/4 = **3/4**, p(A2) = **1/4**, A3 = 0.
- q(B1) = (6 − 5)/4 = **1/4**, B2 = **3/4**.
- **v = (36 − 15)/4 = 21/4 = 5.25.**
