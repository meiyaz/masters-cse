<div class="pb"></div>

## DSA - Semester Exam Question Paper - Max. Marks 100

<div class="paper">M.E./M.Tech Degree Examinations, Jan 2026 · 45125C03 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. What is space complexity? <span class="m">2 Marks</span>

**Space complexity** is the total memory an algorithm needs to finish, as a function of the input size n.
**S(P) = c + S<sub>p</sub>(n)**: a fixed part c (code, simple variables) + a variable part (arrays, recursion stack).
*Example:* recursive sum of n items needs O(n) stack; the loop version needs O(1).

### Q2. Define Lazy binomial heap. <span class="m">2 Marks</span>

A **lazy binomial heap** is a binomial heap that **delays joining its trees**: the root list may hold many trees of the same degree.
Insert and meld only add to the root list, **O(1)**. Trees of equal degree are linked later, during delete-min, **O(log n) amortized**.

### Q3. What is a zig-zig operation in splay trees? <span class="m">2 Marks</span>

The step used when node x and its parent p are **both left children or both right children** (g = grandparent).
Two rotations in the same direction: **first p over g, then x over p**. x moves up two levels.

### Q4. What is job sequencing with deadlines? <span class="m">2 Marks</span>

n jobs are given; job i has a deadline dᵢ and a profit pᵢ, earned only if it finishes by its deadline. Each job takes one unit of time on one machine.
**Aim:** choose and order the jobs that give the **maximum total profit** (greedy: highest profit first).

### Q5. What is the 0/1 knapsack problem? <span class="m">2 Marks</span>

n objects with weights wᵢ and profits pᵢ, and a bag of capacity m. Each object is taken **fully or not at all**.
**Maximise Σ pᵢxᵢ subject to Σ wᵢxᵢ ≤ m, xᵢ ∈ {0, 1}.**

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Briefly explain Backward Substitution method to solve recurrences in detail with an example. <span class="m">6 Marks</span>

**Idea:** start from T(n) and keep replacing the T(…) on the right with its own formula, going back until the base case.

**Steps:**

1. Write the recurrence and the base case.
2. Replace the T term again and again.
3. Find the pattern after k steps.
4. Choose k so that the base case is reached.
5. Add up the terms and give the order.

**Example 1:** T(n) = T(n − 1) + n, T(0) = 0

T(n) = T(n − 1) + n
= T(n − 2) + (n − 1) + n
= T(n − 3) + (n − 2) + (n − 1) + n
After k steps: T(n) = T(n − k) + (n − k + 1) + … + n
Put k = n: T(n) = T(0) + 1 + 2 + … + n = n(n + 1)/2 = **Θ(n²)**

**Example 2 (merge sort):** T(n) = 2T(n/2) + n, T(1) = 1

T(n) = 2[2T(n/4) + n/2] + n = 4T(n/4) + 2n
= 8T(n/8) + 3n
After k steps: T(n) = 2<sup>k</sup> T(n/2<sup>k</sup>) + kn
Put n/2<sup>k</sup> = 1, so k = log₂ n: T(n) = n + n log₂ n = **Θ(n log n)**

**Check:** T(8) = 8 + 8 × 3 = 32, and the recurrence also gives 32 ✔.

### Q6 (B). Briefly explain Recursion Tree Method to solve recurrences with an example. <span class="m">6 Marks</span>

**Idea:** draw the recursive calls as a tree. Each node holds the cost of that call without its sub-calls. Add the costs level by level.

**Steps:**

1. Root = f(n); each node has a children for T(n) = aT(n/b) + f(n).
2. Find the cost of each level.
3. Height = log<sub>b</sub> n.
4. Total = sum of all levels.

**Example:** T(n) = 2T(n/2) + n, T(1) = 1

```dot
rankdir=TB; node[shape=box];
a[label="n"];b1[label="n/2"];b2[label="n/2"];c1[label="n/4"];c2[label="n/4"];c3[label="n/4"];c4[label="n/4"];d1[label="1"];d2[label="1"];d3[label="1"];d4[label="1"];
a->{b1,b2}; b1->{c1,c2}; b2->{c3,c4}; c1->d1[style=dashed,arrowhead=none]; c2->d2[style=dashed,arrowhead=none]; c3->d3[style=dashed,arrowhead=none]; c4->d4[style=dashed,arrowhead=none];
r0[label="→ n",shape=plaintext,style=""];r1[label="→ n",shape=plaintext,style=""];r2[label="→ n",shape=plaintext,style=""];r3[label="→ n leaves × 1 = n",shape=plaintext,style=""];
{rank=same;a;r0} {rank=same;b1;b2;r1} {rank=same;c1;c2;c3;c4;r2} {rank=same;d1;d2;d3;d4;r3}
r0->r1->r2->r3[style=invis];
```

| Level | Nodes | Cost of one node | Level cost |
|---|---|---|---|
| 0 | 1 | n | n |
| 1 | 2 | n/2 | n |
| i | 2<sup>i</sup> | n/2<sup>i</sup> | n |
| log₂ n | n | 1 | n |

There are log₂ n + 1 levels and each costs n:
T(n) = n(log₂ n + 1) = **Θ(n log n)**

**Use:** gives a good guess, which can then be proved by the substitution method.

### Q7 (A). Discuss briefly the Leftist heap with an example. <span class="m">6 Marks</span>

A **leftist heap** is a heap-ordered binary tree that leans to the left, so that **two heaps can be merged in O(log n)**.

**Null path length:** npl(x) = shortest distance from x to a node with a missing child. npl(null) = −1, npl(leaf) = 0.

**Properties:**

1. **Heap order:** parent ≤ children.
2. **Leftist property:** npl(left) ≥ npl(right) at every node.
3. The right path has at most log₂(n + 1) nodes.

**Merge:** compare the roots; merge the larger-root heap with the **right subtree** of the smaller root; swap the children if npl(left) < npl(right).

**Example: merge H1 and H2** (npl is written beside each key)

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.6,fixedsize=true,fontsize=11];
subgraph cluster_0{label="H1";style=rounded;margin=10; a1[label="3 : 1"];a2[label="10 : 0"];a1m[label="",style=invis,width=0.08,height=0.08];a3[label="8 : 0"];a1--a2;a1--a1m[style=invis,weight=20];a1--a3;{rank=same;a2--a1m--a3[style=invis]}}
subgraph cluster_1{label="H2";style=rounded;margin=10; b1[label="6 : 1"];b2[label="12 : 0"];b1m[label="",style=invis,width=0.08,height=0.08];b3[label="7 : 0"];b1--b2;b1--b1m[style=invis,weight=20];b1--b3;{rank=same;b2--b1m--b3[style=invis]}}
subgraph cluster_2{label="Merged leftist heap";style=rounded;margin=10; c1[label="3 : 1",fillcolor="#c6f6d5"];c2[label="6 : 1"];c3[label="12 : 0"];c2m[label="",style=invis,width=0.08,height=0.08];c4[label="7 : 0"];c5[label="8 : 0"];c4m[label="",style=invis,width=0.08,height=0.08];c4r[label="",style=invis,width=0.6,height=0.6];c4--c5;c4--c4m[style=invis,weight=20];c4--c4r[style=invis,weight=1];{rank=same;c5--c4m--c4r[style=invis]}c2--c3;c2--c2m[style=invis,weight=20];c2--c4;{rank=same;c3--c2m--c4[style=invis]}c1m[label="",style=invis,width=0.08,height=0.08];c6[label="10 : 0"];c1--c2;c1--c1m[style=invis,weight=20];c1--c6;{rank=same;c2--c1m--c6[style=invis]}}
}
```

- 3 < 6: merge 8 with H2. 6 < 8: merge 7 and 8 → 8 goes under 7 (moved to the left).
- Back at 3: npl(10) = 0 < npl(6) = 1 → **swap the children**.

**Insert** = merge with a one-node heap. **Delete-min** = remove the root and merge its two subtrees. Both O(log n).

### Q7 (B). Write note on Skew heap. <span class="m">6 Marks</span>

A **skew heap** is a self-adjusting form of the leftist heap. It keeps only the **heap order** (parent ≤ children); no npl is stored and there is no balance rule.

**Merge(h1, h2):**

```
if h1 is empty return h2; if h2 is empty return h1
if h1.key > h2.key: exchange h1 and h2
h1.right = Merge(h1.right, h2)
swap h1.left and h1.right        // always
return h1
```

**Example:** merge 3 (10, 8) and 6 (12, 7).

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="H1";style=rounded;margin=10; a1[label="3"];a2[label="10"];a1m[label="",style=invis,width=0.08,height=0.08];a3[label="8"];a1--a2;a1--a1m[style=invis,weight=20];a1--a3;{rank=same;a2--a1m--a3[style=invis]}}
subgraph cluster_1{label="H2";style=rounded;margin=10; b1[label="6"];b2[label="12"];b1m[label="",style=invis,width=0.08,height=0.08];b3[label="7"];b1--b2;b1--b1m[style=invis,weight=20];b1--b3;{rank=same;b2--b1m--b3[style=invis]}}
subgraph cluster_2{label="After merge";style=rounded;margin=10; c1[label="3",fillcolor="#c6f6d5"];c2[label="6"];c3[label="7"];c4[label="8"];c3m[label="",style=invis,width=0.08,height=0.08];c3r[label="",style=invis,width=0.42,height=0.42];c3--c4;c3--c3m[style=invis,weight=20];c3--c3r[style=invis,weight=1];{rank=same;c4--c3m--c3r[style=invis]}c2m[label="",style=invis,width=0.08,height=0.08];c5[label="12"];c2--c3;c2--c2m[style=invis,weight=20];c2--c5;{rank=same;c3--c2m--c5[style=invis]}c1m[label="",style=invis,width=0.08,height=0.08];c6[label="10"];c1--c2;c1--c1m[style=invis,weight=20];c1--c6;{rank=same;c2--c1m--c6[style=invis]}}
}
```

