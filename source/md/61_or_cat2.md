
<div class="pb"></div>

## OR - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 30-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: PERT/CPM and Dynamic Programming</div>

<div class="fix">The original PDF answered only the Part A questions and Q5 (A) of this paper. All other answers below are new.</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. What are the three main phases of a project? <span class="m">2 Marks</span>

1. **Planning** - define objectives, break the project into activities, estimate times and resources, draw the network.
2. **Scheduling** - compute earliest/latest start and finish times, floats and the critical path; prepare a time chart and resource allocation.
3. **Controlling** - monitor progress against the schedule, update the network, and take corrective action (re-scheduling, crashing) when there are deviations.

### Q2. What are the characteristics of a good network representing a project? <span class="m">2 Marks</span>

1. Only **one initial event and one terminal event**.
2. Each activity is represented by **exactly one arrow**; no two activities have the same head and tail events (use dummies).
3. **No loops (cycles)** - the network flows from left to right.
4. **No dangling** - every event except the last has an outgoing activity and every event except the first has an incoming one.
5. Events numbered so that tail number < head number (Fulkerson's rule); use the minimum number of dummy activities.

### Q3. Explain dangling in a project. <span class="m">2 Marks</span>

**Dangling** occurs when an activity (or event) is **disconnected from the rest of the network** - an activity ends at an event that has no further activities and that is not the project's end event (or an activity starts without a link from the start). This violates the rule of a single end event. It is corrected by joining the dangling event to the final event (or the appropriate successor) by a **dummy activity**.

<pre>
  1 ---A---> 2 ---B---> 4 (end)          1 ---A---> 2 ---B---> 4 (end)
              \                    ==>               \          ^
               C---> 3  (dangling)                    C--> 3 ---: dummy
</pre>

### Q4. What is dynamic programming? <span class="m">2 Marks</span>

**Dynamic programming (DP)** (Richard Bellman) is a mathematical technique for solving **multistage decision problems**: the problem is split into **stages**, each with **states** and **decisions**; the optimal decision at each stage is found recursively using **Bellman's principle of optimality** - whatever the initial state and decision, the remaining decisions must form an optimal policy for the state resulting from the first decision. Stage results are stored and reused.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Distinguish between CPM and PERT. <span class="m">6 Marks</span>

| Basis | CPM (Critical Path Method) | PERT (Programme Evaluation and Review Technique) |
|---|---|---|
| Origin | Du Pont & Remington Rand (1957) for plant maintenance | US Navy, Polaris missile project (1958) |
| Model | **Deterministic** | **Probabilistic** |
| Time estimate | **One** time estimate per activity | **Three** estimates: optimistic t₀, most likely t<sub>m</sub>, pessimistic t<sub>p</sub>; t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>)/6 (β-distribution) |
| Orientation | **Activity-oriented** | **Event-oriented** |
| Emphasis | Time **and cost** - time-cost trade-off (crashing) | Time only; probability of meeting a deadline |
| Uncertainty | Not considered | Handled by variances, normal distribution |
| Suitable for | **Repetitive** projects with known times - construction, maintenance | **Non-repetitive / research & development** projects with uncertain times |
| Critical path | Path with zero total float | Path with zero slack; project duration T<sub>E</sub> with variance σ² |
| Network | Activity-on-arrow, dummies may not be needed often | Event-on-node/arrow, dummies often used |
| Output | Exact schedule, floats | Expected completion time, probability of completion |

### Q5 (B). Explain the PERT procedure. <span class="m">6 Marks</span>

1. **List activities** with their precedence relationships and draw the **network** (events numbered by Fulkerson's rule).
2. For each activity obtain the **three time estimates**: optimistic t₀ (a), most likely t<sub>m</sub> (m), pessimistic t<sub>p</sub> (b).
3. Compute the **expected time** of each activity: **t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>) / 6**.
4. Compute the **variance** of each activity: **σ² = [(t<sub>p</sub> − t₀) / 6]²**.
5. Using t<sub>e</sub>, perform the **forward pass** to obtain earliest event times T<sub>E</sub> and the **backward pass** to obtain latest event times T<sub>L</sub>.
6. Compute **slack** of each event (T<sub>L</sub> − T<sub>E</sub>); the events with zero slack form the **critical path**; expected project length T<sub>E</sub> = length of the critical path.
7. **Project variance** σ<sup>2</sup><sub>p</sub> = sum of variances of the critical activities; σ<sub>p</sub> = √σ<sup>2</sup><sub>p</sub>.
8. **Probability** of completing within scheduled time T<sub>s</sub>: Z = (T<sub>s</sub> − T<sub>E</sub>) / σ<sub>p</sub>; read P(Z) from the **normal table**.
9. Analyse results - if probability is low, re-plan (add resources, re-sequence).

