
<div class="pb"></div>

## OR - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 30-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: PERT/CPM and Dynamic Programming</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. What are the three main phases of a project? <span class="m">2 Marks</span>

1. **Planning** - list activities, estimate times, draw the network.
2. **Scheduling** - find start/finish times, floats and the critical path.
3. **Controlling** - monitor progress and re-schedule when there are delays.

### Q2. What are the characteristics of a good network representing a project? <span class="m">2 Marks</span>

1. One start event and one end event.
2. Each activity is one arrow; no two activities share the same head and tail (use dummies).
3. No loops and no dangling activities.
4. Events numbered so that tail < head.

### Q3. Explain dangling in a project. <span class="m">2 Marks</span>

**Dangling** is an activity that ends at an event with no further activity, when that event is not the project's end. It breaks the single-end-event rule and is fixed by joining that event to the end event with a **dummy activity**.

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="A"]; 2->4[label="B"]; 2->3[label="C"]; 3->4[label="dummy",style=dashed];
end[label="4 = end",shape=plaintext,style="",fixedsize=false];
```

### Q4. What is dynamic programming? <span class="m">2 Marks</span>

**Dynamic programming** (Bellman) solves **multistage decision problems** by splitting them into **stages** with **states** and solving them one stage at a time with a recursive relation, using the **principle of optimality**.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Distinguish between CPM and PERT. <span class="m">6 Marks</span>

| Basis | CPM | PERT |
|---|---|---|
| Model | deterministic | probabilistic |
| Time estimates | one per activity | three: t₀, t<sub>m</sub>, t<sub>p</sub>; t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>)/6 |
| Orientation | activity-oriented | event-oriented |
| Focus | time and cost (crashing) | time; probability of meeting a deadline |
| Suited to | repetitive projects (construction, maintenance) | new, research projects |
| Origin | Du Pont, 1957 | US Navy (Polaris), 1958 |

### Q5 (B). Explain the PERT procedure. <span class="m">6 Marks</span>

1. List the activities and their order; draw the network.
2. Get three times for each activity: optimistic t₀, most likely t<sub>m</sub>, pessimistic t<sub>p</sub>.
3. Expected time **t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>)/6**; variance **σ² = ((t<sub>p</sub> − t₀)/6)²**.
4. Forward and backward passes with t<sub>e</sub>; events with zero slack form the **critical path**; T<sub>E</sub> = its length.
5. Project variance σ<sub>p</sub>² = sum of the variances on the critical path.
6. Probability of finishing by T<sub>s</sub>: **Z = (T<sub>s</sub> − T<sub>E</sub>)/σ<sub>p</sub>**, read from the normal table.

### Q6 (A). Draw the network and determine the critical path: 1-2 (6), 1-3 (5), 2-4 (10), 3-4 (3), 3-5 (4), 4-5 (6), 4-6 (2), 5-6 (9) days. <span class="m">6 Marks</span>

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true]; edge[penwidth=1.2];
1->2[label="6",color="#c53030",penwidth=2.4]; 1->3[label="5"]; 2->4[label="10",color="#c53030",penwidth=2.4]; 3->4[label="3"]; 3->5[label="4"]; 4->5[label="6",color="#c53030",penwidth=2.4]; 4->6[label="2"]; 5->6[label="9",color="#c53030",penwidth=2.4];
```
*Red arrows: critical path 1-2-4-5-6 = 31 days.*

**Forward pass:** E₁ 0, E₂ 6, E₃ 5, E₄ 16, E₅ 22, E₆ 31.
**Backward pass:** L₆ 31, L₅ 22, L₄ 16, L₃ 13, L₂ 6, L₁ 0.

| Activity | t | ES | EF | LS | LF | TF |
|---|---|---|---|---|---|---|
| **1-2** | 6 | 0 | 6 | 0 | 6 | **0** |
| 1-3 | 5 | 0 | 5 | 8 | 13 | 8 |
| **2-4** | 10 | 6 | 16 | 6 | 16 | **0** |
| 3-4 | 3 | 5 | 8 | 13 | 16 | 8 |
| 3-5 | 4 | 5 | 9 | 18 | 22 | 13 |
| **4-5** | 6 | 16 | 22 | 16 | 22 | **0** |
| 4-6 | 2 | 16 | 18 | 29 | 31 | 13 |
| **5-6** | 9 | 22 | 31 | 22 | 31 | **0** |

**Critical path 1-2-4-5-6, duration 31 days.**

