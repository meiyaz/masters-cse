@unit LINEAR PROGRAMMING
@topic Geometry of LP and the graphical method | c1:Q1; c1:Q6 (A); c1:Q8 (A); a1:A1 Q2; a1:A1 Q3; c1:Q5 (A); c1:Q5 (B); a1:A1 Q1; e:Q1; e:Q6 (A)
**What an LPP is.** A linear programming problem chooses values of decision variables to optimise (maximise or minimise) a **linear objective function**, subject to **linear constraints** and **non-negativity** of the variables.

**Formulation steps.**

1. Define the decision variables (what you control, with units).
2. Write the objective (profit to maximise or cost to minimise).
3. Write one constraint for each limited resource or requirement.
4. Add non-negativity: all variables ≥ 0.

Example: a firm makes doors (x₁) and windows (x₂) with profits ₹3 and ₹5 (in hundreds). Plant 1 has 4 hours (each door 1 h), plant 2 has 12 hours (each window 2 h), plant 3 has 18 hours (door 3 h, window 2 h).
Max Z = 3x₁ + 5x₂ subject to x₁ ≤ 4, 2x₂ ≤ 12, 3x₁ + 2x₂ ≤ 18, x₁, x₂ ≥ 0.

**Geometry.** Each constraint is a half-plane; their intersection is the **feasible region**, always a **convex** polygon (possibly unbounded). The **fundamental theorem of LP**: if an optimum exists, it occurs at a **corner (extreme) point** of the feasible region.

**Graphical method (two variables).**

1. Draw each constraint as a line (find its two intercepts) and shade the feasible side.
2. Mark the feasible region common to all constraints.
3. List its corner points (intercepts and intersections of lines).
4. Evaluate Z at each corner and pick the best. Alternatively slide the iso-profit line Z = k parallel to itself until it last touches the region.

```plot
lp([(1,0,4,'<=','x₁ = 4'),(0,2,12,'<=','2x₂ = 12'),(3,2,18,'<=','3x₁ + 2x₂ = 18'),(1,0,0,'>=','a'),(0,1,0,'>=','b')],(-0.2,7),(-0.2,9.5),pts=[(0,0,'(0, 0)'),(4,0,'(4, 0)'),(4,3,'(4, 3)'),(2,6,'(2, 6)'),(0,6,'(0, 6)')],opt=(2,6))
```

Solving the example:

| Corner | Z = 3x₁ + 5x₂ |
|---|---|
| (0, 0) | 0 |
| (4, 0) | 12 |
| (4, 3) | 27 |
| (2, 6) | **36** |
| (0, 6) | 30 |

Optimum x₁ = 2, x₂ = 6, Z = 36. Corner (2, 6) is where 2x₂ = 12 meets 3x₁ + 2x₂ = 18.

**What the graph can show.** A unique optimum; alternative optima (the objective line is parallel to a binding edge); an unbounded region with an unbounded objective; an empty region (infeasible).

**Exam tip.** Show the formulation, a neat graph with every line labelled, the corner-point table and the answer with units.

@topic LP in standard form | c1:Q2; c1:Q3; e:Q6 (B)
**Standard (equation) form**, needed for the simplex method:

- the objective is maximised (or minimised, depending on the textbook; Taha uses either);
- every constraint is an **equation**;
- every right-hand side is **≥ 0**;
- every variable is **≥ 0**.

**Conversions.**

| Original | Converted |
|---|---|
| ≤ constraint | add a **slack** variable s ≥ 0: x₁ + x₂ ≤ 4 → x₁ + x₂ + s₁ = 4 |
| ≥ constraint | subtract a **surplus** s ≥ 0 and add an **artificial** A ≥ 0: x₁ + x₂ ≥ 2 → x₁ + x₂ − s₂ + A₁ = 2 |
| = constraint | add an artificial variable for a starting basis |
| negative RHS | multiply the constraint by −1 (the inequality reverses) |
| Min Z | Max (−Z), then the answer is Min Z = −Max(−Z) |
| unrestricted x | x = x′ − x″ with x′, x″ ≥ 0 |

Slack and surplus variables have cost 0 in the objective; artificial variables get a large penalty (−M in a Max problem) or are handled by the two-phase method.

**Basic solutions.** With m equations and n variables (n > m), set n − m variables to 0 (**non-basic**) and solve for the other m (**basic**). There are at most C(n, m) basic solutions. A basic solution with every variable ≥ 0 is a **basic feasible solution (BFS)**. BFSs correspond exactly to corner points of the feasible region, which is why the simplex method moves between BFSs.

Example: x₁ + x₂ + s₁ = 4 with n = 3, m = 1: basic solutions are (4, 0, 0), (0, 4, 0), (0, 0, 4), all feasible.

**Exam tip.** Convert a mixed (≤, ≥, =, Min) problem fully into standard form, naming each added variable, and explain basic versus non-basic variables.

@topic Simplex method | c1:Q6 (B); c1:Q8 (B); a1:A1 Q4; a1:A1 Q5; e:Q11 (A)
**Idea.** Start at a basic feasible solution (usually the origin, with slack variables basic) and move along edges to an adjacent corner that improves Z, until no improvement is possible.

**Steps (maximisation, all ≤ constraints).**

1. Write the standard form with slacks; build the initial table with the slacks as the basis.
2. Compute Zⱼ − Cⱼ for every column (the net evaluation row).
3. If all Zⱼ − Cⱼ ≥ 0, the table is **optimal**.
4. Otherwise the **entering variable** is the column with the most negative Zⱼ − Cⱼ.
5. **Minimum ratio test**: for each row with a positive entry in that column, compute b / entry; the smallest ratio gives the **leaving variable**. The intersection is the **pivot element**.
6. Divide the pivot row by the pivot; subtract multiples of it from the other rows so the rest of the pivot column becomes 0. Go to step 2.

**Worked example.** Max Z = 3x₁ + 5x₂; x₁ ≤ 4, 2x₂ ≤ 12, 3x₁ + 2x₂ ≤ 18.

Iteration 1 (basis s₁, s₂, s₃ = 4, 12, 18): Zⱼ − Cⱼ = (−3, −5, 0, 0, 0). x₂ enters (−5). Ratios: s₂ 12/2 = 6, s₃ 18/2 = 9 → **s₂ leaves**, pivot 2.

Iteration 2: x₂ = 6, s₁ = 4, s₃ = 6; Z = 30. Row of Zⱼ − Cⱼ for x₁ is −3, so x₁ enters. Ratios: s₁ 4/1 = 4, s₃ 6/3 = 2 → **s₃ leaves**, pivot 3.

Iteration 3: x₁ = 2, x₂ = 6, s₁ = 2; all Zⱼ − Cⱼ ≥ 0, so optimal: **Z = 36** (matches the graphical answer). The final Zⱼ − Cⱼ under s₂ and s₃ (3/2 and 1) are the shadow prices.

**Artificial variables.**

- **Big-M method**: give each artificial a cost −M (Max) or +M (Min), M very large, so the simplex drives them out of the basis. If one stays positive in the optimal table, the problem is infeasible.
- **Two-phase method**: Phase I minimises the sum of artificials. If the minimum is 0, drop them and run Phase II with the real objective from that basis; if it is positive, the problem is infeasible. This avoids numerical trouble with a huge M.

**Exam tip.** Show every table with the basis, Cᵦ, b, Zⱼ − Cⱼ row and ratio column; mark the pivot each time and state the final answer and Z.