### Q6 (A). Draw the network and determine the critical path: 1-2 (6), 1-3 (5), 2-4 (10), 3-4 (3), 3-5 (4), 4-5 (6), 4-6 (2), 5-6 (9) days. <span class="m">6 Marks</span>

<pre>
            6           10
      +----------> (2) ---------+
      |                         v       6          9
     (1)                       (4) ----------> (5) -------> (6)
      |                         ^ \             ^           ^
      +----------> (3) ---------+  \            |           |
            5        \     3        +-----------+-----2-----+
                      \ 4                       |
                       +------------------------+
   Critical path (bold): 1 -> 2 -> 4 -> 5 -> 6
</pre>

**Forward pass (earliest times E):** E₁ = 0; E₂ = 6; E₃ = 5; E₄ = max(6 + 10, 5 + 3) = **16**; E₅ = max(5 + 4, 16 + 6) = **22**; E₆ = max(16 + 2, 22 + 9) = **31**.
**Backward pass (latest times L):** L₆ = 31; L₅ = 31 − 9 = 22; L₄ = min(22 − 6, 31 − 2) = 16; L₃ = min(16 − 3, 22 − 4) = 13; L₂ = 16 − 10 = 6; L₁ = min(6 − 6, 13 − 5) = 0.

| Activity | Duration | ES | EF | LS | LF | Total float |
|---|---|---|---|---|---|---|
| **1-2** | 6 | 0 | 6 | 0 | 6 | **0** |
| 1-3 | 5 | 0 | 5 | 8 | 13 | 8 |
| **2-4** | 10 | 6 | 16 | 6 | 16 | **0** |
| 3-4 | 3 | 5 | 8 | 13 | 16 | 8 |
| 3-5 | 4 | 5 | 9 | 18 | 22 | 13 |
| **4-5** | 6 | 16 | 22 | 16 | 22 | **0** |
| 4-6 | 2 | 16 | 18 | 29 | 31 | 13 |
| **5-6** | 9 | 22 | 31 | 22 | 31 | **0** |

**Critical path: 1 → 2 → 4 → 5 → 6; project duration = 31 days.**

### Q6 (B). Calculate ES, EF, LS and LF of each activity and determine the critical path: 1-2 (8), 1-3 (7), 1-5 (12), 2-3 (4), 2-4 (10), 3-4 (3), 3-5 (5), 3-6 (10), 4-6 (7), 5-6 (4) weeks. <span class="m">6 Marks</span>

<pre>
              8           10
        +--------> (2) ----------> (4) ------+
        |           |  4            ^         |  7
        |           v               | 3       v
       (1) --7--> (3) --------------+       (6)
        |           |  \ 10 ----------------> ^
        |           | 5                       | 4
        +---12----> (5) ----------------------+
   Critical path: 1 -> 2 -> 4 -> 6
</pre>

**Forward pass:** E₁ = 0; E₂ = 8; E₃ = max(7, 8 + 4) = 12; E₄ = max(8 + 10, 12 + 3) = **18**; E₅ = max(12, 12 + 5) = 17; E₆ = max(18 + 7, 12 + 10, 17 + 4) = **25**.
**Backward pass:** L₆ = 25; L₅ = 25 − 4 = 21; L₄ = 25 − 7 = 18; L₃ = min(18 − 3, 21 − 5, 25 − 10) = 15; L₂ = min(15 − 4, 18 − 10) = 8; L₁ = min(8 − 8, 15 − 7, 21 − 12) = 0.

| Activity | t | ES | EF | LS | LF | Total float | Free float |
|---|---|---|---|---|---|---|---|
| **1-2** | 8 | 0 | 8 | 0 | 8 | **0** | 0 |
| 1-3 | 7 | 0 | 7 | 8 | 15 | 8 | 5 |
| 1-5 | 12 | 0 | 12 | 9 | 21 | 9 | 5 |
| 2-3 | 4 | 8 | 12 | 11 | 15 | 3 | 0 |
| **2-4** | 10 | 8 | 18 | 8 | 18 | **0** | 0 |
| 3-4 | 3 | 12 | 15 | 15 | 18 | 3 | 3 |
| 3-5 | 5 | 12 | 17 | 16 | 21 | 4 | 0 |
| 3-6 | 10 | 12 | 22 | 15 | 25 | 3 | 3 |
| **4-6** | 7 | 18 | 25 | 18 | 25 | **0** | 0 |
| 5-6 | 4 | 17 | 21 | 21 | 25 | 4 | 4 |