### Q6 (B). Calculate ES, EF, LS and LF of each activity and determine the critical path: 1-2 (8), 1-3 (7), 1-5 (12), 2-3 (4), 2-4 (10), 3-4 (3), 3-5 (5), 3-6 (10), 4-6 (7), 5-6 (4) weeks. <span class="m">6 Marks</span>

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="8",color="#c53030",penwidth=2.4]; 1->3[label="7"]; 1->5[label="12"]; 2->3[label="4"]; 2->4[label="10",color="#c53030",penwidth=2.4]; 3->4[label="3"]; 3->5[label="5"]; 3->6[label="10"]; 4->6[label="7",color="#c53030",penwidth=2.4]; 5->6[label="4"];
```
*Red arrows: critical path 1-2-4-6 = 25 weeks.*

**Forward pass:** E₁ 0, E₂ 8, E₃ 12, E₄ 18, E₅ 17, E₆ 25.
**Backward pass:** L₆ 25, L₅ 21, L₄ 18, L₃ 15, L₂ 8, L₁ 0.

| Activity | t | ES | EF | LS | LF | TF |
|---|---|---|---|---|---|---|
| **1-2** | 8 | 0 | 8 | 0 | 8 | **0** |
| 1-3 | 7 | 0 | 7 | 8 | 15 | 8 |
| 1-5 | 12 | 0 | 12 | 9 | 21 | 9 |
| 2-3 | 4 | 8 | 12 | 11 | 15 | 3 |
| **2-4** | 10 | 8 | 18 | 8 | 18 | **0** |
| 3-4 | 3 | 12 | 15 | 15 | 18 | 3 |
| 3-5 | 5 | 12 | 17 | 16 | 21 | 4 |
| 3-6 | 10 | 12 | 22 | 15 | 25 | 3 |
| **4-6** | 7 | 18 | 25 | 18 | 25 | **0** |
| 5-6 | 4 | 17 | 21 | 21 | 25 | 4 |

**Critical path 1-2-4-6, duration 25 weeks.**

### Q7 (A). State the applications of dynamic programming. <span class="m">6 Marks</span>

1. **Production and inventory planning** - how much to produce each period at least cost.
2. **Resource allocation** - dividing money, workers or salesmen among activities.
3. **Shortest route (stage-coach) problems.**
4. **Equipment replacement** - when to replace a machine.
5. **Cargo loading / knapsack** - best load within a weight limit.
6. **Capital budgeting** - choosing projects within a budget.
7. **Reliability** - number of spare units per stage.
8. Solving **linear and non-linear programming** problems.

### Q7 (B). What are the essential characteristics of dynamic programming problems? <span class="m">6 Marks</span>

1. **Stages:** the problem is divided into stages, with a decision at each.
2. **States:** each stage has states describing the system at that point.
3. **Transformation:** the decision at a stage changes the state into a state of the next stage.
4. **Principle of optimality:** given the current state, the best remaining decisions do not depend on earlier decisions.
5. **Recursive relation:** fₙ(s) = opt<sub>x</sub> { rₙ(s, x) + fₙ₊₁(T(s, x)) }.
6. **Solution** proceeds stage by stage (backward or forward) until the whole problem is solved.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Construct the network; compute (a) expected duration, (b) variance of each activity, (c) expected variance of the project length. <span class="m">12 Marks</span>

t<sub>e</sub> = (t₀ + 4t<sub>m</sub> + t<sub>p</sub>)/6; σ² = ((t<sub>p</sub> − t₀)/6)².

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

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="4",color="#c53030",penwidth=2.4]; 2->3[label="2"]; 2->4[label="3",color="#c53030",penwidth=2.4]; 3->5[label="4"]; 4->5[label="3"]; 4->6[label="5",color="#c53030",penwidth=2.4]; 5->7[label="5"]; 6->7[label="7",color="#c53030",penwidth=2.4]; 7->8[label="4",color="#c53030",penwidth=2.4]; 7->9[label="2"]; 8->10[label="6",color="#c53030",penwidth=2.4]; 9->10[label="5"];
```
*Labels are expected times t<sub>e</sub>; red arrows show the critical path.*

**Forward pass (T<sub>E</sub>):** 1: 0, 2: 4, 3: 6, 4: 7, 5: 10, 6: 12, 7: 19, 8: 23, 9: 21, 10: 29.
**Backward pass (T<sub>L</sub>):** 10: 29, 9: 24, 8: 23, 7: 19, 6: 12, 5: 14, 4: 7, 3: 10, 2: 4, 1: 0.

