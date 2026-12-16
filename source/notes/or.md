@unit LINEAR PROGRAMMING
@topic Geometry of LP and the graphical method | c1:Q1; c1:Q6 (A); c1:Q8 (A); a1:A1 Q2; a1:A1 Q3
- An LPP has a **linear objective**, **linear constraints** and **non-negative variables**. Each constraint is a half-plane; their intersection is the **feasible region**, a convex polygon (possibly unbounded).
- **Fundamental theorem:** if an optimum exists, it occurs at a **corner (extreme) point** of the feasible region.
- **Graphical method (2 variables):** draw each constraint line, shade the feasible side, list the corner points, evaluate Z at each, pick the best. Alternatively slide the iso-profit line Z = k until it last touches the region.
- **Formulation steps:** (1) define decision variables, (2) write the objective, (3) write each resource/requirement as a constraint, (4) add non-negativity.

@topic LP in standard form | c1:Q2; c1:Q3
- Standard form: maximise, all constraints **equations**, all RHS **≥ 0**, all variables **≥ 0**.
- ≤ constraint → add **slack** sᵢ; ≥ constraint → subtract **surplus** and add **artificial** variable Aᵢ; = constraint → add artificial.
- Min Z = −Max(−Z). An unrestricted variable x = x′ − x″.
- **Basic solution:** with m equations and n variables, set n − m variables to 0 and solve; feasible if all ≥ 0. Basic feasible solutions = corner points.

@topic Simplex method | c1:Q6 (B); c1:Q8 (B); a1:A1 Q4; a1:A1 Q5
- Start from an initial basic feasible solution (slacks in the basis), improve one corner at a time.
- **Entering variable:** most negative Zⱼ − Cⱼ (maximisation). **Leaving variable:** minimum positive ratio b / (pivot column entry > 0).
- Pivot: divide the pivot row by the pivot element; make all other entries of the pivot column zero.
- **Optimal** when all Zⱼ − Cⱼ ≥ 0. Value read from the b column.
- **Big-M method:** artificial variables get cost −M in Max (or +M in Min). **Two-phase method:** Phase I minimises the sum of artificials; if it is 0, Phase II solves the original objective from that basis.

@topic Revised simplex method
- Works with the **basis inverse B⁻¹** instead of the whole tableau - fewer computations for large, sparse problems (used in software).
- Each iteration: (1) compute simplex multipliers π = c_B B⁻¹; (2) reduced cost of each non-basic column dⱼ = πaⱼ − cⱼ; choose the most negative to enter; (3) compute the entering column B⁻¹aⱼ and the ratio test with B⁻¹b to find the leaving variable; (4) update B⁻¹ (product form of inverse) and repeat until all dⱼ ≥ 0.
- Gives the same sequence of bases as the ordinary simplex method.

@topic Exceptional cases in LP | c1:Q6 (B); a1:A1 Q3
- **Unbounded solution:** an entering column has no positive entry (no ratio) → Z can grow without limit (CAT-I Q6 B; Assignment 1 Q3 ii).
- **Infeasible problem:** no point satisfies all constraints; in Big-M an artificial variable stays positive in the final table.
- **Alternative (multiple) optima:** in the optimal table a non-basic variable has Zⱼ − Cⱼ = 0; graphically the objective is parallel to a binding edge (CAT-II Q9 A has this).
- **Degeneracy:** a basic variable equals 0, or a tie in the minimum ratio (CAT-I Q8 B). May cause cycling in theory; break ties consistently.

@topic Duality theory
- Every LP (**primal**) has a **dual**. For primal Max Z = cx, Ax ≤ b, x ≥ 0 the dual is **Min W = bᵀy, Aᵀy ≥ cᵀ, y ≥ 0**.
- Rules: number of dual variables = number of primal constraints; RHS ↔ objective coefficients; matrix transposed; ≤ ↔ ≥; an equality constraint gives an unrestricted dual variable.
- **Duality theorems:** weak duality Z ≤ W for any feasible pair; strong duality - optimal values are equal; complementary slackness - if a primal constraint has slack, its dual variable is 0.
- Dual values (**shadow prices**) = value of one more unit of each resource.
- *Example:* Max Z = 3x₁ + 5x₂; x₁ ≤ 4, 2x₂ ≤ 12, 3x₁ + 2x₂ ≤ 18. Dual: Min W = 4y₁ + 12y₂ + 18y₃; y₁ + 3y₃ ≥ 3, 2y₂ + 2y₃ ≥ 5. Primal optimum (2, 6), Z = 36; dual optimum y = (0, 3/2, 1), W = 36.

@topic Dual simplex method
- Used when the starting table is **optimal (all Zⱼ − Cⱼ ≥ 0) but infeasible** (some b < 0) - typical for Min problems with ≥ constraints after multiplying by −1.
- **Leaving variable:** the basic variable with the most negative b. **Entering variable:** among columns with negative entries in that row, the smallest |(Zⱼ − Cⱼ) / aᵢⱼ|. Pivot as usual; stop when all b ≥ 0.
- *Example:* Min Z = 2x₁ + x₂; 3x₁ + x₂ ≥ 3, 4x₁ + 3x₂ ≥ 6, x₁ + 2x₂ ≤ 3. Optimum x₁ = 3/5, x₂ = 6/5, Z = 12/5.