@topic Revised simplex method
**Why it exists.** The ordinary simplex method updates the whole table every iteration, although most columns are never used. The revised method keeps only the **basis inverse B⁻¹** and computes what it needs from the original data, which saves work and memory on large sparse problems. It is how LP software works.

**Notation.** Constraints Ax = b; B is the m × m matrix of the current basic columns; c_B their costs; x_B = B⁻¹b.

**One iteration (maximisation).**

1. **Simplex multipliers**: π = c_B B⁻¹ (the current dual values).
2. **Pricing**: for each non-basic column aⱼ, dⱼ = πaⱼ − cⱼ (this equals Zⱼ − Cⱼ). If all dⱼ ≥ 0, stop: x_B = B⁻¹b is optimal and Z = c_B x_B.
3. **Entering**: choose the most negative dⱼ, column k.
4. **Entering column**: compute αₖ = B⁻¹aₖ.
5. **Ratio test**: among rows with αᵢₖ > 0, the minimum (B⁻¹b)ᵢ / αᵢₖ gives the leaving variable r. If no αᵢₖ > 0, the problem is unbounded.
6. **Update B⁻¹**: using the **product form of the inverse**, B⁻¹(new) = E·B⁻¹(old), where E is the identity with column r replaced by the "eta" column (−αᵢₖ/αᵣₖ for i ≠ r and 1/αᵣₖ for i = r).

**Comparison.**

| | Ordinary simplex | Revised simplex |
|---|---|---|
| Stores | full m × n table | B⁻¹ (m × m) plus original data |
| Work per iteration | updates all columns | prices columns, updates one column and B⁻¹ |
| Best for | hand calculation, small problems | large sparse problems, computers |
| Gives directly | the whole table | dual values π at every step |

Both visit the same sequence of bases and give the same answer.

**Exam tip.** Write the five steps with formulas, mention the product form of the inverse, and give the comparison table; for 12 marks, do two iterations of a 2-variable example.

@topic Exceptional cases in LP | c1:Q6 (B); a1:A1 Q3
**1. Unbounded solution.** The objective can increase without limit. In the simplex table an entering column has **no positive entry**, so the ratio test has no candidate. Graphically the feasible region is open in the direction of improvement. Example: Max Z = 2x₁ + x₂, x₁ − x₂ ≤ 1, x₁ ≥ 0, x₂ ≥ 0 lets x₁ and x₂ grow together forever. (See CAT-I Q6 B and Assignment 1 Q3 ii.) In practice it signals a missing constraint.

**2. Infeasible problem.** No point satisfies every constraint (for example x₁ + x₂ ≤ 2 and x₁ + x₂ ≥ 5). In the Big-M method an **artificial variable remains in the basis at a positive value** in the optimal table; in two-phase, Phase I ends with a positive minimum.

**3. Alternative (multiple) optima.** More than one corner gives the same best Z, and so does every point on the edge between them. In the optimal table a **non-basic variable has Zⱼ − Cⱼ = 0**; bringing it in gives another optimal corner. Graphically the objective line is parallel to a binding constraint. (CAT-II Q9 A has this case.)

