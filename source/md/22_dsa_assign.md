<div class="pb"></div>

## DSA - Assignment I (Long Answers)

### A-I Q1. Explain algorithms as a technology. Discuss the time and space complexity of algorithms and their importance in computing. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q1</b> and <b>CAT-I Q5 (B)</b>. Add the points below.</div>

**Algorithms as a technology:** time and memory are limited, so the algorithm decides what is practical. Computer A (10¹⁰ instr/s, insertion sort 2n²) sorts 10⁷ numbers in **20 000 s (5.5 h)**; computer B (10⁷ instr/s, merge sort 50 n lg n) takes **≈ 1163 s (< 20 min)**.

**Importance:** routing and search engines, cryptography in e-commerce, scheduling, genome alignment, database indexes.

### A-I Q2. Explain asymptotic analysis and asymptotic notations. Discuss average-case and worst-case analysis of algorithms. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b> and <b>CAT-I Q5 (A)</b>.</div>

### A-I Q3. Explain program performance measurement and the importance of efficient algorithms. Discuss the role of data structures in algorithm design. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (B)</b> and the "algorithms as a technology" part of A-I Q1. Add the table below.</div>

**Role of data structures:** an algorithm is only as fast as its basic operations.

| Need | Data structure | Effect |
|---|---|---|
| repeated min (Dijkstra, Prim) | heap | O(log n) per step |
| lookup by key | hash table / balanced BST | O(1) / O(log n) |
| ordered insert/delete | AVL, red-black, B-tree | O(log n) |
| graph traversal | adjacency list + queue | O(V + E) |
| disjoint sets (Kruskal) | union-find | nearly O(1) |

Dijkstra: array O(V²), binary heap O((V + E) log V), Fibonacci heap O(E + V log V).

### A-I Q4. Explain recurrence relations used in algorithm analysis. Discuss the Substitution Method and Recursion-Tree Method with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (A)</b>, <b>CAT-I Q6 (B)</b> and <b>CAT-I Q8 (B)</b>. Add the points below.</div>

**Recurrence:** a function defined by its values on smaller inputs, e.g. merge sort T(n) = 2T(n/2) + n; binary search T(n) = T(n/2) + 1.

**Master method** for T(n) = aT(n/b) + f(n):

- f = O(n<sup>log_b a − ε</sup>) → Θ(n<sup>log_b a</sup>)
- f = Θ(n<sup>log_b a</sup>) → Θ(n<sup>log_b a</sup> log n)
- f = Ω(n<sup>log_b a + ε</sup>) (and regular) → Θ(f(n))

### A-I Q5. Explain the following heap structures: Min-Max Heaps, Deaps, Leftist Heaps, and Binomial Heaps. Discuss their properties and applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q9 (B)</b>, <b>CAT-I Q4 + Q7 (B)</b> and <b>CAT-I Q7 (A)</b>. Add the table below.</div>

| Heap | Strength | Use |
|---|---|---|
| Min-max heap | delete-min and delete-max O(log n) | double-ended priority queue |
| Deap | same, simpler comparisons | double-ended priority queue |
| Leftist heap | merge O(log n) | merging priority queues |
| Binomial heap | union O(log n) | mergeable queues, base of Fibonacci heap |

<div class="pb"></div>

## DSA - Assignment II (Long Answers)

### A-II Q1. Explain Binary Search Trees and AVL Trees. Describe their insertion, deletion and searching operations with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q1</b> and <b>CAT-II Q5 (A)</b>. Add the points below.</div>

**BST operations (O(h)):**

- **Search:** go left if smaller, right if larger.
- **Insert:** follow the search path and attach at the NIL.
- **Delete:** leaf → remove; one child → link child to parent; two children → copy the in-order successor and delete it.

*Example:* in 50, 30, 70, 20, 40, 60, 80 - delete 20 (leaf), 30 (40 takes its place), 50 (60 replaces it).

**AVL deletion:** BST delete, then rotate at each node with |BF| = 2 going up; may need several rotations. *Example:* in 50 (30 (20, 40), 60 (−, 70)) delete 70 then 60 → BF(50) = +2 → right rotation → root 30.

