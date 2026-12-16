
<div class="pb"></div>

# 2. Data Structures and Algorithms (45125C03)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 07-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: analysis & recurrences · CO2: heaps</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define an algorithm. Why is algorithm efficiency important as a technology? <span class="m">2 Marks</span>

An **algorithm** is a finite sequence of well-defined, unambiguous steps that takes some input and produces the required output in finite time (properties: input, output, definiteness, finiteness, effectiveness).

**Efficiency as a technology:** total system performance depends on choosing efficient algorithms as much as on fast hardware. E.g., sorting 10⁷ numbers: insertion sort (2n² steps) on a fast machine takes hours, while merge sort (50 n log n) on a machine 1000× slower finishes in minutes.

### Q2. State the formal definitions of Big-O and Big-Omega notations. <span class="m">2 Marks</span>

- **Big-O (upper bound):** f(n) = O(g(n)) if there exist positive constants c and n₀ such that **0 ≤ f(n) ≤ c·g(n) for all n ≥ n₀**.
- **Big-Omega (lower bound):** f(n) = Ω(g(n)) if there exist positive constants c and n₀ such that **0 ≤ c·g(n) ≤ f(n) for all n ≥ n₀**.

Example: 3n² + 5n + 2 = O(n²) (c = 4, n₀ = 6) and = Ω(n²) (c = 3, n₀ = 1).

### Q3. Define a Min-Max heap. Where is the maximum element stored? <span class="m">2 Marks</span>

A **Min-Max heap** is a complete binary tree whose levels alternate between **min levels** (root level and every even level) and **max levels** (odd levels). A node on a min level has a key ≤ all keys in its subtree; a node on a max level has a key ≥ all keys in its subtree. It supports both delete-min and delete-max in O(log n).

**Maximum element:** stored in one of the **two children of the root** (level 1, a max level) - the larger of them. (If the heap has only one element, the root.)

### Q4. List the key properties of a Leftist heap. <span class="m">2 Marks</span>

1. **Heap order:** key of every node ≤ keys of its children (min-leftist tree).
2. **Leftist property:** for every node x, **npl(left(x)) ≥ npl(right(x))**, where npl (null path length / shortest distance to an external node) of null = −1 (or 0 with external nodes counted as 1).
3. npl(x) = 1 + npl(right(x)); the **right path is the shortest** - at most ⌊log₂(n + 1)⌋ nodes.
4. Merge, insert and delete-min all run in **O(log n)** by working on the right paths.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain average-case and worst-case analysis with an example. Why is worst-case analysis commonly preferred? <span class="m">6 Marks</span>

The running time of an algorithm depends on the particular input, not only its size n.

- **Worst-case time T<sub>worst</sub>(n):** maximum time over all inputs of size n.
- **Best-case time:** minimum time over all inputs of size n.
- **Average-case time T<sub>avg</sub>(n):** expected time over all inputs of size n, assuming a probability distribution of inputs: T<sub>avg</sub>(n) = Σ P(I)·t(I).

**Example 1 - linear search for key x in A[1..n]**

- Best case: x is A[1] → 1 comparison → Θ(1).
- Worst case: x is last or absent → n comparisons → **Θ(n)**.
- Average case (x present, equally likely in each position): (1 + 2 + … + n)/n = **(n + 1)/2** → Θ(n).

**Example 2 - insertion sort**

- Best case (already sorted): n − 1 comparisons → Θ(n).
- Worst case (reverse sorted): Σ (j − 1) = n(n − 1)/2 → **Θ(n²)**.
- Average case: each element moves past about half the sorted part → n²/4 → Θ(n²).

**Why worst case is preferred**

1. It is a **guarantee** - the algorithm will never take longer (important for real-time, safety-critical systems).
2. For many algorithms the worst case **occurs often** (e.g., searching for an absent key).
3. The average case is often **as bad as the worst case** (insertion sort: both Θ(n²)).
4. Average-case analysis needs an assumed **input distribution**, which may not hold in practice, and is mathematically harder.