- 8 goes under 7; swap at 7, swap at 6, swap at 3.

**Operations:** insert = merge with one node; delete-min = remove the root and merge its subtrees.

**Cost:** one operation may take O(n), but any sequence costs **O(log n) amortized** per operation.

**Compared with a leftist heap:** no extra field, shorter code, always swaps; a leftist heap swaps only when npl(left) < npl(right) and gives O(log n) in the worst case.

### Q8 (A). Explain the insertion operation in 2-3-4 trees with an example. <span class="m">6 Marks</span>

**2-3-4 tree:** a node has 1, 2 or 3 keys and so 2, 3 or 4 children; all leaves are on the same level.

**Insertion (top-down, one pass):**

1. Start at the root and go down as in a search.
2. **Split every full node (3 keys) met on the way:** the middle key moves up to the parent, the other two become separate nodes.
3. If the root is full, its middle key becomes a new root and the height grows by 1.
4. Put the new key in the leaf. There is always room.

**Example:** insert 10, 20, 30, 40, 50, 60, 70, 80, 90

```dot
graph{ node[shape=record,style="filled",fillcolor="#e8f4fd",color="#2b6cb0"];
subgraph cluster_a{label="10, 20, 30: root is full";style=rounded; a[label="10 | 20 | 30",fillcolor="#fed7d7"]}
subgraph cluster_b{label="40: split the root, then add 40";style=rounded; b[label="20"];b1[label="10"];b2[label="30 | 40"]; b--{b1;b2}}
subgraph cluster_c{label="50, 60: [30 40 50] splits, 40 goes up";style=rounded; c[label="20 | 40"];c1[label="10"];c2[label="30"];c3[label="50 | 60"]; c--{c1;c2;c3}}
}
```

```dot
graph{ node[shape=record,style="filled",fillcolor="#e8f4fd",color="#2b6cb0"];
subgraph cluster_d{label="70, 80: [50 60 70] splits, 60 goes up";style=rounded; d[label="20 | 40 | 60",fillcolor="#fed7d7"];d1[label="10"];d2[label="30"];d3[label="50"];d4[label="70 | 80"]; d--{d1;d2;d3;d4}}
subgraph cluster_e{label="90: the root is full, so it splits first";style=rounded; e[label="40"];e1[label="20"];e2[label="60"];f1[label="10"];f2[label="30"];f3[label="50"];f4[label="70 | 80 | 90"]; e--{e1;e2}; e1--{f1;f2}; e2--{f3;f4}}
}
```

**Time:** O(log n), as the height is at most log₂(n + 1) and one split is O(1).

### Q8 (B). Explain the insertion operation in B-trees. <span class="m">6 Marks</span>

**B-tree of order m:** a node has at most m children and m − 1 keys; every node except the root has at least ⌈m/2⌉ children; all leaves are on the same level.

**Insertion:**

1. Search for the leaf where the key belongs.
2. Insert the key in sorted order.
3. If the leaf now has m keys, **split** it: the **median key moves up** to the parent, the left and right halves become two nodes.
4. If the parent overflows, split it too. A split of the root makes a new root, so the tree **grows from the top**.

**Example (order 5, at most 4 keys):** insert 1, 7, 6, 2, 11, 4, 8, 13, 10

```dot
graph{ node[shape=record,style="filled",fillcolor="#e8f4fd",color="#2b6cb0"];
subgraph cluster_a{label="1, 7, 6, 2, then 11: 5 keys, overflow";style=rounded; a[label="1 | 2 | 6 | 7 | 11",fillcolor="#fed7d7"]}
subgraph cluster_b{label="Split: median 6 moves up";style=rounded; b[label="6"];b1[label="1 | 2"];b2[label="7 | 11"]; b--{b1;b2}}
subgraph cluster_c{label="4, 8, 13, then 10: [7 8 10 11 13] splits, 10 moves up";style=rounded; c[label="6 | 10"];c1[label="1 | 2 | 4"];c2[label="7 | 8"];c3[label="11 | 13"]; c--{c1;c2;c3}}
}
```

**Time:** O(log<sub>m</sub> n) disk reads, and at most one split per level.
**Use:** database indexes and file systems, as one node fills one disk block.

### Q9 (A). Explain Tree-Vertex Splitting and how it is used to solve large tree problems efficiently. <span class="m">6 Marks</span>

**Problem:** a directed tree carries a signal from the root (power or data network). Edge weight w = loss or delay on that edge. No path may lose more than the **tolerance δ**. Place **boosters** at the **fewest** nodes; a booster (split node) restarts the loss at 0.

**Greedy method - from the leaves to the root:**

- d(leaf) = 0
- d(u) = max over the children v of { d(v) + w(u, v) }
- If **d(u) + w(parent of u, u) > δ**, split u: place a booster and set d(u) = 0.

```
TVS(T):
  d[T] = 0
  for each child v of T: TVS(v); d[T] = max(d[T], d[v] + w(T, v))
  if T is not the root and d[T] + w(parent(T), T) > δ:
     print T; d[T] = 0
```

**Example:** δ = 5

```dot
rankdir=TB; node[shape=circle,width=0.45,fixedsize=true]; edge[arrowsize=0.7];
1[label="1"];2[label="2",fillcolor="#fed7d7"];3[label="3"];4[label="4"];5[label="5"];6[label="6",fillcolor="#fed7d7"];7[label="7"];
1->2[label=" 4"];1->3[label=" 2"];2->4[label=" 2"];2->5[label=" 1"];3->6[label=" 3"];6->7[label=" 3"];
k[label="red = booster",shape=plaintext,style="",fixedsize=false];
```

| Node | d | d + edge to parent | Result |
|---|---|---|---|
| 4, 5, 7 | 0 | 2, 1, 3 | fine |
| 2 | 2 | 2 + 4 = 6 > 5 | **split**, d = 0 |
| 6 | 3 | 3 + 3 = 6 > 5 | **split**, d = 0 |
| 3 | 0 + 3 = 3 | 3 + 2 = 5 | fine |
| 1 | max(4, 5) = 5 | root | fine |

**Boosters at {2, 6}.**

**Why it is efficient for large trees:**

- Each node is visited once: **O(n)**. Trying every subset of nodes would take O(2ⁿ).
- The split nodes cut the big tree into small sub-trees, and each one can be handled separately.

### Q9 (B). Explain the Job Sequencing with Deadlines problem using the Greedy method. <span class="m">6 Marks</span>

**Problem:** n jobs, each needs one unit of time on one machine. Job i earns profit pᵢ only if it finishes by its deadline dᵢ. Choose the jobs with the maximum total profit.

