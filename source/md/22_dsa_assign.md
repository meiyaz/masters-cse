
<div class="pb"></div>

## DSA - Assignment I (Long Answers)

### A-I Q1. Explain algorithms as a technology. Discuss the time and space complexity of algorithms and their importance in computing. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q1</b> (expanded) and <b>CAT-I Q5 (B)</b>. Add the points below.</div>

**Algorithms as a technology:** even with infinitely fast computers and free memory we would still need correct algorithms; in reality time and space are limited resources, so efficiency decides what is practical. Example (Cormen): Computer A executes 10¹⁰ instructions/s and runs insertion sort coded as 2n² instructions; Computer B executes 10⁷ instructions/s (1000× slower) and runs merge sort coded as 50 n lg n. To sort n = 10⁷ numbers: A takes 2·(10⁷)²/10¹⁰ = **20 000 s (5.5 hours)**; B takes 50·10⁷·lg 10⁷/10⁷ ≈ **1163 s (< 20 min)**. The better algorithm beats 1000× faster hardware.

**Importance in computing:** the Internet (routing, search engines), e-commerce (cryptography, digital signatures), manufacturing and logistics (linear programming, scheduling), genomics (dynamic programming for sequence alignment), databases (B-trees, hashing) - all depend on efficient algorithms.

### A-I Q2. Explain asymptotic analysis and asymptotic notations. Discuss average-case and worst-case analysis of algorithms. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b> (notations with graphs) and <b>CAT-I Q5 (A)</b> (average vs worst case).</div>

### A-I Q3. Explain program performance measurement and the importance of efficient algorithms. Discuss the role of data structures in algorithm design. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (B)</b> and the "algorithms as a technology" part of A-I Q1. Add the section below.</div>

**Role of data structures in algorithm design:** an algorithm's efficiency depends on how fast its basic operations can be done, which depends on the data structure.

| Need of the algorithm | Suitable data structure | Effect |
|---|---|---|
| Repeated min/max extraction (Dijkstra, Prim, Huffman) | Binary / Fibonacci heap | O(log n) instead of O(n) per step |
| Fast lookup by key | Hash table / balanced BST | O(1) expected / O(log n) |
| Ordered data with insert/delete | AVL, red-black, B-tree | O(log n) worst case |
| Graph traversal | Adjacency list + queue/stack | BFS/DFS in O(V + E) |
| Disjoint sets (Kruskal) | Union-find with path compression | Almost O(1) per operation |
| Prefix search | Trie | O(length of key) |

Example: Dijkstra with an array takes O(V²); with a binary heap O((V + E) log V); with a Fibonacci heap O(E + V log V). Same algorithm, different data structure, very different performance.

### A-I Q4. Explain recurrence relations used in algorithm analysis. Discuss the Substitution Method and Recursion-Tree Method with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (A)</b> (substitution), <b>CAT-I Q6 (B)</b> (recursion tree) and <b>CAT-I Q8 (B)</b> (both methods). Add the introduction and Master method below.</div>

**Recurrence:** an equation that describes a function in terms of its value on smaller inputs - arises naturally from recursive (divide-and-conquer) algorithms. Examples: merge sort T(n) = 2T(n/2) + Θ(n); binary search T(n) = T(n/2) + Θ(1); Tower of Hanoi T(n) = 2T(n − 1) + 1 = 2ⁿ − 1.

**Methods:** (1) substitution - guess and prove by induction; (2) recursion tree - draw costs per level and sum; (3) iteration (unrolling); (4) **Master method** for T(n) = aT(n/b) + f(n):

- Case 1: f(n) = O(n<sup>log_b a − ε</sup>) → T(n) = Θ(n<sup>log_b a</sup>) (e.g., T = 8T(n/2) + n² → Θ(n³)).
- Case 2: f(n) = Θ(n<sup>log_b a</sup>) → Θ(n<sup>log_b a</sup> log n) (e.g., merge sort → Θ(n log n)).
- Case 3: f(n) = Ω(n<sup>log_b a + ε</sup>) and regularity a f(n/b) ≤ c f(n) → Θ(f(n)) (e.g., T = 3T(n/4) + n² → Θ(n²)).

