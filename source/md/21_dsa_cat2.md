
<div class="pb"></div>

## DSA - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 18-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: search trees · CO4: algorithm design</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define a binary search tree. State its worst-case search time. <span class="m">2 Marks</span>

A **binary search tree (BST)** is a binary tree in which, for every node x, all keys in the **left subtree are less than** key[x] and all keys in the **right subtree are greater than** key[x]; both subtrees are themselves BSTs. (In-order traversal gives sorted order.)

**Worst-case search time: O(n)** - when the tree degenerates into a chain (e.g., keys inserted in sorted order) and height = n − 1. In general search is O(h); for a balanced tree h = O(log n).

### Q2. What is the balance factor of an AVL tree? List the rotations used to restore balance. <span class="m">2 Marks</span>

**Balance factor BF(x) = height(left subtree) − height(right subtree)**; in an AVL tree every node must have BF ∈ {−1, 0, +1}.

**Rotations:** (1) **LL** - single right rotation; (2) **RR** - single left rotation; (3) **LR** - left rotation at child then right rotation at node (double); (4) **RL** - right rotation at child then left rotation at node (double).

### Q3. Define the job sequencing with deadlines problem. <span class="m">2 Marks</span>

Given n jobs, each job i has a **deadline dᵢ** and a **profit pᵢ > 0** that is earned only if the job is completed by its deadline. Each job takes **one unit of time** and only **one machine** is available. A **feasible solution** is a subset J of jobs that can all be completed by their deadlines; the aim is to find the feasible subset with **maximum total profit Σ pᵢ (i ∈ J)**. Solved by the greedy method (take jobs in decreasing order of profit, keep if still feasible).

### Q4. State the worst-case and average-case time complexity of Quicksort. <span class="m">2 Marks</span>

- **Worst case: Θ(n²)** - when partitioning is always maximally unbalanced (e.g., sorted input with first/last element as pivot): T(n) = T(n − 1) + Θ(n).
- **Average case: Θ(n log n)** (≈ 1.39 n log₂ n comparisons); best case also Θ(n log n).

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain AVL tree insertion with all four rotations. Insert 20, 30, 40, 50, 60, 70 into an empty AVL tree. <span class="m">6 Marks</span>

**Insertion:** insert as in a BST, then go back up towards the root updating heights and balance factors. At the first node A with |BF| = 2, apply a rotation depending on where the new node went:

<pre>
 LL (insert in left of left)      RR (insert in right of right)
      A(+2)          B               A(-2)              B
     /             /   \               \              /   \
    B(+1)   ==>   x     A     ==>       B(-1)  ==>   A     x
   /                                     \
  x           single RIGHT rotation        x     single LEFT rotation

 LR (left child, its right)       RL (right child, its left)
      A(+2)        A          x      A(-2)      A            x
     /            /         /  \       \          \        /  \
    B(-1)  ==>   x    ==>  B    A       B(+1) ==>   x ==> A    B
     \          /                      /             \
      x        B     left at B,       x               B   right at B,
                     then right at A                      then left at A
</pre>

**Inserting 20, 30, 40, 50, 60, 70**

| Step | Insert | Tree before fixing (BF) | Action | Tree after |
|---|---|---|---|---|
| 1 | 20 | 20 | - | 20 |
| 2 | 30 | 20(−1) → 30 | balanced | 20 → right 30 |
| 3 | 40 | 20(−2), 30(−1), 40 | **RR at 20** (left rotation) | 30 (20, 40) |
| 4 | 50 | 30(−1), 40(−1), 50 | balanced | 30 (20, 40 → right 50) |
| 5 | 60 | 40(−2), 50(−1), 60 | **RR at 40** | 30 (20, 50 (40, 60)) |
| 6 | 70 | 30(−2): left ht 1, right ht 3; 50(−1) | **RR at 30** | 50 (30 (20, 40), 60 (−, 70)) |

<pre>
 After 40:      After 60:            Final (after 70):
    30             30                      50
   /  \           /  \                   /    \
  20   40        20   50               30      60
                     /  \             /  \       \
                    40   60          20   40      70
</pre>