<div class="ref">Write part A of <b>CAT-II Q9 (B)</b>.</div>

**Time slots for the example:**

| Slot | 0 - 1 | 1 - 2 |
|---|---|---|
| Job | J4 (27) | J1 (100) |

**Why the latest free slot?** It keeps the earlier slots free for jobs with a shorter deadline. With union-find the slot search becomes almost O(1), so the total is O(n log n) for sorting.

### Q10 (A). Explain how a multistage graph problem is solved using dynamic programming. <span class="m">6 Marks</span>

**Multistage graph:** a directed graph whose vertices are split into stages V₁ … V<sub>k</sub>. Edges go only from one stage to the next. V₁ has the source s, V<sub>k</sub> has the sink t. **Find the cheapest path from s to t.**

**DP (forward approach):** start at the sink and go back to the source.

- cost(t) = 0
- **cost(j) = min { c(j, l) + cost(l) }** over all edges (j, l)
- d(j) = the l that gives the minimum

**Example:**

```dot
rankdir=LR; node[shape=circle,width=0.45,fixedsize=true]; edge[arrowsize=0.7];
{rank=same;2->3->4[style=invis]} {rank=same;5->6->7[style=invis]}
1->2[label="9"];1->3[label="7",color="#c53030",penwidth=2.2];1->4[label="5"];2->5[label="4"];2->6[label="2"];3->5[label="2",color="#c53030",penwidth=2.2];3->6[label="7"];4->6[label="11"];4->7[label="8"];5->8[label="6",color="#c53030",penwidth=2.2];6->8[label="5"];7->8[label="4"];
```

| Stage | Vertex | cost | d |
|---|---|---|---|
| 3 | 5, 6, 7 | 6, 5, 4 | 8 |
| 2 | 2 | min(4 + 6, 2 + 5) = 7 | 6 |
| 2 | 3 | min(2 + 6, 7 + 5) = 8 | 5 |
| 2 | 4 | min(11 + 5, 8 + 4) = 12 | 7 |
| 1 | 1 | min(9 + 7, 7 + 8, 5 + 12) = **15** | 3 |

**Path: 1 → 3 → 5 → 8, cost 15.**

**Why DP works:** by the principle of optimality, the rest of the best path is also a best path. Each sub-path cost is computed once and stored.
**Time:** Θ(|V| + |E|).

### Q10 (B). Explain the graph coloring problem. <span class="m">6 Marks</span>

**Problem:** colour the vertices of a graph with at most m colours so that **no two adjacent vertices have the same colour**. The smallest such m is the **chromatic number**.

**Backtracking:** x[k] = colour of vertex k. Give each vertex the next colour that no neighbour has. If no colour is left, go back to the previous vertex and change it.

```
mColoring(k):
  repeat
     NextValue(k)                 // next legal colour, 0 if none
     if x[k] == 0 return          // backtrack
     if k == n print x
     else mColoring(k + 1)
```

**Example:** edges 1-2, 1-3, 1-4, 2-3, 3-4 and m = 3

```dot
graph{ layout=neato; node[shape=circle,width=0.55,fixedsize=true];
1[pos="0,1.1!",label="1: R",fillcolor="#fed7d7"];2[pos="1.7,1.1!",label="2: G",fillcolor="#c6f6d5"];3[pos="1.7,0!",label="3: B",fillcolor="#bee3f8"];4[pos="0,0!",label="4: G",fillcolor="#c6f6d5"];
1--2; 2--3; 3--4; 4--1; 1--3;
}
```

| Vertex | Coloured neighbours | Colour |
|---|---|---|
| 1 | - | Red |
| 2 | 1 (Red) | Green |
| 3 | 1 (Red), 2 (Green) | Blue |
| 4 | 1 (Red), 3 (Blue) | Green |

With 2 colours vertex 3 cannot be coloured, so the chromatic number is **3**.

**Time:** O(n·mⁿ) in the worst case.
**Uses:** exam timetables, map colouring, register allocation, radio frequencies.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). Discuss briefly the sequence of steps in designing and analyzing an algorithm. <span class="m">12 Marks</span>

```dot
rankdir=TB; node[width=3.6,height=0.38,fontsize=11]; ranksep=0.2;
a[label="1. Understand the problem"];b[label="2. Decide: machine, exact or approximate,\ndata structure, design technique"];c[label="3. Design the algorithm"];d[label="4. Prove that it is correct"];e[label="5. Analyse time and space"];f[label="6. Code the algorithm"];g[label="7. Test and measure"];
a->b->c->d->e->f->g; e:e->c:e[style=dashed,constraint=false,label="  wrong or too slow:\n  design again",fontsize=11];
```

**1. Understand the problem:** read it fully, work small examples by hand, and fix the input (an *instance*), the output and the special cases.

**2. Decide on:**

- **Machine:** one processor (RAM model, sequential) or many (parallel algorithm).
- **Exact or approximate:** exact when possible; approximate for very hard problems such as travelling salesman.
- **Data structure:** array, list, heap, tree, graph, hash table.
- **Design technique:** divide and conquer, greedy, dynamic programming, backtracking, branch and bound.

**3. Design the algorithm:** write it in words, as a **flowchart** or in **pseudocode** (the usual way).

**4. Prove correctness:** show that it gives the right output for **every** legal input in finite time. Common tools: mathematical induction and loop invariants. One counterexample is enough to prove it wrong.

**5. Analyse the algorithm:**

- **Time efficiency:** how fast it runs. **Space efficiency:** how much extra memory it needs.
- Find the input size n, choose the **basic operation**, count how often it runs (best, worst, average) and write it with O, Ω, Θ.
- Also check **simplicity** and **generality**. If the result is not good enough, go back and redesign.

**6. Code the algorithm:** write the program in a language, with care for efficient loops and correct limits.

**7. Test and measure:** *debugging* removes errors; *profiling* measures the time and memory on sample data, and the result is compared with the analysis.

**Example: greatest common divisor of 60 and 24**

| Step | For this problem |
|---|---|
| Understand | input: two positive integers m, n; output: the largest number that divides both |
| Decide | sequential, exact, simple variables, reduce to a smaller problem |
| Design | Euclid: `while n ≠ 0: r = m mod n; m = n; n = r` and return m |
| Prove | gcd(m, n) = gcd(n, m mod n), and n gets smaller each time, so it stops |
| Analyse | basic operation: mod; O(log n) divisions; O(1) space |
| Code | a 5-line function in C or Java |
| Test | gcd(60, 24) → (24, 12) → (12, 0) → **12** ✔ |

**Conclusion:** the steps are repeated until the algorithm is correct, simple and fast enough.

### Q11 (B). Discuss in detail all the asymptotic notations with examples. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b>.</div>

**All five notations at a glance:**

| Notation | Meaning | Like | Example |
|---|---|---|---|
| O(g) | f grows no faster than g | ≤ | 2n + 3 = O(n) |
| Ω(g) | f grows at least as fast as g | ≥ | 2n + 3 = Ω(n) |
| Θ(g) | f grows at the same rate as g | = | 2n + 3 = Θ(n) |
| o(g) | f grows strictly slower: lim f/g = 0 | < | 2n = o(n²) |
| ω(g) | f grows strictly faster: lim f/g = ∞ | > | n² = ω(n) |

### Q12 (A). Explain the structure and operations of a max heap with examples. <span class="m">12 Marks</span>

**Structure:** a **max heap** is a **complete binary tree** in which every parent is **≥ its children**. The largest key is at the root.