### Q5 (B). Explain the time and space complexity of an algorithm. How are they measured in practice (program performance measurement)? <span class="m">6 Marks</span>

**Space complexity S(P)** = memory needed to run the program = **fixed part c** (instruction space, simple variables, constants - independent of input) + **variable part S<sub>P</sub>(n)** (space depending on instance: dynamic arrays, recursion stack). Example: recursive sum of n elements needs a stack of depth n → S(n) = O(n); iterative sum needs O(1).

**Time complexity T(P)** = compile time (ignored) + run time. Measured by **counting operations**:

- *Step count method:* count program steps (each statement = 1 step; loop body × iterations). E.g., `for i = 1 to n: s = s + a[i]` → 2n + 3 steps.
- *Operation count:* count only the key operation (comparisons in sorting).
- Then express asymptotically (O, Ω, Θ).

**Program performance measurement (in practice)**

1. **Analytical** - operation/step counts and asymptotic notation (machine independent).
2. **Experimental (timing)** - run the program on inputs of growing size and measure elapsed time with a clock, e.g., `clock()` / `System.nanoTime()`:

```
start = clock();
for (r = 0; r < repetitions; r++) sort(a, n);   // repeat for short runs
elapsed = (clock() - start) / repetitions;
```

   - Repeat runs because clock resolution is coarse; choose inputs for worst/average case (e.g., reverse-sorted, random); plot time vs n and compare with predicted growth.
3. **Profilers and counters** - gprof, perf: time per function, cache misses; **memory profilers** (Valgrind) for space.

Factors affecting measured time: processor speed, compiler optimisation, cache, other processes - hence asymptotic analysis is used for comparing algorithms, measurement for tuning programs.

### Q6 (A). Solve the recurrence T(n) = 2T(n/2) + n using the Substitution Method. <span class="m">6 Marks</span>

**Step 1 - Guess:** T(n) = O(n log n), i.e., T(n) ≤ c·n log₂ n for a suitable constant c > 0 and n ≥ n₀.

**Step 2 - Induction hypothesis:** assume the bound holds for all m < n, in particular for m = ⌊n/2⌋: T(n/2) ≤ c(n/2) log₂(n/2).

**Step 3 - Substitute:**

T(n) = 2T(n/2) + n
≤ 2·c(n/2) log₂(n/2) + n
= c·n (log₂ n − log₂ 2) + n
= c·n log₂ n − c·n + n
= c·n log₂ n − (c − 1)n
**≤ c·n log₂ n**, provided c ≥ 1.

**Step 4 - Boundary condition:** take T(1) = 1. For n = 1, c·1·log 1 = 0 < T(1), so the bound fails at n = 1; we only need it for n ≥ n₀. Choose n₀ = 2: T(2) = 2T(1) + 2 = 4 ≤ c·2 log₂2 = 2c → c ≥ 2. T(3) = 2T(1) + 3 = 5 ≤ c·3 log₂3 ≈ 4.75c → true for c ≥ 2.
So with **c = 2, n₀ = 2**, T(n) ≤ 2n log₂ n for all n ≥ 2.

**Step 5 - Lower bound (similarly):** assume T(n/2) ≥ d(n/2) log(n/2) → T(n) ≥ d·n log n − d·n + n ≥ d·n log n for d ≤ 1.

**Result: T(n) = Θ(n log n).** (Agrees with Master theorem case 2: a = 2, b = 2, n<sup>log_b a</sup> = n = f(n).)

### Q6 (B). Use the Recursion-Tree Method to solve T(n) = 3T(n/4) + cn². <span class="m">6 Marks</span>

Each node costs c × (size)². The root has 3 children each of size n/4.