Final AVL tree: root **50**; height 2; BF(50) = 0, BF(30) = 0, BF(60) = −1. (Only RR cases arose because the keys were inserted in increasing order.)

### Q5 (B). Describe insertion and deletion in a 2-3 tree with suitable examples. <span class="m">6 Marks</span>

**2-3 tree:** every internal node is a **2-node** (1 key, 2 children) or a **3-node** (2 keys, 3 children); all leaves are at the **same level**; keys in a node are sorted and separate the subtrees. Height is between log₃ n and log₂ n → search, insert, delete O(log n).

**Insertion**

1. Search for the key; insertion always happens at a **leaf**.
2. If the leaf is a 2-node → put the key in it (becomes a 3-node). Done.
3. If the leaf is a 3-node → it temporarily has 3 keys: **split** into two 2-nodes with the smallest and largest key, and **promote the middle key** to the parent. If the parent overflows, split it too; if the root splits, a new root is created (tree grows in height at the top).

*Example:* insert 10, 20, 30, 40, 50.

<pre>
 10      10 20     10 20 30 -> split      [20]          [20]            [20 40]
                                         /    \        /    \           /   |   \
                                       [10]  [30]    [10] [30 40]    [10] [30] [50]
                                                     insert 40       insert 50: [30 40 50] splits,
                                                                     40 goes up to parent
</pre>

**Deletion**

1. If the key is in an internal node, swap it with its **in-order successor** (always in a leaf) and delete from the leaf.
2. If the leaf still has a key (was a 3-node) → done.
3. If the leaf becomes empty (**underflow**):
   - **Redistribute (borrow):** if an adjacent sibling is a 3-node, move the separating key from the parent down and the sibling's nearest key up.
   - **Merge:** if the sibling is a 2-node, combine the sibling and the separating key from the parent into one 3-node; the parent loses a key and may underflow - repeat upward. If the root becomes empty, remove it (height decreases).

*Example:* from tree [20 40] with leaves [10], [30], [50]: delete 50 → leaf empty; sibling [30] is a 2-node → merge [30 40]; parent becomes [20] with children [10], [30 40]. Delete 10 next → sibling [30 40] is a 3-node → borrow: 20 comes down, 30 goes up → root [30], leaves [20], [40].

### Q6 (A). Explain the properties of a red-black tree and its insertion procedure with an example. <span class="m">6 Marks</span>

**Red-black tree** - a BST with one extra bit per node (colour) satisfying:

1. Every node is **red or black**.
2. The **root is black**.
3. Every leaf (NIL) is **black**.
4. A **red node has black children** (no two reds in a row).
5. Every path from a node to its descendant NILs has the **same number of black nodes** (black-height).

⇒ height ≤ 2 log₂(n + 1), so operations are O(log n).

**Insertion procedure**

1. Insert z as in a BST and colour it **red** (does not change black-height).
2. If z's parent is black → done. If the parent is red, property 4 is violated → **RB-INSERT-FIXUP** (parent p is a left child of grandparent g; mirror cases for right):
   - **Case 1 - uncle y is red:** recolour p and y black, g red; move z to g and repeat.
   - **Case 2 - uncle black, z is a right child (triangle):** z = p; **left-rotate(z)** → becomes Case 3.
   - **Case 3 - uncle black, z is a left child (line):** colour p black, g red; **right-rotate(g)**.
3. Finally colour the root black. At most 2 rotations per insertion.

**Example: insert 10, 20, 30, 15**

<pre>
 10(B)       10(B)             (30 inserted: parent 20 red,      20(B)
              \                 uncle NIL black, line case)      /   \
              20(R)            -> recolour 20 black, 10 red,   10(R) 30(R)
                                  left-rotate at 10

 Insert 15: parent 10 red, uncle 30 red -> Case 1: 10,30 black; 20 red;
            root -> black again.
                 20(B)
                /    \
             10(B)   30(B)
                \
                15(R)
</pre>

### Q6 (B). Compare 2-3-4 trees and red-black trees. <span class="m">6 Marks</span>