It is stored in an array without pointers. For the node at index i (from 1): **parent = ⌊i/2⌋, left child = 2i, right child = 2i + 1**. Height = ⌊log₂ n⌋.

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
a1[label="50",fillcolor="#c6f6d5"];a2[label="30"];a3[label="10"];a2m[label="",style=invis,width=0.08,height=0.08];a4[label="20"];a2--a3;a2--a2m[style=invis,weight=20];a2--a4;{rank=same;a3--a2m--a4[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a5[label="40"];a6[label="35"];a5m[label="",style=invis,width=0.08,height=0.08];a5r[label="",style=invis,width=0.42,height=0.42];a5--a6;a5--a5m[style=invis,weight=20];a5--a5r[style=invis,weight=1];{rank=same;a6--a5m--a5r[style=invis]}a1--a2;a1--a1m[style=invis,weight=20];a1--a5;{rank=same;a2--a1m--a5[style=invis]}
}
```

| Index | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Key | 50 | 30 | 40 | 10 | 20 | 35 |

**1. Find-max:** return the root. O(1).

**2. Insert (move up):**

1. Put the new key at the next free place (end of the array).
2. While it is larger than its parent, swap them.

*Insert 45:* it goes under 40. 45 > 40 → swap. 45 < 50 → stop.

**3. Delete-max (move down):**

1. Take out the root and move the **last** key to the root.
2. Swap it with its **larger child** until it is ≥ both children.

*Delete 50:* 40 moves to the root. The larger child is 45 → swap. Now 40 ≥ 35 → stop.

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="After inserting 45";style=rounded;margin=10; a1[label="50"];a2[label="30"];a3[label="10"];a2m[label="",style=invis,width=0.08,height=0.08];a4[label="20"];a2--a3;a2--a2m[style=invis,weight=20];a2--a4;{rank=same;a3--a2m--a4[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a5[label="45",fillcolor="#fefcbf"];a6[label="35"];a5m[label="",style=invis,width=0.08,height=0.08];a7[label="40"];a5--a6;a5--a5m[style=invis,weight=20];a5--a7;{rank=same;a6--a5m--a7[style=invis]}a1--a2;a1--a1m[style=invis,weight=20];a1--a5;{rank=same;a2--a1m--a5[style=invis]}}
subgraph cluster_1{label="After deleting the maximum, 50";style=rounded;margin=10; b1[label="45",fillcolor="#fefcbf"];b2[label="30"];b3[label="10"];b2m[label="",style=invis,width=0.08,height=0.08];b4[label="20"];b2--b3;b2--b2m[style=invis,weight=20];b2--b4;{rank=same;b3--b2m--b4[style=invis]}b1m[label="",style=invis,width=0.08,height=0.08];b5[label="40"];b6[label="35"];b5m[label="",style=invis,width=0.08,height=0.08];b5r[label="",style=invis,width=0.42,height=0.42];b5--b6;b5--b5m[style=invis,weight=20];b5--b5r[style=invis,weight=1];{rank=same;b6--b5m--b5r[style=invis]}b1--b2;b1--b1m[style=invis,weight=20];b1--b5;{rank=same;b2--b1m--b5[style=invis]}}
}
```

**4. Build a heap (heapify):** move down every node from ⌊n/2⌋ to 1.

*Keys 10, 20, 15, 30, 40:*

- i = 2: 20 against 30, 40 → swap with 40 → 10, 40, 15, 30, 20
- i = 1: 10 against 40, 15 → swap with 40; then 10 against 30, 20 → swap with 30 → **40, 30, 15, 10, 20**

Building takes only **O(n)**, because most nodes are near the bottom and move very little.

**5. Increase-key:** raise the key, then move it up. O(log n).

```
Insert(x):  n = n + 1; i = n
            while i > 1 and A[i/2] < x: A[i] = A[i/2]; i = i/2
            A[i] = x
DeleteMax(): max = A[1]; x = A[n]; n = n - 1; i = 1
            while 2i <= n:
               j = 2i; if j < n and A[j+1] > A[j]: j = j + 1
               if x >= A[j]: break
               A[i] = A[j]; i = j
            A[i] = x; return max
```

| Operation | Time |
|---|---|
| Find-max | O(1) |
| Insert, delete-max, increase-key | O(log n) |
| Build heap | O(n) |
| Heap sort | O(n log n) |

**Uses:** priority queues, job scheduling, heap sort (build the heap, then delete the maximum n − 1 times), finding the k largest items.

### Q12 (B). Explain Leftist heaps. Discuss null path length, merge operation, insertion, and deletion. <span class="m">12 Marks</span>

A **leftist heap** is a heap-ordered binary tree built for fast **merging**: O(log n), while two array heaps need O(n).

**1. Null path length (npl):** npl(x) = length of the shortest path from x down to a node with fewer than two children.

- npl(null) = −1 and npl(leaf) = 0
- **npl(x) = 1 + min(npl(left), npl(right))**

**Properties:**

1. **Heap order:** key(parent) ≤ key(child), so the minimum is at the root.
2. **Leftist property:** npl(left) ≥ npl(right) at every node, so npl(x) = 1 + npl(right).
3. If the right path has r nodes, the tree has at least 2<sup>r</sup> − 1 nodes. So the right path has at most **log₂(n + 1)** nodes. All the work is done on this short path.

**2. Merge(h1, h2):**

```
if h1 is empty return h2; if h2 is empty return h1
if h1.key > h2.key: exchange h1 and h2
h1.right = Merge(h1.right, h2)
if npl(h1.left) < npl(h1.right): swap h1.left and h1.right
h1.npl = 1 + npl(h1.right)
return h1
```

**Example** (npl is written beside each key):

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.6,fixedsize=true,fontsize=11];
subgraph cluster_0{label="H1";style=rounded;margin=10; a1[label="3 : 1"];a2[label="10 : 0"];a1m[label="",style=invis,width=0.08,height=0.08];a3[label="8 : 0"];a1--a2;a1--a1m[style=invis,weight=20];a1--a3;{rank=same;a2--a1m--a3[style=invis]}}
subgraph cluster_1{label="H2";style=rounded;margin=10; b1[label="6 : 1"];b2[label="12 : 0"];b1m[label="",style=invis,width=0.08,height=0.08];b3[label="7 : 0"];b1--b2;b1--b1m[style=invis,weight=20];b1--b3;{rank=same;b2--b1m--b3[style=invis]}}
subgraph cluster_2{label="Merged";style=rounded;margin=10; c1[label="3 : 1",fillcolor="#c6f6d5"];c2[label="6 : 1"];c3[label="12 : 0"];c2m[label="",style=invis,width=0.08,height=0.08];c4[label="7 : 0"];c5[label="8 : 0"];c4m[label="",style=invis,width=0.08,height=0.08];c4r[label="",style=invis,width=0.6,height=0.6];c4--c5;c4--c4m[style=invis,weight=20];c4--c4r[style=invis,weight=1];{rank=same;c5--c4m--c4r[style=invis]}c2--c3;c2--c2m[style=invis,weight=20];c2--c4;{rank=same;c3--c2m--c4[style=invis]}c1m[label="",style=invis,width=0.08,height=0.08];c6[label="10 : 0"];c1--c2;c1--c1m[style=invis,weight=20];c1--c6;{rank=same;c2--c1m--c6[style=invis]}}
}
```

| Step | Compare | Action |
|---|---|---|
| 1 | 3 < 6 | keep 3; merge its right child 8 with H2 |
| 2 | 6 < 8 | keep 6; merge its right child 7 with 8 |
| 3 | 7 < 8 | 8 becomes the right child of 7; left is empty (−1 < 0) → **swap** |
| 4 | at 6 | npl(12) = 0, npl(7) = 0 → no swap |
| 5 | at 3 | npl(10) = 0 < npl(6) = 1 → **swap** |

**3. Insertion:** make a one-node heap and merge it with the heap.

*Insert 5:* 3 < 5 → merge 5 with the right child 10 → 5 becomes the parent of 10. npl(6) = 1 ≥ npl(5) = 0 → no swap at 3.

**4. Deletion (delete-min):** remove the root and merge its left and right subtrees.

*Delete 3:* merge the heaps with roots 6 and 5. 5 < 6 → 5 is the new root; its right child is the heap of 6. npl(10) = 0 < npl(6) = 1 → swap.

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.6,fixedsize=true,fontsize=11];
subgraph cluster_0{label="After inserting 5";style=rounded;margin=10; a1[label="3 : 1"];a2[label="6 : 1"];a3[label="12 : 0"];a2m[label="",style=invis,width=0.08,height=0.08];a4[label="7 : 0"];a5[label="8 : 0"];a4m[label="",style=invis,width=0.08,height=0.08];a4r[label="",style=invis,width=0.6,height=0.6];a4--a5;a4--a4m[style=invis,weight=20];a4--a4r[style=invis,weight=1];{rank=same;a5--a4m--a4r[style=invis]}a2--a3;a2--a2m[style=invis,weight=20];a2--a4;{rank=same;a3--a2m--a4[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a6[label="5 : 0",fillcolor="#fefcbf"];a7[label="10 : 0"];a6m[label="",style=invis,width=0.08,height=0.08];a6r[label="",style=invis,width=0.6,height=0.6];a6--a7;a6--a6m[style=invis,weight=20];a6--a6r[style=invis,weight=1];{rank=same;a7--a6m--a6r[style=invis]}a1--a2;a1--a1m[style=invis,weight=20];a1--a6;{rank=same;a2--a1m--a6[style=invis]}}
subgraph cluster_1{label="After delete-min (3 removed)";style=rounded;margin=10; b1[label="5 : 1",fillcolor="#c6f6d5"];b2[label="6 : 1"];b3[label="12 : 0"];b2m[label="",style=invis,width=0.08,height=0.08];b4[label="7 : 0"];b5[label="8 : 0"];b4m[label="",style=invis,width=0.08,height=0.08];b4r[label="",style=invis,width=0.6,height=0.6];b4--b5;b4--b4m[style=invis,weight=20];b4--b4r[style=invis,weight=1];{rank=same;b5--b4m--b4r[style=invis]}b2--b3;b2--b2m[style=invis,weight=20];b2--b4;{rank=same;b3--b2m--b4[style=invis]}b1m[label="",style=invis,width=0.08,height=0.08];b6[label="10 : 0"];b1--b2;b1--b1m[style=invis,weight=20];b1--b6;{rank=same;b2--b1m--b6[style=invis]}}
}
```