(ES = E<sub>i</sub>, EF = ES + t, LF = L<sub>j</sub>, LS = LF − t, TF = LS − ES, FF = E<sub>j</sub> − EF.)
**Critical path: 1 → 2 → 4 → 6; project duration = 25 weeks.**

### Q7 (A). State the applications of dynamic programming. <span class="m">6 Marks</span>

1. **Production planning and inventory control** - how much to produce/order in each period to meet demand at minimum production + holding cost.
2. **Resource allocation** - distributing limited money, workers or machines among activities/regions to maximise return (e.g., salesmen to territories).
3. **Shortest route / stage-coach problem** - minimum-cost path through a multistage network; network routing.
4. **Capital budgeting / investment** - selecting projects under a budget.
5. **Equipment replacement** - when to replace a machine to minimise cost over a planning horizon.
6. **Cargo loading / knapsack problems** - choose items to load to maximise value within weight limit.
7. **Reliability improvement** - how many parallel units at each stage to maximise system reliability under cost constraints.
8. **Linear and non-linear programming problems** (solving LPP by DP).
9. **Employment smoothing / workforce planning**, scheduling, and **optimal control** in engineering.
10. **Computer science** - sequence alignment, matrix-chain multiplication, travelling salesman (small), speech recognition (Viterbi).

### Q7 (B). What are the essential characteristics of dynamic programming problems? <span class="m">6 Marks</span>

1. **Stages:** the problem can be divided into stages, with a **policy decision** required at each stage (e.g., each year, each machine, each city).
2. **States:** each stage has a number of states - the possible conditions of the system at that stage (e.g., stock level, budget left). The state contains all information needed for future decisions.
3. **Decision transforms state:** the decision at a stage transforms the current state into a state of the next stage (state transformation function).
4. **Principle of optimality (Markovian property):** given the current state, the optimal policy for the remaining stages is **independent of the decisions taken in previous stages**.
5. **Recursive relationship:** a recursive equation identifies the optimal policy for stage n given the optimal policy for stage n + 1 (backward) or n − 1 (forward): f<sub>n</sub>(s) = opt<sub>x</sub> { r<sub>n</sub>(s, x) + f<sub>n+1</sub>(T(s, x)) }.
6. **Solution procedure:** start at the last (or first) stage, solve each stage for all states, move stage by stage until the optimal policy for the whole problem is found.
7. The number of stages is finite, and the return function is **separable** (total return is a sum or product of stage returns).

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Construct the network; compute (a) expected duration, (b) variance of each activity, (c) expected variance of the project length. <span class="m">12 Marks</span>

**Formulae:** t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>)/6; σ² = ((t<sub>p</sub> − t₀)/6)².

| Activity | t₀ | t<sub>m</sub> | t<sub>p</sub> | t<sub>e</sub> | σ² |
|---|---|---|---|---|---|
| **1-2** | 3 | 4 | 5 | **4** | 1/9 |
| 2-3 | 1 | 2 | 3 | 2 | 1/9 |
| **2-4** | 2 | 3 | 4 | **3** | 1/9 |
| 3-5 | 3 | 4 | 5 | 4 | 1/9 |
| 4-5 | 1 | 3 | 5 | 3 | 4/9 |
| **4-6** | 3 | 5 | 7 | **5** | 4/9 |
| 5-7 | 4 | 5 | 6 | 5 | 1/9 |
| **6-7** | 6 | 7 | 8 | **7** | 1/9 |
| **7-8** | 2 | 4 | 6 | **4** | 4/9 |
| 7-9 | 1 | 2 | 3 | 2 | 1/9 |
| **8-10** | 4 | 6 | 8 | **6** | 4/9 |
| 9-10 | 3 | 5 | 7 | 5 | 4/9 |

**Network**

<pre>
                 2         4
          +---> (3) -----------> (5) ---+
      4   |                       ^      | 5          4        6
  (1)--->(2)                   3  |      v      +--> (8) -------> (10)
          |   3        3          |     (7) ----+                  ^
          +---> (4) ---------------+     ^       +--> (9) ---------+
                  |          5           |  7       2         5
                  +--------> (6) --------+
</pre>