A **2-3-4 tree** (B-tree of order 4) has 2-nodes, 3-nodes and 4-nodes (1, 2 or 3 keys) with all leaves at the same depth. A **red-black tree is a binary representation of a 2-3-4 tree**: a black node with its red children forms one 2-3-4 node.

<pre>
 2-3-4 node          Red-black equivalent
   [b]                   b(B)
   [a b]           b(B)        or      a(B)
                   /                     \
                 a(R)                    b(R)
   [a b c]               b(B)
                        /    \
                      a(R)   c(R)
</pre>

| Basis | 2-3-4 tree | Red-black tree |
|---|---|---|
| Node type | Multi-way: 1–3 keys, 2–4 children | Binary: 1 key, 2 children, 1 colour bit |
| Balance rule | All leaves at the same level (perfectly balanced) | Colour rules; height ≤ 2 log₂(n + 1) |
| Height | ≤ log₂(n + 1) | ≤ 2 log₂(n + 1) (black height = 2-3-4 height) |
| Insertion | Split full 4-nodes (top-down or bottom-up) | Recolouring (= split) and rotations |
| Split of 4-node | Middle key moves up | Colour flip: parent red, children black |
| Memory | Wastes space - every node sized for 3 keys/4 pointers | Compact uniform nodes |
| Implementation | Complex (different node types) | Simpler code, uses standard BST search |
| Use | Teaching model; basis of B-trees for disks | Libraries: C++ std::map, Java TreeMap, Linux kernel |

**Conclusion:** both give O(log n) search, insert and delete and are equivalent in structure; red-black trees are the practical in-memory implementation of 2-3-4 trees.

### Q7 (A). Explain the Quicksort algorithm with an example. Analyse its time complexity. <span class="m">6 Marks</span>

**Divide and conquer:** *Divide* - partition A[p..r] around a pivot x so that A[p..q−1] ≤ x ≤ A[q+1..r]; *Conquer* - sort both parts recursively; *Combine* - nothing (in place).

```
QUICKSORT(A, p, r)
  if p < r
     q = PARTITION(A, p, r)
     QUICKSORT(A, p, q-1); QUICKSORT(A, q+1, r)

PARTITION(A, p, r)          // Lomuto, pivot = A[r]
  x = A[r]; i = p - 1
  for j = p to r-1
      if A[j] <= x: i = i + 1; swap A[i], A[j]
  swap A[i+1], A[r]; return i+1
```

**Example:** A = [2, 8, 7, 1, 3, 5, 6, 4], pivot 4.
j scans: 2 ≤ 4 → i=1 [2 …]; 8, 7 skip; 1 ≤ 4 → swap with 8 → [2 1 7 8 …]; 3 ≤ 4 → swap with 7 → [2 1 3 8 7 5 6 4]; 5, 6 skip; finally swap 4 with 8 → **[2 1 3 | 4 | 7 5 6 8]**, q = 4. Recurse on [2 1 3] → [1 2 3] and [7 5 6 8] → [5 6 7 8]. Result **[1 2 3 4 5 6 7 8]**.

**Analysis** (partition costs Θ(n)):

- **Worst case:** splits of size n − 1 and 0 every time (sorted / reverse sorted input): T(n) = T(n − 1) + Θ(n) = Θ(n²).
- **Best case:** equal halves: T(n) = 2T(n/2) + Θ(n) = Θ(n log n).
- **Balanced but uneven split** (e.g., 9:1): T(n) = T(9n/10) + T(n/10) + cn; depth log<sub>10/9</sub> n, each level ≤ cn → Θ(n log n). Any constant-proportion split gives n log n.
- **Average case:** expected comparisons ≈ 2n ln n ≈ 1.39 n log₂ n → **Θ(n log n)**. Randomised pivot makes this expected time independent of input.
- **Space:** O(log n) stack on average (O(n) worst; reduced by recursing on the smaller part first).

### Q7 (B). Explain Strassen's matrix multiplication and derive its time complexity. <span class="m">6 Marks</span>

**Ordinary divide and conquer:** split A, B, C (n × n, n a power of 2) into four n/2 × n/2 blocks: C₁₁ = A₁₁B₁₁ + A₁₂B₂₁, etc. → 8 multiplications + 4 additions: T(n) = 8T(n/2) + Θ(n²) = Θ(n³) - no gain.