<pre>
 Level 0:                 c n^2                              -> c n^2
                     /       |       \
 Level 1:     c(n/4)^2   c(n/4)^2   c(n/4)^2                 -> (3/16) c n^2
               / | \       / | \      / | \
 Level 2:   9 nodes of c(n/16)^2                             -> (3/16)^2 c n^2
   ...
 Level i:   3^i nodes of c(n/4^i)^2                          -> (3/16)^i c n^2
   ...
 Leaves (depth log_4 n):  3^(log_4 n) = n^(log_4 3) nodes     -> Theta(n^0.79)
</pre>

- Sub-problem size at depth i = n/4<sup>i</sup> → reaches 1 when i = **log₄ n** (tree height).
- Cost of level i = 3<sup>i</sup> · c(n/4<sup>i</sup>)² = **(3/16)<sup>i</sup> cn²**.
- Number of leaves = 3<sup>log₄ n</sup> = **n<sup>log₄ 3</sup>** ≈ n<sup>0.79</sup>, each Θ(1).

**Sum:**

T(n) = Σ<sub>i=0</sub><sup>log₄n − 1</sup> (3/16)<sup>i</sup> cn² + Θ(n<sup>log₄3</sup>)
< Σ<sub>i=0</sub><sup>∞</sup> (3/16)<sup>i</sup> cn² + Θ(n<sup>log₄3</sup>)
= cn² / (1 − 3/16) + Θ(n<sup>log₄3</sup>)
= **(16/13) cn²** + Θ(n<sup>0.79</sup>) = **O(n²)**.

Since the root alone costs cn², T(n) = Ω(n²). **Hence T(n) = Θ(n²).**

**Verification by substitution:** guess T(n) ≤ d n²: T(n) ≤ 3d(n/4)² + cn² = (3/16)dn² + cn² ≤ dn² when d ≥ (16/13)c. ✔

### Q7 (A). Explain the structure of a Binomial heap and its properties. How are two binomial trees of the same order linked? <span class="m">6 Marks</span>

**Binomial tree B<sub>k</sub>** (defined recursively): B₀ is a single node; B<sub>k</sub> consists of two B<sub>k−1</sub> trees linked so that the root of one becomes the **leftmost child** of the root of the other.

**Properties of B<sub>k</sub>:** (1) **2<sup>k</sup> nodes**; (2) height **k**; (3) exactly **C(k, i)** nodes at depth i (hence the name); (4) root has degree k, the largest of any node; its children, left to right, are roots of B<sub>k−1</sub>, B<sub>k−2</sub>, …, B₀.

<pre>
 B0   B1     B2          B3
 o    o      o           o
      |     /|          /|\
      o    o o         o o o
           |          /| |
           o         o o o
                     |
                     o
</pre>

**Binomial heap H:** a set (root list) of binomial trees such that

1. Each tree is **min-heap ordered** (key of node ≥ key of parent).
2. There is **at most one binomial tree of each degree** k. Hence an n-node heap has at most ⌊log₂ n⌋ + 1 trees - they correspond to the 1-bits of n in binary (e.g., n = 13 = 1101₂ → B₃, B₂, B₀).
3. Roots are kept in a linked **root list** in increasing order of degree. Each node stores key, degree, parent, child (leftmost), sibling.

**Linking two trees of the same order (BINOMIAL-LINK(y, z))** - makes y a child of z, where key[z] ≤ key[y]:

```
BINOMIAL-LINK(y, z)
   p[y]       ← z
   sibling[y] ← child[z]
   child[z]   ← y
   degree[z]  ← degree[z] + 1
```

Two B<sub>k−1</sub> trees become one B<sub>k</sub> in **O(1)** time; the root with the smaller key stays as root.

**Operations:** Make-heap O(1); Find-min O(log n) (scan roots); **Union** O(log n) - merge root lists by degree and link equal-degree trees like binary addition with carries; Insert O(log n) (union with one-node heap); Extract-min O(log n) (remove min root, reverse its children into a new heap, union); Decrease-key O(log n) (bubble up); Delete O(log n).