### A-II Q2. Explain the structure and operations of 2-3 Trees and 2-3-4 Trees. Compare their properties and advantages. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b> and <b>CAT-II Q6 (B)</b>. Add the points below.</div>

**2-3-4 tree:** nodes with 1–3 keys; all leaves at one depth.

- **Top-down insertion:** split every 4-node met on the way down (middle key goes up), then insert in a leaf - one pass.
- **Deletion:** on the way down make sure each node has at least 2 keys (borrow or merge), then delete at a leaf.

*Example:* [10 20 30] + 40 → split root to [20] / [10] [30], then [30 40].

| | 2-3 tree | 2-3-4 tree |
|---|---|---|
| Nodes | 2, 3 | 2, 3, 4 |
| Insert | bottom-up split | top-down, one pass |
| Binary form | left-leaning red-black | red-black |

### A-II Q3. Discuss Red-Black Trees and B-Trees. Explain their insertion and deletion operations and analyse their applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (A)</b> and <b>CAT-II Q8 (B)</b>. Add the points below.</div>

**Red-black deletion:** BST delete; if a black node was removed, fix the "extra black" at x with sibling w:

1. w red → recolour, rotate at parent.
2. w black, both children black → colour w red, move up.
3. w black, near child red → recolour, rotate at w.
4. w black, far child red → recolour, rotate at parent; done.

At most 3 rotations, O(log n).

**Applications:** red-black trees - C++ map/set, Java TreeMap, Linux scheduler; B-trees - database indexes and file systems (a node fits a disk block; order 200, 3 levels ≈ 8 million keys).

### A-II Q4. Explain Splay Trees and Tries with suitable examples. Discuss their operations, characteristics and applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (A)</b>.</div>

### A-II Q5. Explain the Quick Sort algorithm using Divide and Conquer. Also describe Strassen's Matrix Multiplication with a suitable example and analyse their time complexities. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> and <b>CAT-II Q7 (B)</b>. Add the 2×2 check below.</div>

**Check:** A = [[1, 2], [3, 4]], B = [[5, 6], [7, 8]]: P = 65, Q = 35, R = −2, S = 8, T = 24, U = 22, V = −30 → C = [[19, 22], [43, 50]] ✔.

<div class="pb"></div>

## DSA - Assignment III (Long Answers)

### A-III Q1. Explain the Job Sequencing with Deadlines problem with a suitable example. <span class="m a">Assignment</span>

<div class="ref">Write part A of <b>CAT-II Q9 (B)</b>.</div>

### A-III Q2. What is Optimal Storage on Tapes? Explain the method with a suitable example. <span class="m a">Assignment</span>

<div class="ref">Write part B of <b>CAT-II Q9 (B)</b>.</div>

### A-III Q3. Explain the Multistage Graph problem and 0/1 Knapsack problem using Dynamic Programming. <span class="m a">Assignment</span>

**Dynamic programming:** combine stored solutions of overlapping sub-problems, using the **principle of optimality**.

**A. Multistage graph:** vertices in stages V₁ = {s} … V<sub>k</sub> = {t}; edges go stage to stage; find the cheapest s–t path.
cost(j) = min over edges (j, l) { c(j, l) + cost(l) }, cost(t) = 0.

**Example:** 1→2 (9), 1→3 (7), 1→4 (5); 2→5 (4), 2→6 (2); 3→5 (2), 3→6 (7); 4→6 (11), 4→7 (8); 5→8 (6), 6→8 (5), 7→8 (4).

| Vertex | cost | next |
|---|---|---|
| 5, 6, 7 | 6, 5, 4 | 8 |
| 2 | min(10, 7) = 7 | 6 |
| 3 | min(8, 12) = 8 | 5 |
| 4 | min(16, 12) = 12 | 7 |
| 1 | min(16, 15, 17) = **15** | 3 |

**Path 1 → 3 → 5 → 8, cost 15.**

**B. 0/1 knapsack:** maximise Σpᵢxᵢ with Σwᵢxᵢ ≤ m, xᵢ ∈ {0, 1}. f<sub>i</sub>(y) = max{f<sub>i−1</sub>(y), f<sub>i−1</sub>(y − wᵢ) + pᵢ}. Set method: S<sup>i</sup> = S<sup>i−1</sup> ∪ (S<sup>i−1</sup> + (pᵢ, wᵢ)), dropping overweight and dominated pairs.