**Strassen's idea:** use only **7 multiplications** of n/2 × n/2 matrices (with 18 additions/subtractions):

| Product | Formula |
|---|---|
| P = M₁ | (A₁₁ + A₂₂)(B₁₁ + B₂₂) |
| Q = M₂ | (A₂₁ + A₂₂) B₁₁ |
| R = M₃ | A₁₁ (B₁₂ − B₂₂) |
| S = M₄ | A₂₂ (B₂₁ − B₁₁) |
| T = M₅ | (A₁₁ + A₁₂) B₂₂ |
| U = M₆ | (A₂₁ − A₁₁)(B₁₁ + B₁₂) |
| V = M₇ | (A₁₂ − A₂₂)(B₂₁ + B₂₂) |

C₁₁ = P + S − T + V, C₁₂ = R + T, C₂₁ = Q + S, C₂₂ = P + R − Q + U.

**Small check:** A = [[1, 2], [3, 4]], B = [[5, 6], [7, 8]]: P = 5·13 = 65, Q = 7·5 = 35, R = 1·(−2) = −2, S = 4·2 = 8, T = 3·8 = 24, U = 2·11 = 22, V = (−2)·15 = −30. C₁₁ = 65 + 8 − 24 − 30 = **19**, C₁₂ = −2 + 24 = **22**, C₂₁ = 35 + 8 = **43**, C₂₂ = 65 − 2 − 35 + 22 = **50** ✔ (= ordinary product).

**Derivation:** T(n) = 7T(n/2) + cn² for n > 1, T(1) = 1.

T(n) = cn² [1 + 7/4 + (7/4)² + … + (7/4)<sup>k−1</sup>] + 7ᵏ T(1), with k = log₂ n
≤ cn² (7/4)<sup>log₂ n</sup> · (constant) + 7<sup>log₂ n</sup>
= c′ n² · n<sup>log₂ 7 − 2</sup> + n<sup>log₂ 7</sup>  (since (7/4)<sup>log₂ n</sup> = n<sup>log₂ 7 − log₂ 4</sup>)
= **Θ(n<sup>log₂ 7</sup>) ≈ Θ(n<sup>2.81</sup>)**.

(Master theorem: a = 7, b = 2, f(n) = n² = O(n<sup>log₂7 − ε</sup>) → case 1.) Practical only for large n because of the extra additions and numerical stability issues.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain splay trees: splaying operations (zig, zig-zig, zig-zag) with examples. Add a note on Tries. <span class="m">12 Marks</span>

**Splay tree** - a self-adjusting BST (Sleator & Tarjan). After every access (search, insert, delete) the accessed node x is moved to the root by **splaying**. No balance information is stored. Frequently used items stay near the root. Any sequence of m operations costs **O(m log n)**, i.e., **O(log n) amortized** per operation (single operation may be O(n)).

**Splaying steps** - let p = parent of x and g = parent of p:

**1. Zig (p is the root):** one rotation of x over p.

<pre>
      p                x
     / \              / \
    x   C    ==>     A   p
   / \                  / \
  A   B                B   C
</pre>

**2. Zig-zig (x and p are both left children, or both right):** rotate **p over g first**, then **x over p**.

<pre>
        g                 x
       / \               / \
      p   D             A   p
     / \       ==>         / \
    x   C                 B   g
   / \                       / \
  A   B                     C   D
</pre>

**3. Zig-zag (x is a right child and p a left child, or vice versa):** rotate **x over p**, then **x over g**.

<pre>
      g                     x
     / \                  /   \
    p   D                p     g
   / \        ==>       / \   / \
  A   x                A   B C   D
     / \
    B   C
</pre>

Repeat until x is the root (a final zig if needed). Zig-zig roughly halves the depth of nodes on the access path - this gives the amortized bound.

**Example - search 1 in a left chain 5-4-3-2-1:**

<pre>
       5              5            1
      /              /              \
     4              4                4
    /      zig-zig /     zig-zig    / \
   3       at 1-2-3   1   at 1-4-5  2   5
  /        ==>         \   ==>       \
 2                      2             3