*To delete any other node:* cut out its subtree, merge the node's two children, attach the result in its place, and correct the npl values going up.

| Operation | Time |
|---|---|
| Find-min | O(1) |
| Merge, insert, delete-min | O(log n) |
| Build from n keys | O(n) |

**Uses:** mergeable priority queues, for example joining the job queues of two servers.

### Q13 (A). Describe the various operations that can be performed on a Binary Search Tree with example for each operation. <span class="m">12 Marks</span>

**BST:** a binary tree in which every key in the left subtree is smaller and every key in the right subtree is larger than the node. All operations below take **O(h)**, where h is the height.

**Example tree:**

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
a1[label="50"];a2[label="30"];a3[label="20"];a2m[label="",style=invis,width=0.08,height=0.08];a4[label="40"];a2--a3;a2--a2m[style=invis,weight=20];a2--a4;{rank=same;a3--a2m--a4[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a5[label="70"];a6[label="60"];a5m[label="",style=invis,width=0.08,height=0.08];a7[label="80"];a5--a6;a5--a5m[style=invis,weight=20];a5--a7;{rank=same;a6--a5m--a7[style=invis]}a1--a2;a1--a1m[style=invis,weight=20];a1--a5;{rank=same;a2--a1m--a5[style=invis]}
}
```

**1. Search:** compare with the root; go left if smaller, right if larger, stop when it is found or the link is empty.
*Search 60:* 60 > 50 → right; 60 < 70 → left; **found** (3 comparisons).

```
Search(t, x): while t ≠ null and t.key ≠ x: t = (x < t.key) ? t.left : t.right
              return t
```

**2. Find minimum and maximum:** go left (or right) as far as possible.
*Minimum:* 50 → 30 → **20**. *Maximum:* 50 → 70 → **80**.

**3. Insert:** search for the key and attach a new node where the search ends.
*Insert 65:* 50 → 70 → 60 → right child of **60**.

**4. Traversal:** visit every node, O(n).

| Traversal | Order | Result |
|---|---|---|
| Inorder | left, root, right | 20 30 40 50 60 70 80 (sorted) |
| Preorder | root, left, right | 50 30 20 40 70 60 80 |
| Postorder | left, right, root | 20 40 30 60 80 70 50 |

**5. Successor and predecessor:** successor = smallest key in the right subtree (or the nearest ancestor from which we went left).
*Successor of 50* = **60**; *predecessor of 50* = **40**.

**6. Delete:** three cases. Continue with the tree after inserting 65.

| Case | What to do | Example |
|---|---|---|
| Leaf | just remove it | delete **20** |
| One child | link the child to the parent | delete **60** → 65 takes its place |
| Two children | copy the inorder successor into the node, then delete the successor | delete **50** → 65 becomes the root |

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="After inserting 65";style=rounded;margin=10; a1[label="50"];a2[label="30"];a3[label="20"];a2m[label="",style=invis,width=0.08,height=0.08];a4[label="40"];a2--a3;a2--a2m[style=invis,weight=20];a2--a4;{rank=same;a3--a2m--a4[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a5[label="70"];a6[label="60"];a6l[label="",style=invis,width=0.42,height=0.42];a6m[label="",style=invis,width=0.08,height=0.08];a7[label="65",fillcolor="#c6f6d5"];a6--a6l[style=invis,weight=1];a6--a6m[style=invis,weight=20];a6--a7;{rank=same;a6l--a6m--a7[style=invis]}a5m[label="",style=invis,width=0.08,height=0.08];a8[label="80"];a5--a6;a5--a5m[style=invis,weight=20];a5--a8;{rank=same;a6--a5m--a8[style=invis]}a1--a2;a1--a1m[style=invis,weight=20];a1--a5;{rank=same;a2--a1m--a5[style=invis]}}
subgraph cluster_1{label="Delete 20 (leaf)";style=rounded;margin=10; b1[label="50"];b2[label="30"];b2l[label="",style=invis,width=0.42,height=0.42];b2m[label="",style=invis,width=0.08,height=0.08];b3[label="40"];b2--b2l[style=invis,weight=1];b2--b2m[style=invis,weight=20];b2--b3;{rank=same;b2l--b2m--b3[style=invis]}b1m[label="",style=invis,width=0.08,height=0.08];b4[label="70"];b5[label="60"];b5l[label="",style=invis,width=0.42,height=0.42];b5m[label="",style=invis,width=0.08,height=0.08];b6[label="65"];b5--b5l[style=invis,weight=1];b5--b5m[style=invis,weight=20];b5--b6;{rank=same;b5l--b5m--b6[style=invis]}b4m[label="",style=invis,width=0.08,height=0.08];b7[label="80"];b4--b5;b4--b4m[style=invis,weight=20];b4--b7;{rank=same;b5--b4m--b7[style=invis]}b1--b2;b1--b1m[style=invis,weight=20];b1--b4;{rank=same;b2--b1m--b4[style=invis]}}
}
```

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="Delete 60 (one child)";style=rounded;margin=10; a1[label="50"];a2[label="30"];a2l[label="",style=invis,width=0.42,height=0.42];a2m[label="",style=invis,width=0.08,height=0.08];a3[label="40"];a2--a2l[style=invis,weight=1];a2--a2m[style=invis,weight=20];a2--a3;{rank=same;a2l--a2m--a3[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a4[label="70"];a5[label="65",fillcolor="#fefcbf"];a4m[label="",style=invis,width=0.08,height=0.08];a6[label="80"];a4--a5;a4--a4m[style=invis,weight=20];a4--a6;{rank=same;a5--a4m--a6[style=invis]}a1--a2;a1--a1m[style=invis,weight=20];a1--a4;{rank=same;a2--a1m--a4[style=invis]}}
subgraph cluster_1{label="Delete 50 (two children)";style=rounded;margin=10; b1[label="65",fillcolor="#fefcbf"];b2[label="30"];b2l[label="",style=invis,width=0.42,height=0.42];b2m[label="",style=invis,width=0.08,height=0.08];b3[label="40"];b2--b2l[style=invis,weight=1];b2--b2m[style=invis,weight=20];b2--b3;{rank=same;b2l--b2m--b3[style=invis]}b1m[label="",style=invis,width=0.08,height=0.08];b4[label="70"];b4l[label="",style=invis,width=0.42,height=0.42];b4m[label="",style=invis,width=0.08,height=0.08];b5[label="80"];b4--b4l[style=invis,weight=1];b4--b4m[style=invis,weight=20];b4--b5;{rank=same;b4l--b4m--b5[style=invis]}b1--b2;b1--b1m[style=invis,weight=20];b1--b4;{rank=same;b2--b1m--b4[style=invis]}}
}
```

**Time:**

| | Search, insert, delete |
|---|---|
| Average (random keys) | O(log n) |
| Worst (keys come in sorted order, the tree is a chain) | O(n) |

Balanced trees (AVL, red-black) keep the height at O(log n) always.

### Q13 (B). Describe the different rotations defined for AVL tree. <span class="m">12 Marks</span>

**AVL tree:** a BST in which, at every node, the **balance factor BF = height(left) − height(right) is −1, 0 or +1**.
After an insertion or deletion a node may get BF = +2 or −2. A **rotation** brings it back in O(1) and keeps the BST order.

Let z be the **lowest** node with |BF| = 2, y its taller child and x the taller child of y.

| Case | Shape | BF of z, y | Rotation |
|---|---|---|---|
| **LL** | left of left | +2, +1 | single right at z |
| **RR** | right of right | −2, −1 | single left at z |
| **LR** | right of left | +2, −1 | left at y, then right at z |
| **RL** | left of right | −2, +1 | right at y, then left at z |

**1. LL rotation (single right).** *Insert 30, 20, 10.*

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="30 has BF = +2";style=rounded;margin=10; a1[label="30",fillcolor="#fed7d7"];a2[label="20"];a3[label="10"];a2m[label="",style=invis,width=0.08,height=0.08];a2r[label="",style=invis,width=0.42,height=0.42];a2--a3;a2--a2m[style=invis,weight=20];a2--a2r[style=invis,weight=1];{rank=same;a3--a2m--a2r[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a1r[label="",style=invis,width=0.42,height=0.42];a1--a2;a1--a1m[style=invis,weight=20];a1--a1r[style=invis,weight=1];{rank=same;a2--a1m--a1r[style=invis]}}
subgraph cluster_1{label="Right rotation at 30";style=rounded;margin=10; b1[label="20",fillcolor="#c6f6d5"];b2[label="10"];b1m[label="",style=invis,width=0.08,height=0.08];b3[label="30"];b1--b2;b1--b1m[style=invis,weight=20];b1--b3;{rank=same;b2--b1m--b3[style=invis]}}
}
```

**2. RR rotation (single left).** *Insert 10, 20, 30.*

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="10 has BF = -2";style=rounded;margin=10; a1[label="10",fillcolor="#fed7d7"];a1l[label="",style=invis,width=0.42,height=0.42];a1m[label="",style=invis,width=0.08,height=0.08];a2[label="20"];a2l[label="",style=invis,width=0.42,height=0.42];a2m[label="",style=invis,width=0.08,height=0.08];a3[label="30"];a2--a2l[style=invis,weight=1];a2--a2m[style=invis,weight=20];a2--a3;{rank=same;a2l--a2m--a3[style=invis]}a1--a1l[style=invis,weight=1];a1--a1m[style=invis,weight=20];a1--a2;{rank=same;a1l--a1m--a2[style=invis]}}
subgraph cluster_1{label="Left rotation at 10";style=rounded;margin=10; b1[label="20",fillcolor="#c6f6d5"];b2[label="10"];b1m[label="",style=invis,width=0.08,height=0.08];b3[label="30"];b1--b2;b1--b1m[style=invis,weight=20];b1--b3;{rank=same;b2--b1m--b3[style=invis]}}
}
```

**3. LR rotation (double).** *Insert 30, 10, 20.*

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="30 has BF = +2, 10 has BF = -1";style=rounded;margin=10; a1[label="30",fillcolor="#fed7d7"];a2[label="10"];a2l[label="",style=invis,width=0.42,height=0.42];a2m[label="",style=invis,width=0.08,height=0.08];a3[label="20"];a2--a2l[style=invis,weight=1];a2--a2m[style=invis,weight=20];a2--a3;{rank=same;a2l--a2m--a3[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a1r[label="",style=invis,width=0.42,height=0.42];a1--a2;a1--a1m[style=invis,weight=20];a1--a1r[style=invis,weight=1];{rank=same;a2--a1m--a1r[style=invis]}}
subgraph cluster_1{label="Step 1: left at 10";style=rounded;margin=10; b1[label="30",fillcolor="#fed7d7"];b2[label="20"];b3[label="10"];b2m[label="",style=invis,width=0.08,height=0.08];b2r[label="",style=invis,width=0.42,height=0.42];b2--b3;b2--b2m[style=invis,weight=20];b2--b2r[style=invis,weight=1];{rank=same;b3--b2m--b2r[style=invis]}b1m[label="",style=invis,width=0.08,height=0.08];b1r[label="",style=invis,width=0.42,height=0.42];b1--b2;b1--b1m[style=invis,weight=20];b1--b1r[style=invis,weight=1];{rank=same;b2--b1m--b1r[style=invis]}}
subgraph cluster_2{label="Step 2: right at 30";style=rounded;margin=10; c1[label="20",fillcolor="#c6f6d5"];c2[label="10"];c1m[label="",style=invis,width=0.08,height=0.08];c3[label="30"];c1--c2;c1--c1m[style=invis,weight=20];c1--c3;{rank=same;c2--c1m--c3[style=invis]}}
}
```

