@@ 1 2 | Define Theta (Θ) notation.
f(n) = **Θ(g(n))** if there exist positive constants c₁, c₂ and n₀ such that **c₁·g(n) ≤ f(n) ≤ c₂·g(n)** for all n ≥ n₀. It gives a **tight bound**. Example: 3n² + 2n = Θ(n²).

@@ 1 2 | State the master theorem.
For T(n) = aT(n/b) + f(n), a ≥ 1, b > 1:
1. f(n) = O(n<sup>log_b a − ε</sup>) → T(n) = Θ(n<sup>log_b a</sup>)
2. f(n) = Θ(n<sup>log_b a</sup>) → T(n) = Θ(n<sup>log_b a</sup> log n)
3. f(n) = Ω(n<sup>log_b a + ε</sup>) and regularity holds → T(n) = Θ(f(n))

@@ 2 2 | What is a binomial tree Bₖ?
**B₀** is a single node; **Bₖ** is formed by linking two Bₖ₋₁ trees, one becoming the leftmost child of the other's root. Bₖ has **2ᵏ nodes**, height k, and C(k, i) nodes at depth i.

@@ 2 2 | What is the amortised cost of decrease-key in a Fibonacci heap?
**O(1) amortised.** The node is cut from its parent and added to the root list; cascading cuts of marked parents are paid for by the potential function (trees + 2 × marked nodes).

@@ 2 2 | What is a skew heap?
A **skew heap** is a self-adjusting binary heap-ordered tree. Merge is done along the right paths and the children of every node on the merge path are **swapped unconditionally**. No balance information is stored; merge is O(log n) amortised.

@@ 3 2 | What is a trie?
A **trie** (digital search tree) stores strings by their characters: each edge is a character and each path from the root spells a key prefix. Search time is **O(length of key)**, independent of the number of keys. Used for dictionaries and autocomplete.

@@ 3 2 | State the properties of a B-tree of order m.
1. Every node has at most **m children**; every internal node except the root has at least **⌈m/2⌉** children.
2. The root has at least 2 children (if not a leaf).
3. A node with k children holds **k − 1 keys** in sorted order.
4. **All leaves are at the same level.**

@@ 3 2 | What is splaying?
**Splaying** moves an accessed node to the **root** of a splay tree using zig, zig-zig and zig-zag rotations. Frequently used nodes stay near the root; all operations take **O(log n) amortised** time.

