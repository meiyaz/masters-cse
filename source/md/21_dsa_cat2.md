<div class="pb"></div>

## DSA - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 18-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: search trees · CO4: algorithm design</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define a binary search tree. State its worst-case search time. <span class="m">2 Marks</span>

A **BST** is a binary tree where every node's left subtree has smaller keys and right subtree larger keys.
**Worst-case search: O(n)**, when the tree becomes a chain (keys inserted in sorted order).

### Q2. What is the balance factor of an AVL tree? List the rotations used to restore balance. <span class="m">2 Marks</span>

**BF = height(left) − height(right)**; must be −1, 0 or +1.
**Rotations:** LL (single right), RR (single left), LR (left then right), RL (right then left).

### Q3. Define the job sequencing with deadlines problem. <span class="m">2 Marks</span>

n jobs, each with deadline dᵢ and profit pᵢ earned only if done by the deadline; each takes one unit time on one machine. Find the feasible set of jobs with **maximum total profit**.

### Q4. State the worst-case and average-case time complexity of Quicksort. <span class="m">2 Marks</span>

- **Worst case: Θ(n²)** (always unbalanced split, e.g. sorted input).
- **Average case: Θ(n log n)**.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain AVL tree insertion with all four rotations. Insert 20, 30, 40, 50, 60, 70 into an empty AVL tree. <span class="m">6 Marks</span>

Insert as in a BST, update balance factors going up; at the first node with |BF| = 2 rotate:

- **LL:** single right rotation. **RR:** single left rotation.
- **LR:** left at child, then right at node. **RL:** right at child, then left at node.

**Insert 20, 30, 40, 50, 60, 70:**

| Insert | Problem | Fix |
|---|---|---|
| 20, 30 | - | - |
| 40 | BF(20) = −2 | RR at 20 → root 30 |
| 50 | - | - |
| 60 | BF(40) = −2 | RR at 40 |
| 70 | BF(30) = −2 | RR at 30 → root 50 |

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
subgraph cluster_a{label="After 40";style=rounded; a30[label="30"];a20[label="20"];a40[label="40"]; a30--{a20;a40}}
subgraph cluster_b{label="After 60 (RR rotation)";style=rounded; b30[label="30"];b20[label="20"];b50[label="50"];b40[label="40"];b60[label="60"]; b30--{b20;b50}; b50--{b40;b60}}
subgraph cluster_c{label="Final";style=rounded; c50[label="50"];c30[label="30"];c60[label="60"];c20[label="20"];c40[label="40"];c70[label="70"];cx[style=invis]; c50--{c30;c60}; c30--{c20;c40}; c60--cx[style=invis]; c60--c70}
}
```

### Q5 (B). Describe insertion and deletion in a 2-3 tree with suitable examples. <span class="m">6 Marks</span>

**2-3 tree:** nodes have 1 key (2 children) or 2 keys (3 children); all leaves on one level; operations O(log n).

**Insertion:** insert at a leaf. If the leaf now has 3 keys, **split** it and send the middle key up; repeat if the parent overflows; a root split adds a new root.

```dot
graph{ node[shape=record,style="filled",fillcolor="#e8f4fd",color="#2b6cb0"];
subgraph cluster_a{label="Insert 10, 20, 30: node full";style=rounded; a[label="10 | 20 | 30",fillcolor="#fed7d7"]}
subgraph cluster_b{label="Split: 20 moves up";style=rounded; b[label="20"];b1[label="10"];b2[label="30"]; b--{b1;b2}}
subgraph cluster_c{label="Insert 40, 50: [30 40 50] splits, 40 goes up";style=rounded; c[label="20 | 40"];c1[label="10"];c2[label="30"];c3[label="50"]; c--{c1;c2;c3}}
}
```

**Deletion:** swap an internal key with its in-order successor, delete from the leaf. If the leaf empties:

- **Borrow** from a 3-node sibling through the parent, or
- **Merge** with a 2-node sibling and the parent key (may repeat upward; empty root removed).

*Example:* delete 50 → merge [30 40], root [20]; delete 10 → borrow: root [30], leaves [20], [40].

### Q6 (A). Explain the properties of a red-black tree and its insertion procedure with an example. <span class="m">6 Marks</span>

**Properties:**

1. Every node is red or black.
2. Root is black.
3. NIL leaves are black.
4. A red node has black children.
5. All paths from a node to its NILs have the same number of black nodes.

So height ≤ 2 log₂(n + 1).

**Insertion:** insert as in a BST and colour it **red**; if the parent is red, fix:

- **Case 1 - uncle red:** recolour parent and uncle black, grandparent red; move up.
- **Case 2 - uncle black, z an inner child:** rotate at the parent → case 3.
- **Case 3 - uncle black, z an outer child:** recolour parent black, grandparent red; rotate at grandparent.

Finally make the root black.

**Example: insert 10, 20, 30, 15**

```dot
graph{ node[shape=circle,width=0.5,fixedsize=true,fontcolor="white"];
subgraph cluster_a{label="Insert 30: line 10-20-30 → rotate";style=rounded; a20[label="20",fillcolor="black"];a10[label="10",fillcolor="#c53030"];a30[label="30",fillcolor="#c53030"]; a20--{a10;a30}}
subgraph cluster_b{label="Insert 15: uncle 30 red → recolour";style=rounded; b20[label="20",fillcolor="black"];b10[label="10",fillcolor="black"];b30[label="30",fillcolor="black"];bx[style=invis];b15[label="15",fillcolor="#c53030"]; b20--{b10;b30}; b10--bx[style=invis]; b10--b15}
}
```

### Q6 (B). Compare 2-3-4 trees and red-black trees. <span class="m">6 Marks</span>

A red-black tree is a **binary form of a 2-3-4 tree**: a black node with its red children is one 2-3-4 node.

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true]; b[label="b",fillcolor="black",fontcolor="white"];a[label="a",fillcolor="#c53030",fontcolor="white"];c[label="c",fillcolor="#c53030",fontcolor="white"]; b--{a;c}; l[label="4-node of a 2-3-4 tree = black node with two red children",shape=plaintext,style="",fixedsize=false];}
```