**4. RL rotation (double).** *Insert 10, 30, 20.*

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="10 has BF = -2, 30 has BF = +1";style=rounded;margin=10; a1[label="10",fillcolor="#fed7d7"];a1l[label="",style=invis,width=0.42,height=0.42];a1m[label="",style=invis,width=0.08,height=0.08];a2[label="30"];a3[label="20"];a2m[label="",style=invis,width=0.08,height=0.08];a2r[label="",style=invis,width=0.42,height=0.42];a2--a3;a2--a2m[style=invis,weight=20];a2--a2r[style=invis,weight=1];{rank=same;a3--a2m--a2r[style=invis]}a1--a1l[style=invis,weight=1];a1--a1m[style=invis,weight=20];a1--a2;{rank=same;a1l--a1m--a2[style=invis]}}
subgraph cluster_1{label="Step 1: right at 30";style=rounded;margin=10; b1[label="10",fillcolor="#fed7d7"];b1l[label="",style=invis,width=0.42,height=0.42];b1m[label="",style=invis,width=0.08,height=0.08];b2[label="20"];b2l[label="",style=invis,width=0.42,height=0.42];b2m[label="",style=invis,width=0.08,height=0.08];b3[label="30"];b2--b2l[style=invis,weight=1];b2--b2m[style=invis,weight=20];b2--b3;{rank=same;b2l--b2m--b3[style=invis]}b1--b1l[style=invis,weight=1];b1--b1m[style=invis,weight=20];b1--b2;{rank=same;b1l--b1m--b2[style=invis]}}
subgraph cluster_2{label="Step 2: left at 10";style=rounded;margin=10; c1[label="20",fillcolor="#c6f6d5"];c2[label="10"];c1m[label="",style=invis,width=0.08,height=0.08];c3[label="30"];c1--c2;c1--c1m[style=invis,weight=20];c1--c3;{rank=same;c2--c1m--c3[style=invis]}}
}
```

**With subtrees (LL):** y moves up and z becomes its right child. The middle subtree B changes parent from y to z.

```dot
graph{ nodesep=0.12;ranksep=0.22; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
subgraph cluster_0{label="Before";style=rounded;margin=10; a1[label="z",fillcolor="#fed7d7"];a2[label="y"];a3[label="A",shape=triangle];a2m[label="",style=invis,width=0.08,height=0.08];a4[label="B",shape=triangle,fillcolor="#fefcbf"];a2--a3;a2--a2m[style=invis,weight=20];a2--a4;{rank=same;a3--a2m--a4[style=invis]}a1m[label="",style=invis,width=0.08,height=0.08];a5[label="C",shape=triangle];a1--a2;a1--a1m[style=invis,weight=20];a1--a5;{rank=same;a2--a1m--a5[style=invis]}}
subgraph cluster_1{label="After the right rotation at z";style=rounded;margin=10; b1[label="y",fillcolor="#c6f6d5"];b2[label="A",shape=triangle];b1m[label="",style=invis,width=0.08,height=0.08];b3[label="z"];b4[label="B",shape=triangle,fillcolor="#fefcbf"];b3m[label="",style=invis,width=0.08,height=0.08];b5[label="C",shape=triangle];b3--b4;b3--b3m[style=invis,weight=20];b3--b5;{rank=same;b4--b3m--b5[style=invis]}b1--b2;b1--b1m[style=invis,weight=20];b1--b3;{rank=same;b2--b1m--b3[style=invis]}}
}
```

Order before and after: A < y < B < z < C, so it is still a BST.

```
RotateRight(z): y = z.left;  z.left = y.right;  y.right = z
                update height(z), then height(y); return y