**Pitfall in substitution:** proving T(n) ≤ cn for T(n) = 2T(n/2) + n "gives" T(n) ≤ cn + n - this does **not** prove O(n); the exact form of the hypothesis must be obtained.

### A-I Q5. Explain the following heap structures: Min-Max Heaps, Deaps, Leftist Heaps, and Binomial Heaps. Discuss their properties and applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q9 (B)</b> (Min-Max heaps and Deaps), <b>CAT-I Q4 + Q7 (B)</b> (Leftist heaps) and <b>CAT-I Q7 (A)</b> (Binomial heaps). Add the applications table.</div>

| Heap | Special ability | Applications |
|---|---|---|
| Min-Max heap | Delete-min and delete-max both O(log n) | Double-ended priority queues, external sorting, sliding-window median |
| Deap | Same as min-max heap, simpler comparisons | Double-ended priority queues |
| Leftist heap | Merge in O(log n) | Merging priority queues, event simulation, graph algorithms |
| Binomial heap | Union in O(log n) | Mergeable priority queues, base of Fibonacci heaps |

<div class="pb"></div>

## DSA - Assignment II (Long Answers)

### A-II Q1. Explain Binary Search Trees and AVL Trees. Describe their insertion, deletion and searching operations with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q1</b> (expanded) and <b>CAT-II Q5 (A)</b> (AVL insertion). Add the BST operations and AVL deletion below.</div>

**BST search(x, k):** if x = NIL or k = key[x] return x; if k < key[x] search left, else search right - O(h).
**BST insert:** follow the search path to a NIL and attach the new node there.
**BST delete z:** (1) z is a leaf → remove; (2) z has one child → link the child to z's parent; (3) z has two children → find its in-order successor y (minimum of right subtree), copy y's key into z, delete y (which has no left child).

*Example:* keys 50, 30, 70, 20, 40, 60, 80. Delete 20 (leaf); delete 30 (now one child 40 → 40 takes its place); delete 50 (two children → successor 60 replaces 50).

**AVL deletion:** delete as in a BST, then walk up to the root updating balance factors; at each node with |BF| = 2 apply the rotation by the balance factor of its *taller child*: R0/R1 → single rotation, R−1 → double rotation (L-cases symmetric). Unlike insertion, **several rotations may be needed** (up to O(log n)).

*Example:* AVL from CAT-II Q5 (A) [50 (30 (20, 40), 60 (−, 70))]. Delete 70 → 60 has BF 0, 50 has BF +1 - balanced. Delete 60 next → 50 has BF +2 and left child 30 has BF 0 → single right rotation at 50 → root 30, left 20, right 50 (40, −).

**Complexities:** BST O(h), worst O(n); AVL O(log n) for search, insert, delete (height ≤ 1.44 log₂ n).

### A-II Q2. Explain the structure and operations of 2-3 Trees and 2-3-4 Trees. Compare their properties and advantages. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b> (2-3 trees) and <b>CAT-II Q6 (B)</b> (2-3-4 vs red-black). Add the 2-3-4 operations and the comparison below.</div>

**2-3-4 tree:** nodes with 1, 2 or 3 keys (2, 3 or 4 children); all leaves at the same depth. **Top-down insertion:** while going down the search path, **split every 4-node encountered** (its middle key moves up to the parent, which is guaranteed not to be a 4-node). The new key is then inserted into a leaf that is not full - a single downward pass. **Deletion:** while going down, make sure every node visited has at least 2 keys (by borrowing from a sibling or merging with a sibling and a parent key), then delete from a leaf.

*Example:* insert 10, 20, 30 → [10 20 30] (4-node). Insert 40: the root 4-node is split first → [20] with children [10], [30]; then 40 goes into [30 40].