**Forward pass (T<sub>E</sub>):** 1: 0; 2: 4; 3: 6; 4: 7; 5: max(6 + 4, 7 + 3) = 10; 6: 7 + 5 = 12; 7: max(10 + 5, 12 + 7) = **19**; 8: 23; 9: 21; 10: max(23 + 6, 21 + 5) = **29**.
**Backward pass (T<sub>L</sub>):** 10: 29; 9: 24; 8: 23; 7: min(23 − 4, 24 − 2) = 19; 6: 12; 5: 14; 4: min(14 − 3, 12 − 5) = 7; 3: 10; 2: min(10 − 2, 7 − 3) = 4; 1: 0.

Events with zero slack: 1, 2, 4, 6, 7, 8, 10.
**Critical path: 1 → 2 → 4 → 6 → 7 → 8 → 10; expected project length T<sub>E</sub> = 4 + 3 + 5 + 7 + 4 + 6 = 29 weeks.**

**(c) Variance of project length** = sum of variances on the critical path
= 1/9 + 1/9 + 4/9 + 1/9 + 4/9 + 4/9 = **15/9 = 5/3 ≈ 1.67** (σ<sub>p</sub> ≈ 1.29 weeks).

### Q8 (B). Project with least time a, greatest time b and most likely time m (days). (i) Draw the network. (ii) Probability of completion in 27 days. <span class="m">12 Marks</span>

| Activity | a (least) | m (most likely) | b (greatest) | t<sub>e</sub> = (a + 4m + b)/6 | σ² = ((b − a)/6)² |
|---|---|---|---|---|---|
| 1-2 | 3 | 6 | 15 | 7 | 4 |
| 1-3 | 2 | 15 | 14 | 12.67 | 4 |
| **1-4** | 6 | 12 | 30 | **14** | **16** |
| 2-5 | 2 | 5 | 8 | 5 | 1 |
| 2-6 | 5 | 11 | 7 | 9.33 | 0.11 |
| 3-6 | 3 | 6 | 15 | 7 | 4 |
| **4-7** | 3 | 9 | 27 | **11** | **16** |
| 5-7 | 1 | 4 | 7 | 4 | 1 |
| 6-7 | 2 | 5 | 8 | 5 | 1 |

<div class="small">Note: for 1-3 and 2-6 the given "most likely" value lies outside [a, b] - a misprint in the question. Used as printed; it does not affect the critical path.</div>

**(i) Network**

<pre>
            7            5           4
      +--> (2) -------> (5) -----------------+
      |      \  9.33                          v
      |       +-------> (6) ------5------->  (7)
  (1) |  12.67          ^                    ^
      +--> (3) ----7----+                    |
      |                                      |
      +--> (4) ------------11----------------+
          14
</pre>

**Path lengths**

| Path | Length |
|---|---|
| 1-2-5-7 | 7 + 5 + 4 = 16 |
| 1-2-6-7 | 7 + 9.33 + 5 = 21.33 |
| 1-3-6-7 | 12.67 + 7 + 5 = 24.67 |
| **1-4-7** | **14 + 11 = 25** |

**Critical path: 1 → 4 → 7; T<sub>E</sub> = 25 days.**

**(ii) Probability**

σ<sup>2</sup><sub>p</sub> = 16 + 16 = 32 → σ<sub>p</sub> = √32 = 5.66 days.
Z = (T<sub>s</sub> − T<sub>E</sub>) / σ<sub>p</sub> = (27 − 25) / 5.66 = **0.35**.
From the normal table, P(Z ≤ 0.35) = 0.5 + 0.1368 = **0.6368**.

**Probability of completing the project in 27 days ≈ 63.7%.**

### Q9 (A). Solve by dynamic programming: Maximise Z = 4x₁ + 14x₂ subject to 2x₁ + 7x₂ ≤ 21, 7x₁ + 2x₂ ≤ 21, x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

**Formulation as a 2-stage problem:** stage j decides xⱼ; states = resources remaining in the two constraints, (B₁ⱼ, B₂ⱼ).

**Stage 2 (decide x₂, given remaining resources B₁, B₂):**
f₂(B₁, B₂) = max 14x₂ over 0 ≤ x₂ ≤ min(B₁/7, B₂/2) → x₂* = min(B₁/7, B₂/2), f₂ = 14·min(B₁/7, B₂/2).

**Stage 1 (decide x₁ with B₁ = 21, B₂ = 21):** after choosing x₁, remaining resources are 21 − 2x₁ and 21 − 7x₁ (requires 0 ≤ x₁ ≤ 3).
f₁(21, 21) = max over 0 ≤ x₁ ≤ 3 of { 4x₁ + 14·min( (21 − 2x₁)/7 , (21 − 7x₁)/2 ) }.