RotateLeft(z):  y = z.right; z.right = y.left;  y.left = z
                update height(z), then height(y); return y
LR: z.left = RotateLeft(z.left);    return RotateRight(z)
RL: z.right = RotateRight(z.right); return RotateLeft(z)
```

**How many rotations?** An insertion needs at most one single or double rotation. A deletion may need one at every level, O(log n).
**Result:** the height stays below 1.44 log₂ n, so search, insert and delete are always O(log n).

### Q14 (A). Explain Quick sort with an example. <span class="m">12 Marks</span>

**Quick sort** (C.A.R. Hoare) uses **divide and conquer**:

- **Divide:** choose a pivot and put the smaller keys on its left and the larger keys on its right.
- **Conquer:** sort the two parts in the same way.
- **Combine:** nothing to do; the array is sorted in place.

```
QUICKSORT(A, p, r)
  if p < r
     q = PARTITION(A, p, r)
     QUICKSORT(A, p, q-1)
     QUICKSORT(A, q+1, r)

PARTITION(A, p, r)
  x = A[r]; i = p - 1                  // last key is the pivot
  for j = p to r-1
     if A[j] <= x: i = i + 1; swap A[i], A[j]
  swap A[i+1], A[r]
  return i + 1
```

**Example:** sort 2, 8, 7, 1, 3, 5, 6, 4. First partition, pivot = **4**:

| j | A[j] ≤ 4? | Action | Array |
|---|---|---|---|
| 1 | 2, yes | i = 1 | 2 8 7 1 3 5 6 4 |
| 2, 3 | 8, 7, no | - | 2 8 7 1 3 5 6 4 |
| 4 | 1, yes | i = 2, swap 8 and 1 | 2 1 7 8 3 5 6 4 |
| 5 | 3, yes | i = 3, swap 7 and 3 | 2 1 3 8 7 5 6 4 |
| 6, 7 | 5, 6, no | - | 2 1 3 8 7 5 6 4 |
| end | - | swap 8 and the pivot 4 | **2 1 3 [4] 7 5 6 8** |

**All the calls:**

```dot
rankdir=TB; node[shape=box]; edge[arrowsize=0.7];
a[label="2 8 7 1 3 5 6 [4]"];b[label="2 1 [3]"];c[label="7 5 6 [8]"];d[label="2 [1]"];e[label="7 5 [6]"];f[label="2"];g[label="5"];h[label="7"];s[label="Sorted: 1 2 3 4 5 6 7 8",fillcolor="#c6f6d5"];
a->{b;c}; b->d; c->e; d->f; e->{g;h}; f->s[style=invis]; g->s[style=invis]; h->s[style=invis];
k[label="[ ] = pivot",shape=plaintext,style=""];{rank=same;a;k}
```

**Analysis:** PARTITION compares the pivot with every other key, so it costs Θ(n).

| Case | When | Recurrence | Time |
|---|---|---|---|
| Best | pivot is always the middle key | T(n) = 2T(n/2) + n | **Θ(n log n)** |
| Worst | pivot is always the smallest or largest (sorted input) | T(n) = T(n − 1) + n | **Θ(n²)** |
| Average | random order | see below | **Θ(n log n)** |

**Average case:** every pivot position is equally likely, so

T(n) = (n − 1) + (2/n) Σ T(i), for i = 0 to n − 1

Multiply by n and subtract the same formula for n − 1:

T(n)/(n + 1) = T(n − 1)/n + 2(n − 1)/(n(n + 1))

Adding these up gives T(n) ≈ 2n ln n ≈ **1.39 n log₂ n** comparisons.

**Space:** O(log n) stack on average, O(n) in the worst case.

**Improvements:** random pivot or median of three; insertion sort for small parts; sort the smaller part first to keep the stack small.

**Merits:** in place, very fast in practice, good use of the cache. **Demerits:** not stable, Θ(n²) in the worst case.

### Q14 (B). Describe the divide-and-conquer technique for solving the Convex Hull using the Merge Hull method. <span class="m">12 Marks</span>

**Convex hull:** the smallest convex polygon that contains all the given points, like a rubber band stretched around nails.

**Merge hull (Preparata and Hong):**

1. **Sort** the points by x (once).
2. **Divide** them into a left half L and a right half R.
3. **Conquer:** find Hull(L) and Hull(R) recursively. For 3 points or fewer, the hull is the segment or triangle itself.
4. **Merge:** find the **upper tangent** and the **lower tangent** of the two hulls. Join the hulls by these two lines and drop the points between them.

**Finding the upper tangent:**

```
a = rightmost point of Hull(L); b = leftmost point of Hull(R)
repeat
   while the next point of Hull(L) lies above line ab: a = that point
   while the next point of Hull(R) lies above line ab: b = that point
until neither a nor b moves
```

The lower tangent is found in the same way with "below".

**Above or below?** Use the cross product for points p, q, r:
(q<sub>x</sub> − p<sub>x</sub>)(r<sub>y</sub> − p<sub>y</sub>) − (q<sub>y</sub> − p<sub>y</sub>)(r<sub>x</sub> − p<sub>x</sub>)
**> 0:** r is to the left of pq (above, when q is on the right); **< 0:** to the right (below); **= 0:** on the line.

**Example:** (1, 3), (2, 5), (3, 1), (4, 4), (6, 2), (7, 5), (8, 1), (9, 3)

- L = (1, 3), (2, 5), (3, 1), (4, 4) and R = (6, 2), (7, 5), (8, 1), (9, 3)

```plot
L=np.array([[1,3],[3,1],[4,4],[2,5],[1,3]]);R=np.array([[6,2],[8,1],[9,3],[7,5],[6,2]])
ax.fill(L[:,0],L[:,1],alpha=.15);ax.plot(L[:,0],L[:,1],'o-');ax.fill(R[:,0],R[:,1],alpha=.15);ax.plot(R[:,0],R[:,1],'o-')
ax.plot([2,7],[5,5],'r--');ax.plot([3,8],[1,1],'r--')
ax.text(4.5,5.15,'upper tangent',color='r',ha='center',fontsize=9);ax.text(5.5,0.55,'lower tangent',color='r',ha='center',fontsize=9);ax.text(2.1,3,'Hull(L)');ax.text(7.1,3,'Hull(R)')
for x,y,dx,dy in [(1,3,-.75,0),(2,5,-.35,.2),(3,1,-.35,-.45),(4,4,.1,.1),(6,2,-.75,.05),(7,5,-.1,.2),(8,1,-.1,-.45),(9,3,.1,0)]: ax.text(x+dx,y+dy,f'({x}, {y})',fontsize=8)
ax.set_xlim(0,10);ax.set_ylim(0.3,5.7);ax.set_xticks([]);ax.set_yticks([]);ax.spines['left'].set_visible(False);ax.spines['bottom'].set_visible(False)
```

| Tangent | Start | Moves | Result |
|---|---|---|---|
| Upper | (4, 4) - (6, 2) | b → (7, 5), then a → (2, 5) | **(2, 5) - (7, 5)** |
| Lower | (4, 4) - (6, 2) | a → (3, 1), then b → (8, 1) | **(3, 1) - (8, 1)** |

Points (4, 4) and (6, 2) lie between the tangents and are dropped.

**Final hull:** (1, 3), (3, 1), (8, 1), (9, 3), (7, 5), (2, 5).

```dot
rankdir=LR; a[label="Sort by x\nO(n log n)"];b[label="Split into\nL and R"];c[label="Hull(L), Hull(R)\nrecursively"];d[label="Find the two\ntangents"];e[label="Join, drop the\npoints between"]; a->b->c->d->e;
```

**Time:**

- Sorting once: O(n log n).
- In a merge each pointer only moves forward along its hull, so the merge is O(n).
- T(n) = 2T(n/2) + O(n) = **O(n log n)**. This is the best possible in general, because sorting can be reduced to the convex hull problem.

**Uses:** collision detection, image processing, map boundaries, robot path planning.

### Q15 (A). Explain the 8-Queens problem and write the backtracking approach used to find a solution. <span class="m">12 Marks</span>

**Problem:** place 8 queens on an 8 × 8 chessboard so that no two attack each other: **no two in the same row, column or diagonal**.

**Representation:** put one queen in each row. x[i] = column of the queen in row i, so a solution is (x₁, x₂, …, x₈).

**Constraints** for rows i and j:

- Different columns: x[i] ≠ x[j]
- Different diagonals: |x[i] − x[j]| ≠ |i − j|

**Backtracking:** place the queens row by row. If a row has no safe column, go back to the previous row and move that queen to its next safe column.

```
Place(k, i)                       // can the queen of row k stand in column i?
  for j = 1 to k-1
     if x[j] == i or |x[j] - i| == |j - k| return false
  return true