**Critical path 1-2-4-6-7-8-10; expected length T<sub>E</sub> = 29 weeks.**
**Project variance** = 1/9 + 1/9 + 4/9 + 1/9 + 4/9 + 4/9 = **15/9 ≈ 1.67** (σ<sub>p</sub> ≈ 1.29).

### Q8 (B). Project with least time a, greatest time b and most likely time m (days). (i) Draw the network. (ii) Probability of completion in 27 days. <span class="m">12 Marks</span>

| Activity | a | m | b | t<sub>e</sub> | σ² |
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

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true];
1->2[label="7"]; 1->3[label="12.67"]; 1->4[label="14",color="#c53030",penwidth=2.4]; 2->5[label="5"]; 2->6[label="9.33"]; 3->6[label="7"]; 4->7[label="11",color="#c53030",penwidth=2.4]; 5->7[label="4"]; 6->7[label="5"];
```
*Labels are expected times t<sub>e</sub>; red arrows show the critical path.*

| Path | Length |
|---|---|
| 1-2-5-7 | 16 |
| 1-2-6-7 | 21.33 |
| 1-3-6-7 | 24.67 |
| **1-4-7** | **25** |

**Critical path 1-4-7, T<sub>E</sub> = 25 days.**
σ<sub>p</sub>² = 16 + 16 = 32, σ<sub>p</sub> = 5.66.
Z = (27 − 25)/5.66 = 0.35 → P = 0.5 + 0.1368 = **0.6368 ≈ 64%**.

### Q9 (A). Solve by dynamic programming: Maximise Z = 4x₁ + 14x₂ subject to 2x₁ + 7x₂ ≤ 21, 7x₁ + 2x₂ ≤ 21, x₁, x₂ ≥ 0. <span class="m">12 Marks</span>

**Stages:** stage 1 decides x₁, stage 2 decides x₂. **States:** resources left in the two constraints.

**Stage 2:** with resources (B₁, B₂) left, x₂ ≤ min(B₁/7, B₂/2), so f₂ = 14·min(B₁/7, B₂/2).

**Stage 1:** after choosing x₁ (0 ≤ x₁ ≤ 3), resources left are 21 − 2x₁ and 21 − 7x₁:
f₁ = max { 4x₁ + 14·min((21 − 2x₁)/7, (21 − 7x₁)/2) }.

The two terms are equal when x₁ = 7/3.

- 0 ≤ x₁ ≤ 7/3: f = 4x₁ + 2(21 − 2x₁) = **42**
- 7/3 ≤ x₁ ≤ 3: f = 147 − 45x₁ (falls from 42 to 12)

So the maximum is 42; at x₁ = 7/3, x₂ = 7/3.
**Optimum: x₁ = 7/3, x₂ = 7/3, Max Z = 42** (alternative optimum (0, 3) also gives 42).

### Q9 (B). Explain the concept of dynamic programming problem. <span class="m">12 Marks</span>

**Meaning:** dynamic programming (Bellman, 1957) solves a **multistage decision problem** as a series of smaller one-variable problems linked by a recursive relation.

**Terms:**

| Term | Meaning |
|---|---|
| Stage | point where a decision is taken |
| State | condition of the system at a stage |
| Decision | choice made at a stage |
| Return | gain or cost of the decision |
| Policy | set of decisions for all stages |

**Principle of optimality:** whatever the first state and decision, the remaining decisions must be optimal for the state that results.

**Recursive equation (backward):** fₙ(sₙ) = opt<sub>xₙ</sub> { rₙ(sₙ, xₙ) + fₙ₊₁(sₙ₊₁) }, with f<sub>N+1</sub> = 0.

```dot
rankdir=LR; node[shape=box]; s1[label="s₁"];s2[label="s₂"];s3[label="s₃"];d[label="…",shape=plaintext,style=""];sn[label="s(N+1)"];
s1->s2[label="decision x₁\nreturn r₁"]; s2->s3[label="x₂ / r₂"]; s3->d; d->sn[label="x_N / r_N"];
```

**Steps:**

1. Divide the problem into stages and define the states.
2. Write the return and the state transformation for each stage.
3. Write the recursive relation.
4. Solve the last stage for all states, then work back stage by stage.
5. Trace forward to read the optimal decision at each stage.

**Example:** minimise y₁ + y₂ + … + yₙ with y₁y₂…yₙ = b gives fₙ(b) = n·b<sup>1/n</sup>, all yⱼ = b<sup>1/n</sup>.

**Merits:** reduces a big problem to small ones; works for non-linear and integer problems. **Limitation:** computation grows quickly with the number of states (curse of dimensionality).