/                        \
1                         3
</pre>

The depth of the path is roughly halved; repeated accesses become cheap.

**Operations:** *Search* - BST search, then splay the found node (or last node visited). *Insert* - BST insert, splay the new node. *Delete* - splay x to root, remove it, splay the maximum of the left subtree to its root and attach the right subtree. *Split/Join* - easy using splay.

**Amortized analysis:** potential Φ = Σ log(size of subtree of each node); amortized cost of splaying x ≤ 3(rank(root) − rank(x)) + 1 = O(log n).

**Applications:** caches, memory allocators, network routers, implementations of sets/maps where access is skewed.

**Note on Tries (digital search trees)**

- A **trie** stores strings; each edge is labelled with a character; each node represents a **prefix**; a special end marker ($ or a flag) marks complete words.
- Search/insert/delete of a word of length m takes **O(m)** time - independent of number of words n.

<pre>
 Words: CAT, CAR, CART, DOG
           (root)
           /    \
          C      D
          |      |
          A      O
         / \     |
        T$  R$   G$
             |
             T$
</pre>

- **Variants:** compressed trie / Patricia tree (chains of single children merged), suffix trie/tree (all suffixes of a text), ternary search trie.
- **Advantages:** fast prefix search, sorted output by traversal, no collisions. **Disadvantage:** high memory (|Σ| pointers per node).
- **Applications:** autocomplete, spell checkers, IP routing (longest-prefix match), dictionaries, T9 predictive text.

### Q8 (B). Explain B-trees of order 5 with insertion and deletion operations on a suitable example. <span class="m">12 Marks</span>

**B-tree of order m** (here **m = 5**) - a balanced multi-way search tree used for disk-based storage:

1. Every node has at most **m = 5 children** and **m − 1 = 4 keys**.
2. Every non-root internal node has at least **⌈m/2⌉ = 3 children** (**2 keys**).
3. The root has at least 2 children (if not a leaf) - at least 1 key.
4. All leaves are at the **same level**.
5. Keys in a node are sorted; the subtree between keys kᵢ and kᵢ₊₁ holds keys between them.

Height ≈ log<sub>⌈m/2⌉</sub> n → few disk reads per search.

**Insertion** - find the leaf; insert the key in order. If the leaf has 5 keys (overflow), **split** it: the **median (3rd key)** goes up to the parent, left 2 and right 2 keys form two nodes. Splits may propagate up; a root split creates a new root.

**Example: insert 1, 7, 6, 2, 11, 4, 8, 13, 10, 5, 19, 9, 18, 24, 3, 12, 14, 20, 21, 16**

1. 1, 7, 6, 2 → leaf **[1 2 6 7]** (full).
2. Insert 11 → [1 2 6 7 11] overflow → median **6** goes up: root [6], leaves [1 2], [7 11].
3. Insert 4, 8, 13 → [1 2 4], [7 8 11 13].
4. Insert 10 → [7 8 10 11 13] overflow → median **10** up: root [6 10]; leaves [1 2 4], [7 8], [11 13].
5. Insert 5 → [1 2 4 5]; 19 → [11 13 19]; 9 → [7 8 9]; 18 → [11 13 18 19].
6. Insert 24 → [11 13 18 19 24] overflow → **18** up: root [6 10 18]; leaves [1 2 4 5], [7 8 9], [11 13], [19 24].
7. Insert 3 → [1 2 3 4 5] overflow → **3** up: root [3 6 10 18]; leaves [1 2], [4 5], [7 8 9], [11 13], [19 24].
8. Insert 12 → [11 12 13]; 14 → [11 12 13 14]; 20 → [19 20 24]; 21 → [19 20 21 24].
9. Insert 16 → [11 12 13 14 16] overflow → **13** goes up → root [3 6 10 13 18] has 5 keys → overflow → split root: **10** becomes new root.

<pre>
                           [10]
                 /                    \
            [3  6]                  [13  18]
          /   |   \               /    |     \
      [1 2] [4 5] [7 8 9]   [11 12] [14 16] [19 20 21 24]
