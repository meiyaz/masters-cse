@@ 1 2 | What is a feasible solution and an optimal solution of an LPP?
- **Feasible solution:** a set of values of the variables that satisfies **all constraints and non-negativity** conditions.
- **Optimal solution:** a feasible solution that gives the **best (maximum or minimum) value** of the objective function.

@@ 2 2 | What is degeneracy in a transportation problem?
A basic feasible solution is **degenerate** when the number of occupied cells is **less than m + n − 1**. It is resolved by placing a very small quantity **ε** in a suitable independent empty cell so that u and v can be found.

@@ 2 2 | What is the North-West Corner Rule?
**NWCR** starts allocation at the **top-left (north-west) cell**, allocates the maximum possible, then moves right or down when a column or row is satisfied, until all supply and demand are used. It ignores costs.

@@ 2 2 | What is an assignment problem?
An **assignment problem** assigns **n jobs to n persons (one each)** so that the total cost (or time) is minimum. It is a special transportation problem with all supplies and demands equal to 1, solved by the **Hungarian method**.

@@ 3 2 | Define total float.
**Total float** of activity (i, j) is the time by which it can be delayed **without delaying the project**: TF = Lⱼ − Eᵢ − tᵢⱼ = LS − ES. Critical activities have TF = 0.

@@ 4 2 | What is a stage and a state in dynamic programming?
- **Stage:** a point in the problem where a **decision** is made (e.g. each variable or period).
- **State:** the information describing the problem's condition at a stage, needed to make the remaining decisions (e.g. resources left).

@@ 4 2 | Differentiate forward and backward recursion in DP.
- **Backward recursion:** solve from the **last stage to the first**, f_n depends on f_(n−1) of later stages.
- **Forward recursion:** solve from the **first stage to the last**. Both give the same optimum.

@@ 4 2 | What is a recursive equation in DP?
The relation linking the optimum of a stage to the next: **fₙ(sₙ) = opt over xₙ [ rₙ(sₙ, xₙ) + fₙ₋₁(sₙ₋₁) ]**, where rₙ is the stage return and sₙ₋₁ is the state after the decision.

@@ 5 2 | What is a saddle point?
A **saddle point** is a payoff that is both the **minimum of its row and the maximum of its column**, i.e. maximin = minimax. Both players then use **pure strategies**, and that payoff is the value of the game.

@@ 5 2 | Differentiate pure and mixed strategy.
- **Pure strategy:** the player always chooses **one particular** course of action.
- **Mixed strategy:** the player chooses among several courses with fixed **probabilities** (used when there is no saddle point).

@@ 5 2 | What is a two-person zero-sum game?
A game with **two players** where the **gain of one equals the loss of the other**, so the sum of payoffs is zero in every outcome. The payoff matrix shows A's gains.

@@ 5 2 | State Johnson's rule for n jobs on two machines.
1. Find the **smallest processing time** among all jobs on M1 and M2.
2. If it is on **M1**, put that job **as early as possible**; if on **M2**, put it **as late as possible**.
3. Remove the job and repeat (break ties arbitrarily).
This gives the sequence with **minimum total elapsed time**.