@@ 4 2 | What is the greedy method?
The **greedy method** builds a solution step by step, at each step choosing the option that looks **best at that moment** (locally optimal) and never reconsidering it. It works when the problem has the greedy-choice property and optimal substructure (e.g. job sequencing, Kruskal's MST).

@@ 4 2 | What is divide and conquer?
**Divide and conquer** splits a problem into smaller sub-problems of the same type, **solves them recursively**, and **combines** their solutions. Examples: quicksort, merge sort, Strassen's multiplication. Time is often given by T(n) = aT(n/b) + f(n).

@@ 4 2 | State the complexity of Strassen's matrix multiplication.
Strassen uses **7 multiplications** of n/2 × n/2 matrices instead of 8: T(n) = 7T(n/2) + O(n²) = **O(n<sup>log₂7</sup>) ≈ O(n<sup>2.81</sup>)**, compared with O(n³) for the usual method.

@@ 4 2 | What is the tree vertex splitting problem?
Given a weighted directed tree representing a network with a tolerance limit δ, place **boosters** at the **minimum number of nodes** so that the signal loss from the source to every node does not exceed δ. Solved greedily bottom-up.

@@ 5 2 | State the principle of optimality.
**An optimal sequence of decisions has the property that, whatever the first decision, the remaining decisions must be optimal with respect to the state resulting from the first decision.** It is the basis of dynamic programming.

@@ 5 2 | What is a multistage graph?
A **multistage graph** is a directed graph whose vertices are divided into k ≥ 2 disjoint **stages**, with edges only from stage i to stage i + 1, one source s and one sink t. The problem is to find the **minimum-cost path from s to t**, solved by DP.

@@ 5 2 | What is backtracking?
**Backtracking** builds a solution one component at a time and **abandons a partial solution as soon as it cannot lead to a valid answer** (bounding function), then goes back and tries the next choice. It explores a state-space tree depth-first (e.g. 8-queens, graph colouring).

@@ 5 2 | Define chromatic number.
The **chromatic number** χ(G) of a graph is the **smallest number of colours** needed to colour its vertices so that no two adjacent vertices have the same colour.

@@ 5 2 | Differentiate dynamic programming and the greedy method.
| Dynamic programming | Greedy |
|---|---|
| considers all sub-problem solutions and stores them | makes one locally best choice |
| always optimal when principle of optimality holds | optimal only for some problems |
| more time and space | faster, less memory |

@@ 2 6 | Explain lazy binomial heaps and compare them with binomial heaps.
A **lazy binomial heap** postpones consolidation.

- **Insert:** add a B₀ tree to the root list, O(1).
- **Meld:** concatenate the two root lists, O(1).
- **Find-min:** keep a pointer to the minimum root, O(1).
- **Delete-min:** remove the min root, add its children to the root list, then **consolidate** - link trees of equal degree until all degrees differ (like binary addition). Cost O(log n) amortised.

| Operation | Binomial heap | Lazy binomial heap |
|---|---|---|
| Insert | O(log n) | O(1) |
| Meld | O(log n) | O(1) |
| Find-min | O(log n) or O(1) | O(1) |
| Delete-min | O(log n) | O(log n) amortised |

**Use:** when many inserts and melds happen before deletions; Fibonacci heaps extend this idea with lazy decrease-key.

@@ 5 6 | Explain the 0/1 knapsack problem using dynamic programming with an example.
**Problem:** n items with weights wᵢ and profits pᵢ, capacity m; choose xᵢ ∈ {0, 1} to maximise Σpᵢxᵢ with Σwᵢxᵢ ≤ m.

**Recurrence:** f(i, w) = max{ f(i − 1, w), f(i − 1, w − wᵢ) + pᵢ } (second term only if wᵢ ≤ w); f(0, w) = 0.

**Example:** m = 5; items (w, p): 1 (2, 3), 2 (3, 4), 3 (4, 5).

| i \ w | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 | 0 | 0 | 3 | 4 | 5 | 7 |

**Answer:** f(3, 5) = **7**, by taking items 1 and 2 (weight 5). Trace back: f(3,5) = f(2,5) → item 3 out; f(2,5) ≠ f(1,5) → item 2 in; f(1,2) = 3 → item 1 in.

**Time:** O(n·m) (pseudo-polynomial).

@@ 5 6 | Explain the 8-queens problem using backtracking.
**Problem:** place 8 queens on an 8 × 8 board so that **no two share a row, column or diagonal**.

**Representation:** x[k] = column of the queen in row k (one queen per row).

**Place(k, i):** valid if for all j < k: x[j] ≠ i and |x[j] − i| ≠ |j − k|.

```
NQueens(k, n):
  for i = 1 to n:
    if Place(k, i):
      x[k] = i
      if k == n: print x
      else NQueens(k + 1, n)
```

**4-queens trace:** (1) row 1 col 1 → row 2 col 3 → row 3 no place → back → row 2 col 4 → row 3 col 2 → row 4 no place → back to row 1 col 2 → row 2 col 4 → row 3 col 1 → row 4 col 3 ✓ → solution **(2, 4, 1, 3)**.

**Result:** 8-queens has **92 solutions** (12 distinct). The bounding function prunes most of the 8⁸ board placements.

@@ 5 6 | Explain the graph colouring problem using backtracking.
**m-colouring problem:** colour the vertices of G with at most m colours so that adjacent vertices differ.

**Method:** x[k] = colour of vertex k.

```
mColoring(k):
  repeat
    NextValue(k)           // next legal colour for vertex k
    if x[k] == 0: return   // no colour left - backtrack
    if k == n: print x
    else mColoring(k + 1)
```

NextValue tries colours 1..m and accepts colour c if **no adjacent vertex already has c**.

**Example:** a 4-cycle a–b–c–d–a with m = 2: a = 1, b = 2, c = 1, d = 2 ✓. With m = 3 for a triangle, every permutation of three colours works.

**State-space tree:** degree m, height n; worst case O(n·mⁿ).

**Applications:** register allocation, exam timetabling, map colouring, frequency assignment.