| Basis | 2-3-4 tree | Red-black tree |
|---|---|---|
| Node | 1–3 keys, 2–4 children | 1 key, 2 children, colour bit |
| Balance | all leaves same level | colour rules |
| Height | ≤ log₂(n + 1) | ≤ 2 log₂(n + 1) |
| Insert | split 4-nodes | recolour and rotate |
| Memory | wasted in small nodes | compact |
| Use | basis of B-trees | std::map, TreeMap |

Both give O(log n) operations.

### Q7 (A). Explain the Quicksort algorithm with an example. Analyse its time complexity. <span class="m">6 Marks</span>

**Divide** around a pivot, **conquer** both parts recursively, no combine step.

```
QUICKSORT(A, p, r)
  if p < r: q = PARTITION(A, p, r); QUICKSORT(A, p, q-1); QUICKSORT(A, q+1, r)
PARTITION(A, p, r)
  x = A[r]; i = p - 1
  for j = p to r-1: if A[j] <= x: i++; swap A[i], A[j]
  swap A[i+1], A[r]; return i+1
```

**Example:** [2 8 7 1 3 5 6 4], pivot 4 → [2 1 3 | 4 | 7 5 6 8]; recursing gives [1 2 3 4 5 6 7 8].

**Analysis:**

- Worst: T(n) = T(n − 1) + n = **Θ(n²)** (sorted input).
- Best: T(n) = 2T(n/2) + n = **Θ(n log n)**.
- Any fixed-ratio split (9:1) still gives Θ(n log n).
- Average ≈ 1.39 n log₂ n comparisons = **Θ(n log n)**; random pivot avoids the bad case.

### Q7 (B). Explain Strassen's matrix multiplication and derive its time complexity. <span class="m">6 Marks</span>

Ordinary block multiplication needs 8 half-size products: T(n) = 8T(n/2) + n² = Θ(n³). Strassen uses **7 products**:

| | Formula |
|---|---|
| P | (A₁₁ + A₂₂)(B₁₁ + B₂₂) |
| Q | (A₂₁ + A₂₂)B₁₁ |
| R | A₁₁(B₁₂ − B₂₂) |
| S | A₂₂(B₂₁ − B₁₁) |
| T | (A₁₁ + A₁₂)B₂₂ |
| U | (A₂₁ − A₁₁)(B₁₁ + B₁₂) |
| V | (A₁₂ − A₂₂)(B₂₁ + B₂₂) |

C₁₁ = P + S − T + V, C₁₂ = R + T, C₂₁ = Q + S, C₂₂ = P + R − Q + U.

**Derivation:** T(n) = 7T(n/2) + cn². Unrolling: T(n) = cn²[1 + 7/4 + … + (7/4)<sup>log n − 1</sup>] + 7<sup>log₂ n</sup> = **Θ(n<sup>log₂7</sup>) ≈ Θ(n<sup>2.81</sup>)** (Master theorem case 1).

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain splay trees: splaying operations (zig, zig-zig, zig-zag) with examples. Add a note on Tries. <span class="m">12 Marks</span>

**Splay tree:** a self-adjusting BST; after each access the node is moved to the root by **splaying**. No balance data is stored; operations are **O(log n) amortized**.

