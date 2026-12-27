<div class="pb"></div>

# 6. Operations Research

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 05-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: LPP (formulation, graphical, simplex) and Transportation</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Write the working procedure for the graphical method. <span class="m">2 Marks</span>

1. Draw each constraint as a line on the x₁–x₂ plane and mark its feasible side.
2. The common region with x₁, x₂ ≥ 0 is the **feasible region**; find its corner points.
3. Evaluate Z at each corner; the best value is the optimum.

### Q2. Define slack and surplus variables. <span class="m">2 Marks</span>

- **Slack:** added to a **≤** constraint to make it an equation; it is the unused resource. 2x₁ + x₂ ≤ 600 → 2x₁ + x₂ + s₁ = 600.
- **Surplus:** subtracted from a **≥** constraint; it is the excess over the minimum. x₁ + x₂ ≥ 4 → x₁ + x₂ − s₂ = 4.

### Q3. What are the characteristics of the standard form of an LPP? <span class="m">2 Marks</span>

1. Objective is maximisation (Min Z = −Max(−Z)).
2. All constraints are equations (slack/surplus added).
3. All right-hand sides are non-negative.
4. All variables are non-negative.

### Q4. What is the balanced transportation problem? <span class="m">2 Marks</span>

A transportation problem is **balanced** when **total supply = total demand** (Σaᵢ = Σbⱼ). If not, add a **dummy source or destination** with zero cost for the difference.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Product A (profit ₹2) and B (profit ₹3); A needs 1 min on M1 and 2 min on M2; B needs 1 min on M1 and 1 min on M2; M1 available 6 h 40 min, M2 available 10 h. Formulate as LPP. <span class="m">6 Marks</span>

**Variables:** x₁ = units of A, x₂ = units of B per day.

| Machine | A | B | Available |
|---|---|---|---|
| M1 | 1 min | 1 min | 400 min |
| M2 | 2 min | 1 min | 600 min |
| Profit | ₹2 | ₹3 | |

**Maximise Z = 2x₁ + 3x₂**
subject to x₁ + x₂ ≤ 400 (M1), 2x₁ + x₂ ≤ 600 (M2), x₁, x₂ ≥ 0.

### Q5 (B). Leather products A (₹4) and B (₹3); A takes twice the time of B; if all were B, 1000/day possible; leather for 800 products/day; spare parts: 400/day for A, 700/day for B. Formulate as LPP. <span class="m">6 Marks</span>

**Variables:** x₁ = units of A, x₂ = units of B per day.

- Time: A takes 2 units of B's time, total 1000 → **2x₁ + x₂ ≤ 1000**
- Leather: **x₁ + x₂ ≤ 800**
- Spare parts: **x₁ ≤ 400**, **x₂ ≤ 700**

**Maximise Z = 4x₁ + 3x₂** subject to the above and x₁, x₂ ≥ 0.

### Q6 (A). Maximise Z = x₁ − 2x₂ subject to −x₁ + x₂ ≤ 1, 6x₁ + 4x₂ ≥ 24, 0 ≤ x₁ ≤ 5, 2 ≤ x₂ ≤ 4 (graphical method). <span class="m">6 Marks</span>

Lines: −x₁ + x₂ = 1 through (0, 1); 6x₁ + 4x₂ = 24 through (4, 0), (0, 6); x₁ = 5; x₂ = 2; x₂ = 4.

```plot
lp([(-1,1,1,'<=','−x₁ + x₂ = 1'),(6,4,24,'>=','6x₁ + 4x₂ = 24'),(1,0,5,'<=','x₁ = 5'),(0,1,2,'>=','x₂ = 2'),(0,1,4,'<=','x₂ = 4')],(0,6),(0,6.5),
   pts=[(8/3,2,'A(8/3, 2)'),(2,3,'B(2, 3)'),(3,4,'C(3, 4)'),(5,4,'D(5, 4)'),(5,2,'E(5, 2)')],opt=(5,2))
```

| Corner | Z = x₁ − 2x₂ |
|---|---|
| A (8/3, 2) | −4/3 |
| B (2, 3) | −4 |
| C (3, 4) | −5 |
| D (5, 4) | −3 |
| **E (5, 2)** | **1** |

**Optimum: x₁ = 5, x₂ = 2, Max Z = 1.**