</pre>

**Deletion** (minimum 2 keys in a non-root node)

1. **Key in a leaf with more than 2 keys** → simply remove. *Delete 20:* [19 20 21 24] → [19 21 24].
2. **Key in an internal node** → replace by its in-order predecessor or successor (from a leaf) and delete that from the leaf. *Delete 13:* replace by successor 14 → parent [14 18], leaf [16] now has only 1 key → underflow → step 3.
3. **Underflow - borrow** from an adjacent sibling with more than 2 keys through the parent: leaf [16] borrows from right sibling [19 21 24]: 18 comes down, 19 goes up → parent [14 19], leaves [16 18], [21 24].
4. **Underflow - merge** when both siblings have exactly 2 keys: combine the node, the sibling and the separating parent key into one node. *Delete 5:* leaf [4] underflows; siblings [1 2] and [7 8 9]; borrow from [7 8 9] (has 3 keys): 6 comes down, 7 goes up → parent [3 7], leaves [4 6], [8 9]. If later 4 is deleted, [6] with siblings [1 2] and [8 9] (both minimum) → **merge** [1 2] + 3 + [6] = [1 2 3 6]; parent loses 3 → [7]; parent underflows → borrow/merge at the next level; if the root becomes empty, the tree height shrinks.

**Complexities:** search, insert, delete O(log n) time and O(log<sub>m</sub> n) disk accesses. **Applications:** database indexes, file systems (B⁺-trees in NTFS, ext4, MySQL InnoDB).

### Q9 (A). Explain the divide-and-conquer convex hull algorithm. Add a note on tree-vertex splitting. <span class="m">12 Marks</span>

**Convex hull** of a set S of n points in the plane: the smallest convex polygon containing all points (imagine a rubber band around nails).

**Divide-and-conquer algorithm (merge hull)**

1. **Pre-process:** sort points by x-coordinate - O(n log n).
2. **Divide:** split into left half L and right half R by a vertical line through the median x.
3. **Conquer:** recursively find Hull(L) and Hull(R) (stop at ≤ 3 points - hull is the triangle/segment).
4. **Merge:** find the **upper tangent** and **lower tangent** joining the two hulls; discard the points between them on the inner sides.
   - *Upper tangent:* start with a = rightmost point of Hull(L), b = leftmost of Hull(R). Repeat: while the line ab is not tangent to L, move a **counter-clockwise** (up) on L; while not tangent to R, move b **clockwise** (up) on R - until neither moves.
   - *Lower tangent:* symmetric (a clockwise, b counter-clockwise).
   - Tangency tested with the **orientation (cross product)** of three points.

<pre>
      Hull(L)                 Hull(R)
       a1 *----- upper tangent -----* b1
         / \                       / \
        *   * a                  b *   *
         \ /                       \ /
       a2 *----- lower tangent -----* b2
   result: walk L from a2 up to a1, cross to b1, walk R to b2, back to a2
</pre>

**Analysis:** merge takes O(n) (each pointer moves around a hull at most once) → T(n) = 2T(n/2) + O(n) = **O(n log n)** - optimal for comparison-based hull algorithms.

**Alternative D&C - QuickHull:** take leftmost A and rightmost B; the line AB divides points into upper and lower sets; in each set find the point C farthest from AB (it is on the hull); points inside triangle ABC are discarded; recurse on segments AC and CB. Average O(n log n), worst O(n²).

**Note on Tree-Vertex Splitting Problem (TVSP)** - greedy method

- **Problem:** a directed tree T (e.g., a power/oil distribution network) with weighted edges (losses/delays). A signal starting at the root loses strength along edges; the received value at a node must not go below a tolerance - equivalently, **path delay must not exceed δ**. We may place **boosters** (split a vertex) to reset delay to 0. Find the **minimum number of boosters**.
- **Greedy algorithm (post-order):** for each node u compute

  d(u) = max over children v of { d(v) + w(u, v) }  (0 for a leaf).

  If for some child v, d(v) + w(u, v) > δ, place a booster at **v** (v is split) and set d(v) = 0 before computing d(u).