Let x be the node, p its parent and g its grandparent.

**Zig** (p is the root): one rotation.

```dot
graph{ node[shape=circle,width=0.4,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; p[label="p"];x[label="x",fillcolor="#fefcbf"];C[label="C",shape=triangle];A[label="A",shape=triangle];B[label="B",shape=triangle]; p--{x;C}; x--{A;B}}
subgraph cluster_b{label="After zig (rotate right at p)";style=rounded; x2[label="x",fillcolor="#fefcbf"];A2[label="A",shape=triangle];p2[label="p"];B2[label="B",shape=triangle];C2[label="C",shape=triangle]; x2--{A2;p2}; p2--{B2;C2}}
}
```

**Zig-zig** (x and p on the same side): rotate p over g, then x over p.

```dot
graph{ node[shape=circle,width=0.4,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; g[label="g"];p[label="p"];D[label="D",shape=triangle];x[label="x",fillcolor="#fefcbf"];C[label="C",shape=triangle];A[label="A",shape=triangle];B[label="B",shape=triangle]; g--{p;D}; p--{x;C}; x--{A;B}}
subgraph cluster_b{label="After zig-zig";style=rounded; x2[label="x",fillcolor="#fefcbf"];A2[label="A",shape=triangle];p2[label="p"];B2[label="B",shape=triangle];g2[label="g"];C2[label="C",shape=triangle];D2[label="D",shape=triangle]; x2--{A2;p2}; p2--{B2;g2}; g2--{C2;D2}}
}
```

**Zig-zag** (x and p on opposite sides): rotate x over p, then x over g.

```dot
graph{ node[shape=circle,width=0.4,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; g[label="g"];p[label="p"];D[label="D",shape=triangle];A[label="A",shape=triangle];x[label="x",fillcolor="#fefcbf"];B[label="B",shape=triangle];C[label="C",shape=triangle]; g--{p;D}; p--{A;x}; x--{B;C}}
subgraph cluster_b{label="After zig-zag";style=rounded; x2[label="x",fillcolor="#fefcbf"];p2[label="p"];g2[label="g"];A2[label="A",shape=triangle];B2[label="B",shape=triangle];C2[label="C",shape=triangle];D2[label="D",shape=triangle]; x2--{p2;g2}; p2--{A2;B2}; g2--{C2;D2}}
}
```

**Example:** searching 1 in the chain 5-4-3-2-1 makes 1 the root and roughly halves the path depth.

**Operations:** search, insert (splay the new node), delete (splay, remove, join subtrees). **Use:** caches, memory allocators.

**Tries:**