### Q7 (B). Compare Leftist heaps and Skew heaps with respect to structure, merge operation and amortized cost. <span class="m">6 Marks</span>

| Basis | Leftist heap | Skew heap |
|---|---|---|
| Structure | Binary tree with heap order **and** leftist property npl(left) ≥ npl(right) | Binary tree with heap order only - **no structural condition** |
| Extra field | Each node stores **npl** (null path length) | No extra field |
| Right path | Guaranteed short: ≤ log₂(n + 1) nodes | Can be long (up to O(n)) in a single operation |
| Merge | Merge along right paths recursively; on the way back, **swap children only if npl(left) < npl(right)**; update npl | Merge along right paths; **always swap** left and right children of every node on the merge path (except possibly the last) |
| Merge cost | **O(log n) worst case** | **O(log n) amortized**; single merge may be O(n) |
| Insert / delete-min | O(log n) worst case (both use merge) | O(log n) amortized |
| Code | Slightly longer (maintain npl) | Simpler, self-adjusting |
| Analogy | Like AVL (balanced by condition) | Like splay tree (self-adjusting) |

**Merge example (both):** merge H1 (root 3) and H2 (root 6): since 3 < 6, keep 3 as root and recursively merge its right subtree with H2; then leftist swaps if npl rule is violated, skew always swaps.

**Amortized analysis of skew heap:** a node is *heavy* if its right subtree has more than half the nodes of its subtree. Potential Φ = number of heavy right nodes. A right path has at most log n light nodes; each heavy node on the path becomes light after the swap, paying for its own cost. So the amortized cost of merge ≤ 3 log n = **O(log n)**.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain asymptotic notations (Big-O, Omega, Theta) with graphs and examples. <span class="m">12 Marks</span>

**Purpose:** describe the growth rate of running time for large n, ignoring constant factors and lower-order terms, so algorithms can be compared independent of machine.

**1. Big-O - asymptotic upper bound**

f(n) = O(g(n)) ⟺ ∃ c > 0, n₀ > 0 : 0 ≤ f(n) ≤ c·g(n) ∀ n ≥ n₀.

<pre>
   ^             c.g(n)
   |            /
   |          /   f(n)
   |        / _.-'
   |      /.-'
   |    .'/
   |  .' /
   +----|---------------> n
        n0     f(n) stays below c.g(n) after n0
</pre>

*Example:* f(n) = 3n² + 5n + 2. For n ≥ 6, 5n + 2 ≤ n² → f(n) ≤ 4n². So f(n) = **O(n²)** with c = 4, n₀ = 6. Also f(n) = O(n³) (loose bound).

**2. Big-Omega - asymptotic lower bound**

f(n) = Ω(g(n)) ⟺ ∃ c > 0, n₀ : 0 ≤ c·g(n) ≤ f(n) ∀ n ≥ n₀.

<pre>
   ^        f(n)
   |       /
   |     /     c.g(n)
   |   /   _.-'
   |  / .-'
   | /.'
   +----|---------------> n
        n0     f(n) stays above c.g(n) after n0
</pre>

*Example:* 3n² + 5n + 2 ≥ 3n² for all n ≥ 1 → **Ω(n²)** with c = 3, n₀ = 1.

**3. Big-Theta - tight bound**

f(n) = Θ(g(n)) ⟺ ∃ c₁, c₂ > 0, n₀ : 0 ≤ c₁g(n) ≤ f(n) ≤ c₂g(n) ∀ n ≥ n₀.

<pre>
   ^          c2.g(n)
   |         /   f(n)
   |       /  _/     c1.g(n)
   |     / _/   _.-'
   |   /_/ _.-'
   |  //.-'
   +----|---------------> n
        n0    f(n) sandwiched between c1.g(n) and c2.g(n)
</pre>

