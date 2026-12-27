<div class="pb"></div>

# 2. Data Structures and Algorithms (45125C03)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 07-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: analysis & recurrences · CO2: heaps</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define an algorithm. Why is algorithm efficiency important as a technology? <span class="m">2 Marks</span>

An **algorithm** is a finite sequence of clear steps that turns input into output in finite time.
**Efficiency matters** as much as hardware: merge sort on a slow machine beats insertion sort on a machine 1000× faster for 10⁷ items.

### Q2. State the formal definitions of Big-O and Big-Omega notations. <span class="m">2 Marks</span>

- **f(n) = O(g(n))** if ∃ c, n₀ > 0 with 0 ≤ f(n) ≤ c·g(n) for all n ≥ n₀ (upper bound).
- **f(n) = Ω(g(n))** if ∃ c, n₀ > 0 with 0 ≤ c·g(n) ≤ f(n) for all n ≥ n₀ (lower bound).

### Q3. Define a Min-Max heap. Where is the maximum element stored? <span class="m">2 Marks</span>

A **min-max heap** is a complete binary tree whose levels alternate min and max (root on a min level); each node is ≤ (min level) or ≥ (max level) all keys below it.
**Maximum:** the larger of the root's two children.

### Q4. List the key properties of a Leftist heap. <span class="m">2 Marks</span>

1. Heap order (parent ≤ children).
2. **npl(left) ≥ npl(right)** at every node.
3. The right path is shortest: at most ⌊log₂(n + 1)⌋ nodes.
4. Merge, insert and delete-min take O(log n).

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain average-case and worst-case analysis with an example. Why is worst-case analysis commonly preferred? <span class="m">6 Marks</span>

- **Worst case:** maximum time over all inputs of size n.
- **Best case:** minimum time.
- **Average case:** expected time over all inputs, T<sub>avg</sub> = Σ P(I)·t(I).

**Linear search:** best 1 comparison; worst n (key last or absent) → Θ(n); average (n + 1)/2 → Θ(n).
**Insertion sort:** best n − 1 (sorted); worst n(n − 1)/2 → Θ(n²); average about n²/4.

**Why worst case:**

1. It is a guaranteed upper limit.
2. It often happens (e.g. searching for an absent key).
3. The average is often as bad (insertion sort).
4. Average analysis needs an assumed input distribution and is harder.

### Q5 (B). Explain the time and space complexity of an algorithm. How are they measured in practice (program performance measurement)? <span class="m">6 Marks</span>

**Space complexity** = fixed part (code, simple variables) + variable part (dynamic data, recursion stack). Recursive sum of n items needs O(n) stack; iterative needs O(1).

**Time complexity** = run time, found by counting steps (each statement 1 step × times executed) or key operations, then written as O, Ω, Θ. E.g. `for i = 1..n: s += a[i]` → 2n + 3 steps.

**Measurement in practice:**

1. **Analytical:** step counts and asymptotic notation.
2. **Experimental:** time runs on growing n with a clock and plot time against n.

```
start = clock();
for (r = 0; r < reps; r++) sort(a, n);
elapsed = (clock() - start) / reps;
```

3. **Profilers** (gprof, perf, Valgrind) for time per function and memory.

### Q6 (A). Solve the recurrence T(n) = 2T(n/2) + n using the Substitution Method. <span class="m">6 Marks</span>

**Guess:** T(n) ≤ c·n log₂ n.

**Assume** it holds for n/2: T(n/2) ≤ c(n/2) log₂(n/2).

**Substitute:**
T(n) ≤ 2·c(n/2) log₂(n/2) + n
= c·n log₂ n − c·n + n
≤ c·n log₂ n, for c ≥ 1.

**Base case:** T(1) = 1, T(2) = 4 ≤ 2c and T(3) = 5 ≤ 4.75c hold for c = 2, n₀ = 2.

The lower bound follows the same way, so **T(n) = Θ(n log n)** (agrees with the Master theorem, case 2).

### Q6 (B). Use the Recursion-Tree Method to solve T(n) = 3T(n/4) + cn². <span class="m">6 Marks</span>

```dot
rankdir=TB; node[shape=box];
a[label="c n²"];
b1[label="c(n/4)²"];b2[label="c(n/4)²"];b3[label="c(n/4)²"];
c1[label="c(n/16)²"];c2[label="c(n/16)²"];c3[label="c(n/16)²"];c4[label="…",shape=plaintext,style=""];
a->{b1,b2,b3}; b1->{c1,c2,c3}; b2->c4; b3->c4[style=invis];
r0[label="→ c n²",shape=plaintext,style=""];r1[label="→ (3/16) c n²",shape=plaintext,style=""];r2[label="→ (3/16)² c n²",shape=plaintext,style=""];r3[label="Leaves: n^(log₄3) nodes → Θ(n^0.79)",shape=plaintext,style=""];
{rank=same;a;r0} {rank=same;b1;b2;b3;r1} {rank=same;c1;c2;c3;c4;r2} c1->r3[style=invis];
```