| Basis | 2-3 tree | 2-3-4 tree |
|---|---|---|
| Node sizes | 2-node, 3-node | 2-, 3-, 4-node |
| Insertion | Bottom-up split (may go back up to root) | Top-down split in one pass |
| Height | log₃ n … log₂ n | log₄ n … log₂ n |
| Binary representation | Left-leaning red-black tree | Red-black tree |
| Advantage | Fewer node types, simpler | Single-pass insert/delete; better for concurrency |

### A-II Q3. Discuss Red-Black Trees and B-Trees. Explain their insertion and deletion operations and analyse their applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (A)</b> (red-black insertion) and <b>CAT-II Q8 (B)</b> (B-trees). Add red-black deletion and applications below.</div>

**Red-black deletion:** delete as in a BST. If the removed node y was **black**, black-height is reduced on one path - the replacing node x carries an "extra black". **RB-DELETE-FIXUP** (x is a left child, sibling w; mirror for right):

1. **Case 1 - w red:** colour w black, parent red, left-rotate(parent) → converts to case 2, 3 or 4.
2. **Case 2 - w black, both children of w black:** colour w red, move x up to its parent.
3. **Case 3 - w black, w's left child red, right child black:** swap colours of w and its left child, right-rotate(w) → case 4.
4. **Case 4 - w black, w's right child red:** w takes the parent's colour, parent black, w's right child black, left-rotate(parent); done.

At most **3 rotations**; O(log n).

**Applications:** red-black trees - in-memory ordered maps (C++ STL map/set, Java TreeMap), Linux CFS scheduler, epoll; B-trees/B⁺-trees - database indexes and file systems, because a node fills one disk block and height is very small (a B-tree of order 200 with 3 levels holds about 8 million keys).

### A-II Q4. Explain Splay Trees and Tries with suitable examples. Discuss their operations, characteristics and applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (A)</b> in full.</div>

### A-II Q5. Explain the Quick Sort algorithm using Divide and Conquer. Also describe Strassen's Matrix Multiplication with a suitable example and analyse their time complexities. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> (Quicksort) and <b>CAT-II Q7 (B)</b> (Strassen with the 2×2 example).</div>

<div class="pb"></div>

## DSA - Assignment III (Long Answers)

### A-III Q1. Explain the Job Sequencing with Deadlines problem with a suitable example. <span class="m a">Assignment</span>

<div class="ref">Write part A of <b>CAT-II Q9 (B)</b> (both examples).</div>

### A-III Q2. What is Optimal Storage on Tapes? Explain the method with a suitable example. <span class="m a">Assignment</span>

<div class="ref">Write part B of <b>CAT-II Q9 (B)</b>.</div>

### A-III Q3. Explain the Multistage Graph problem and 0/1 Knapsack problem using Dynamic Programming. <span class="m a">Assignment</span>

**Dynamic programming:** solve a problem by combining solutions of overlapping sub-problems, storing each result once; based on the **principle of optimality** - an optimal sequence of decisions has optimal sub-sequences.

**A. Multistage graph**

A directed graph whose vertices are divided into k ≥ 2 disjoint stages V₁ … V<sub>k</sub>; every edge goes from stage i to stage i + 1; V₁ = {s}, V<sub>k</sub> = {t}. Find the **minimum-cost path from s to t**.

**Forward approach:** cost(i, j) = min over edges (j, l) with l ∈ V<sub>i+1</sub> of { c(j, l) + cost(i + 1, l) }, with cost(k, t) = 0. Compute from the last stage backwards.

**Example (4 stages):** s = 1; stage 2 = {2, 3, 4}; stage 3 = {5, 6, 7}; t = 8.
Edges: 1→2 (9), 1→3 (7), 1→4 (5); 2→5 (4), 2→6 (2); 3→5 (2), 3→6 (7); 4→6 (11), 4→7 (8); 5→8 (6), 6→8 (5), 7→8 (4).

<pre>
 Stage1     Stage2        Stage3        Stage4
            9 (2) --4--> (5) --6--\
 (1) --7--> (3) --2--/            >--> (8)
            5 (4) --8--> (7) --4--/
   (2)->(6) 2, (3)->(6) 7, (4)->(6) 11, (6)->(8) 5