*Example:* 3 ≤ (3n² + 5n + 2)/n² ≤ 4 for n ≥ 6 → **Θ(n²)** with c₁ = 3, c₂ = 4, n₀ = 6.
*Example:* ½n² − 3n = Θ(n²) with c₁ = 1/14, c₂ = 1/2, n₀ = 7.

**Theorem:** f(n) = Θ(g(n)) ⟺ f(n) = O(g(n)) and f(n) = Ω(g(n)).

**4. Little-o and little-omega (strict bounds):** f = o(g) if f(n)/g(n) → 0 (e.g., 2n = o(n²)); f = ω(g) if f(n)/g(n) → ∞ (e.g., n²/2 = ω(n)).

**Properties:** transitivity (f = O(g), g = O(h) ⇒ f = O(h)); reflexivity (f = Θ(f)); symmetry (f = Θ(g) ⇔ g = Θ(f)); transpose symmetry (f = O(g) ⇔ g = Ω(f)); for polynomials, a<sub>k</sub>n<sup>k</sup> + … = Θ(n<sup>k</sup>).

**Common growth rates (slow → fast):** 1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n!

| n | log n | n log n | n² | 2ⁿ |
|---|---|---|---|---|
| 10 | 3.3 | 33 | 100 | 1024 |
| 100 | 6.6 | 664 | 10⁴ | 1.3 × 10³⁰ |
| 1000 | 10 | 9966 | 10⁶ | ≈ 10³⁰¹ |

**Use in analysis:** linear search worst case Θ(n); binary search Θ(log n); merge sort Θ(n log n) in all cases; insertion sort O(n²) and Ω(n).

### Q8 (B). Solve T(n) = T(n/3) + T(2n/3) + n using the Recursion-Tree and Substitution Methods. <span class="m">12 Marks</span>

**Part 1 - Recursion tree**

<pre>
 Level 0:                       n                                  -> n
                          /           \
 Level 1:             n/3             2n/3                          -> n
                     /    \          /    \
 Level 2:         n/9    2n/9     2n/9    4n/9                      -> n
                  ...                       ...
 shortest path (always n/3):  depth log_3 n
 longest path (always 2n/3):  depth log_{3/2} n
</pre>

- Every full level costs exactly **n** (n/3 + 2n/3 = n; level 2: n/9 + 2n/9 + 2n/9 + 4n/9 = n).
- The leftmost branch reaches size 1 at depth **log₃ n**; the rightmost at depth **log<sub>3/2</sub> n**.
- Levels 0 … log₃ n are complete → T(n) ≥ n log₃ n = **Ω(n log n)**.
- There are at most log<sub>3/2</sub> n + 1 levels, each costing ≤ n → T(n) ≤ n log<sub>3/2</sub> n + n = **O(n log n)**.
- (Leaves: the tree is not complete, so leaf count is less than 2<sup>log_{3/2} n</sup>; leaf cost does not change the bound here.)

**Guess:** T(n) = Θ(n log n).

**Part 2 - Substitution (upper bound)**

Hypothesis: T(m) ≤ d·m lg m for all m < n (lg = log₂).

T(n) ≤ d(n/3) lg(n/3) + d(2n/3) lg(2n/3) + n
= d(n/3)(lg n − lg 3) + d(2n/3)(lg n − lg(3/2)) + n
= d·n lg n − d[(n/3) lg 3 + (2n/3) lg(3/2)] + n
= d·n lg n − d·n[(1/3) lg 3 + (2/3) lg 3 − (2/3) lg 2] + n
= d·n lg n − d·n[lg 3 − 2/3] + n
**≤ d·n lg n**, if d·(lg 3 − 2/3) ≥ 1, i.e., **d ≥ 1/(lg 3 − 2/3) ≈ 1.09**.

So T(n) = O(n lg n).