- **Example:** δ = 5; edges 1→2 (4), 1→3 (2), 2→4 (2), 2→5 (1), 3→6 (3), 6→7 (3). Leaves: d(4)=d(5)=d(7)=0. d(6) = 3. At node 3: d(6) + 3 = 6 > 5 → booster at **6** → d(3) = 0 + 3 = 3. Node 2: d = max(2, 1) = 2. Root: d(2) + 4 = 6 > 5 → booster at **2**; d(3) + 2 = 5 ≤ 5 → d(1) = 5. Boosters at {2, 6}.
- Time **O(n)**; the greedy choice is optimal.

### Q9 (B). Explain job sequencing with deadlines and optimal storage on tapes with suitable examples. <span class="m">12 Marks</span>

**A. Job sequencing with deadlines (greedy)**

**Problem:** n jobs, deadline dᵢ, profit pᵢ; each job takes 1 unit of time on a single machine; profit only if finished by its deadline; maximise total profit.

**Greedy strategy:** consider jobs in **non-increasing order of profit**; add a job to the set J if J ∪ {i} is still feasible. Feasibility check: keep J sorted by deadline; a set is feasible iff the job at position k has deadline ≥ k. Simple implementation: put each job in the **latest free slot ≤ its deadline**.

```
JS(d, p, n)   // jobs sorted so p1 >= p2 >= ... >= pn
  slot[1..maxd] = free
  for i = 1 to n
     for t = min(maxd, d[i]) downto 1
        if slot[t] free: slot[t] = i; break
```

Time O(n²) (O(n log n) with disjoint-set union-find).

**Example 1:** n = 4, (p₁, p₂, p₃, p₄) = (100, 10, 15, 27), (d₁, d₂, d₃, d₄) = (2, 1, 2, 1).
Sorted by profit: J1 (100, d 2), J4 (27, d 1), J3 (15, d 2), J2 (10, d 1).

| Job | Profit | Deadline | Slot chosen | J |
|---|---|---|---|---|
| J1 | 100 | 2 | slot 2 | {1} |
| J4 | 27 | 1 | slot 1 | {1, 4} |
| J3 | 15 | 2 | slots 1, 2 full → reject | {1, 4} |
| J2 | 10 | 1 | full → reject | {1, 4} |

Order of processing: **J4 then J1**; maximum profit = **127**.

**Example 2:** 5 jobs, p = (20, 15, 10, 5, 1), d = (2, 2, 1, 3, 3) → J1 slot 2, J2 slot 1, J3 rejected, J4 slot 3, J5 rejected → sequence J2, J1, J4, profit **40**.

**B. Optimal storage on tapes (greedy)**

**Problem:** n programs of lengths l₁ … lₙ stored on one tape (sequential access). To retrieve program at position j, all earlier programs must be read: retrieval time tⱼ = Σ<sub>k≤j</sub> l<sub>i_k</sub>. If all programs are retrieved equally often, minimise **Mean Retrieval Time MRT = (1/n) Σ tⱼ**, i.e., minimise D(I) = Σ<sub>j</sub> Σ<sub>k≤j</sub> l<sub>i_k</sub>.

**Greedy:** store programs in **non-decreasing order of length** (shortest first). Proof idea: if a longer program precedes a shorter one, swapping them reduces D (exchange argument). Time O(n log n) for sorting.

**Example:** n = 3, (l₁, l₂, l₃) = (5, 10, 3). All 3! = 6 orders:

| Order | D(I) |
|---|---|
| 1, 2, 3 | 5 + 15 + 18 = 38 |
| 1, 3, 2 | 5 + 8 + 18 = 31 |
| 2, 1, 3 | 10 + 15 + 18 = 43 |
| 2, 3, 1 | 10 + 13 + 18 = 41 |
| **3, 1, 2** | **3 + 8 + 18 = 29** ← minimum |
| 3, 2, 1 | 3 + 13 + 18 = 34 |

Optimal order (3, 1, 2) = increasing length; MRT = 29/3 ≈ **9.67**.

**Multiple tapes (m tapes):** sort by length and assign programs to tapes in round-robin order (program i to tape i mod m) - also optimal.