</pre>

| Vertex | cost (to t) | next |
|---|---|---|
| 5 | 6 | 8 |
| 6 | 5 | 8 |
| 7 | 4 | 8 |
| 2 | min(4 + 6, 2 + 5) = **7** | 6 |
| 3 | min(2 + 6, 7 + 5) = **8** | 5 |
| 4 | min(11 + 5, 8 + 4) = **12** | 7 |
| 1 | min(9 + 7, 7 + 8, 5 + 12) = **15** | 3 |

**Minimum-cost path: 1 → 3 → 5 → 8, cost 15.** Time Θ(V + E).
(Backward approach computes bcost(i, j) from s forward - same answer.)

**B. 0/1 Knapsack (DP)**

n objects, weights wᵢ, profits pᵢ, capacity m; choose xᵢ ∈ {0, 1} to maximise Σ pᵢxᵢ subject to Σ wᵢxᵢ ≤ m.

**Recurrence:** f<sub>i</sub>(y) = max{ f<sub>i−1</sub>(y), f<sub>i−1</sub>(y − wᵢ) + pᵢ }, f₀(y) = 0. Using **ordered sets of (profit, weight) pairs**: S⁰ = {(0, 0)}; S<sup>i</sup> = S<sup>i−1</sup> ∪ S<sub>1</sub><sup>i</sup>, where S<sub>1</sub><sup>i</sup> = S<sup>i−1</sup> + (pᵢ, wᵢ); remove pairs with weight > m and **dominated pairs** (a pair with more weight and less profit than another).

**Example:** n = 3, m = 6, (w₁, w₂, w₃) = (2, 3, 4), (p₁, p₂, p₃) = (1, 2, 5).

- S⁰ = {(0, 0)}
- S¹ = {(0, 0), (1, 2)}
- S² = {(0, 0), (1, 2), (2, 3), (3, 5)}
- S₁³ = S² + (5, 4) = {(5, 4), (6, 6), (7, 7), (8, 9)} → drop (7, 7), (8, 9) (weight > 6)
- S³ = {(0, 0), (1, 2), (2, 3), (5, 4), (6, 6)} - (3, 5) removed (dominated by (5, 4))

Best pair (6, 6) → **maximum profit 6**. Trace back: (6, 6) ∉ S² → x₃ = 1; (6 − 5, 6 − 4) = (1, 2) ∈ S¹ and ∉ S⁰ → x₁ = 1, and (1, 2) ∈ S² came from S¹ → x₂ = 0. **Solution (x₁, x₂, x₃) = (1, 0, 1).**

Table method takes O(nm); the set method O(2ⁿ) worst case but usually far smaller.

### A-III Q4. Explain the Flow Shop Scheduling problem and 8-Queens problem with suitable examples. <span class="m a">Assignment</span>

**A. Flow shop scheduling**

n jobs, each with m tasks T<sub>1i</sub>, …, T<sub>mi</sub> that must be done on processors P₁, P₂, …, P<sub>m</sub> **in that order**; a processor does one task at a time. Find a schedule (permutation) that **minimises the finish time (makespan)**. For m = 2 the optimal non-preemptive schedule is found by **Johnson's rule** (greedy):

1. Find the smallest time among all a<sub>i</sub> (P₁) and b<sub>i</sub> (P₂).
2. If it is on P₁, place the job as **early** as possible; if on P₂, as **late** as possible.
3. Remove the job and repeat. Time O(n log n).

**Example:** jobs J1…J4 with (P₁, P₂) times: J1 (3, 6), J2 (5, 2), J3 (1, 2), J4 (6, 6).
Smallest 1 = J3 on P₁ → first. Next 2 = J2 on P₂ → last. Next 3 = J1 on P₁ → second. J4 → third. **Order J3, J1, J4, J2.**