**Lower bound:** assume T(m) ≥ e·m lg m. Same algebra gives T(n) ≥ e·n lg n − e·n(lg 3 − 2/3) + n ≥ e·n lg n if e ≤ 1/(lg 3 − 2/3) ≈ 1.09. So T(n) = Ω(n lg n).

**Result: T(n) = Θ(n log n).** (Unequal splits still give n log n because every level does Θ(n) work and the depth is logarithmic.)

### Q9 (A). Explain Fibonacci heaps: structure, insert, union, extract-min and decrease-key with amortized costs. <span class="m">12 Marks</span>

**Structure**

- A collection of **min-heap-ordered trees** (not necessarily binomial). Roots kept in a **circular doubly linked root list**; pointer **min[H]** to the minimum root; n[H] = number of nodes.
- Each node x: key, p[x], child[x] (any one child), left[x], right[x] (circular sibling list), **degree[x]**, **mark[x]** (true if x has lost a child since it last became a child of another node).
- Operations are "lazy": work is postponed until extract-min.

<pre>
 min[H]
   |
   v
  (3) <-> (17) <-> (24) <-> (23) <-> (7)      root list (circular)
  /|\      |       / \
(18)(52)(38)(30)  (26*)(46)                   * = marked node
 |        |        |
(39)     (41)     (35)
</pre>

**Potential function:** Φ(H) = **t(H) + 2m(H)** (t = number of roots, m = number of marked nodes). Amortized cost = actual cost + ΔΦ.

**1. Insert(x)** - create a one-node tree, add it to the root list, update min. Actual O(1); ΔΦ = +1 → **O(1) amortized**.

**2. Union(H₁, H₂)** - concatenate the two root lists, min = smaller of the two mins. ΔΦ = 0 → **O(1)**.

**3. Find-min** - return min[H] → O(1).

**4. Extract-min**

1. Remove min node z; add each of its children to the root list.
2. **Consolidate:** use an array A[0..D(n)]; for each root w with degree d, while A[d] is occupied by y, **link** the root with the larger key under the other (Fib-Heap-Link: remove y from root list, make it a child of x, clear mark[y], degree[x]++), d++; store result in A[d].
3. Rebuild root list from A and find the new min.

Actual cost O(D(n) + t(H)); after consolidation at most D(n) + 1 roots → amortized **O(D(n)) = O(log n)**, where D(n) ≤ ⌊log<sub>φ</sub> n⌋ (φ = 1.618).

**5. Decrease-key(x, k)**

1. key[x] ← k. If heap order with parent y is not violated, stop.
2. Else **CUT(x, y):** remove x from y's child list, add x to root list, mark[x] = false.
3. **CASCADING-CUT(y):** if y is unmarked, mark it (it has lost one child); if y is already marked, cut y too and continue with its parent - up to the first unmarked node or root.
4. Update min.

Actual cost O(c) for c cascading cuts; but each cut unmarks a node (−2 potential) and adds a root (+1) → amortized **O(1)**.

**6. Delete(x)** - decrease-key(x, −∞), then extract-min → O(log n) amortized.

**Why marks?** They ensure a node of degree k has at least F<sub>k+2</sub> ≥ φᵏ descendants, so maximum degree is O(log n).

| Operation | Binary heap | Binomial heap | Fibonacci heap (amortized) |
|---|---|---|---|
| Insert | O(log n) | O(log n) | **O(1)** |
| Find-min | O(1) | O(log n) | **O(1)** |
| Extract-min | O(log n) | O(log n) | **O(log n)** |
| Union | O(n) | O(log n) | **O(1)** |
| Decrease-key | O(log n) | O(log n) | **O(1)** |
| Delete | O(log n) | O(log n) | O(log n) |

**Applications:** Dijkstra's shortest paths → O(E + V log V); Prim's MST → O(E + V log V).

### Q9 (B). Describe Deaps and Min-Max heaps with insertion and delete-min. Explain how Lazy-Binomial heaps differ from Binomial heaps. <span class="m">12 Marks</span>