NQueens(k, n)
  for i = 1 to n
     if Place(k, i)
        x[k] = i
        if k == n print x[1..n]
        else NQueens(k+1, n)
```

Call **NQueens(1, 8)**.

**How it works, shown with 4 queens:**

```dot
rankdir=TB; node[shape=box,fontsize=11]; edge[arrowsize=0.6]; nodesep=0.25;
r[label="start"];a[label="x1 = 1"];b[label="x1 = 2"];a3[label="x2 = 3"];a4[label="x2 = 4"];a42[label="x3 = 2"];b4[label="x2 = 4"];b41[label="x3 = 1"];b413[label="x4 = 3",fillcolor="#c6f6d5"];
d1[label="no place in row 3:\ngo back",shape=plaintext,style="",fontcolor="#c53030"];d2[label="no place in row 4:\ngo back",shape=plaintext,style="",fontcolor="#c53030"];ok[label="solution (2, 4, 1, 3)",shape=plaintext,style="",fontcolor="#22543d"];
r->a;r->b;a->a3;a->a4;a4->a42;b->b4;b4->b41;b41->b413;a3->d1[style=dashed];a42->d2[style=dashed];b413->ok[style=dashed];
```

1. Queen 1 in column 1, queen 2 in column 3 → row 3 has no safe place → back.
2. Queen 2 in column 4, queen 3 in column 2 → row 4 has no safe place → back to row 1.
3. Queen 1 in column 2, queen 2 in 4, queen 3 in 1, queen 4 in 3 → **solution (2, 4, 1, 3)**.

**One solution for 8 queens: (4, 6, 8, 2, 7, 1, 3, 5)**

```plot
q=[4,6,8,2,7,1,3,5]
for r in range(8):
    for c in range(8): ax.add_patch(plt.Rectangle((c,7-r),1,1,color='#e2e8f0' if (r+c)%2 else 'white'))
for r,c in enumerate(q): ax.text(c-0.5,7-r+0.5,'♛',ha='center',va='center',fontsize=18,color='#2b6cb0')
ax.set_xlim(0,8);ax.set_ylim(0,8);ax.set_xticks([i+0.5 for i in range(8)]);ax.set_xticklabels(range(1,9));ax.set_yticks([i+0.5 for i in range(8)]);ax.set_yticklabels(range(8,0,-1));ax.set_aspect('equal');ax.set_title('Solution (4, 6, 8, 2, 7, 1, 3, 5)',fontsize=10)
```

**Check of rows 1 and 4:** x₁ = 4, x₄ = 2 → columns differ; |4 − 2| = 2 and |1 − 4| = 3 → not on a diagonal ✔.

**Why backtracking is good:**

| Method | Boards to look at |
|---|---|
| Any 8 of the 64 squares | 4 426 165 368 |
| One queen per row | 8⁸ = 16 777 216 |
| One per row and column | 8! = 40 320 |
| **Backtracking** | **2057 nodes** of the state-space tree |

There are **92 solutions** (12 if rotations and reflections are counted once). The worst-case time is O(n!).

### Q15 (B). Explain knapsack problem using backtracking. <span class="m">12 Marks</span>

**Problem:** n objects with weight wᵢ and profit pᵢ, and a bag of capacity m. Take each object fully (xᵢ = 1) or leave it (xᵢ = 0).

**Maximise Σ pᵢxᵢ subject to Σ wᵢxᵢ ≤ m.**

**State-space tree:** level k decides object k. The left branch is x<sub>k</sub> = 1 (take), the right branch is x<sub>k</sub> = 0 (leave). The full tree has 2ⁿ leaves, so branches must be cut.

**Method:**

1. Sort the objects by profit per weight, p/w, highest first.
2. Go depth first, left branch first.
3. **Cut a left branch** if the object does not fit.
4. **Cut a right branch** if its **bound ≤ best profit so far**.

**Bound** = profit so far + the rest of the bag filled greedily with the next objects, where the last one may be taken as a **fraction**. No solution below that node can be better than this.

```
Bound(cp, cw, k)                     // best possible from here
  for i = k+1 to n
     if cw + w[i] <= m: cw = cw + w[i]; cp = cp + p[i]
     else return cp + (m - cw) * p[i] / w[i]
  return cp

Knapsack(k, cp, cw)
  if k > n return
  if cw + w[k] <= m                  // take object k
     x[k] = 1
     if cp + p[k] > best: best = cp + p[k]; save x
     Knapsack(k+1, cp + p[k], cw + w[k])
  if Bound(cp, cw, k) > best         // leave object k
     x[k] = 0
     Knapsack(k+1, cp, cw)
```

**Example:** n = 4, m = 16

| Object | p | w | p/w |
|---|---|---|---|
| 1 | 40 | 2 | 20 |
| 2 | 30 | 5 | 6 |
| 3 | 50 | 10 | 5 |
| 4 | 10 | 5 | 2 |

Bound at the root = 40 + 30 + 9 × 5 = **115**.

```dot
rankdir=TB; node[shape=box,fontsize=11]; edge[arrowsize=0.6,fontsize=10]; nodesep=0.22;
r[label="p 0, w 0\nbound 115"];a[label="p 40, w 2\nbound 115"];z[label="bound 82\ncut",fillcolor="#fed7d7"];
b[label="p 70, w 7\nbound 115"];c[label="p 40, w 2\nbound 98"];
d[label="w 17 > 16\ncut",fillcolor="#fed7d7"];e[label="p 70, w 7\nbound 80"];f[label="p 90, w 12\nBEST",fillcolor="#c6f6d5"];g[label="bound 50\ncut",fillcolor="#fed7d7"];
h[label="p 80, w 12\nbest so far",fillcolor="#fefcbf"];i[label="bound 70\ncut",fillcolor="#fed7d7"];j[label="w 17 > 16\ncut",fillcolor="#fed7d7"];k[label="bound 90\ncut",fillcolor="#fed7d7"];
r->a[label="x1=1"];r->z[label="x1=0"];a->b[label="x2=1"];a->c[label="x2=0"];b->d[label="x3=1"];b->e[label="x3=0"];c->f[label="x3=1"];c->g[label="x3=0"];e->h[label="x4=1"];e->i[label="x4=0"];f->j[label="x4=1"];f->k[label="x4=0"];
```

| Step | Choice | p, w | Bound | Result |
|---|---|---|---|---|
| 1 | take 1, take 2 | 70, 7 | 115 | best = 70 |
| 2 | take 3 | - , 17 | - | too heavy |
| 3 | leave 3, take 4 | 80, 12 | 80 | best = 80 |
| 4 | leave 3, leave 4 | 70, 7 | 70 ≤ 80 | cut |
| 5 | leave 2, take 3 | 90, 12 | 98 | **best = 90** |
| 6 | then object 4 | - , 17 | - | too heavy |
| 7 | leave 4 | 90, 12 | 90 ≤ 90 | cut |
| 8 | leave 2, leave 3 | 40, 2 | 50 ≤ 90 | cut |
| 9 | leave 1 | 0, 0 | 82 ≤ 90 | cut |

**Answer: x = (1, 0, 1, 0) - objects 1 and 3, weight 12, profit 90.**

**Time:** O(2ⁿ) in the worst case, but the bound cuts most of the tree. Here only 7 nodes were visited instead of 31.

**Compared with dynamic programming:** DP needs O(n·m) time and a table; backtracking needs only O(n) memory and works even when the weights are not whole numbers.