- Height = log₄ n; level i costs (3/16)<sup>i</sup>cn².
- T(n) < cn² Σ (3/16)<sup>i</sup> + Θ(n<sup>log₄3</sup>) = **(16/13)cn²** + Θ(n<sup>0.79</sup>) = O(n²).
- The root alone costs cn², so T(n) = Ω(n²).

**T(n) = Θ(n²).** Check: T(n) ≤ 3d(n/4)² + cn² ≤ dn² for d ≥ (16/13)c ✔.

### Q7 (A). Explain the structure of a Binomial heap and its properties. How are two binomial trees of the same order linked? <span class="m">6 Marks</span>

**Binomial tree B<sub>k</sub>:** B₀ is one node; B<sub>k</sub> = two B<sub>k−1</sub> with one root made the leftmost child of the other.
**Properties:** 2<sup>k</sup> nodes; height k; C(k, i) nodes at depth i; root degree k with children B<sub>k−1</sub> … B₀.

```dot
graph{ node[shape=circle,width=0.3,label=""];
subgraph cluster0{label="B0";style=rounded; a0}
subgraph cluster1{label="B1";style=rounded; b0--b1}
subgraph cluster2{label="B2";style=rounded; c0--c1; c0--c2; c1--c3}
subgraph cluster3{label="B3";style=rounded; d0--d1; d0--d2; d0--d3; d1--d4; d1--d5; d2--d6; d4--d7}
}
```

**Binomial heap:** a root list of min-heap-ordered binomial trees with **at most one tree of each degree** (they match the 1-bits of n: 13 = 1101₂ → B₃, B₂, B₀).

**Linking (y under z, key[z] ≤ key[y]):**

```
p[y] = z; sibling[y] = child[z]; child[z] = y; degree[z]++
```

Takes O(1). Union, insert, extract-min and decrease-key are O(log n).

### Q7 (B). Compare Leftist heaps and Skew heaps with respect to structure, merge operation and amortized cost. <span class="m">6 Marks</span>

| Basis | Leftist heap | Skew heap |
|---|---|---|
| Structure | heap order + npl(left) ≥ npl(right) | heap order only |
| Extra field | npl in each node | none |
| Right path | at most log₂(n + 1) | can be O(n) |
| Merge | merge right paths; swap children only if npl rule fails | merge right paths; **always swap** children |
| Cost | O(log n) worst case | O(log n) **amortized** |
| Code | longer | simpler |

**Amortized idea (skew):** potential = number of heavy right nodes; each heavy node on the merge path becomes light, so merge costs O(log n) amortized.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain asymptotic notations (Big-O, Omega, Theta) with graphs and examples. <span class="m">12 Marks</span>

Asymptotic notation describes growth for large n, ignoring constants.

**1. Big-O (upper bound):** f(n) = O(g(n)) if f(n) ≤ c·g(n) for n ≥ n₀.

```plot
n=np.linspace(0.2,10,200);ax.plot(n,1.5*n+1,label='c·g(n)');ax.plot(n,0.15*n**1.6+0.5*np.sin(n*2)+2,label='f(n)')
ax.axvline(2.2,ls=':',color='gray');ax.set_xticks([2.2]);ax.set_xticklabels(['n₀']);ax.set_yticks([]);ax.set_xlabel('n');ax.set_title('f(n) = O(g(n))',fontsize=10);ax.legend(frameon=False)
```

Example: 3n² + 5n + 2 ≤ 4n² for n ≥ 6 → **O(n²)**.

**2. Big-Omega (lower bound):** f(n) = Ω(g(n)) if f(n) ≥ c·g(n) for n ≥ n₀.

```plot
n=np.linspace(0.2,10,200);ax.plot(n,0.8*n,label='c·g(n)');ax.plot(n,1.2*n+0.4*np.sin(2*n)+0.3,label='f(n)')
ax.axvline(1.5,ls=':',color='gray');ax.set_xticks([1.5]);ax.set_xticklabels(['n₀']);ax.set_yticks([]);ax.set_xlabel('n');ax.set_title('f(n) = Ω(g(n))',fontsize=10);ax.legend(frameon=False)
```