**A. Min-Max heap**

Complete binary tree; root level (0) is a **min level**, level 1 a **max level**, alternating. Root = minimum; max = larger child of root.

<pre>
 level 0 (min):                 7
 level 1 (max):          70           40
 level 2 (min):       30     9     10     15
 level 3 (max):     45 50  30 20  12
</pre>

**Insertion of x** (place at next free leaf position, then verify):

1. Let p be the parent of the new node.
2. If p is on a **min level**: if x < p → swap x with p and then **VerifyMin** (move x up through min levels, i.e., compare with grandparents, while x < grandparent). Else → **VerifyMax** from the new position (move up through max levels while x > grandparent).
3. If p is on a **max level**: if x > p → swap and VerifyMax upward via grandparents; else VerifyMin.
4. Time O(log n) - only grandparents are compared.

*Example:* insert 5 into the heap above. The next free position is the right child of 10 (level 3). Its parent 10 is on a **min level** and 5 < 10 → swap (10 moves down to level 3). Now VerifyMin from 10's old position: grandparent is the root 7 and 5 < 7 → swap. **5 becomes the root**, 7 moves to level 2. Heap property holds.

**Delete-min:**

1. Remove root; take the last leaf x out (heap shrinks).
2. Reinsert x at the root: if root has no children, done. Otherwise find **k = smallest among children and grandparents** of the root.
3. If x ≤ key[k], place x at root. Else if k is a **child**, place k at root and x at k's position (done - k's position has no grandchildren on a min level). If k is a **grandchild**: move k to root; if x > parent of k, swap x with that parent (a max node); continue the trickle-down from k's position.
4. O(log n). Delete-max is symmetric starting at the larger child of the root.

**B. Deap (double-ended heap)**

- Complete binary tree whose **root is empty**.
- **Left subtree is a min-heap**, **right subtree is a max-heap**.
- For every node i in the min-heap, let j be its **corresponding node** in the max-heap (same position; if it does not exist, use its parent): **key(i) ≤ key(j)**.

<pre>
                    ( empty )
             /                    \
         5 (min-heap)          45 (max-heap)
        /     \                /       \
      10       8            25          40
     /  \     /  \         /  \
   15   19   9   30      20   22
</pre>

**Insertion:** place x at the next free position n.

1. If n is in the **max-heap**, let i = its corresponding min-heap node. If x < key(i): move key(i) to position n and **MinInsert** x upward in the min-heap; else **MaxInsert** x at n (bubble up in max-heap).
2. If n is in the **min-heap**, let j = corresponding max node. If x > key(j): move key(j) to n and MaxInsert x in the max-heap; else MinInsert x at n.
O(log n).

**Delete-min:** min is the root of the left subtree. Remove it; take the last element t out; push the "hole" down the min-heap by moving the smaller child up until a leaf; then insert t at that leaf position using the deap insertion rule (compare with corresponding max node). O(log n). Delete-max is symmetric.

**C. Lazy-Binomial heap vs Binomial heap**

| Basis | Binomial heap | Lazy-binomial heap |
|---|---|---|
| Root list | At most one tree of each degree, kept consolidated | Any number of trees of the same degree allowed |
| Insert | Union with one-node heap → link equal degrees → O(log n) | Just add the node to the root list → **O(1)** |
| Union / meld | Merge + carry-linking → O(log n) | Concatenate root lists → **O(1)** |
| Delete-min | O(log n) worst case | Remove min, add children to list, then **consolidate** (link equal-degree trees) → O(n) worst case, **O(log n) amortized** |
| Find-min | O(log n) (scan ≤ log n roots) or O(1) with pointer | O(1) with min pointer |
| Analysis | Worst-case bounds | Amortized (potential = number of trees) |

Lazy-binomial heaps are the stepping stone to Fibonacci heaps (which add cuts and marks to get O(1) decrease-key).