**4. Degeneracy.** A basic variable takes the value 0, usually because of a **tie in the minimum ratio test**. An iteration may then not increase Z. In rare cases the method can **cycle** through the same bases forever; this is prevented by a consistent tie-breaking rule (Bland's rule, or the lexicographic rule). (CAT-I Q8 B has a tie.)

**5. Redundant constraint.** A constraint that does not affect the feasible region; it can be dropped.

**Summary for the table.**

| Case | Sign in the simplex table |
|---|---|
| Unbounded | entering column has no positive element |
| Infeasible | artificial variable positive at optimality |
| Alternative optima | non-basic Zⱼ − Cⱼ = 0 at optimality |
| Degeneracy | a basic variable = 0, tie in ratios |

**Exam tip.** For each case give its definition, how it shows in the table and how it looks on a graph.

@topic Duality theory
**Every LP has a dual.** For the primal Max Z = cx, Ax ≤ b, x ≥ 0 the dual is **Min W = bᵀy, Aᵀy ≥ cᵀ, y ≥ 0**.

**Writing the dual.**

| Primal (Max) | Dual (Min) |
|---|---|
| m constraints | m variables y₁ … yₘ |
| n variables | n constraints |
| objective coefficients c | right-hand sides |
| right-hand sides b | objective coefficients |
| matrix A | its transpose Aᵀ |
| ≤ constraint | yᵢ ≥ 0 |
| = constraint | yᵢ unrestricted |
| xⱼ ≥ 0 | ≥ constraint |
| xⱼ unrestricted | = constraint |

The dual of the dual is the primal.

**Duality theorems.**

- **Weak duality**: for any primal-feasible x and dual-feasible y, Z ≤ W. So any feasible dual value bounds the primal optimum.
- **Strong duality**: if either has a finite optimum, so does the other, and **Z* = W***.
- If the primal is unbounded, the dual is infeasible (and vice versa).
- **Complementary slackness**: at optimality, if a primal constraint has positive slack, its dual variable is 0; if a dual variable is positive, its primal constraint is binding (tight). Likewise for the dual constraints and primal variables.

**Reading the dual from the final simplex table.** The optimal dual values are the Zⱼ − Cⱼ entries under the slack columns.

**Economic meaning.** The dual variable yᵢ is the **shadow price** of resource i: how much Z rises per extra unit of that resource (within a range). Resources with slack have shadow price 0.

**Example.** Max Z = 3x₁ + 5x₂; x₁ ≤ 4, 2x₂ ≤ 12, 3x₁ + 2x₂ ≤ 18.
Dual: Min W = 4y₁ + 12y₂ + 18y₃; y₁ + 3y₃ ≥ 3, 2y₂ + 2y₃ ≥ 5, y ≥ 0.
Primal optimum (2, 6), Z = 36; dual optimum y = (0, 3/2, 1), W = 4·0 + 12·1.5 + 18·1 = 36. ✓ Plant 1 has slack (x₁ = 2 < 4), so y₁ = 0, as complementary slackness requires.

**Exam tip.** Write the dual of a mixed-constraint primal carefully using the table, state the three theorems, and verify Z* = W* on an example.

@topic Dual simplex method | e:Q11 (B)
**When to use it.** The starting table is **optimal** (all Zⱼ − Cⱼ ≥ 0) but **infeasible** (some b < 0). This happens naturally for Min problems with ≥ constraints: multiply each ≥ by −1 to get ≤ with negative RHS, add slacks, and start without artificial variables.

**Steps.**

1. Convert: Min Z → Max (−Z); each ≥ constraint × (−1); add slacks. All Zⱼ − Cⱼ ≥ 0 at the start.
2. **Leaving variable**: the basic variable with the **most negative b**. If all b ≥ 0, the current table is optimal and feasible: stop.
3. **Entering variable**: among the columns with a **negative** entry in the leaving row, take the smallest ratio |(Zⱼ − Cⱼ) / aᵣⱼ|. If no entry is negative, the problem is infeasible.
4. Pivot as usual and repeat.

The dual simplex keeps optimality and works toward feasibility; the ordinary simplex keeps feasibility and works toward optimality.

**Worked example.** Min Z = 2x₁ + x₂ subject to 3x₁ + x₂ ≥ 3, 4x₁ + 3x₂ ≥ 6, x₁ + 2x₂ ≤ 3.

- Rewrite: −3x₁ − x₂ + s₁ = −3, −4x₁ − 3x₂ + s₂ = −6, x₁ + 2x₂ + s₃ = 3; Max (−Z) = −2x₁ − x₂.
- s₂ = −6 is most negative → s₂ leaves. Ratios |−2/−4| = 0.5 and |−1/−3| = 0.33 → x₂ enters.
- Next table: s₁ = −1 is negative → s₁ leaves; x₁ enters.
- Final: all b ≥ 0. **x₁ = 3/5, x₂ = 6/5, Z = 12/5**.

**Uses.** Sensitivity analysis and post-optimality: after adding a new constraint that the current optimum violates, the dual simplex restores feasibility in a few steps. It is also the engine of cutting-plane methods in integer programming.

**Exam tip.** State when it applies, the two selection rules (row first, then column), and show the full tables for one example.

@unit NETWORK ANALYSIS
@topic Transportation problem | c1:Q4; c1:Q7 (A); c1:Q7 (B); c1:Q9 (A); c1:Q9 (B); a1:A1 Q6; a1:A1 Q7; a1:A1 Q8; a1:A1 Q9; e:Q2; e:Q7 (A); e:Q7 (B); e:Q12 (A)
**Problem.** m sources with supplies aᵢ, n destinations with demands bⱼ, and a unit cost cᵢⱼ of shipping from i to j. Choose shipments xᵢⱼ ≥ 0 to minimise Σ cᵢⱼxᵢⱼ with each row summing to aᵢ and each column to bⱼ.

**Balanced vs unbalanced.** It is balanced if Σaᵢ = Σbⱼ. Otherwise add a **dummy** source or destination with zero costs to absorb the difference.

**Initial basic feasible solution.**

- **North-West Corner Rule (NWCR)**: start at the top-left cell, allocate as much as possible, move right or down as supply or demand is used up. Fast but ignores cost.
- **Least Cost Method (LCM)**: allocate as much as possible to the cheapest cell, cross out the exhausted row or column, repeat.
- **Vogel's Approximation Method (VAM)**: for every row and column compute a penalty (difference between its two lowest costs); choose the largest penalty and allocate to its cheapest cell; repeat. Usually closest to optimal.

A basic solution has exactly **m + n − 1** allocations. Fewer means **degeneracy**: place a tiny ε in an empty cell that does not form a loop.

**Worked example.** Costs (rows S1–S3, columns D1–D4):

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| S1 | 2 | 3 | 11 | 7 | 6 |
| S2 | 1 | 0 | 6 | 1 | 1 |
| S3 | 5 | 8 | 15 | 9 | 10 |
| Demand | 7 | 5 | 3 | 2 | 17 |

- NWCR cost = 116; LCM cost = 112; VAM cost = 102 (S1: D1 1, D2 5; S2: D4 1; S3: D1 6, D3 3, D4 1).

**Optimality test: MODI (u–v) method.**

1. For occupied cells set uᵢ + vⱼ = cᵢⱼ; put u₁ = 0 and solve.
2. For empty cells compute Δᵢⱼ = cᵢⱼ − (uᵢ + vⱼ).
3. If all Δ ≥ 0 the solution is optimal.
4. Otherwise choose the most negative Δ, draw a **closed loop** through occupied cells with alternating + and −, and move the smallest "−" allocation θ around the loop. Repeat.

From the VAM solution: u = (0, −5, 3), v = (2, 3, 12, 6). Cells (S1, D3) and (S2, D3) have Δ = −1. Loop at (S1, D3) with θ = 1 gives cost 101; then (S2, D3) has Δ = −1, and a second loop gives the optimum **100**: S1→D2 5, S1→D3 1, S2→D3 1, S3→D1 7, S3→D3 1, S3→D4 2.

**Exam tip.** Show the VAM penalty table at each step, check m + n − 1, compute u, v and Δ in a table, draw the loop, and finish with the optimal allocation and cost.

@topic Transshipment problem
**Problem.** A transportation problem in which goods may pass **through intermediate points**: other sources, other destinations or separate transit points (warehouses, ports). Shipping through a node may be cheaper than shipping directly.

**Conversion to a transportation problem.**

1. Every node that can send goods becomes a source, and every node that can receive goods becomes a destination. A pure transit node is both.
2. Choose a **buffer stock B**, at least the total supply (usually B = Σ supply). It represents the most that could pass through any node.
3. Supply of a node = its original supply + B (a pure transit node has supply B).
4. Demand of a node = its original demand + B (a pure transit node has demand B).
5. The cost from a node to itself is 0; forbidden routes get a very large cost M.
6. Solve the resulting balanced transportation problem by VAM and MODI.

**Interpretation.** An allocation from node i to itself is unused buffer; any other allocation is a real shipment, and goods counted as arriving at and leaving an intermediate node have passed through it.

**Example sketch.** Two factories F1 (supply 100) and F2 (supply 200), two markets M1 (demand 150) and M2 (demand 150), and a warehouse W. With B = 300: F1 supply 400, F2 supply 500, W supply and demand 300, M1 demand 450, M2 demand 450, and the self-costs are 0. If F1→W→M2 costs 2 + 1 = 3 while F1→M2 directly costs 5, the optimum routes F1's goods through W.

**Exam tip.** Explain why transshipment is needed, give the buffer conversion rules, set up the expanded cost table for a small example and state how to read the answer.

@topic Assignment problem | a1:A1 Q10; e:Q12 (B)
**Problem.** Assign n jobs to n workers, one job each, to minimise the total cost (or time). It is a transportation problem with every supply and demand equal to 1, but it is so degenerate that a special method is faster.

**Hungarian method (Kuhn).**

1. **Row reduction**: subtract each row's minimum from every element of that row.
2. **Column reduction**: subtract each column's minimum from that column.
3. **Cover all zeros** with the minimum number of horizontal and vertical lines.
4. If the number of lines = n, an optimal assignment exists among the zeros: assign rows or columns with a single zero first, cross out the other zeros in that row and column, and repeat.
5. Otherwise find the smallest uncovered element k, subtract k from every uncovered element, add k to elements at line intersections, leave other covered elements unchanged, and go to step 3.

**Worked example.** Costs (workers W1–W4 × jobs J1–J4):

| | J1 | J2 | J3 | J4 |
|---|---|---|---|---|
| W1 | 10 | 12 | 19 | 11 |
| W2 | 5 | 10 | 7 | 8 |
| W3 | 12 | 14 | 13 | 11 |
| W4 | 8 | 15 | 11 | 9 |

Row minima 10, 5, 11, 8, then column reduction, then covering lines and adjustment lead to the optimal assignment **W1→J2, W2→J3, W3→J4, W4→J1**, total cost 12 + 7 + 11 + 8 = **38**.

**Variations.**

- **Unbalanced** (more jobs than workers or vice versa): add a dummy row or column of zeros.
- **Maximisation** (profits): subtract every element from the largest element, then minimise.
- **Restricted assignment** (a worker cannot do a job): set that cost to a very large M.
- **Alternative optima**: if more than one zero pattern gives n assignments.

**Exam tip.** Show the matrix after each reduction, the covering lines, each adjustment step, and the final assignment boxed with the total cost.

@topic Travelling-salesman problem
**Problem.** A salesman must visit each of n cities exactly once and return to the start, minimising the total distance (or cost, or time). There are (n − 1)!/2 distinct tours for a symmetric problem, so brute force fails quickly (10 cities → 181 440 tours).

**As an assignment problem.** Let xᵢⱼ = 1 if the salesman goes directly from city i to city j. The assignment constraints (leave each city once, enter each city once) plus **cᵢᵢ = ∞** (no staying put) are necessary but not sufficient: the solution must also be **one complete tour, with no sub-tours** (like A→B→A plus C→D→C).

**Method.**

1. Solve the assignment problem by the Hungarian method with cᵢᵢ = ∞.
2. If the assignment forms one tour, it is optimal.
3. If it has sub-tours, examine the next-best assignments: make the smallest change that links the sub-tours (try the zeros or small reduced costs that break a sub-tour), or use **branch and bound**, branching on including or excluding a particular link and bounding by the reduced-matrix cost.

**Worked example (4 cities, symmetric).** Distances A-B 10, A-C 15, A-D 20, B-C 35, B-D 25, C-D 30. The three distinct tours:

| Tour | Length |
|---|---|
| A-B-C-D-A | 10 + 35 + 30 + 20 = 95 |
| A-B-D-C-A | 10 + 25 + 30 + 15 = **80** |
| A-C-B-D-A | 15 + 35 + 25 + 20 = 95 |

**Best tour A → B → D → C → A = 80.**

**Heuristics for large n.** Nearest neighbour (go to the closest unvisited city), cheapest insertion, 2-opt (swap two edges if it shortens the tour).

**Applications.** Delivery routes, PCB drilling order, machine set-up sequencing (where cᵢⱼ is the set-up time from job i to job j).

**Exam tip.** Explain the link to the assignment problem and the no-sub-tour condition, then solve a 4–5 city example and check the final assignment is a single tour.

@topic Shortest route problem
**Problem.** In a network with non-negative arc lengths, find the shortest path from a source node to a destination (or to every node). Used for routing, transport planning and equipment replacement models.

**Dijkstra's algorithm.**

1. Give the source the permanent label [0, –]; every other node is unlabelled.
2. For the most recently labelled node i, give each neighbour j a temporary label [dᵢ + dᵢⱼ, i], keeping the smaller label if j already has one.
3. Make the smallest temporary label permanent.
4. Repeat until the destination (or every node) is permanent. Trace back the predecessor parts of the labels to get the path.

It needs non-negative lengths; with negative arcs use the Bellman–Ford or Floyd's algorithm.

**Worked example.** Arcs A→B 4, A→C 2, C→B 1, B→D 5, C→D 8, C→E 10, D→E 2, D→F 6, E→F 3.

| Step | Permanent | Temporary labels |
|---|---|---|
| 1 | A = 0 | B 4 (A), C 2 (A) |
| 2 | C = 2 | B 3 (C), D 10 (C), E 12 (C) |
| 3 | B = 3 | D 8 (B), E 12 |
| 4 | D = 8 | E 10 (D), F 14 (D) |
| 5 | E = 10 | F 13 (E) |
| 6 | F = 13 | – |

**Shortest A → F: A-C-B-D-E-F = 13.**

**Floyd's algorithm** finds all-pairs shortest paths with a distance matrix updated for each intermediate node k: dᵢⱼ = min(dᵢⱼ, dᵢₖ + dₖⱼ), O(n³).

**Exam tip.** Draw the network, show the labels step by step in a table, and trace the path back from the destination.

@topic Minimal spanning tree
**Problem.** Connect all n nodes of a network with n − 1 links of minimum total length, with no cycles. Applications: laying cables, pipelines, roads or computer networks at least cost.

**Kruskal's algorithm.**

1. Sort all edges in increasing order of length.
2. Take the shortest remaining edge; add it if it does not form a cycle with the edges already chosen.
3. Stop when n − 1 edges are chosen.

**Prim's algorithm.**

1. Start from any node.
2. Repeatedly add the shortest edge that joins a node in the tree to a node outside it.
3. Stop when every node is in the tree.

Both are greedy and always give an optimal tree; Kruskal suits sparse networks, Prim suits dense ones.

**Worked example.** Edges AB 1, BD 2, BC 3, AC 4, CD 5, DE 6, CE 7.

- Kruskal: AB (1) ✓, BD (2) ✓, BC (3) ✓, AC (4) would make a cycle A-B-C ✗, CD (5) cycle ✗, DE (6) ✓. Four edges for five nodes: done.
- Tree {AB, BD, BC, DE}, **total = 12**.
- Prim from A gives the same tree: AB, then BD, then BC, then DE.

**Exam tip.** Draw the network, list edges in order with ✓/✗ and the reason, draw the final tree and give its length. Mention that the MST is unique when all edge lengths are distinct.

@topic Maximum flow problem
**Problem.** A network has a source S, a sink T and arcs with capacities (maximum flow per unit time). Find the largest total flow from S to T such that every arc's flow is within its capacity and flow is conserved at every intermediate node. Used for pipelines, traffic, telecommunication and supply networks.

**Ford–Fulkerson (augmenting path) method.**

1. Start with zero flow everywhere.
2. Find a path from S to T in the **residual network** where every arc has spare capacity (forward arcs with flow < capacity, or backward arcs carrying flow that can be cancelled).
3. Push the **bottleneck** amount (the smallest spare capacity on the path) along it.
4. Update residual capacities: forward capacity falls by that amount, reverse capacity rises by it.
5. Repeat until no augmenting path exists. Choosing shortest paths by BFS (Edmonds–Karp) guarantees O(VE²) time.

**Max-flow min-cut theorem.** A **cut** splits the nodes into a set containing S and a set containing T; its capacity is the sum of capacities of arcs from the S side to the T side. The maximum flow equals the capacity of the minimum cut. The final residual network shows this cut: the nodes still reachable from S.

**Worked example.** S-A 10, S-B 8, A-B 2, A-T 6, A-C 5, C-T 4, B-T 10.

- Path S-A-T: push 6. Path S-A-C-T: push 4. Path S-B-T: push 8.
- Total = 6 + 4 + 8 = **18**.
- The cut {S} | {A, B, C, T} has capacity 10 + 8 = 18, equal to the flow, which proves 18 is maximal.

**Exam tip.** Show each augmenting path with its bottleneck in a table, the final flows on every arc, and identify the minimum cut as proof.

@unit PROJECT MANAGEMENT BY PERT AND CPM
@topic Basic terminology | c2:Q1; c2:Q2; c2:Q3; c2:Q5 (A)
**Project.** A set of interrelated activities with a definite start and end, done to reach an objective (building a house, launching software).

**Network terms.**

| Term | Meaning |
|---|---|
| Activity | a task that consumes time and resources; drawn as an arrow (activity-on-arrow) |
| Event (node) | an instant marking the start or end of activities; drawn as a circle |
| Predecessor | an activity that must finish before another can start |
| Dummy activity | a dashed arrow with zero time and resources, used only to show a dependency or keep activities' identities unique |
| Path | a sequence of activities from start to end |
| Critical path | the longest path; its length is the project duration |
| Float (slack) | how long an activity can be delayed without delaying the project |

**Rules for drawing networks.**

1. One start event and one end event.
2. Each activity is represented by exactly one arrow.
3. No two activities have the same start and end events (use a dummy).
4. No loops (cycles) and no dangling activities (every arrow except the last leads into another).
5. Arrows go left to right; events are numbered so the tail number is smaller than the head (Fulkerson's rule).

**Phases of project management.**

- **Planning**: list activities, estimate times, find dependencies.
- **Scheduling**: compute start and finish times, the critical path and floats.
- **Controlling**: monitor progress, update the network, re-allocate resources.

**CPM versus PERT.**

| CPM | PERT |
|---|---|
| deterministic: one time estimate | probabilistic: three estimates (optimistic, most likely, pessimistic) |
| activity-oriented | event-oriented |
| used for repetitive projects with known times (construction) | used for new, uncertain projects (research, development) |
| includes cost–time trade-off (crashing) | gives the probability of finishing by a date |

**Diagram.**

*Fixing a dangling activity with a dummy*

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A"]; 2->4[label="B"]; 2->3[label="C"]; 3->4[label="dummy",style=dashed];
end[label="4 = end",shape=plaintext,style="",fixedsize=false];
```

**Exam tip.** Define each term with a small figure (including a dummy), list the rules and give the CPM/PERT comparison table.

@topic Constructing a project network | e:Q8 (A); e:Q8 (B)
**Steps.**

1. List every activity with its **immediate predecessors** and duration.
2. Draw activities with no predecessors from the start event.
3. Add each activity after its predecessors have been drawn, moving left to right.
4. Where two activities share the same start and end events, insert a **dummy** so each has a unique pair of events.
5. Where an activity depends on only some of the activities ending at an event, use a dummy to show just that partial dependency.
6. Join all final activities to a single end event.
7. Number the events by **Fulkerson's rule**: number the start event 1; delete its outgoing arrows; number the new events with no incoming arrows 2, 3, …; repeat until all events are numbered. This ensures the tail number of every arrow is smaller than its head.

**Example of a dummy.** Activities A and B can both start at once; C needs A only; D needs both A and B. Draw A: 1→2, B: 1→3, a dummy 2→3 (so D sees A's finish), C from 2 and D from 3.

**Common mistakes.** Loops (an activity depending on itself through others), dangling arrows, two arrows between the same pair of events, unnecessary dummies.

**Diagram.**

*Network with two dummies: F needs B, C, E and H needs E*

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A"]; 1->3[label="D"]; 2->4[label="B"]; 2->5[label="C"]; 5->4[label="dummy",style=dashed]; 3->6[label="E"]; 6->4[label="dummy",style=dashed]; 4->7[label="F"]; 7->8[label="G"]; 6->8[label="H"]; 8->9[label="I"];
```

**Exam tip.** Draw the network neatly from a predecessor table, explain every dummy you use, and number events by Fulkerson's rule.

@topic CPM network computations | c2:Q6 (A); c2:Q6 (B); a2:A2 Q1; a2:A2 Q2; e:Q3; e:Q13 (A); e:Q13 (B)
**Forward pass** (earliest event times): E₁ = 0; **Eⱼ = max over arrows (i, j) of (Eᵢ + tᵢⱼ)**. The project duration is E at the last event.

**Backward pass** (latest event times): L at the last event = its E; **Lᵢ = min over arrows (i, j) of (Lⱼ − tᵢⱼ)**.

**Activity times for activity (i, j) with duration t.**

- Earliest start ES = Eᵢ; earliest finish EF = ES + t.
- Latest finish LF = Lⱼ; latest start LS = LF − t.

**Floats.**

- **Total float** TF = LS − ES = Lⱼ − Eᵢ − t: delay possible without delaying the project.
- **Free float** FF = Eⱼ − Eᵢ − t: delay possible without delaying any later activity.
- **Independent float** IF = Eⱼ − Lᵢ − t (taken as 0 if negative): delay possible even if predecessors finish late and successors start early.
- IF ≤ FF ≤ TF.

**Critical path.** Activities with **TF = 0**; they form the longest path. Any delay on it delays the project.

**Worked example.** Activities (i–j, days): A 1–2 4, B 1–3 6, C 2–4 5, D 3–4 2, E 2–5 7, F 4–5 4, G 5–6 2.


```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A 4",color="#c53030",penwidth=2.4]; 1->3[label="B 6"]; 2->4[label="C 5",color="#c53030",penwidth=2.4]; 3->4[label="D 2"]; 2->5[label="E 7"]; 4->5[label="F 4",color="#c53030",penwidth=2.4]; 5->6[label="G 2",color="#c53030",penwidth=2.4];
```

- Forward: E₁ 0, E₂ 4, E₃ 6, E₄ max(4 + 5, 6 + 2) = 9, E₅ max(4 + 7, 9 + 4) = 13, E₆ 15.
- Backward: L₆ 15, L₅ 13, L₄ 9, L₃ 9 − 2 = 7, L₂ min(9 − 5, 13 − 7) = 4, L₁ min(4 − 4, 7 − 6) = 0.

| Act | t | ES | EF | LS | LF | TF | FF |
|---|---|---|---|---|---|---|---|
| A | 4 | 0 | 4 | 0 | 4 | 0 | 0 |
| B | 6 | 0 | 6 | 1 | 7 | 1 | 0 |
| C | 5 | 4 | 9 | 4 | 9 | 0 | 0 |
| D | 2 | 6 | 8 | 7 | 9 | 1 | 1 |
| E | 7 | 4 | 11 | 6 | 13 | 2 | 2 |
| F | 4 | 9 | 13 | 9 | 13 | 0 | 0 |
| G | 2 | 13 | 15 | 13 | 15 | 0 | 0 |

**Critical path A-C-F-G, 15 days.**

**Crashing** (CPM cost–time trade-off): shorten critical activities with the lowest cost slope (crash cost − normal cost)/(normal time − crash time), one step at a time, rechecking the critical path, until the target duration or the minimum total cost is reached.

**Exam tip.** Show E and L on the network nodes, the full activity table with all floats, and highlight the critical path.

@topic PERT network computations | c2:Q5 (B); c2:Q8 (A); c2:Q8 (B); a2:A2 Q9; a2:A2 Q10; a2:A2 Q3; a2:A2 Q4
**Three time estimates per activity.**

- t₀ (optimistic): shortest possible time if everything goes well.
- tₘ (most likely): the usual time.
- tₚ (pessimistic): longest time if things go badly (excluding disasters).

Activity time is assumed to follow a **beta distribution**, giving:

- **Expected time tₑ = (t₀ + 4tₘ + tₚ)/6**
- **Variance σ² = ((tₚ − t₀)/6)²**

**Procedure.**

1. Compute tₑ and σ² for every activity.
2. Using tₑ, do the forward and backward passes and find the critical path; its length Tₑ is the expected project duration.
3. Project variance σ²_T = sum of the variances of the critical activities (assuming independence); σ_T is its square root.
4. By the central limit theorem the project time is about normally distributed. For a scheduled time Tₛ, **Z = (Tₛ − Tₑ)/σ_T**, and P(project ≤ Tₛ) = Φ(Z) from the normal table.
5. For a desired probability, find Z from the table and solve Tₛ = Tₑ + Zσ_T.

**Worked example.** Activities (i–j; t₀, tₘ, tₚ): A 1–2 (2, 4, 6), B 1–3 (3, 5, 13), C 2–4 (4, 6, 8), D 3–4 (2, 3, 4), E 4–5 (1, 2, 9).

| Act | tₑ | σ² |
|---|---|---|
| A | 4 | 0.444 |
| B | 6 | 2.778 |
| C | 6 | 0.444 |
| D | 3 | 0.111 |
| E | 3 | 1.778 |


```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A 4",color="#c53030",penwidth=2.4]; 1->3[label="B 6"]; 2->4[label="C 6",color="#c53030",penwidth=2.4]; 3->4[label="D 3"]; 4->5[label="E 3",color="#c53030",penwidth=2.4];
```

- Paths: A-C-E = 13, B-D-E = 12. **Critical path A-C-E, Tₑ = 13 weeks.**
- σ²_T = 0.444 + 0.444 + 1.778 = 2.667, σ_T = 1.633.
- P(finish within 14 weeks): Z = (14 − 13)/1.633 = 0.61, Φ(0.61) ≈ **0.73** (73%).
- Note: the near-critical path B-D-E has larger variance (4.667), so it could also overrun; PERT's single-path assumption slightly overstates the probability.

**Exam tip.** Tabulate tₑ and σ², mark the critical path, show the Z calculation with the table value, and interpret the probability in words.

@unit DYNAMIC PROGRAMMING
@topic DP and the principle of optimality | c2:Q4; c2:Q7 (B); c2:Q9 (B); a2:A2 Q5; e:Q4
**Dynamic programming** (Bellman, 1950s) solves a problem that involves a **sequence of interrelated decisions** by breaking it into stages and solving one stage at a time, combining the results with a recursive equation.

**Components.**

| Term | Meaning |
|---|---|
| Stage | a point where a decision is made (a month, a city, a resource unit) |
| State | the information needed at a stage to make the remaining decisions (stock on hand, current city, capital left) |
| Decision | the choice made at a stage (how much to order, which route) |
| Return | the immediate profit or cost of the decision |
| Transition | how the decision changes the state for the next stage |
| Policy | a rule giving the decision for every state at every stage |

**Bellman's principle of optimality.** "An optimal policy has the property that, whatever the initial state and initial decision, the remaining decisions must constitute an optimal policy with regard to the state resulting from the first decision."

In plain words: if the best route from Delhi to Chennai passes through Hyderabad, the part from Hyderabad to Chennai must be the best route from Hyderabad to Chennai.

**Recursive equation** (backward form, n stages):

fₙ(sₙ) = optimum over decisions xₙ of { rₙ(sₙ, xₙ) + fₙ₊₁(sₙ₊₁) }, with sₙ₊₁ = T(sₙ, xₙ) and f at the end = 0.

**Worked example (classic).** Divide a positive quantity c into three parts to maximise their product y₁y₂y₃.

- Stage 1: f₁(c) = c.
- Stage 2: f₂(c) = max over 0 ≤ y ≤ c of y·(c − y), maximised at y = c/2: f₂(c) = (c/2)².
- Stage 3: f₃(c) = max over y of y·f₂(c − y) = y·((c − y)/2)², maximised at y = c/3.
- So each part is c/3 and the maximum product is **(c/3)³**. In general, n parts each c/n give (c/n)ⁿ.

**Characteristics of DP problems.** The problem divides into stages; each stage has states; the decision at a stage transforms the state; given the current state, the best remaining decisions do not depend on earlier ones (the Markov property).

**Diagram.**

*Stages and states*

```dot
rankdir=LR; node[shape=box]; s1[label="s₁"];s2[label="s₂"];s3[label="s₃"];d[label="…",shape=plaintext,style=""];sn[label="s(N+1)"];
s1->s2[label="decision x₁\nreturn r₁"]; s2->s3[label="x₂ / r₂"]; s3->d; d->sn[label="x_N / r_N"];
```

**Exam tip.** Define the components with an example, quote the principle in Bellman's words and in plain words, write the recursive equation and solve the product-maximisation example.

@topic Forward and backward recursion | c2:Q9 (A); a2:A2 Q7; a2:A2 Q8; e:Q9 (A); e:Q14 (A); e:Q14 (B)
**Backward recursion.** Start at the **last stage** and move toward the first. fₙ(s) is the best return from stage n to the end, given state s at stage n. Used when the final condition is fixed or when the problem is naturally described from the end (for example, the stage-coach problem in Taha).

**Forward recursion.** Start at the **first stage** and move toward the last. fₙ(s) is the best return from the beginning up to stage n, ending in state s. Natural when the initial state is fixed (for example, starting capital).

Both give the **same optimal value**; they differ only in the order of computation. Choose whichever makes the states and transitions easier to write.

**Stage-coach (shortest route) example** with stages 1 → {2, 3, 4} → {5, 6, 7} → {8, 9} → 10:

- Backward: f₄(8) and f₄(9) are the distances to 10; f₃(5) = min over j ∈ {8, 9} of (d(5, j) + f₄(j)); continue back to f₁(1).
- Forward: f₁(2), f₁(3), f₁(4) are distances from 1; f₂(5) = min over i ∈ {2, 3, 4} of (f₁(i) + d(i, 5)); continue forward to node 10.
- At each step record the minimising decision so the path can be read off at the end.

**Table layout (one stage, backward).**

| State s | Decision x₁ | Decision x₂ | Decision x₃ | f(s) | best x |
|---|---|---|---|---|---|
| … | return + f(next) | … | … | min | … |

**Solving LP by DP.** Max Z = Σ cⱼxⱼ with one resource constraint Σ aⱼxⱼ ≤ b: treat each variable as a stage and the remaining resource as the state: fⱼ(s) = max over xⱼ of { cⱼxⱼ + fⱼ₊₁(s − aⱼxⱼ) }.

**Exam tip.** Define both recursions, say they reach the same answer, and solve one route or allocation problem showing a table for every stage and the final path or allocation.

@topic Applications of DP | c2:Q7 (A); a2:A2 Q6; e:Q9 (B)
**Typical applications** (each with its stage, state and decision):

| Problem | Stage | State | Decision |
|---|---|---|---|
| Shortest route (stage-coach) | leg of the journey | current city | next city |
| Resource / budget allocation | activity or project | resource left | amount given to this activity |
| Production and inventory planning | period | stock at the start | quantity to produce |
| Equipment replacement | year | age of the machine | keep or replace |
| Cargo loading (knapsack) | item type | capacity left | number of units loaded |
| Reliability improvement | component | budget left | number of parallel units |
| Employment smoothing | period | workforce level | hire or fire |
| Capital budgeting | plant | capital left | project chosen |
| Solving LP / non-linear programming | variable | resource left | value of the variable |

**Resource allocation example.** A company has 4 salesmen to assign to 3 regions; the profit from assigning k salesmen to region j is pⱼ(k). Stages are regions, the state is salesmen left, the decision is how many to send. f₃(s) = p₃(s); f₂(s) = max over k of { p₂(k) + f₃(s − k) }; f₁(4) = max over k of { p₁(k) + f₂(4 − k) }. Reading back the decisions gives the allocation.

**Equipment replacement idea.** Each year decide to keep the machine (pay higher running cost) or replace it (pay the price, get lower running cost); fₙ(age) = min{ keep cost + fₙ₊₁(age + 1), replace cost + fₙ₊₁(1) }.

**Advantages of DP.** Handles non-linear returns and integer decisions; gives the whole policy (best decision for every state), useful for sensitivity analysis; reduces an exponential search to a sum over stages.

**Limitations.** No single general algorithm (each problem needs its own formulation); the curse of dimensionality when there are many state variables.

**Exam tip.** List six or more applications with stage/state/decision, and work one allocation example fully.

@topic Problem of dimensionality
**Curse of dimensionality** (Bellman's term). DP must evaluate the optimal return f for **every possible state at every stage**. When the state is described by several variables, the number of states is the product of their ranges, so it grows **exponentially** with the number of state variables.

**Example.** One resource with 100 levels gives 100 states per stage. Three resources with 100 levels each give 100³ = 10⁶ states per stage. If each state needs 100 decisions examined, that is 10⁸ evaluations per stage, and the table for f must be stored for every stage.

**Consequences.**

- Computation time and memory explode.
- DP is practical only when the state has one, two or perhaps three variables.
- Continuous state variables must be discretised, and finer grids make it worse.

**Remedies.**

- **Lagrange multipliers**: move one constraint into the objective with a penalty, reducing the state by one dimension; adjust the multiplier until the constraint is met.
- **State aggregation / coarse grids**: group similar states, then refine around the best region.
- **Decomposition**: split the problem into nearly independent sub-problems.
- **Approximate DP / reinforcement learning**: approximate f with a formula or neural network instead of a full table.
- **Successive approximations**: optimise one state variable at a time while fixing the others.

**Exam tip.** Define the curse, give the numeric example, and list three or four remedies; this is usually a 2- or 6-mark question.

@unit GAME THEORY AND SEQUENCING MODEL
@topic Game theory, saddle point, two-person zero-sum games | a3:A3 Q1; a3:A3 Q2; e:Q5
**Game theory** studies decision making when two or more intelligent opponents with conflicting interests each choose strategies, and the outcome depends on everyone's choices.

**Terms.**

| Term | Meaning |
|---|---|
| Player | a decision maker (two players: A and B) |
| Strategy | a complete plan of action; pure (one action) or mixed (probabilities over actions) |
| Payoff matrix | the gains of player A for every pair of strategies; B's gains are the negatives |
| Two-person zero-sum game | one player's gain equals the other's loss; the sum of payoffs is zero |
| Value of the game v | the expected payoff to A when both play optimally |
| Fair game | v = 0 |

**Assumptions.** Both players know the payoff matrix, act rationally, choose simultaneously, and A maximises while B minimises A's gain.

**Maximin–minimax principle.**

- A expects the worst in each row and picks the row with the **best of the row minima**: the **maximin** value (lower value of the game).
- B expects the worst in each column and picks the column with the **lowest of the column maxima**: the **minimax** value (upper value).
- Always maximin ≤ v ≤ minimax.
- If maximin = minimax, the game has a **saddle point**: both players use pure strategies and v equals that entry.

**Example.**

| | B1 | B2 | B3 | Row min |
|---|---|---|---|---|
| A1 | 4 | 2 | 5 | 2 |
| A2 | 6 | 3 | 4 | **3** |
| A3 | 5 | 1 | 2 | 1 |
| Col max | 6 | **3** | 5 | |

Maximin = 3 = minimax, so the saddle point is (A2, B2); **v = 3**. The game is not fair (v ≠ 0) and favours A.

**Exam tip.** Define the terms, explain maximin and minimax, and find the saddle point of a 3 × 3 or 4 × 4 matrix with row minima and column maxima written beside it.

@topic Pure and mixed strategies; algebraic method | a3:A3 Q3; a3:A3 Q5; e:Q10 (A)
**Pure strategy**: a player always chooses the same action. Optimal when the game has a saddle point.

**Mixed strategy**: a player chooses among actions with probabilities, so the opponent cannot predict the choice. Needed when there is **no saddle point** (maximin < minimax). The value then lies strictly between the two.

**2 × 2 game without a saddle point.** Payoff matrix [[a, b], [c, d]] for A, with A playing row 1 with probability p and B playing column 1 with probability q:

- p = (d − c)/(a + d − b − c), so A plays (p, 1 − p)
- q = (d − b)/(a + d − b − c), so B plays (q, 1 − q)
- **v = (ad − bc)/(a + d − b − c)**

**Derivation idea.** A chooses p so that B's two columns give the same expected payoff: ap + c(1 − p) = bp + d(1 − p). Solving gives p; substituting gives v.

**Worked example.** [[5, 1], [3, 4]]. Row minima 1, 3 → maximin 3; column maxima 5, 4 → minimax 4. No saddle point.

- Denominator 5 + 4 − 1 − 3 = 5.
- p = (4 − 3)/5 = **1/5**, so A plays (1/5, 4/5).
- q = (4 − 1)/5 = **3/5**, so B plays (3/5, 2/5).
- **v = (20 − 3)/5 = 17/5 = 3.4**, between 3 and 4 as expected.

**Method of oddments** (same answer): A's oddment for row 1 is |c − d|, for row 2 |a − b|; probabilities are the oddments over their sum.

**Larger games.** Reduce by dominance first; then use the algebraic method (equal expected payoffs for the strategies actually used), the matrix method, or convert to an LP (v as a variable, each column's expected payoff ≥ v) solved by simplex.

**Exam tip.** Show there is no saddle point, then apply the formulas with every substitution shown and interpret the strategies.

@topic Graphical method (2 × n or m × 2) | e:Q15 (A); e:Q15 (B)
**When.** One player has only **two strategies** (a 2 × n or m × 2 game) and there is no saddle point.

**2 × n game (A has two rows).**

1. A plays row 1 with probability p and row 2 with 1 − p.
2. For each of B's columns j, A's expected payoff is a line: Eⱼ(p) = a₁ⱼp + a₂ⱼ(1 − p). Draw two vertical axes at p = 0 and p = 1; plot a₂ⱼ on the left axis and a₁ⱼ on the right, and join them.
3. B will choose the column that gives A the least, so A's guaranteed payoff is the **lower envelope** of the lines.
4. A chooses p at the **highest point** of the lower envelope (maximin). The height there is v.
5. The two lines crossing at that point identify the two columns B should use; solve the resulting 2 × 2 game for B's probabilities.

**m × 2 game (B has two columns).** Plot one line per row of A; take the **upper envelope** and its **lowest point** (minimax).

**Worked example.** A = [[2, 2, 3, −2], [4, 3, 2, 6]].

- Lines: B1: 2p + 4(1 − p); B2: 2p + 3(1 − p); B3: 3p + 2(1 − p); B4: −2p + 6(1 − p).

```plot
p=np.linspace(0,1,100);L=[4-2*p,3-p,2+p,6-8*p]
for y,n in zip(L,['B1','B2','B3','B4']): ax.plot(p,y,label=n)
ax.plot(p,np.minimum.reduce(L),color='k',lw=3,alpha=0.35,label='lower envelope');ax.plot(4/9,22/9,'*',color='#c53030',ms=13)
ax.annotate('p = 4/9, v = 22/9',(4/9,22/9),xytext=(0.12,0.3),arrowprops=dict(arrowstyle='->'),fontsize=9)
ax.set_xlabel('p = P(A plays row 1)');ax.set_ylabel('Expected payoff');ax.legend(frameon=False,fontsize=8)
```

- The highest point of the lower envelope is where B3 and B4 cross: 3p + 2 − 2p = −2p + 6 − 6p → p + 2 = 6 − 8p → p = 4/9.
- Reduced 2 × 2 game [[3, −2], [2, 6]]: A plays **(4/9, 5/9)**; B plays **(0, 0, 8/9, 1/9)**; **v = 22/9**.

**Exam tip.** Draw the graph to scale with every line labelled, shade the envelope, mark the optimal point, then finish with the 2 × 2 formulas.

@topic Principle of dominance | a3:A3 Q4; e:Q10 (B)
**Idea.** Remove strategies that a rational player would never use, reducing the game to a smaller one before solving it.

**Rules (payoffs are A's gains).**

1. **Row dominance**: if every element of row i is ≤ the corresponding element of row k, row i is dominated (A always does at least as well with row k): **delete row i**.
2. **Column dominance**: if every element of column j is ≥ the corresponding element of column l, column j is dominated (B loses at least as much with column j): **delete column j**.
3. **Average dominance**: a row (or column) dominated by an average or convex combination of other rows (columns) can also be deleted.
4. Repeat until no more reductions are possible; then solve the reduced game by saddle point, 2 × 2 formulas, graphical method or LP.

**Worked example.**

| | B1 | B2 | B3 | B4 |
|---|---|---|---|---|
| A1 | 3 | 2 | 4 | 0 |
| A2 | 3 | 4 | 2 | 4 |
| A3 | 4 | 2 | 4 | 0 |
| A4 | 0 | 4 | 0 | 8 |

- Row A1 ≤ row A3 element by element → delete A1.
- In the remaining rows, column B1 (3, 4, 0) ≥ column B3 (2, 4, 0) → delete B1.
- Then column B2 (4, 2, 4) is ≥ the average of B3 and B4: ((2 + 4)/2, (4 + 0)/2, (0 + 8)/2) = (3, 2, 4) → delete B2.
- Now rows A2 (2, 4), A3 (4, 0), A4 (0, 8). A2 ≤ the average of A3 and A4: (2, 4) ≤ (2, 4) → delete A2.
- Reduced game [[4, 0], [0, 8]] (A3, A4 versus B3, B4): p = 8/12 = 2/3, q = 2/3, **v = 32/12 = 8/3**.

**Exam tip.** State each deletion with the comparison written out, then solve the reduced game and translate the probabilities back to the original strategies (deleted ones get probability 0).

@topic Sequencing: n jobs through two machines | a3:A3 Q6; a3:A3 Q7
**Sequencing problem.** Decide the order in which jobs are processed on machines to minimise the **total elapsed time** (makespan) from the start of the first job to the end of the last.

**Assumptions.** Every job goes through the machines in the same order (M1 then M2); processing times are known and independent of order; a machine handles one job at a time; no job is interrupted (no pre-emption); transfer time between machines is negligible; each job is processed once on each machine.

**Johnson's rule (two machines).**

1. List the times of every job on M1 and M2.
2. Find the smallest time in the whole list.
3. If it is on M1, place that job **as early as possible**; if on M2, **as late as possible**. Ties: choose either.
4. Remove the job and repeat until all jobs are placed.
5. Draw a time chart to get the total elapsed time and the idle time of each machine.

**Worked example.** Times (M1, M2): J1 (5, 2), J2 (1, 6), J3 (9, 7), J4 (3, 8), J5 (10, 4).

- Smallest 1 (J2 on M1) → first: J2 _ _ _ _.
- Next 2 (J1 on M2) → last: J2 _ _ _ J1.
- Next 3 (J4 on M1) → J2 J4 _ _ J1.
- Next 4 (J5 on M2) → J2 J4 _ J5 J1.
- J3 fills the gap: **J2, J4, J3, J5, J1**.

| Job | M1 in–out | M2 in–out |
|---|---|---|
| J2 | 0–1 | 1–7 |
| J4 | 1–4 | 7–15 |
| J3 | 4–13 | 15–22 |
| J5 | 13–23 | 23–27 |
| J1 | 23–28 | 28–30 |

**Total elapsed time = 30 hours.** Idle time: M1 is idle 30 − 28 = 2 hours at the end; M2 is idle 1 (at the start) + 1 (23 − 22) + 1 (28 − 27) = 3 hours.

**Exam tip.** Show the placement step by step, then the in–out table, the total elapsed time and both machines' idle times.

@topic n jobs through m machines | a3:A3 Q8
**Problem.** n jobs, each processed on m machines M1, M2, …, Mₘ in the same order. The general case has no simple exact rule, but Johnson's rule extends when a condition holds.

**Condition** (either one is enough):

- min (times on M1) ≥ max (times on each middle machine M2 … Mₘ₋₁), or
- min (times on Mₘ) ≥ max (times on each middle machine).

**Method.**

1. Check the condition.
2. Form two fictitious machines: **G = M1 + M2 + … + Mₘ₋₁** and **H = M2 + M3 + … + Mₘ** (for three machines, G = M1 + M2 and H = M2 + M3).
3. Apply Johnson's two-machine rule to G and H to get the sequence.
4. Compute the actual total elapsed time with an in–out table on all m machines.

If the condition fails, use trial sequences, branch and bound or heuristics (CDS, NEH), since the general problem is NP-hard.

**Worked example (3 machines).** Times (M1, M2, M3): J1 (3, 3, 5), J2 (8, 4, 8), J3 (7, 2, 10), J4 (5, 1, 7), J5 (2, 5, 6).

- min M3 = 5 ≥ max M2 = 5 ✓ (the M1 test fails: min M1 = 2 < 5).
- G = M1 + M2: J1 6, J2 12, J3 9, J4 6, J5 7. H = M2 + M3: J1 8, J2 12, J3 12, J4 8, J5 11.
- Johnson on G, H: smallest 6 on G (J1, J4) → first; 7 (J5 on G) next; 9 (J3 on G) next; J2 last. Sequence **J1, J4, J5, J3, J2**.
- In–out table on three machines gives a **total elapsed time of 42 hours**, which is optimal for this data (checked against all 120 orders).

**Exam tip.** Write the condition check explicitly, build the G and H table, apply Johnson's rule and finish with the three-machine in–out table.

@topic Two jobs through m machines - graphical method
**Problem.** Two jobs must each be processed on m machines, but **each job has its own machine order**. Find the schedule that minimises the total elapsed time.

**Graphical method (Akers).**

1. Draw two perpendicular axes: job 1's machines along the x-axis in its processing order, each as a segment of length equal to its time; job 2's machines along the y-axis in its order.
2. For each machine, shade the rectangle where both jobs would need it at the same time (x in job 1's segment for that machine and y in job 2's segment for the same machine). These are forbidden regions.
3. Draw a path from the origin (0, 0) to the far corner (total of job 1, total of job 2) using:
   - horizontal lines (only job 1 is being processed),
   - vertical lines (only job 2 is being processed),
   - 45° lines (both jobs are being processed on different machines).
4. The path must not pass through a shaded rectangle (it goes around it horizontally or vertically).
5. The best path has the **longest total 45° portion**, which means the least idle time.

**Elapsed time.** Total time = job 1's total processing time + total length of vertical segments (the time job 1 waits), which also equals job 2's total + horizontal segments.

**Example idea.** Job 1 order A, B, C, D with times 2, 4, 5, 1; job 2 order D, B, A, C with times 6, 4, 2, 3. Plot the segments, shade the four common-machine rectangles, then find the path; read off which job goes first on each shared machine.

**Exam tip.** Explain the three kinds of line, draw a neat graph with the shaded rectangles and the chosen path, and compute the elapsed time from the vertical (or horizontal) segments.