- Each edge is a character; each node a prefix; end markers show complete words.
- Search or insert of a word of length m is **O(m)**.

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
r[label="root",fixedsize=false,shape=box]; c[label="C"];d[label="D"];a[label="A"];o[label="O"];t[label="T",fillcolor="#c6f6d5"];rr[label="R",fillcolor="#c6f6d5"];g[label="G",fillcolor="#c6f6d5"];t2[label="T",fillcolor="#c6f6d5"];
r--{c;d}; c--a; a--{t;rr}; rr--t2; d--o--g;
k[label="Words: CAT, CAR, CART, DOG (green = end of a word)",shape=plaintext,style="",fixedsize=false];
}
```

- Variants: compressed (Patricia) trie, suffix trie.
- Uses: autocomplete, spell check, IP longest-prefix match. Drawback: memory.

### Q8 (B). Explain B-trees of order 5 with insertion and deletion operations on a suitable example. <span class="m">12 Marks</span>

**B-tree of order 5:** at most 5 children and **4 keys**; non-root nodes at least 3 children (**2 keys**); all leaves on one level; keys sorted.

**Insertion:** add to the leaf; on 5 keys, **split** and send the **median** up; a root split adds a level.

**Insert 1, 7, 6, 2, 11, 4, 8, 13, 10, 5, 19, 9, 18, 24, 3, 12, 14, 20, 21, 16:**

1. [1 2 6 7]; 11 → split, **6** up: [6] / [1 2] [7 11].
2. 4, 8, 13 → [1 2 4], [7 8 11 13]; 10 → split, **10** up: [6 10].
3. 5, 19, 9, 18 → [1 2 4 5], [7 8 9], [11 13 18 19]; 24 → split, **18** up: [6 10 18].
4. 3 → [1 2 3 4 5] splits, **3** up: [3 6 10 18].
5. 12, 14, 20, 21 → [11 12 13 14], [19 20 21 24]; 16 → split, **13** up → root has 5 keys → split, **10** becomes the root.

```dot
graph{ node[shape=record,style=filled,fillcolor="#e8f4fd",color="#2b6cb0"];
r[label="10"]; a[label="3 | 6"]; b[label="13 | 18"];
l1[label="1 | 2"];l2[label="4 | 5"];l3[label="7 | 8 | 9"];l4[label="11 | 12"];l5[label="14 | 16"];l6[label="19 | 20 | 21 | 24"];
r--{a;b}; a--{l1;l2;l3}; b--{l4;l5;l6};
}
```

**Deletion:**

1. Leaf with more than 2 keys → just remove (delete 20).
2. Internal key → replace by successor, delete it from its leaf (delete 13 → 14 moves up; [16] underflows).
3. **Borrow** from a sibling with spare keys through the parent ([16] gets 18, 19 moves up).
4. **Merge** with a minimum sibling and the parent key when no sibling can lend; the root may disappear and height shrinks.

**Use:** database indexes and file systems (B⁺-trees).

### Q9 (A). Explain the divide-and-conquer convex hull algorithm. Add a note on tree-vertex splitting. <span class="m">12 Marks</span>

**Convex hull:** the smallest convex polygon containing all points.

**Divide-and-conquer (merge hull):**

1. Sort points by x.
2. Split into left and right halves.
3. Find each half's hull recursively (≤ 3 points: direct).
4. **Merge:** find the **upper and lower tangents** - from the rightmost point of L and leftmost of R, move each point along its hull until the line touches both hulls (checked by cross product); drop points between the tangents.

```plot
L=np.array([[1,2],[2,4],[3.2,3.6],[3.5,1.5],[2.2,0.6],[1,2]]);R=np.array([[6,1],[5.5,3.2],[7,4.6],[8.5,3],[8,1.2],[6,1]])
ax.fill(L[:,0],L[:,1],alpha=.15);ax.plot(L[:,0],L[:,1],'o-');ax.fill(R[:,0],R[:,1],alpha=.15);ax.plot(R[:,0],R[:,1],'o-')
ax.plot([2,7],[4,4.6],'r--');ax.plot([2.2,6],[0.6,1],'r--')
ax.text(4,4.55,'upper tangent',color='r',fontsize=9);ax.text(3.6,0.45,'lower tangent',color='r',fontsize=9);ax.text(1.6,2.6,'Hull(L)');ax.text(6.6,2.6,'Hull(R)')
ax.set_xticks([]);ax.set_yticks([]);ax.spines['left'].set_visible(False);ax.spines['bottom'].set_visible(False)
```

T(n) = 2T(n/2) + O(n) = **O(n log n)**.

**QuickHull:** split by the line through leftmost and rightmost points, take the farthest point, drop points inside the triangle, recurse; average O(n log n), worst O(n²).

**Tree-vertex splitting (greedy):** in a weighted tree, place the fewest **boosters** so no path delay exceeds δ.

- Post-order: d(u) = max over children v of d(v) + w(u, v); if d(v) + w(u, v) > δ, put a booster at v (d(v) = 0).
- **Example:** δ = 5; edges 1→2 (4), 1→3 (2), 2→4 (2), 2→5 (1), 3→6 (3), 6→7 (3). d(6) = 3; at 3: 3 + 3 = 6 > 5 → booster at **6**; at root: d(2) + 4 = 6 > 5 → booster at **2**. Boosters {2, 6}. Time O(n).

### Q9 (B). Explain job sequencing with deadlines and optimal storage on tapes with suitable examples. <span class="m">12 Marks</span>

**A. Job sequencing (greedy):** take jobs in **decreasing profit**; put each in the **latest free slot ≤ its deadline**; skip if none. O(n²).

```
for each job i in profit order
   for t = d[i] downto 1
      if slot[t] free: slot[t] = i; break
```

**Example:** p = (100, 10, 15, 27), d = (2, 1, 2, 1).

| Job | Profit | Deadline | Result |
|---|---|---|---|
| J1 | 100 | 2 | slot 2 |
| J4 | 27 | 1 | slot 1 |
| J3 | 15 | 2 | rejected |
| J2 | 10 | 1 | rejected |

Sequence **J4, J1**; profit **127**.

**B. Optimal storage on tapes:** n programs on one tape; reading program j needs all before it. Minimise **MRT = (1/n) Σ tⱼ**.

**Greedy:** store in **increasing order of length** (exchange argument). O(n log n).

**Example:** lengths (5, 10, 3):

| Order | D(I) |
|---|---|
| 1, 2, 3 | 38 |
| 1, 3, 2 | 31 |
| 2, 1, 3 | 43 |
| 2, 3, 1 | 41 |
| **3, 1, 2** | **29** |
| 3, 2, 1 | 34 |

Best order (3, 1, 2); MRT = 29/3 ≈ **9.67**. For m tapes, assign sorted programs round robin.