@unit NETWORK ANALYSIS
@topic Transportation problem | c1:Q4; c1:Q7 (A); c1:Q7 (B); c1:Q9 (A); c1:Q9 (B); a1:A1 Q6; a1:A1 Q7; a1:A1 Q8; a1:A1 Q9
- m sources (supply aᵢ), n destinations (demand bⱼ), unit cost cᵢⱼ; minimise total cost. Balanced if Σaᵢ = Σbⱼ, else add a **dummy** row/column with zero cost.
- **Initial solution:** North-West Corner Rule (fast, ignores cost), Least Cost Method, **Vogel's Approximation Method** (penalty = difference of two lowest costs; usually best).
- A basic solution needs **m + n − 1** allocations; fewer = **degenerate** → put ε in an independent cell.
- **Optimality (MODI / u-v method):** uᵢ + vⱼ = cᵢⱼ for occupied cells; Δᵢⱼ = cᵢⱼ − (uᵢ + vⱼ) for empty cells; all Δ ≥ 0 → optimal; else form a closed loop at the most negative cell and shift the smallest + allocation along it.

@topic Transshipment problem
- Goods may pass **through intermediate points** (other sources or destinations) before reaching the final destination.
- Convert to a transportation problem: every node becomes both a source and a destination; add a **buffer stock B** (usually B = total supply) to every node's supply and demand; cost from a node to itself = 0. Then solve with VAM + MODI.

@topic Assignment problem | a1:A1 Q10
- n jobs to n workers, one each, minimise total cost. Special transportation problem (all supplies/demands = 1).
- **Hungarian method:** (1) row reduction, (2) column reduction, (3) cover all zeros with the minimum number of lines; if lines = n, make assignments (single zeros first); (4) else subtract the smallest uncovered value from uncovered cells, add it at intersections, repeat.
- Unbalanced → add dummy row/column of zeros. Maximisation → subtract every element from the largest. Restricted assignment → cost M.

@topic Travelling-salesman problem
- Visit every city exactly once and return to the start at minimum total distance. Like an assignment problem with the extra condition that the solution is **one complete tour** (no sub-tours); set cᵢᵢ = ∞.
- Method: solve as an assignment problem; if the result is one tour it is optimal; otherwise try the next best assignments (branch and bound) to break sub-tours.
- *Example (4 cities):* distances A-B 10, A-C 15, A-D 20, B-C 35, B-D 25, C-D 30. Tours: A-B-C-D-A = 95, A-B-D-C-A = 80, A-C-B-D-A = 95. **Best tour A → B → D → C → A = 80.**

@topic Shortest route problem
- Find the minimum-distance path from a source to every other node. **Dijkstra's algorithm** (non-negative weights): permanently label the closest unlabelled node, update its neighbours' temporary labels, repeat.
- *Example:* A→B 4, A→C 2, C→B 1, B→D 5, C→D 8, C→E 10, D→E 2, D→F 6, E→F 3. Labels: C = 2, B = 3 (via C), D = 8, E = 10, F = 13. **Shortest A → F: A-C-B-D-E-F = 13.**

@topic Minimal spanning tree
- Connect all n nodes with n − 1 edges of minimum total length (cables, pipelines, roads).
- **Kruskal:** sort edges by length, add the shortest edge that does not make a cycle. **Prim:** grow the tree from any node, each time adding the shortest edge to a new node.
- *Example:* AB 1, BD 2, BC 3, AC 4, CD 5, DE 6, CE 7 → choose AB, BD, BC, DE; **total = 12**.

@topic Maximum flow problem
- Find the largest flow from source S to sink T without exceeding arc capacities.
- **Ford–Fulkerson / augmenting path method:** find any path S → T with spare capacity, push the bottleneck amount, update residual capacities (including reverse arcs), repeat until no augmenting path remains.
- **Max-flow min-cut theorem:** maximum flow = capacity of the minimum cut.
- *Example:* S-A 10, S-B 8, A-B 2, A-T 6, A-C 5, C-T 4, B-T 10 → max flow = **18** (equals the cut around S).

@unit PROJECT MANAGEMENT BY PERT AND CPM
@topic Basic terminology | c2:Q1; c2:Q2; c2:Q3; c2:Q5 (A)
- **Activity:** task needing time and resources (arrow). **Event:** start/finish point (node). **Dummy:** zero-time arrow showing only dependency.
- **Network rules:** one start and one end event, no loops, no dangling, each activity once, i < j numbering (Fulkerson).
- Phases: planning, scheduling, controlling.
- CPM: deterministic, one time, cost-time trade-off. PERT: probabilistic, three times, event-oriented.

@topic Constructing a project network
- List activities and immediate predecessors; draw from left to right; use dummies when two activities share both end events or to show partial dependencies; number events by Fulkerson's rule (number a node only when all incoming arrows are numbered).