Example: 3n² + 5n + 2 ≥ 3n² → **Ω(n²)**.

**3. Big-Theta (tight):** c₁g(n) ≤ f(n) ≤ c₂g(n) for n ≥ n₀.

```plot
n=np.linspace(0.2,10,200);ax.plot(n,1.6*n,label='c₂·g(n)');ax.plot(n,1.2*n+0.4*np.sin(2*n),label='f(n)');ax.plot(n,0.8*n,label='c₁·g(n)')
ax.axvline(1.5,ls=':',color='gray');ax.set_xticks([1.5]);ax.set_xticklabels(['n₀']);ax.set_yticks([]);ax.set_xlabel('n');ax.set_title('f(n) = Θ(g(n))',fontsize=10);ax.legend(frameon=False)
```

Example: 3n² ≤ 3n² + 5n + 2 ≤ 4n² for n ≥ 6 → **Θ(n²)**.

f = Θ(g) ⇔ f = O(g) and f = Ω(g). Little-o and little-ω are strict versions (2n = o(n²)).

**Properties:** transitive, reflexive, Θ symmetric; f = O(g) ⇔ g = Ω(f).

**Growth order:** 1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n!

| n | log n | n log n | n² | 2ⁿ |
|---|---|---|---|---|
| 10 | 3.3 | 33 | 100 | 1024 |
| 1000 | 10 | 9966 | 10⁶ | ≈ 10³⁰¹ |

**Examples:** binary search Θ(log n); merge sort Θ(n log n); insertion sort O(n²) and Ω(n).

### Q8 (B). Solve T(n) = T(n/3) + T(2n/3) + n using the Recursion-Tree and Substitution Methods. <span class="m">12 Marks</span>

**Recursion tree:**

```dot
rankdir=TB;
a[label="n"];b1[label="n/3"];b2[label="2n/3"];c1[label="n/9"];c2[label="2n/9"];c3[label="2n/9"];c4[label="4n/9"];
a->{b1,b2}; b1->{c1,c2}; b2->{c3,c4};
r0[label="→ n",shape=plaintext,style=""];r1[label="→ n",shape=plaintext,style=""];r2[label="→ n",shape=plaintext,style=""];
{rank=same;a;r0} {rank=same;b1;b2;r1} {rank=same;c1;c2;c3;c4;r2}
note[label="Shortest path: log₃ n levels · longest: log₃/₂ n levels → T(n) = O(n log n)",shape=plaintext,style=""]; c4->note[style=invis];
```

- Each full level costs **n**.
- Levels up to log₃ n are full → T(n) ≥ n log₃ n = Ω(n log n).
- At most log<sub>3/2</sub> n + 1 levels, each ≤ n → T(n) = O(n log n).

**Substitution (upper bound):** assume T(m) ≤ d·m lg m.

T(n) ≤ d(n/3) lg(n/3) + d(2n/3) lg(2n/3) + n
= d·n lg n − d·n(lg 3 − 2/3) + n
≤ d·n lg n if **d ≥ 1/(lg 3 − 2/3) ≈ 1.09**.

The lower bound works the same way with e ≤ 1.09.

**T(n) = Θ(n log n).**

### Q9 (A). Explain Fibonacci heaps: structure, insert, union, extract-min and decrease-key with amortized costs. <span class="m">12 Marks</span>