| Job | P₁ start–end | P₂ start–end |
|---|---|---|
| J3 | 0–1 | 1–3 |
| J1 | 1–4 | 4–10 |
| J4 | 4–10 | 10–16 |
| J2 | 10–15 | 16–18 |

Makespan = **18** (for m ≥ 3 the problem is NP-hard).

**B. 8-Queens problem (backtracking)**

Place 8 queens on an 8 × 8 board so that no two attack each other (no common row, column or diagonal). Represent a solution as (x₁, …, x₈), where xᵢ = column of the queen in row i. Explicit constraint: xᵢ ∈ {1 … 8}; implicit constraints: all xᵢ distinct and **|xᵢ − xⱼ| ≠ |i − j|** (diagonals).

```
Place(k, i): for j = 1 to k-1
     if x[j] == i or abs(x[j] - i) == abs(j - k) return false
  return true
NQueens(k, n): for i = 1 to n
     if Place(k, i): x[k] = i
        if k == n print x   else NQueens(k+1, n)
```

The state-space tree has 8⁸ leaves, but bounding (Place) prunes most branches.

**One solution: (4, 6, 8, 2, 7, 1, 3, 5)** - rows 1 to 8.

<pre>
   1 2 3 4 5 6 7 8
 1 . . . Q . . . .
 2 . . . . . Q . .
 3 . . . . . . . Q
 4 . Q . . . . . .
 5 . . . . . . Q .
 6 Q . . . . . . .
 7 . . Q . . . . .
 8 . . . . Q . . .
</pre>

There are 92 solutions (12 distinct up to symmetry). 4-Queens solution: (2, 4, 1, 3).

### A-III Q5. Explain the Graph Coloring problem and Knapsack problem using the Backtracking technique. <span class="m a">Assignment</span>

**Backtracking:** build the solution vector one component at a time; after each choice test the **bounding function**; if the partial vector cannot lead to a solution, **backtrack** (undo and try the next value). Search is a depth-first traversal of the state-space tree.

**A. Graph colouring (m-colouring)**

Given graph G and m colours, colour the vertices so that **adjacent vertices have different colours**. The smallest such m is the **chromatic number**.

```
mColoring(k):
  repeat
     NextValue(k)            // next legal colour for vertex k
     if x[k] == 0 return     // no colour left -> backtrack
     if k == n print x  else mColoring(k+1)
  until false
NextValue(k): x[k] = (x[k]+1) mod (m+1); if 0 return
     for j = 1..n: if edge(k,j) and x[j] == x[k] -> try next colour
```

**Example:** vertices 1–4, edges 1-2, 1-3, 1-4, 2-3, 3-4, m = 3.

<pre>
   1 ----- 2
   | \     |
   |   \   |
   4 ----- 3
</pre>

x₁ = 1; x₂ = 2 (≠ 1); x₃ ≠ 1, 2 → 3; x₄ ≠ x₁ (1), ≠ x₃ (3) → 2. **Solution (1, 2, 3, 2)**. With m = 2, vertex 3 has no legal colour → backtracking fails everywhere → chromatic number = **3**. Time O(n·mⁿ) worst case.

**B. 0/1 Knapsack (backtracking)**

Objects sorted by **pᵢ/wᵢ decreasing**. State-space tree: at level i decide xᵢ = 1 (left) or 0 (right). **Bounding function:** upper bound = current profit + profit of remaining objects filled greedily with a **fraction** of the last one. Explore the right branch (xᵢ = 0) only if its bound > best profit found so far.

**Example:** m = 6, objects (w, p) = (2, 1), (3, 2), (4, 5); by ratio: object 3 (1.25), object 2 (0.67), object 1 (0.5).

- Take obj 3 (w 4, p 5); obj 2 does not fit (7 > 6) → bound for x₂ = 0: 5 + (2/2)·1 = 6; take obj 1 (w 6, p 6) → **best = 6**.
- Back to obj 3 = 0: bound = 0 + 2 + 1 = 3 < 6 → prune.

**Answer: objects 1 and 3, profit 6** (same as the DP solution in A-III Q3).