### Q6 (B). Solve by simplex: Maximise Z = 5x₁ + 4x₂ subject to x₁ ≤ 7, x₁ − x₂ ≤ 8, x₁, x₂ ≥ 0. <span class="m">6 Marks</span>

Standard form: x₁ + s₁ = 7; x₁ − x₂ + s₂ = 8.

| Basis | c<sub>B</sub> | x₁ | x₂ | s₁ | s₂ | b | Ratio |
|---|---|---|---|---|---|---|---|
| s₁ | 0 | **1** | 0 | 1 | 0 | 7 | 7 ← |
| s₂ | 0 | 1 | −1 | 0 | 1 | 8 | 8 |
| Z<sub>j</sub> − C<sub>j</sub> | | **−5** ↑ | −4 | 0 | 0 | 0 | |

x₁ enters, s₁ leaves; R₂ ← R₂ − R₁.

| Basis | c<sub>B</sub> | x₁ | x₂ | s₁ | s₂ | b |
|---|---|---|---|---|---|---|
| x₁ | 5 | 1 | 0 | 1 | 0 | 7 |
| s₂ | 0 | 0 | −1 | −1 | 1 | 1 |
| Z<sub>j</sub> − C<sub>j</sub> | | 0 | **−4** ↑ | 5 | 0 | 35 |

x₂ should enter, but every entry in its column is ≤ 0, so no ratio exists.
**The LPP has an unbounded solution** (x₁ = 7, x₂ → ∞).

### Q7 (A). Find the initial basic feasible solution by VAM. <span class="m">6 Marks</span>

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| S1 | 6 | 4 | 1 | 5 | 14 |
| S2 | 8 | 9 | 2 | 7 | 16 |
| S3 | 4 | 3 | 6 | 2 | 5 |
| Demand | 6 | 10 | 15 | 4 | 35 |

| Step | Row penalties (S1, S2, S3) | Column penalties (D1…D4) | Cell | Allocation |
|---|---|---|---|---|
| 1 | 3, **5**, 1 | 2, 1, 1, 3 | (S2, D3) | 15 |
| 2 | 1, 1, 1 | 2, 1, -, **3** | (S3, D4) | 4 |
| 3 | **2**, 1, 1 | 2, 1 | (S1, D2) | 10 |
| 4 | only D1 left | | (S1, D1), (S2, D1), (S3, D1) | 4, 1, 1 |

| | D1 | D2 | D3 | D4 |
|---|---|---|---|---|
| S1 | **4** (6) | **10** (4) | | |
| S2 | **1** (8) | | **15** (2) | |
| S3 | **1** (4) | | | **4** (2) |

6 allocations = m + n − 1 ✔.
**Cost = 24 + 40 + 8 + 30 + 4 + 8 = ₹114.**

### Q7 (B). Find the initial basic feasible solution by VAM. <span class="m">6 Marks</span>

| | D1 | D2 | D3 | D4 | Avail. |
|---|---|---|---|---|---|
| S1 | 11 | 13 | 17 | 14 | 200 |
| S2 | 16 | 18 | 14 | 10 | 300 |
| S3 | 21 | 24 | 13 | 10 | 400 |
| Req. | 200 | 225 | 275 | 250 | |

Demand 950 > supply 900 → add **dummy S4** (50, cost 0).

| Step | Row penalties (S1…S4) | Column penalties (D1…D4) | Cell | Allocation |
|---|---|---|---|---|
| 1 | 2, 4, 3, 0 | 11, **13**, 13, 10 | (S4, D2) | 50 |
| 2 | 2, 4, 3 | **5**, 5, 1, 0 | (S1, D1) | 200 |
| 3 | 4, 3 | -, **6**, 1, 0 | (S2, D2) | 175 |
| 4 | **4**, 3 | 1, 0 | (S2, D4) | 125 |
| 5 | only S3 left | | (S3, D3), (S3, D4) | 275, 125 |

| | D1 | D2 | D3 | D4 |
|---|---|---|---|---|
| S1 | **200** (11) | | | |
| S2 | | **175** (18) | | **125** (10) |
| S3 | | | **275** (13) | **125** (10) |
| S4 | | **50** (0) | | |