**Structure:** a set of min-heap-ordered trees; roots in a **circular doubly linked list** with a pointer **min[H]**. Each node has key, parent, one child, left/right siblings, **degree** and **mark** (lost a child since becoming a child).

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
min[label="min",shape=plaintext,style="",fixedsize=false];
n3[label="3",fillcolor="#c6f6d5"];n17[label="17"];n24[label="24"];n23[label="23"];n7[label="7"];
n18[label="18"];n52[label="52"];n38[label="38"];n30[label="30"];n26[label="26",fillcolor="#4a5568",fontcolor="white"];n46[label="46"];
{rank=same; n3--n17--n24--n23--n7[style=dashed]}
min--n3[dir=forward]; n3--{n18;n52;n38}; n17--n30; n24--{n26;n46};
k[label="dark node = marked",shape=plaintext,style="",fixedsize=false];
}
```

**Potential:** Φ = t(H) + 2m(H) (roots + 2 × marked nodes).

1. **Insert:** add a one-node tree to the root list → O(1).
2. **Union:** join the root lists, keep the smaller min → O(1).
3. **Find-min:** O(1).
4. **Extract-min:** remove min, put its children in the root list, then **consolidate** - link roots of equal degree (larger key goes under smaller) until all degrees differ → **O(log n) amortized**.
5. **Decrease-key:** lower the key; if smaller than the parent, **cut** it to the root list; **cascading cut**: if the parent was marked, cut it too and continue; else mark it → **O(1) amortized**.
6. **Delete:** decrease-key to −∞, then extract-min → O(log n).

Marks keep a node of degree k with at least F<sub>k+2</sub> descendants, so degrees stay O(log n).

| Operation | Binary heap | Binomial heap | Fibonacci heap |
|---|---|---|---|
| Insert | O(log n) | O(log n) | **O(1)** |
| Find-min | O(1) | O(log n) | O(1) |
| Extract-min | O(log n) | O(log n) | O(log n) |
| Union | O(n) | O(log n) | **O(1)** |
| Decrease-key | O(log n) | O(log n) | **O(1)** |

**Use:** Dijkstra and Prim in O(E + V log V).

### Q9 (B). Describe Deaps and Min-Max heaps with insertion and delete-min. Explain how Lazy-Binomial heaps differ from Binomial heaps. <span class="m">12 Marks</span>

**A. Min-max heap:** complete binary tree, levels alternate min/max (root min).

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
r[label="7",fillcolor="#c6f6d5"]; a[label="70",fillcolor="#fed7d7"];b[label="40",fillcolor="#fed7d7"];
c[label="30",fillcolor="#c6f6d5"];d[label="9",fillcolor="#c6f6d5"];e[label="10",fillcolor="#c6f6d5"];f[label="15",fillcolor="#c6f6d5"];
g[label="45",fillcolor="#fed7d7"];h[label="50",fillcolor="#fed7d7"];i[label="30",fillcolor="#fed7d7"];j[label="20",fillcolor="#fed7d7"];k[label="12",fillcolor="#fed7d7"];
r--{a;b}; a--{c;d}; b--{e;f}; c--{g;h}; d--{i;j}; e--k;
l0[label="min level",shape=plaintext,style="",fixedsize=false];l1[label="max level",shape=plaintext,style="",fixedsize=false];l2[label="min level",shape=plaintext,style="",fixedsize=false];l3[label="max level",shape=plaintext,style="",fixedsize=false];
{rank=same;r;l0} {rank=same;a;b;l1} {rank=same;c;d;e;f;l2} {rank=same;g;h;i;j;k;l3}
}
```

- **Insert:** put x at the next leaf. If its parent p is on a min level and x < p, swap and move up through min levels (compare grandparents); otherwise move up through max levels. (Opposite if p is on a max level.) O(log n).
- *Example:* insert 5 under 10 → 5 < 10, swap; 5 < root 7, swap → **5 is the new root**.
- **Delete-min:** remove the root, take the last leaf x, find the smallest child or grandchild k of the root; move k up, place x and continue down from k if needed. O(log n).

**B. Deap:** root empty; **left subtree a min-heap, right subtree a max-heap**; each min node i ≤ its corresponding max node j.

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
r[label="",style=dashed];
a[label="5",fillcolor="#c6f6d5"];b[label="45",fillcolor="#fed7d7"];
c[label="10",fillcolor="#c6f6d5"];d[label="8",fillcolor="#c6f6d5"];e[label="25",fillcolor="#fed7d7"];f[label="40",fillcolor="#fed7d7"];
g[label="15",fillcolor="#c6f6d5"];h[label="19",fillcolor="#c6f6d5"];i[label="9",fillcolor="#c6f6d5"];j[label="30",fillcolor="#c6f6d5"];k[label="20",fillcolor="#fed7d7"];l[label="22",fillcolor="#fed7d7"];
r--{a;b}; a--{c;d}; b--{e;f}; c--{g;h}; d--{i;j}; e--{k;l};
lm[label="min heap (left)",shape=plaintext,style="",fixedsize=false];lx[label="max heap (right)",shape=plaintext,style="",fixedsize=false];
{rank=same;lm;r;lx}
}
```

- **Insert:** place x at the next position. In the max side, if x < its partner in the min side, swap and bubble up the min-heap, else bubble up the max-heap (vice versa in the min side). O(log n).
- **Delete-min:** remove the min-heap root, move the hole down by smaller children to a leaf, then insert the last element there by the deap rule. O(log n).

**C. Lazy binomial vs binomial heap:**

| | Binomial heap | Lazy binomial heap |
|---|---|---|
| Root list | one tree per degree | many trees of same degree allowed |
| Insert | O(log n) | O(1) |
| Union | O(log n) | O(1) |
| Delete-min | O(log n) | consolidates; O(log n) amortized |
| Analysis | worst case | amortized |

Lazy binomial heaps lead to Fibonacci heaps.
