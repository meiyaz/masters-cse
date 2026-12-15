@unit ALGORITHMS IN COMPUTING & COMPLEXITY ANALYSIS
@topic Algorithms and algorithms as a technology | c1:Q1; a1:A-I Q1
- Algorithm: finite, definite, effective steps from input to output.
- A better algorithm on slow hardware beats a poor one on fast hardware (insertion sort 2n² vs merge sort 50 n lg n).

@topic Time and space complexity; program performance measurement | c1:Q5 (B); a1:A-I Q3
- Space = fixed part + instance-dependent part (recursion stack). Time by step counts or operation counts, expressed asymptotically.
- Measurement: run on growing n, repeat for clock resolution, plot against predicted growth; profilers.

@topic Asymptotic analysis and notation | c1:Q2; c1:Q8 (A); a1:A-I Q2
- O (upper), Ω (lower), Θ (tight), o, ω. Growth order 1 < log n < n < n log n < n² < 2ⁿ < n!.

@topic Average-case and worst-case analysis; importance of efficient algorithms | c1:Q5 (A)
- Worst case is a guarantee and often typical; average case needs an input distribution.

@topic Recurrences: substitution and recursion-tree methods | c1:Q6 (A); c1:Q6 (B); c1:Q8 (B); a1:A-I Q4
- Substitution: guess and prove by induction (with exact hypothesis form). Recursion tree: cost per level × number of levels. Master theorem for aT(n/b) + f(n).

@topic Data structures and algorithms | a1:A-I Q3
- The right data structure decides the running time (heap for Dijkstra, union-find for Kruskal, B-tree for disks).

@unit HEAP STRUCTURES
@topic Min-max heaps | c1:Q3; c1:Q9 (B); a1:A-I Q5
- Alternating min/max levels; root = min, max among root's children; insert by VerifyMin/VerifyMax via grandparents; O(log n).

@topic Deaps | c1:Q9 (B)
- Empty root, left min-heap, right max-heap, key(i) ≤ key(corresponding j).

@topic Leftist heaps | c1:Q4; c1:Q7 (B)
- npl(left) ≥ npl(right); short right path ≤ log(n + 1); merge along right paths O(log n).

@topic Binomial heaps | c1:Q7 (A)
- Forest of Bₖ trees, at most one per degree; Bₖ has 2ᵏ nodes; link in O(1); union like binary addition O(log n).

@topic Fibonacci heaps | c1:Q9 (A)
- Lazy root list; potential t + 2m; insert, union, decrease-key O(1) amortized; extract-min O(log n); cascading cuts with marks.

@topic Skew heaps | c1:Q7 (B)
- Self-adjusting leftist heap without npl; always swap children on the merge path; O(log n) amortized.

@topic Lazy-binomial heaps | c1:Q9 (B)
- Binomial trees without consolidation until delete-min; insert/meld O(1); delete-min O(log n) amortized.

@unit SEARCH STRUCTURES
@topic Binary search trees | c2:Q1; a2:A-II Q1
- Left < node < right; search/insert/delete O(h); worst O(n).

@topic AVL trees | c2:Q2; c2:Q5 (A); a2:A-II Q1
- |BF| ≤ 1; LL, RR, LR, RL rotations; height ≤ 1.44 log n.

@topic 2-3 trees and 2-3-4 trees | c2:Q5 (B); c2:Q6 (B); a2:A-II Q2
- All leaves same level; insertion splits full nodes (middle key up); deletion borrows or merges.

@topic Red-black trees | c2:Q6 (A); c2:Q6 (B); a2:A-II Q3
- Five colour properties; height ≤ 2 log(n + 1); insert fix-up by recolouring and ≤ 2 rotations; equivalent to 2-3-4 trees.

@topic B-trees | c2:Q8 (B); a2:A-II Q3
- Order m: ≤ m children, ≥ ⌈m/2⌉; split median up on overflow; borrow/merge on underflow; disk indexes.

@topic Splay trees and tries | c2:Q8 (A); a2:A-II Q4
- Splay: zig, zig-zig, zig-zag to root; O(log n) amortized. Trie: prefix tree, O(key length) search.

@unit GREEDY & DIVIDE AND CONQUER
@topic Quicksort | c2:Q4; c2:Q7 (A); a2:A-II Q5
- Partition around pivot; average Θ(n log n), worst Θ(n²); randomised pivot.

@topic Strassen's matrix multiplication | c2:Q7 (B); a2:A-II Q5
- 7 multiplications of half-size matrices; T(n) = 7T(n/2) + cn² = Θ(n^2.81).

@topic Convex hull | c2:Q9 (A)
- Divide by median x, recursive hulls, merge with upper and lower tangents; O(n log n). QuickHull alternative.

@topic Tree-vertex splitting | c2:Q9 (A)
- Greedy post-order: place a booster at child v when d(v) + w(u, v) > δ; O(n).

@topic Job sequencing with deadlines | c2:Q3; c2:Q9 (B); a3:A-III Q1
- Sort by profit; place each job in the latest free slot ≤ deadline.

@topic Optimal storage on tapes | c2:Q9 (B); a3:A-III Q2
- Store in increasing order of length to minimise mean retrieval time.

@unit DYNAMIC PROGRAMMING AND BACKTRACKING
@topic Multistage graphs | a3:A-III Q3
- cost(i, j) = min { c(j, l) + cost(i + 1, l) }; forward or backward approach; Θ(V + E).

@topic 0/1 knapsack using dynamic programming | a3:A-III Q3
- Sets of (profit, weight) pairs with purging of dominated pairs; or table f[i][y] in O(nm).

@topic Flow shop scheduling | a3:A-III Q4
- Two processors: Johnson's rule gives the optimal order; m ≥ 3 is NP-hard.

@topic 8-queens problem | a3:A-III Q4
- Backtracking with Place(k, i): no same column and |xᵢ − xⱼ| ≠ |i − j|; e.g., (4, 6, 8, 2, 7, 1, 3, 5).

@topic Graph colouring | a3:A-III Q5
- m-colouring by backtracking; NextValue picks the next legal colour; chromatic number = smallest m.

@topic Knapsack using backtracking | a3:A-III Q5
- Explore include/exclude tree in ratio order; prune when the fractional upper bound ≤ best found.