6 allocations < m + n − 1 = 7 → degenerate (put ε in an independent cell for MODI).
**Cost = 2200 + 3150 + 1250 + 3575 + 1250 + 0 = ₹11,425.**

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Solve graphically: Minimise Z = 3x₁ + 5x₂ subject to −3x₁ + 4x₂ ≤ 12; x₁ ≤ 4; 2x₁ − x₂ ≥ −2; x₂ ≥ 2; 2x₁ + 3x₂ ≥ 12; x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

| Constraint | Line through | Feasible side |
|---|---|---|
| −3x₁ + 4x₂ ≤ 12 | (0, 3), (4, 6) | below |
| x₁ ≤ 4 | x₁ = 4 | left |
| 2x₁ − x₂ ≥ −2 | (0, 2), (1, 4) | right |
| x₂ ≥ 2 | x₂ = 2 | above |
| 2x₁ + 3x₂ ≥ 12 | (6, 0), (0, 4) | away from origin |

```plot
lp([(-3,4,12,'<=','−3x₁ + 4x₂ = 12'),(1,0,4,'<=','x₁ = 4'),(2,-1,-2,'>=','2x₁ − x₂ = −2'),(0,1,2,'>=','x₂ = 2'),(2,3,12,'>=','2x₁ + 3x₂ = 12')],(0,6.5),(0,7),
   pts=[(3,2,'A(3, 2)'),(4,2,'B(4, 2)'),(4,6,'C(4, 6)'),(0.8,3.6,'D(0.8, 3.6)'),(0.75,3.5,'')],opt=(3,2))
ax.text(0.35,3.02,'E(0.75, 3.5)',fontsize=8.5)
```

**Corner points:**

- A: 2x₁ + 3x₂ = 12, x₂ = 2 → (3, 2)
- B: x₁ = 4, x₂ = 2 → (4, 2)
- C: x₁ = 4, −3x₁ + 4x₂ = 12 → (4, 6)
- D: −3x₁ + 4x₂ = 12, 2x₁ − x₂ = −2 → (0.8, 3.6)
- E: 2x₁ − x₂ = −2, 2x₁ + 3x₂ = 12 → (0.75, 3.5)

| Point | Z = 3x₁ + 5x₂ |
|---|---|
| **A (3, 2)** | **19** |
| B (4, 2) | 22 |
| C (4, 6) | 42 |
| D (0.8, 3.6) | 20.4 |
| E (0.75, 3.5) | 19.75 |

**Optimum: x₁ = 3, x₂ = 2, Min Z = 19.**

### Q8 (B). Solve by simplex: Maximise Z = x₁ + 2x₂ + x₃ subject to 2x₁ + x₂ − x₃ ≤ 2, −2x₁ + x₂ − 5x₃ ≥ −6, 4x₁ + x₂ + x₃ ≤ 6, x₁, x₂, x₃ ≥ 0. <span class="m">12 Marks</span>

Multiply the second constraint by −1: 2x₁ − x₂ + 5x₃ ≤ 6. Add slacks s₁, s₂, s₃.

**Initial table**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| s₁ | 0 | 2 | **1** | −1 | 1 | 0 | 0 | 2 | 2 ← |
| s₂ | 0 | 2 | −1 | 5 | 0 | 1 | 0 | 6 | - |
| s₃ | 0 | 4 | 1 | 1 | 0 | 0 | 1 | 6 | 6 |
| Z<sub>j</sub>−C<sub>j</sub> | | −1 | **−2** ↑ | −1 | 0 | 0 | 0 | 0 | |

x₂ enters, s₁ leaves.

**Iteration 1**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b | Ratio |
|---|---|---|---|---|---|---|---|---|---|
| x₂ | 2 | 2 | 1 | −1 | 1 | 0 | 0 | 2 | - |
| s₂ | 0 | 4 | 0 | **4** | 1 | 1 | 0 | 8 | 2 ← |
| s₃ | 0 | 2 | 0 | 2 | −1 | 0 | 1 | 4 | 2 |
| Z<sub>j</sub>−C<sub>j</sub> | | 3 | 0 | **−3** ↑ | 2 | 0 | 0 | 4 | |

x₃ enters; tie in ratios (degeneracy), choose s₂ to leave.

**Iteration 2**

| Basis | c<sub>B</sub> | x₁ | x₂ | x₃ | s₁ | s₂ | s₃ | b |
|---|---|---|---|---|---|---|---|---|
| x₂ | 2 | 3 | 1 | 0 | 5/4 | 1/4 | 0 | 4 |
| x₃ | 1 | 1 | 0 | 1 | 1/4 | 1/4 | 0 | 2 |
| s₃ | 0 | 0 | 0 | 0 | −3/2 | −1/2 | 1 | 0 |
| Z<sub>j</sub>−C<sub>j</sub> | | 6 | 0 | 0 | 11/4 | 3/4 | 0 | **10** |