**Example:** m = 6, w = (2, 3, 4), p = (1, 2, 5).

- S⁰ = {(0, 0)}
- S¹ = {(0, 0), (1, 2)}
- S² = {(0, 0), (1, 2), (2, 3), (3, 5)}
- S³ = {(0, 0), (1, 2), (2, 3), (5, 4), (6, 6)}

**Max profit 6**, x = (1, 0, 1).

### A-III Q4. Explain the Flow Shop Scheduling problem and 8-Queens problem with suitable examples. <span class="m a">Assignment</span>

**A. Flow shop (2 machines, Johnson's rule):** n jobs processed on P₁ then P₂; minimise makespan. Pick the smallest time: on P₁ → schedule early; on P₂ → schedule late; repeat.

**Example:** J1 (3, 6), J2 (5, 2), J3 (1, 2), J4 (6, 6) → order **J3, J1, J4, J2**.

| Job | P₁ | P₂ |
|---|---|---|
| J3 | 0–1 | 1–3 |
| J1 | 1–4 | 4–10 |
| J4 | 4–10 | 10–16 |
| J2 | 10–15 | 16–18 |

Makespan **18**.

**B. 8-Queens (backtracking):** place 8 queens with no two in the same row, column or diagonal. xᵢ = column of the queen in row i; need xᵢ ≠ xⱼ and |xᵢ − xⱼ| ≠ |i − j|.

```
Place(k, i): for j = 1..k-1: if x[j] == i or |x[j]-i| == |j-k| return false
NQueens(k): for i = 1..8: if Place(k, i): x[k] = i; if k == 8 print x else NQueens(k+1)
```

**One solution: (4, 6, 8, 2, 7, 1, 3, 5)**; there are 92 in all.

```plot
q=[4,6,8,2,7,1,3,5]
for r in range(8):
    for c in range(8): ax.add_patch(plt.Rectangle((c,7-r),1,1,color='#e2e8f0' if (r+c)%2 else 'white'))
for r,c in enumerate(q): ax.text(c-0.5,7-r+0.5,'♛',ha='center',va='center',fontsize=18,color='#2b6cb0')
ax.set_xlim(0,8);ax.set_ylim(0,8);ax.set_xticks([i+0.5 for i in range(8)]);ax.set_xticklabels(range(1,9));ax.set_yticks([i+0.5 for i in range(8)]);ax.set_yticklabels(range(8,0,-1));ax.set_aspect('equal');ax.set_title('Solution (4, 6, 8, 2, 7, 1, 3, 5)',fontsize=10)
```

### A-III Q5. Explain the Graph Coloring problem and Knapsack problem using the Backtracking technique. <span class="m a">Assignment</span>

**Backtracking:** build the solution one component at a time; if a partial solution cannot succeed, undo and try the next value (depth-first search of the state-space tree).

**A. Graph colouring:** colour vertices with m colours so adjacent vertices differ.

```
mColoring(k): repeat
   NextValue(k)                  // next colour not used by a neighbour
   if x[k] == 0 return           // backtrack
   if k == n print x else mColoring(k+1)
```

**Example:** edges 1-2, 1-3, 1-4, 2-3, 3-4; m = 3.

```dot
graph{ layout=neato; node[shape=circle,width=0.45,fixedsize=true];
1[pos="0,1!"];2[pos="1.5,1!"];3[pos="1.5,0!"];4[pos="0,0!"];
1--2; 2--3; 3--4; 4--1; 1--3;
}
```

x = (1, 2, 3, 2). With m = 2 vertex 3 cannot be coloured, so the chromatic number is **3**.

**B. 0/1 knapsack:** sort by p/w; at each level try xᵢ = 1 then 0; prune a branch if its **bound** (current profit + greedy fill of the rest with a fraction) ≤ best found.

**Example:** m = 6, (w, p) = (2, 1), (3, 2), (4, 5). Take object 3 (4, 5); object 2 does not fit; take object 1 → profit **6**. The branch without object 3 has bound 3 < 6 → pruned. **Objects 1 and 3, profit 6.**