@topic CPM network computations | c2:Q6 (A); c2:Q6 (B); a2:A2 Q1; a2:A2 Q2
- **Forward pass:** Eⱼ = max(Eᵢ + tᵢⱼ). **Backward pass:** Lᵢ = min(Lⱼ − tᵢⱼ).
- ES = Eᵢ, EF = ES + t, LF = Lⱼ, LS = LF − t.
- **Total float** = LS − ES; **free float** = Eⱼ − EF; **independent float** = Eⱼ − Lᵢ − t.
- **Critical path:** activities with zero total float; its length = project duration.

@topic PERT network computations | c2:Q5 (B); c2:Q8 (A); c2:Q8 (B); a2:A2 Q9; a2:A2 Q10
- tₑ = (t₀ + 4tₘ + tₚ)/6; σ² = ((tₚ − t₀)/6)².
- Project variance = sum of variances on the critical path. Z = (Tₛ − Tₑ)/σ; read probability from the normal table.

@unit DYNAMIC PROGRAMMING
@topic DP and the principle of optimality | c2:Q4; c2:Q7 (B); c2:Q9 (B); a2:A2 Q5
- Multistage decision problem split into **stages**, **states**, **decisions**, **returns**.
- **Bellman's principle:** the remaining decisions of an optimal policy are optimal for the state they start from.
- Recursive equation fₙ(s) = opt { rₙ(s, x) + fₙ₊₁(T(s, x)) }.

@topic Forward and backward recursion | c2:Q9 (A); a2:A2 Q7; a2:A2 Q8
- **Backward recursion:** start at the last stage and move to the first (common when the final state is fixed).
- **Forward recursion:** start at stage 1 and move forward (natural when the initial state is fixed). Both give the same optimum.

@topic Applications of DP | c2:Q7 (A); a2:A2 Q6
- Shortest route (stage-coach), resource allocation, inventory/production planning, equipment replacement, cargo loading (knapsack), reliability, solving LP/NLP, capital budgeting.

@topic Problem of dimensionality
- **Curse of dimensionality:** the number of states grows exponentially with the number of state variables (e.g., 3 resources each with 100 levels → 10⁶ states per stage), so computation and storage explode. DP is practical only for a few state variables; remedies: Lagrange multipliers, state aggregation, approximation.

@unit GAME THEORY AND SEQUENCING MODEL
@topic Game theory, saddle point, two-person zero-sum games | a3:A3 Q1; a3:A3 Q2
- **Two-person zero-sum game:** one player's gain = other's loss; payoff matrix from row player A's view.
- **Maximin** (best of row minima) for A; **minimax** (best of column maxima) for B. If equal → **saddle point**, pure strategies, value v = that number. Game is **fair** if v = 0.

@topic Pure and mixed strategies; algebraic method | a3:A3 Q3; a3:A3 Q5
- No saddle point → **mixed strategies** (probabilities).
- **2 × 2 formula:** for [[a, b], [c, d]]: p₁ = (d − c)/(a + d − b − c), q₁ = (d − b)/(a + d − b − c), v = (ad − bc)/(a + d − b − c).
- Larger games: algebraic equations, method of matrices, oddments, or LP.

@topic Graphical method (2 × n or m × 2)
- For A with 2 strategies: plot each of B's column payoffs as a line v = aⱼp + bⱼ(1 − p) for p in [0, 1]; take the **lower envelope**; its **highest point** gives A's optimal p and v; the two lines crossing there give B's strategies (solve 2 × 2).
- *Example:* A = [[2, 2, 3, −2], [4, 3, 2, 6]]: optimum uses B's columns 3 and 4 → A plays (4/9, 5/9), B plays (0, 0, 8/9, 1/9), **v = 22/9**.

@topic Principle of dominance | a3:A3 Q4
- Delete a **row** that is ≤ another row element-wise (A never plays it); delete a **column** that is ≥ another column (B never plays it). A row/column dominated by an average of others can also be removed. Reduce, then solve the smaller game.

@topic Sequencing: n jobs through two machines | a3:A3 Q6; a3:A3 Q7
- **Johnson's rule:** pick the smallest time; if on M1 place the job first, if on M2 place it last; remove and repeat. Then draw the time chart for total elapsed time and idle times.

@topic n jobs through m machines | a3:A3 Q8
- Convert to two fictitious machines G = M1 + … + Mₘ₋₁ and H = M2 + … + Mₘ if **min M1 ≥ max of middle machines** or **min Mₘ ≥ max of middle machines**; then apply Johnson's rule.

@topic Two jobs through m machines - graphical method
- Draw job 1's processing times along the x-axis and job 2's along the y-axis, in their machine orders; shade the rectangles where both jobs would need the same machine.
- Draw a path from the origin to the far corner using horizontal (only job 1 working), vertical (only job 2) and 45° lines (both working), avoiding shaded blocks.
- The best path has the **longest 45° part**; elapsed time = job 1's total time + total vertical (idle-for-job-1) length.