**Find which term is smaller:** (21 − 2x₁)/7 = (21 − 7x₁)/2 → 42 − 4x₁ = 147 − 49x₁ → 45x₁ = 105 → **x₁ = 7/3**.

- For 0 ≤ x₁ ≤ 7/3: min = (21 − 2x₁)/7 → f = 4x₁ + 2(21 − 2x₁) = 4x₁ + 42 − 4x₁ = **42** (constant).
- For 7/3 ≤ x₁ ≤ 3: min = (21 − 7x₁)/2 → f = 4x₁ + 7(21 − 7x₁) = 147 − 45x₁, which decreases from 42 (at x₁ = 7/3) to 12.

So the maximum value is **42**, attained for every x₁ in [0, 7/3]. Taking x₁ = 7/3: x₂ = min((21 − 14/3)/7, (21 − 49/3)/2) = min(7/3, 7/3) = **7/3**.

**Optimal solution: x₁ = 7/3, x₂ = 7/3, Max Z = 4(7/3) + 14(7/3) = 126/3 = 42.**
(Alternative optima exist - e.g., x₁ = 0, x₂ = 3 also gives Z = 42 - because the objective is parallel to the constraint 2x₁ + 7x₂ = 21.)

### Q9 (B). Explain the concept of dynamic programming problem. <span class="m">12 Marks</span>

**1. Meaning:** DP (Bellman, 1957) is a technique for **multistage decision processes** in which a sequence of interrelated decisions must be made. Instead of solving one large problem with many variables at once, DP solves a sequence of **smaller problems with one variable each**, linked by a recursive relation.

**2. Basic terms**

| Term | Meaning | Example (shortest route) |
|---|---|---|
| Stage (n) | Point where a decision is made; problem divided into N stages | Each leg of the journey |
| State (sₙ) | Condition of the system at a stage - all information needed for future decisions | City where the traveller is |
| Decision (xₙ) | Choice made at a stage | Which city to go to next |
| Return rₙ(sₙ, xₙ) | Immediate cost/profit of the decision | Distance of that leg |
| Transformation | sₙ₊₁ = T(sₙ, xₙ) - next state | Arrival city |
| Policy | Set of decisions for all stages | Full route |
| Optimal policy | Policy giving the best total return | Shortest route |

**3. Bellman's principle of optimality:** in an optimal policy, no matter what the starting state and the first decision were, the decisions that follow must themselves form an optimal policy for the state produced by that first decision. In short, every tail of an optimal policy is optimal for its own starting state.

**4. Recursive equation (backward):**
f<sub>n</sub>*(s<sub>n</sub>) = opt over x<sub>n</sub> { r<sub>n</sub>(s<sub>n</sub>, x<sub>n</sub>) + f<sub>n+1</sub>*(s<sub>n+1</sub>) }, with f<sub>N+1</sub>* = 0.
(Forward recursion works from stage 1 to N similarly.)

<pre>
   s1 --[x1]--> s2 --[x2]--> s3 ... --[xN]--> s(N+1)
       r1          r2                rN
   Total return = r1 + r2 + ... + rN   (to be optimised)
</pre>

**5. Steps of the DP approach**

1. Identify the decision variables and divide the problem into **stages**.
2. Define the **state variables** at each stage.
3. Write the **return function** for each stage and the **state transformation**.
4. Write the **recursive relationship** (forward or backward).
5. Solve the last stage for all possible states; then move backward stage by stage, using the stored results.
6. Trace forward from the initial state to read the optimal decision at each stage.

**6. Small example - minimise y₁ + y₂ + … + yₙ subject to y₁·y₂·…·yₙ = b (Assignment-2 Q7)**

f<sub>1</sub>(b) = b. f<sub>2</sub>(b) = min over 0 < z ≤ b { z + b/z } → derivative 1 − b/z² = 0 → z = √b → f₂(b) = 2√b. By induction f<sub>n</sub>(b) = n·b<sup>1/n</sup>, with **y₁ = y₂ = … = yₙ = b<sup>1/n</sup>**.

**7. Advantages:** reduces a large problem to a series of small problems; gives optimal solutions for all states (sensitivity information); handles discrete, non-linear and integer problems. **Limitations:** no general algorithm - formulation needs insight; "curse of dimensionality" - computation grows rapidly with the number of state variables.