All Z<sub>j</sub> − C<sub>j</sub> ≥ 0 → optimal.
**x₁ = 0, x₂ = 4, x₃ = 2, Max Z = 10** (degenerate, since s₃ = 0).

### Q9 (A). Solve the transportation problem by VAM (4 factories × 6 warehouses). <span class="m">12 Marks</span>

| | A | B | C | D | E | F | Avail. |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 12 | 9 | 6 | 9 | 10 | 5 |
| F2 | 7 | 3 | 7 | 7 | 5 | 5 | 6 |
| F3 | 6 | 5 | 9 | 11 | 3 | 11 | 2 |
| F4 | 6 | 8 | 11 | 2 | 2 | 10 | 9 |
| Req. | 4 | 4 | 6 | 2 | 4 | 2 | 22 |

| Step | Row penalties (F1…F4) | Column penalties | Cell | Allocation |
|---|---|---|---|---|
| 1 | 3, 2, 2, 0 | **F 5** | (F2, F) | 2 |
| 2 | 3, 2, 2, 0 | **D 4** | (F4, D) | 2 |
| 3 | 0, 2, 2, **4** | A 0, B 2, C 2, E 1 | (F4, E) | 4 |
| 4 | 0, **4**, 1, 2 | A 0, B 2, C 2 | (F2, B) | 4 |
| 5 | 0, -, 3, **5** | A 0, C 0 | (F4, A) | 3 |
| 6 | 0, -, **3** | A 3, C 0 | (F3, A) | 1 |
| 7 | only C left | | (F1, C), (F3, C) | 5, 1 |

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| F1 | | | **5** (9) | | | |
| F2 | | **4** (3) | | | | **2** (5) |
| F3 | **1** (6) | | **1** (9) | | | |
| F4 | **3** (6) | | | **2** (2) | **4** (2) | |

8 allocations < 9 → degenerate (ε at (F3, B)).
**Cost = 45 + 12 + 10 + 6 + 9 + 18 + 4 + 8 = ₹112.** The MODI test gives all Δᵢⱼ ≥ 0, so this is optimal.

### Q9 (B). Find the basic feasible solution by (i) NWCR, (ii) LCM, (iii) VAM. <span class="m">12 Marks</span>

| | A | B | C | D | E | Supply |
|---|---|---|---|---|---|---|
| P | 2 | 11 | 10 | 3 | 7 | 4 |
| Q | 1 | 4 | 7 | 2 | 1 | 8 |
| R | 3 | 9 | 4 | 8 | 12 | 9 |
| Demand | 3 | 3 | 4 | 5 | 6 | 21 |

**(i) NWCR:** (P,A) 3, (P,B) 1, (Q,B) 2, (Q,C) 4, (Q,D) 2, (R,D) 3, (R,E) 6.
Cost = 6 + 11 + 8 + 28 + 4 + 24 + 72 = **₹153**.

**(ii) LCM:** (Q,E) 6 [1], (Q,A) 2 [1], (P,A) 1 [2], (P,D) 3 [3], (R,C) 4 [4], (R,D) 2 [8], (R,B) 3 [9].
Cost = 6 + 2 + 2 + 9 + 16 + 16 + 27 = **₹78**.

**(iii) VAM:**

| Step | Row pen. (P, Q, R) | Column pen. (A…E) | Cell | Allocation |
|---|---|---|---|---|
| 1 | 1, 0, 1 | 1, 5, 3, 1, **6** | (Q, E) | 6 |
| 2 | 1, 1, 1 | 1, **5**, 3, 1 | (Q, B) | 2 |
| 3 | 1, -, 1 | 1, 2, **6**, 5 | (R, C) | 4 |
| 4 | 1, -, 5 | 1, 2, -, **5** | (P, D) | 4 |
| 5 | only R left | | (R,A), (R,B), (R,D) | 3, 1, 1 |

Cost = 12 + 8 + 6 + 9 + 9 + 16 + 8 = **₹68**.

**Comparison:** NWCR ₹153, LCM ₹78, **VAM ₹68** (best).
