@unit ALGORITHMS IN COMPUTING & COMPLEXITY ANALYSIS
@topic Algorithms and algorithms as a technology | c1:Q1; a1:A-I Q1; e:Q11 (A)
**What it is.** An algorithm is a finite sequence of well-defined steps that takes an input and produces an output, solving a stated problem for every valid input. Knuth's five properties are the standard exam answer:

| Property | Meaning |
|---|---|
| Input | zero or more quantities supplied from outside |
| Output | at least one quantity produced |
| Definiteness | every step is precise and unambiguous |
| Finiteness | it terminates after a finite number of steps for every input |
| Effectiveness | each step is basic enough to be done exactly, in finite time, by hand |

A *program* need not be finite (an operating system runs forever); an *algorithm* must be.

**Algorithms as a technology (CLRS chapter 1).** Faster hardware does not remove the need for good algorithms, because the gap between growth rates swamps any constant speed-up.

- Classic example: computer A (10¹⁰ instructions/s) runs insertion sort coded as 2n² instructions; computer B (10⁷ instructions/s, 1000 times slower) runs merge sort coded as 50 n lg n.
- For n = 10⁷: A needs 2·(10⁷)² / 10¹⁰ = 20 000 s (about 5.5 hours); B needs 50·10⁷·lg 10⁷ / 10⁷ ≈ 1163 s (under 20 minutes).
- The slow machine with the better algorithm wins by a factor of about 17, and the factor grows with n.

**Where algorithms sit in computing.** Routing in networks (shortest paths), search engines (indexing, ranking), cryptography (number theory), compilers (parsing, optimisation), bioinformatics (sequence alignment), databases (B-tree indexes, join algorithms), scheduling and resource allocation.

**How to specify an algorithm.** Natural language, pseudocode (most common in exams), flowchart, or a program in a real language. Pseudocode should show control structures (if, while, for), assignment, and procedure calls clearly.

**Steps in designing and analysing an algorithm.**

1. Understand the problem: input, output, special cases.
2. Decide: machine (sequential or parallel), exact or approximate, data structure, design technique.
3. Design the algorithm in pseudocode or a flowchart.
4. Prove that it is correct (induction, loop invariant).
5. Analyse time and space. If it is too slow, go back and redesign.
6. Code it.
7. Test it and measure it.

**Exam tip.** For 2 marks, define and list the five properties. For 6 or 12 marks, add the insertion-sort-versus-merge-sort calculation and two or three application areas.

@topic Time and space complexity; program performance measurement | c1:Q5 (B); a1:A-I Q3; e:Q1; e2:Q1; e2:Q6 (A)
**Space complexity.** S(P) = c + Sₚ(instance), where

- c is the *fixed part*: space for code, simple variables, constants; independent of input size.
- Sₚ is the *variable part*: space that depends on the instance, such as arrays sized by n, and the recursion stack (each call stores parameters, local variables and the return address).
- Example: an iterative sum of n numbers needs n + 3 words (array plus n, i, s); the recursive version needs about 3 words per call times n + 1 calls, so it uses more space even though both are O(n).

**Time complexity.** T(P) = compile time + run time; only run time is analysed. Two ways to count:

1. **Operation counts**: pick the key operation (comparisons in sorting, multiplications in matrix product) and count how often it runs.
2. **Step counts**: assign a step count to each statement (an assignment is 1 step; a loop header runs n + 1 times) and add them. Using a global `count` variable inserted into the program is the textbook way (Horowitz–Sahni).

The result is expressed as a function of input size n, then simplified to its order of growth.

**Program performance measurement** (Sahni) means actually timing the program:

- Use the system clock (`clock()` in C/C++, `System.nanoTime()` in Java).
- Repeat the run many times when one run is shorter than the clock's resolution, then divide.
- Choose input sizes that grow (n = 100, 200, 400, …) and include worst-case inputs.
- Plot measured times against the predicted function (for example n²) and check that the ratio settles to a constant.
- Account for caching, other processes and compiler optimisation; report the hardware and settings.
- Profilers (gprof, perf) show which functions take the time.

**Analysis versus measurement.** Analysis is machine-independent and predicts growth; measurement gives real constants and catches effects that analysis ignores (cache misses, branch mispredictions).

**Exam tip.** Write S(P) = c + Sₚ with a recursive example, the two counting methods, and four or five points on measurement.

@topic Asymptotic analysis and notation | c1:Q2; c1:Q8 (A); a1:A-I Q2; e:Q11 (B); e2:Q11 (A)
**Why asymptotic.** Exact step counts depend on details; for large n only the fastest-growing term matters. Asymptotic notation describes the growth rate and hides constant factors.

**Definitions** (all for n ≥ n₀, with positive constants c, c₁, c₂):

| Notation | Meaning | Definition |
|---|---|---|
| f(n) = O(g(n)) | upper bound | f(n) ≤ c·g(n) |
| f(n) = Ω(g(n)) | lower bound | f(n) ≥ c·g(n) |
| f(n) = Θ(g(n)) | tight bound | c₁·g(n) ≤ f(n) ≤ c₂·g(n) |
| f(n) = o(g(n)) | strictly smaller | f(n) < c·g(n) for every c > 0 |
| f(n) = ω(g(n)) | strictly larger | f(n) > c·g(n) for every c > 0 |

Limit test: if lim f(n)/g(n) = 0 then f = o(g); if it is a positive constant then f = Θ(g); if it is ∞ then f = ω(g).

**Worked example.** Show 3n² + 5n + 2 = Θ(n²).

- Upper: 3n² + 5n + 2 ≤ 3n² + 5n² + 2n² = 10n² for n ≥ 1, so c₂ = 10.
- Lower: 3n² + 5n + 2 ≥ 3n² for n ≥ 1, so c₁ = 3.
- Hence Θ(n²) with c₁ = 3, c₂ = 10, n₀ = 1.

**Order of growth** (slowest to fastest): 1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n! < nⁿ.

**Useful rules.**

- Drop lower-order terms and constants: 7n³ + 100n² = Θ(n³).
- Logs to any base differ only by a constant, so log₂ n = Θ(log₁₀ n).
- Sum rule: O(f) + O(g) = O(max(f, g)). Product rule: O(f)·O(g) = O(f·g).
- Polynomial beats logarithm: (log n)ᵏ = o(n^ε) for any ε > 0. Exponential beats polynomial: nᵏ = o(2ⁿ).

**Common mistake.** O gives only an upper bound; saying "insertion sort is O(n³)" is true but useless. Use Θ when the bound is tight.

**Diagrams.**

```plot
n=np.linspace(0.2,10,200);ax.plot(n,1.5*n+1,label='c·g(n)');ax.plot(n,0.15*n**1.6+0.5*np.sin(n*2)+2,label='f(n)')
ax.axvline(2.2,ls=':',color='gray');ax.set_xticks([2.2]);ax.set_xticklabels(['n₀']);ax.set_yticks([]);ax.set_xlabel('n');ax.set_title('f(n) = O(g(n))',fontsize=10);ax.legend(frameon=False)
```

```plot
n=np.linspace(0.2,10,200);ax.plot(n,0.8*n,label='c·g(n)');ax.plot(n,1.2*n+0.4*np.sin(2*n)+0.3,label='f(n)')
ax.axvline(1.5,ls=':',color='gray');ax.set_xticks([1.5]);ax.set_xticklabels(['n₀']);ax.set_yticks([]);ax.set_xlabel('n');ax.set_title('f(n) = Ω(g(n))',fontsize=10);ax.legend(frameon=False)
```

```plot
n=np.linspace(0.2,10,200);ax.plot(n,1.6*n,label='c₂·g(n)');ax.plot(n,1.2*n+0.4*np.sin(2*n),label='f(n)');ax.plot(n,0.8*n,label='c₁·g(n)')
ax.axvline(1.5,ls=':',color='gray');ax.set_xticks([1.5]);ax.set_xticklabels(['n₀']);ax.set_yticks([]);ax.set_xlabel('n');ax.set_title('f(n) = Θ(g(n))',fontsize=10);ax.legend(frameon=False)
```

**Exam tip.** Give the three main definitions with a sketch of f(n) between c₁g and c₂g, one worked proof, and the growth ordering.

@topic Average-case and worst-case analysis; importance of efficient algorithms | c1:Q5 (A)
**Three cases.** For a fixed input size n, different inputs take different time.

- **Worst case** W(n): the maximum time over all inputs of size n. It is a guarantee, and for many algorithms the worst case occurs often (searching for an absent key).
- **Best case** B(n): the minimum time; rarely useful except to show a lower limit.
- **Average case** A(n): the expected time over a probability distribution of inputs. It needs an assumption, usually that all inputs (or all permutations) are equally likely.

**Example: linear search for key x in n elements.**

- Best case: x is at position 1, so 1 comparison.
- Worst case: x is absent or last, so n comparisons.
- Average (x present, each position equally likely): (1 + 2 + … + n)/n = (n + 1)/2 comparisons. If x is present with probability p: A(n) = p(n + 1)/2 + (1 − p)n.

**Example: quicksort.** Worst case Θ(n²) (already sorted input with first-element pivot); average case Θ(n log n) (about 1.39 n lg n comparisons) over random permutations. This gap is why randomised pivot selection is used.

**Amortised analysis** (related idea): the average cost per operation over a worst-case *sequence* of operations, without any probability. Used for Fibonacci heaps, splay trees and dynamic arrays.

**Importance of efficient algorithms.**

| n | n log₂ n | n² | 2ⁿ |
|---|---|---|---|
| 10 | 33 | 100 | 1024 |
| 100 | 664 | 10⁴ | 1.3 × 10³⁰ |
| 10⁶ | 2 × 10⁷ | 10¹² | astronomically large |

- At 10⁹ operations per second, n² for n = 10⁶ takes about 17 minutes; n log n takes 0.02 s.
- Exponential algorithms are unusable beyond small n however fast the machine is.
- A 100-fold faster computer lets an n² algorithm solve only a 10-fold larger problem, and a 2ⁿ algorithm only about 7 more items.

**Exam tip.** Define the three cases, work linear search fully, mention quicksort's gap, and include a growth table.

@topic Recurrences: substitution and recursion-tree methods | c1:Q6 (A); c1:Q6 (B); c1:Q8 (B); a1:A-I Q4; e:Q6 (A); e:Q6 (B); e2:Q6 (B); e2:Q11 (B)
**Where recurrences come from.** A recursive algorithm's time is expressed in terms of its time on smaller inputs, for example merge sort: T(n) = 2T(n/2) + Θ(n), T(1) = Θ(1).

**1. Substitution method** (guess, then prove by induction).

Example: T(n) = 2T(⌊n/2⌋) + n. Guess T(n) = O(n lg n), that is T(n) ≤ c·n lg n.

- Assume it holds for ⌊n/2⌋: T(⌊n/2⌋) ≤ c⌊n/2⌋ lg⌊n/2⌋.
- Then T(n) ≤ 2c(n/2) lg(n/2) + n = cn lg n − cn lg 2 + n = cn lg n − cn + n ≤ cn lg n when c ≥ 1.
- Base case: choose n₀ = 2 or 3 to avoid lg 1 = 0, and pick c large enough.

Pitfalls: the hypothesis must be proved in *exactly* the guessed form (proving T(n) ≤ cn + n does not show O(n)). If the induction fails by a lower-order term, subtract it: guess T(n) ≤ cn − d.

**Changing variables.** T(n) = 2T(√n) + lg n: let m = lg n, S(m) = T(2ᵐ), giving S(m) = 2S(m/2) + m = O(m lg m), so T(n) = O(lg n · lg lg n).

**Backward substitution** (keep replacing T until the base case, then add up).

Example: T(n) = T(n − 1) + n, T(0) = 0.

- T(n) = T(n − 2) + (n − 1) + n = T(n − 3) + (n − 2) + (n − 1) + n.
- After k steps: T(n − k) + (n − k + 1) + … + n.
- Put k = n: 1 + 2 + … + n = n(n + 1)/2 = Θ(n²).

In the same way T(n) = 2T(n/2) + n gives 2ᵏT(n/2ᵏ) + kn, and with k = lg n this is n + n lg n = Θ(n lg n).

**2. Recursion-tree method** (draw the calls, add cost per level).

Example: T(n) = 3T(n/4) + cn².

- Level 0 costs cn²; level 1 has 3 nodes of cost c(n/4)², total (3/16)cn²; level i costs (3/16)ⁱ cn².
- Depth is log₄ n; the leaves number 3^(log₄ n) = n^(log₄ 3) ≈ n^0.79.
- Total ≤ cn² · Σ(3/16)ⁱ + Θ(n^0.79) = cn² · 16/13 + o(n²) = O(n²).
- The tree gives a good guess; confirm it with substitution for a full answer.

Unequal splits: T(n) = T(n/3) + T(2n/3) + cn. Each level costs at most cn, and the longest path has log₃/₂ n levels, so T(n) = O(n lg n).

**3. Master theorem** for T(n) = aT(n/b) + f(n), a ≥ 1, b > 1. Compare f(n) with n^(log_b a):

| Case | Condition | Result |
|---|---|---|
| 1 | f(n) = O(n^(log_b a − ε)) | T(n) = Θ(n^(log_b a)) |
| 2 | f(n) = Θ(n^(log_b a)) | T(n) = Θ(n^(log_b a) lg n) |
| 3 | f(n) = Ω(n^(log_b a + ε)) and af(n/b) ≤ kf(n), k < 1 | T(n) = Θ(f(n)) |

Examples: T(n) = 9T(n/3) + n is case 1, Θ(n²). T(n) = T(2n/3) + 1 is case 2, Θ(lg n). T(n) = 3T(n/4) + n lg n is case 3, Θ(n lg n). Binary search T(n) = T(n/2) + 1 is Θ(lg n); merge sort is Θ(n lg n); Strassen T(n) = 7T(n/2) + n² is Θ(n^2.81).

**Diagram.**

*Recursion tree for T(n) = 3T(n/4) + cn²*

```dot
rankdir=TB; node[shape=box];
a[label="c n²"];
b1[label="c(n/4)²"];b2[label="c(n/4)²"];b3[label="c(n/4)²"];
c1[label="c(n/16)²"];c2[label="c(n/16)²"];c3[label="c(n/16)²"];c4[label="…",shape=plaintext,style=""];
a->{b1,b2,b3}; b1->{c1,c2,c3}; b2->c4; b3->c4[style=invis];
r0[label="→ c n²",shape=plaintext,style=""];r1[label="→ (3/16) c n²",shape=plaintext,style=""];r2[label="→ (3/16)² c n²",shape=plaintext,style=""];r3[label="Leaves: n^(log₄3) nodes → Θ(n^0.79)",shape=plaintext,style=""];
{rank=same;a;r0} {rank=same;b1;b2;b3;r1} {rank=same;c1;c2;c3;c4;r2} c1->r3[style=invis];
```

**Exam tip.** The syllabus names substitution and recursion tree; show one full example of each, including the induction step, and quote the master theorem as a check.

@topic Data structures and algorithms | a1:A-I Q3
**Relationship.** A data structure is a way of organising data so that the operations an algorithm needs are efficient. The algorithm's running time depends on both its own steps and the cost of the operations it calls. "Algorithms + Data Structures = Programs" (Wirth).

**Abstract data type (ADT) versus data structure.**

- ADT: what operations are offered and what they mean (a priority queue offers insert, find-min, delete-min).
- Data structure: how they are implemented (binary heap, binomial heap, Fibonacci heap).
- The same ADT can have several implementations with different costs.

**Elementary structures.**

| Structure | Access | Search | Insert/delete | Notes |
|---|---|---|---|---|
| Array | O(1) by index | O(n), O(log n) if sorted | O(n) | contiguous, cache friendly |
| Linked list | O(n) | O(n) | O(1) at known position | dynamic size |
| Stack | top only | – | push/pop O(1) | LIFO; recursion, expression evaluation |
| Queue | front only | – | enqueue/dequeue O(1) | FIFO; BFS, scheduling |
| Hash table | – | O(1) average | O(1) average | no ordering |
| Balanced BST | – | O(log n) | O(log n) | ordered operations |
| Heap | min O(1) | O(n) | O(log n) | priority queue |

**How the choice changes the algorithm's cost.**

- Dijkstra's shortest paths: O(V²) with an array, O((V + E) log V) with a binary heap, O(E + V log V) with a Fibonacci heap.
- Kruskal's MST: needs fast union and find; a disjoint-set forest with union by rank and path compression makes it near linear.
- Databases on disk use B-trees because each node fits one disk block, so a search needs only log_m n disk reads.
- Dictionary of words with prefix queries: a trie answers in O(word length) regardless of how many words are stored.

**Exam tip.** Define ADT and data structure, give a short table, then two or three examples where changing the data structure changes the complexity.

@unit HEAP STRUCTURES
@topic Min-max heaps | c1:Q3; c1:Q9 (B); a1:A-I Q5; e:Q12 (A); e2:Q2; e2:Q12 (A)
**First, the max heap (binary heap).** A complete binary tree in which every parent is ≥ its children, so the largest key is at the root. In an array the parent of i is ⌊i/2⌋ and the children are 2i and 2i + 1.

- **Insert:** put the key at the end and move it up while it is larger than its parent. O(log n).
- **Delete-max:** move the last key to the root and move it down, always swapping with the larger child. O(log n).
- **Build heap:** move down every node from ⌊n/2⌋ to 1. O(n).

A max heap finds only the maximum quickly. A min-max heap gives both ends.

**Purpose of a min-max heap.** A double-ended priority queue: find and delete both the minimum and the maximum in O(log n), with find-min and find-max in O(1).

**Structure.** A complete binary tree stored in an array, with levels alternating:

- Even levels (0, 2, 4 …, root at level 0) are **min levels**: a node is ≤ every node in its subtree.
- Odd levels are **max levels**: a node is ≥ every node in its subtree.
- So the minimum is at the root; the maximum is the larger of the root's two children (or the root if n = 1).

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
r[label="5",fillcolor="#c6f6d5"];a[label="70",fillcolor="#fed7d7"];b[label="40",fillcolor="#fed7d7"];c[label="30",fillcolor="#c6f6d5"];d[label="9",fillcolor="#c6f6d5"];e[label="7",fillcolor="#c6f6d5"];f[label="15",fillcolor="#c6f6d5"];g[label="45",fillcolor="#fed7d7"];h[label="50",fillcolor="#fed7d7"];i[label="30",fillcolor="#fed7d7"];
r--{a;b}; a--{c;d}; b--{e;f}; c--{g;h}; d--i;
}
```

*Green = min level, red = max level.*

**Insert x** (place at the next free position i, then fix):

1. Let p be the parent of i.
2. If i's parent is on a min level and x < p: move p down to i, and continue with *VerifyMin* from p's position, comparing x with grandparents (i/4) and moving up while x is smaller.
3. Else if p is on a min level and x > p: continue with *VerifyMax* from i, comparing with grandparents and moving up while x is larger.
4. The max-level case is symmetric.

Because it climbs by grandparents, insertion takes O(log n).

**Delete-min.** Remove the root; take the last element x out of the array and reinsert it at the root:

1. If the root has no children, place x there.
2. Find k, the smallest among the root's children and grandchildren.
3. If x ≤ heap[k], place x at the root.
4. If k is a child, swap (place heap[k] at the root, x at k).
5. If k is a grandchild: move heap[k] up to the root; if x > parent of k, swap x with that parent; then repeat the process at k.

Delete-max is the same with the larger child of the root as the starting point. Both are O(log n).

**Comparison with a deap.** Both give O(1) min/max and O(log n) updates; the deap's insert and delete are slightly simpler to code.

**Exam tip.** Draw a min-max heap of 10–12 keys, insert one value showing the grandparent comparisons, and delete the minimum showing the child/grandchild check.

@topic Deaps | c1:Q9 (B)
**Purpose.** Another double-ended priority queue (double-ended heap) supporting insert, delete-min and delete-max in O(log n).

**Structure.**

- A complete binary tree whose **root is empty**.
- The left subtree of the root is a **min-heap**; the right subtree is a **max-heap**.
- For every node i in the min-heap, let j be its *corresponding node* in the max-heap (same position). If j does not exist, use j's parent. Then **key(i) ≤ key(j)**.

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
r[label="",style=dashed];a[label="5",fillcolor="#c6f6d5"];b[label="45",fillcolor="#fed7d7"];c[label="10",fillcolor="#c6f6d5"];d[label="8",fillcolor="#c6f6d5"];e[label="25",fillcolor="#fed7d7"];f[label="40",fillcolor="#fed7d7"];g[label="15",fillcolor="#c6f6d5"];h[label="19",fillcolor="#c6f6d5"];i[label="9",fillcolor="#c6f6d5"];j[label="30",fillcolor="#c6f6d5"];k[label="20",fillcolor="#fed7d7"];
r--{a;b}; a--{c;d}; b--{e;f}; c--{g;h}; d--{i;j}; e--k;
}
```

*Green = min-heap (left), red = max-heap (right), the root is empty.*

Corresponding node: for a node at array index i in the min-heap, j = i + 2^(⌊log₂ i⌋ − 1); if j > n, use ⌊j/2⌋.

**Insert x** at the new last position n:

- If n is in the max-heap, let i be its corresponding min-heap node. If x < key(i), move key(i) to n and insert x into the min-heap by sifting up from i; otherwise sift x up in the max-heap.
- If n is in the min-heap, let j be its corresponding max-heap node (or parent). If x > key(j), move key(j) to n and sift x up in the max-heap; otherwise sift x up in the min-heap.

**Delete-min.**

1. Remove the min-heap root (position 2), leaving a hole.
2. Move the hole down the min-heap along the smaller child to a leaf.
3. Take the last element x and insert it into the hole's leaf position with the same corresponding-node check as insertion.

Delete-max is symmetric on the right subtree. All operations follow one root-to-leaf path, so they are O(log n).

**Exam tip.** State the three properties, draw an example with corresponding-node arrows, and trace one insertion that crosses from one side to the other.

@topic Leftist heaps | c1:Q4; c1:Q7 (B); e:Q7 (A); e:Q12 (B)
**Purpose.** A priority queue that supports **meld (merge) of two heaps in O(log n)**, which an array-based binary heap cannot do (it needs O(n)).

**Null path length / shortest.** For a node x, s(x) (also called npl or rank) is the length of the shortest path from x to an external (null) node. s(null) = 0; s(x) = 1 + min(s(left), s(right)).

**Leftist property.** For every node, s(left child) ≥ s(right child). So the shortest path is always down the right side, and s(x) = 1 + s(right child).

**Key facts.**

- The right path from the root has length s(root).
- A subtree whose root has s(x) = r has at least 2ʳ − 1 nodes, so s(root) ≤ log₂(n + 1).
- Therefore the right path has O(log n) nodes, and all work is done along right paths.
- A min-leftist tree is also heap-ordered (parent ≤ children).

**Meld(A, B)** (min-leftist):

1. If one is empty, return the other.
2. Let A be the heap with the smaller root. Recursively meld A's right subtree with B; make the result A's new right subtree.
3. If s(left of A) < s(right of A), swap A's children.
4. Update s(A) = 1 + s(right of A).

**Other operations use meld.**

- Insert x: meld the heap with a one-node heap containing x. O(log n).
- Delete-min: remove the root, meld its left and right subtrees. O(log n).
- Initialise from n elements: put n single-node heaps in a queue and repeatedly meld the first two, appending the result; O(n) total.

**Height-biased versus weight-biased.** The version above is height-biased (HBLT). A weight-biased leftist tree (WBLT) uses subtree size w(x) instead of s(x) and allows delete-min in one top-down pass.

**Exam tip.** Define s(x) with a small tree labelled with s values, state the leftist property, and trace one meld showing the child swaps.

@topic Binomial heaps | c1:Q7 (A); e2:Q7 (A)
**Binomial tree Bₖ.** Defined recursively: B₀ is a single node; Bₖ is two Bₖ₋₁ trees linked so that one root becomes the leftmost child of the other.

Properties of Bₖ:

- It has 2ᵏ nodes and height k.
- The root has degree k, with children B_{k−1}, B_{k−2}, …, B₀ from left to right.
- There are C(k, i) nodes at depth i (hence the name "binomial").

**Binomial heap.** A collection (forest) of heap-ordered binomial trees with **at most one tree of each degree**, kept in a root list ordered by degree.

- A heap with n nodes has trees matching the 1-bits of n in binary. For n = 13 = 1101₂: trees B₃, B₂ and B₀.
- So there are at most ⌊log₂ n⌋ + 1 trees.

**Operations.**

| Operation | Method | Time |
|---|---|---|
| Find-min | scan the root list | O(log n) (O(1) with a min pointer) |
| Link two Bₖ | make the larger root a child of the smaller | O(1) |
| Union (meld) | merge root lists by degree, then link equal degrees, like binary addition with carry | O(log n) |
| Insert | union with a one-node heap | O(log n) worst, O(1) amortised |
| Delete-min | remove the min root, reverse its child list into a new heap, union | O(log n) |
| Decrease-key | bubble up inside the tree | O(log n) |
| Delete | decrease-key to −∞, then delete-min | O(log n) |

**Union example.** Heap A has B₀ and B₁ (n = 3); heap B has B₀ (n = 1). Merge lists: B₀, B₀, B₁. Link the two B₀ into a B₁ (carry): now B₁, B₁; link into a B₂. Result: one B₂ with 4 nodes, exactly as 3 + 1 = 100₂.

**Diagram.**

*Binomial trees B0 to B3*

```dot
graph{ node[shape=circle,width=0.3,label=""];
subgraph cluster0{label="B0";style=rounded; a0}
subgraph cluster1{label="B1";style=rounded; b0--b1}
subgraph cluster2{label="B2";style=rounded; c0--c1; c0--c2; c1--c3}
subgraph cluster3{label="B3";style=rounded; d0--d1; d0--d2; d0--d3; d1--d4; d1--d5; d2--d6; d4--d7}
}
```

**Exam tip.** Draw B₀–B₃, state the properties, and show union as binary addition with one worked example.

@topic Fibonacci heaps | c1:Q9 (A); e2:Q12 (B)
**Purpose.** A priority queue with very cheap amortised operations, giving the best known bounds for Dijkstra's and Prim's algorithms (O(E + V log V)).

**Structure.**

- A collection of heap-ordered trees whose roots sit in a circular doubly linked **root list**, with a pointer to the minimum root.
- Children of each node are also in a circular doubly linked list.
- Each node has a **degree** (number of children) and a boolean **mark** (whether it has lost a child since it last became a child).
- Trees are not required to be binomial; they become nearly binomial through consolidation.

**Potential function** for amortised analysis: Φ = t(H) + 2m(H), where t is the number of trees and m the number of marked nodes.

**Operations and amortised costs.**

| Operation | What it does | Amortised time |
|---|---|---|
| Insert | add a single-node tree to the root list; update min | O(1) |
| Find-min | return the min pointer | O(1) |
| Union | splice the two root lists; keep the smaller min | O(1) |
| Extract-min | move the min's children to the root list, remove the min, then **consolidate** | O(log n) |
| Decrease-key | lower the key; if it breaks heap order, **cut** the node to the root list and **cascade** | O(1) |
| Delete | decrease-key to −∞, then extract-min | O(log n) |

**Consolidate.** Walk the root list with an array A indexed by degree. When two roots have the same degree, link them (the larger root becomes a child of the smaller), increasing the degree, and repeat. At the end at most one root per degree remains.

**Cascading cut.** After cutting node x from parent y:

- If y is unmarked, mark it (it has lost one child).
- If y is already marked, cut y too and move it to the root list, unmark it, and continue with y's parent.

This keeps every subtree large: a node of degree k has at least F_{k+2} ≥ φᵏ descendants (φ ≈ 1.618), which is where the name comes from and why the maximum degree is O(log n).

**Diagram.**

*A Fibonacci heap*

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

**Exam tip.** Draw a small Fibonacci heap, show extract-min with consolidation, and a decrease-key that triggers a cascading cut; give the cost table.

@topic Skew heaps | c1:Q7 (B); e:Q7 (B); e2:Q7 (B)
**Idea.** A *self-adjusting* version of the leftist heap: it stores no s-values and keeps no balance condition. Instead, it swaps children unconditionally during every merge, which keeps right paths short on average.

**Merge(A, B)** (min skew heap):

1. If one is empty, return the other.
2. Let A have the smaller root. Merge A's right subtree with B.
3. **Always swap** A's left and right children (the merged result becomes the left child).

In the usual top-down version, every node on the merge path has its children swapped, except possibly the last.

**Other operations.** Insert = merge with a single node. Delete-min = remove the root and merge its two subtrees.

**Complexity.**

- A single operation can take O(n) in the worst case (a long right path is possible).
- Amortised over any sequence, every operation costs **O(log n)** (Sleator and Tarjan, using the potential "number of heavy right children").

**Skew versus leftist.**

| | Leftist heap | Skew heap |
|---|---|---|
| Extra field | s(x) per node | none |
| Swap rule | only if s(left) < s(right) | always |
| Bound | O(log n) worst case | O(log n) amortised |
| Code | slightly longer | very short |

**Exam tip.** Show one merge with the swaps drawn step by step, and state the worst-case versus amortised contrast with leftist heaps.

@topic Lazy-binomial heaps | c1:Q9 (B); e:Q2
**Idea.** A binomial heap that **postpones** the work of combining trees. Instead of keeping at most one tree per degree all the time, it lets duplicates accumulate and cleans up only during delete-min. This is the step from binomial heaps toward Fibonacci heaps.

**Operations.**

- **Insert**: add a new B₀ to the root list. O(1) actual time.
- **Meld**: concatenate the two root lists (circular doubly linked lists). O(1).
- **Find-min**: kept with a min pointer. O(1).
- **Delete-min**: remove the min root, add its children to the root list, then **consolidate**: link trees of equal degree (pairwise, like a Fibonacci heap) until every degree appears at most once; recompute min. Actual time O(t + log n) where t is the number of trees.

**Amortised analysis.** Use potential Φ = number of trees. Insert and meld raise Φ by a constant, so they cost O(1) amortised. Delete-min pays for the linking with the drop in Φ, giving O(log n) amortised.

**Comparison.**

| | Binomial (eager) | Lazy binomial | Fibonacci |
|---|---|---|---|
| Insert | O(log n) | O(1) amortised | O(1) amortised |
| Meld | O(log n) | O(1) | O(1) |
| Delete-min | O(log n) | O(log n) amortised | O(log n) amortised |
| Decrease-key | O(log n) | O(log n) | O(1) amortised |

The lazy binomial heap still keeps every tree binomial, so decrease-key bubbles up in O(log n); Fibonacci heaps add cuts and marks to make decrease-key O(1).

**Exam tip.** Explain "lazy" (defer consolidation), give the potential argument in two lines and the comparison table.

@unit SEARCH STRUCTURES
@topic Binary search trees | c2:Q1; a2:A-II Q1; e:Q13 (A); e2:Q3
**Definition.** A binary tree in which, for every node with key k, all keys in the left subtree are < k and all keys in the right subtree are > k. An in-order traversal lists the keys in sorted order.

**Search(x).** Start at the root; if x equals the key, stop; if smaller go left, else go right; reaching null means x is absent. Cost O(h), h = height.

**Insert(x).** Search for x; at the null link where the search ends, attach a new node. O(h).

**Delete(x).** Three cases:

1. x is a leaf: remove it.
2. x has one child: link the child to x's parent.
3. x has two children: replace x's key with its **in-order successor** (smallest key in the right subtree) or predecessor (largest in the left), then delete that node, which has at most one child.

**Example.** Insert 50, 30, 70, 20, 40, 60, 80. Delete 50: successor 60 replaces it, and 60's original node is removed.

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; a[label="50",fillcolor="#fed7d7"];b[label="30"];c[label="70"];d[label="20"];e[label="40"];f[label="60",fillcolor="#c6f6d5"];g[label="80"]; a--{b;c}; b--{d;e}; c--{f;g}}
subgraph cluster_b{label="After deleting 50";style=rounded; A[label="60",fillcolor="#c6f6d5"];B[label="30"];C[label="70"];E[label="20"];F[label="40"];x[style=invis];G[label="80"]; A--{B;C}; B--{E;F}; C--x[style=invis]; C--G}
}
```

**Height and cost.**

- Best/balanced: h = ⌊log₂ n⌋, operations O(log n).
- Average over random insertion orders: the expected depth of a node is about 1.39 log₂ n (expected height about 2.99 log₂ n), so O(log n).
- Worst (sorted insertions): h = n − 1, a "linked list", so O(n). This is why balanced trees (AVL, red-black, B-trees) exist.

**Other operations.** Find min/max (follow left/right links), successor/predecessor, range queries, k-th smallest (with subtree sizes stored).

**Exam tip.** Define, trace insertion of a key sequence, show all three deletion cases with diagrams, and note the O(n) worst case motivating balancing.

@topic AVL trees | c2:Q2; c2:Q5 (A); a2:A-II Q1; e:Q13 (B); e2:Q8 (A); e2:Q8 (B); e2:Q13 (A)
**Definition** (Adelson-Velsky and Landis, 1962). A binary search tree in which, for every node, the heights of the left and right subtrees differ by at most 1. **Balance factor** bf = height(left) − height(right) ∈ {−1, 0, +1}.

**Height bound.** The minimum number of nodes in an AVL tree of height h satisfies N(h) = N(h−1) + N(h−2) + 1 (a Fibonacci-like recurrence), so h < 1.44 log₂(n + 2). Search, insert and delete are therefore O(log n) in the worst case.

**Insertion.** Insert as in a BST, then walk back up updating balance factors. The first node A whose bf becomes ±2 is rebalanced by one of four rotations, chosen by where the new node went:

| Case | New node in | Fix |
|---|---|---|
| LL | left subtree of A's left child | single right rotation at A |
| RR | right subtree of A's right child | single left rotation at A |
| LR | right subtree of A's left child | left rotation at the child, then right rotation at A (double) |
| RL | left subtree of A's right child | right rotation at the child, then left rotation at A (double) |

After one (single or double) rotation, the subtree regains its old height, so insertion needs at most one rebalancing.

**Example.** Insert 30, 20, 10: node 30 gets bf = +2 with the new node in the left-left position → right rotation gives 20 as root with children 10 and 30. Insert 10, 30, 20: node 10 has bf = −2, new node in RL position → right-rotate 30, then left-rotate 10 → root 20.

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
subgraph cluster_a{label="Before (A unbalanced)";style=rounded; A;B;T3[shape=triangle];T1[shape=triangle];T2[shape=triangle]; A--{B;T3}; B--{T1;T2}}
subgraph cluster_b{label="After LL right rotation";style=rounded; b[label="B"];t1[label="T1",shape=triangle];a[label="A"];t2[label="T2",shape=triangle];t3[label="T3",shape=triangle]; b--{t1;a}; a--{t2;t3}}
}
```

**Deletion.** Delete as in a BST, then walk up; at each unbalanced node apply the rotation chosen by the balance factor of its taller child. Unlike insertion, deletion may need a rotation at every level, O(log n) rotations.

**AVL versus red-black.** AVL trees are more strictly balanced (faster lookups), red-black trees do fewer rotations on updates (better for insert-heavy use).

**Exam tip.** For 12 marks: definition, balance factor, the four rotation cases with diagrams, and a full insertion trace of 8–10 keys showing each rotation.

@topic 2-3 trees and 2-3-4 trees | c2:Q5 (B); c2:Q6 (B); a2:A-II Q2; e:Q8 (A)
**2-3 tree.** A search tree in which

- every internal node is a **2-node** (one key, two children) or a **3-node** (two keys, three children);
- **all leaves are at the same level** (perfectly height balanced);
- keys are ordered: in a 3-node with keys a < b, the left subtree holds keys < a, the middle a…b, the right > b.

Height is between log₃ n and log₂ n, so all operations are O(log n).

**Insertion into a 2-3 tree.** Always insert into a leaf.

1. If the leaf is a 2-node, it becomes a 3-node. Done.
2. If it is a 3-node, it temporarily holds three keys: **split** it, keep the smallest and largest as two 2-nodes, and push the middle key up to the parent.
3. If the parent overflows, split it too; a split of the root creates a new root, which is the only way the tree grows taller.

Example: insert 10, 20, 30 → after 30 the leaf (10, 20, 30) splits, 20 becomes the root with children 10 and 30. Insert 40, 50 → leaf (30, 40, 50) splits, 40 goes up: root (20, 40), leaves 10, 30, 50.

**Deletion.** Swap the key with its in-order successor so deletion happens in a leaf. If the leaf becomes empty: **borrow** from a sibling 3-node through the parent (rotation), or **merge** with a sibling 2-node, pulling a key down from the parent; this may propagate up and shrink the height.

**2-3-4 tree.** Also allows **4-nodes** (three keys, four children). Advantage: insertion can be done in one **top-down** pass by splitting every 4-node met on the way down, so there is always room in the parent and no upward propagation.

**Link to red-black trees.** A 2-3-4 tree maps exactly onto a red-black tree: a 3-node becomes a black node with one red child, a 4-node becomes a black node with two red children. Red-black trees are the binary implementation of 2-3-4 trees.

**Diagram.**

*2-3 tree insertion: 10, 20, 30, 40, 50*

```dot
graph{ node[shape=record,style="filled",fillcolor="#e8f4fd",color="#2b6cb0"];
subgraph cluster_a{label="Insert 10, 20, 30: node full";style=rounded; a[label="10 | 20 | 30",fillcolor="#fed7d7"]}
subgraph cluster_b{label="Split: 20 moves up";style=rounded; b[label="20"];b1[label="10"];b2[label="30"]; b--{b1;b2}}
subgraph cluster_c{label="Insert 40, 50: [30 40 50] splits, 40 goes up";style=rounded; c[label="20 | 40"];c1[label="10"];c2[label="30"];c3[label="50"]; c--{c1;c2;c3}}
}
```

**Exam tip.** Draw the node types, trace a sequence of 7–10 insertions showing each split, and state the 2-3-4 / red-black correspondence.

@topic Red-black trees | c2:Q6 (A); c2:Q6 (B); a2:A-II Q3; e2:Q8 (B); e2:Q13 (B)
**Definition.** A binary search tree with one extra bit per node (colour) and these properties:

1. Every node is red or black.
2. The root is black.
3. Every leaf (NIL) is black.
4. A red node's children are both black (no two reds in a row).
5. Every path from a node to its descendant NIL leaves has the same number of black nodes (the **black-height**).

**Height bound.** A subtree rooted at x has at least 2^(bh(x)) − 1 internal nodes; since at least half the nodes on any root-to-leaf path are black, h ≤ 2 log₂(n + 1). So operations are O(log n).

**Insertion.** Insert as in a BST and colour the new node z **red** (so black-heights are unchanged). Only property 4 can break (if z's parent is red). Fix up while the parent is red, with uncle y:

| Case | Situation | Action |
|---|---|---|
| 1 | uncle y is red | recolour parent and uncle black, grandparent red; move z up to the grandparent |
| 2 | uncle black, z is an "inner" child (zig-zag) | rotate at the parent to make it case 3 |
| 3 | uncle black, z is an "outer" child (zig-zig) | rotate at the grandparent, swap colours of parent and grandparent |

Finally colour the root black. At most two rotations per insertion; recolouring may go up O(log n) levels.

**Example.** Insert 10, 20, 30: 10 black root; 20 red right child; 30 red under red 20 with black (NIL) uncle, outer case → left-rotate at 10, recolour: 20 black root, 10 and 30 red.

**Deletion.** BST delete; if the removed node was black, a "double black" appears and is fixed by four cases based on the sibling's colour and its children (recolour, rotate). At most three rotations.

**Uses.** Java TreeMap, C++ std::map, the Linux kernel's scheduler (CFS) and memory maps.

**Diagram.**

*Red-black insertion: 10, 20, 30, 15*

```dot
graph{ node[shape=circle,width=0.5,fixedsize=true,fontcolor="white"];
subgraph cluster_a{label="Insert 30: line 10-20-30 → rotate";style=rounded; a20[label="20",fillcolor="black"];a10[label="10",fillcolor="#c53030"];a30[label="30",fillcolor="#c53030"]; a20--{a10;a30}}
subgraph cluster_b{label="Insert 15: uncle 30 red → recolour";style=rounded; b20[label="20",fillcolor="black"];b10[label="10",fillcolor="black"];b30[label="30",fillcolor="black"];bx[style=invis];b15[label="15",fillcolor="#c53030"]; b20--{b10;b30}; b10--bx[style=invis]; b10--b15}
}
```

**Exam tip.** List the five properties, prove the height bound in three lines, draw the three insertion cases, and trace a short insertion sequence.

@topic B-trees | c2:Q8 (B); a2:A-II Q3; e:Q8 (B)
**Purpose.** A balanced multiway search tree designed for **disks**: each node fills a disk block, so the tree is very shallow and a search needs few block reads. Used in databases and file systems (B⁺-trees in MySQL InnoDB, NTFS, ext4 directory indexes).

**B-tree of order m** (maximum m children):

- Every node has at most m children and m − 1 keys.
- Every node except the root has at least ⌈m/2⌉ children (at least ⌈m/2⌉ − 1 keys).
- The root has at least 2 children unless it is a leaf.
- All leaves are at the same level.
- Keys inside a node are sorted; the subtree between keys kᵢ and kᵢ₊₁ holds keys in that range.

Height h ≤ log_⌈m/2⌉((n + 1)/2) + 1. With m = 200 and a million keys, h ≤ 3 or 4, so a search reads at most 4 blocks.

**Search.** In each node, search the key list (linearly or by binary search), then follow the right child pointer. O(log_m n) node reads.

**Insertion.** Insert into the correct leaf. If it now has m keys (overflow), **split** it: the middle key moves up to the parent, the left and right halves become two nodes. Splits can cascade to the root, and a root split increases the height by one.

Example (order 5, max 4 keys): insert 1 … 5 into a single leaf; at 5 the leaf (1 2 3 4 5) splits, 3 goes up to a new root with children (1 2) and (4 5).

**Deletion.**

1. If the key is in an internal node, replace it with its predecessor or successor from a leaf and delete that.
2. If a leaf drops below the minimum: **borrow** a key from an adjacent sibling with spare keys (through the parent), or else **merge** with a sibling and pull the separating key down from the parent. Merges can cascade and reduce the height.

**B⁺-tree variant.** All records are in the leaves, internal nodes hold only keys for routing, and leaves are linked for fast range scans.

**Diagram.**

*A B-tree of order 5*

```dot
graph{ node[shape=record,style=filled,fillcolor="#e8f4fd",color="#2b6cb0"];
r[label="10"]; a[label="3 | 6"]; b[label="13 | 18"];
l1[label="1 | 2"];l2[label="4 | 5"];l3[label="7 | 8 | 9"];l4[label="11 | 12"];l5[label="14 | 16"];l6[label="19 | 20 | 21 | 24"];
r--{a;b}; a--{l1;l2;l3}; b--{l4;l5;l6};
}
```

**Exam tip.** Give the properties, the height formula with a numeric example, and trace insertion of 10–15 keys into an order-3 or order-5 tree showing every split.

@topic Splay trees and tries | c2:Q8 (A); a2:A-II Q4; e:Q3
**Splay trees** (Sleator and Tarjan) are self-adjusting BSTs: after every access, the accessed node is moved to the root by a sequence of rotations called **splaying**. No balance information is stored.

Splay steps, with x the node, p its parent, g its grandparent:

| Step | When | Rotations |
|---|---|---|
| Zig | p is the root | one rotation at p |
| Zig-zig | x and p are both left (or both right) children | rotate at g, then at p |
| Zig-zag | x is a left child and p a right child, or vice versa | rotate at p, then at g |

- Search, insert, delete: do the BST operation, then splay the last node touched.
- **Amortised O(log n)** per operation (access lemma), though one operation can cost O(n).
- Recently used items stay near the root, so they suit caches and data with locality. Splaying also roughly halves the depth of nodes on the access path.

**Tries** (from "retrieval") store a set of strings by their characters.

- Each edge is labelled by a character; each node represents a prefix; a flag marks nodes where a word ends.
- Search or insert a word of length L in **O(L)** regardless of how many words are stored.
- Supports prefix queries ("all words starting with *pre*") and sorted output by traversal.
- Space can be large (an array of 26 pointers per node); compressed tries (Patricia, radix trees) merge chains of single-child nodes.

Example: words *to, tea, ten, inn*:

```dot
graph{ node[shape=circle,width=0.45,fixedsize=true];
r[label="root",shape=box,fixedsize=false];t;i;o[fillcolor="#c6f6d5"];e;n1[label="n"];a[fillcolor="#c6f6d5"];n2[label="n",fillcolor="#c6f6d5"];n3[label="n",fillcolor="#c6f6d5"];
r--{t;i}; t--{o;e}; e--{a;n2}; i--n1--n3;
}
```

*Green = end of a word.*

Uses: autocomplete, spell-checkers, IP routing (longest-prefix match), dictionaries.

**Diagrams.**

*Zig*

```dot
graph{ node[shape=circle,width=0.4,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; p[label="p"];x[label="x",fillcolor="#fefcbf"];C[label="C",shape=triangle];A[label="A",shape=triangle];B[label="B",shape=triangle]; p--{x;C}; x--{A;B}}
subgraph cluster_b{label="After zig (rotate right at p)";style=rounded; x2[label="x",fillcolor="#fefcbf"];A2[label="A",shape=triangle];p2[label="p"];B2[label="B",shape=triangle];C2[label="C",shape=triangle]; x2--{A2;p2}; p2--{B2;C2}}
}
```

*Zig-zig*

```dot
graph{ node[shape=circle,width=0.4,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; g[label="g"];p[label="p"];D[label="D",shape=triangle];x[label="x",fillcolor="#fefcbf"];C[label="C",shape=triangle];A[label="A",shape=triangle];B[label="B",shape=triangle]; g--{p;D}; p--{x;C}; x--{A;B}}
subgraph cluster_b{label="After zig-zig";style=rounded; x2[label="x",fillcolor="#fefcbf"];A2[label="A",shape=triangle];p2[label="p"];B2[label="B",shape=triangle];g2[label="g"];C2[label="C",shape=triangle];D2[label="D",shape=triangle]; x2--{A2;p2}; p2--{B2;g2}; g2--{C2;D2}}
}
```

*Zig-zag*

```dot
graph{ node[shape=circle,width=0.4,fixedsize=true];
subgraph cluster_a{label="Before";style=rounded; g[label="g"];p[label="p"];D[label="D",shape=triangle];A[label="A",shape=triangle];x[label="x",fillcolor="#fefcbf"];B[label="B",shape=triangle];C[label="C",shape=triangle]; g--{p;D}; p--{A;x}; x--{B;C}}
subgraph cluster_b{label="After zig-zag";style=rounded; x2[label="x",fillcolor="#fefcbf"];p2[label="p"];g2[label="g"];A2[label="A",shape=triangle];B2[label="B",shape=triangle];C2[label="C",shape=triangle];D2[label="D",shape=triangle]; x2--{p2;g2}; p2--{A2;B2}; g2--{C2;D2}}
}
```

**Exam tip.** For splay trees, draw the three cases and splay a node in a small tree; for tries, build one for 5–6 words and state the O(L) cost.

@unit GREEDY & DIVIDE AND CONQUER
@topic Quicksort | c2:Q4; c2:Q7 (A); a2:A-II Q5; e:Q14 (A); e2:Q14 (A)
**Divide and conquer** solves a problem by (1) dividing it into smaller subproblems, (2) conquering them recursively, and (3) combining the results.

**Quicksort** (Hoare, 1960) applies it to sorting:

1. **Divide**: choose a pivot and **partition** the array so that elements ≤ pivot are to its left and elements ≥ pivot to its right; the pivot ends in its final position.
2. **Conquer**: sort the two parts recursively.
3. **Combine**: nothing to do; the array is already sorted in place.

**Partition (Hoare style, pivot = first element).** Move i right until a[i] ≥ pivot, move j left until a[j] ≤ pivot; if i < j swap and continue; when they cross, swap the pivot with a[j].

**Trace.** a = 65 70 75 80 85 60 55 50 45, pivot 65.

- i stops at 70, j stops at 45 → swap: 65 45 75 80 85 60 55 50 70.
- i stops at 75, j at 50 → swap: 65 45 50 80 85 60 55 75 70.
- i at 80, j at 55 → swap: 65 45 50 55 85 60 80 75 70.
- i at 85, j at 60 → swap: 65 45 50 55 60 85 80 75 70.
- i at 85, j at 60, crossed → swap pivot with 60: **60 45 50 55 65** 85 80 75 70. 65 is in place; recurse on both sides.

**Analysis.**

- Worst case: the pivot is always the smallest or largest (sorted input, first-element pivot): T(n) = T(n − 1) + Θ(n) = **Θ(n²)**.
- Best case: balanced splits: T(n) = 2T(n/2) + Θ(n) = **Θ(n log n)**.
- Average case (random input): **Θ(n log n)**, about 1.39 n log₂ n comparisons.
- Space: O(log n) stack on average (recurse on the smaller part first to guarantee it).
- Not stable; in place.

**Improvements.** Random pivot or median-of-three (avoids the sorted-input worst case); switch to insertion sort for small parts (n < 10–20); three-way partition when there are many duplicates.

**Exam tip.** Write the algorithm and partition pseudocode, trace one full partition, and derive the best and worst cases with recurrences.

@topic Strassen's matrix multiplication | c2:Q7 (B); a2:A-II Q5
**Problem.** Multiply two n × n matrices. The usual method computes each of n² entries with n multiplications: **Θ(n³)**.

**Simple divide and conquer.** Split each matrix into four n/2 × n/2 blocks:

C₁₁ = A₁₁B₁₁ + A₁₂B₂₁, C₁₂ = A₁₁B₁₂ + A₁₂B₂₂, C₂₁ = A₂₁B₁₁ + A₂₂B₂₁, C₂₂ = A₂₁B₁₂ + A₂₂B₂₂.

That is 8 multiplications of half-size matrices: T(n) = 8T(n/2) + Θ(n²) = Θ(n³). No gain.

**Strassen (1969)** uses only **7** multiplications and 18 additions/subtractions:

- P = (A₁₁ + A₂₂)(B₁₁ + B₂₂)
- Q = (A₂₁ + A₂₂)B₁₁
- R = A₁₁(B₁₂ − B₂₂)
- S = A₂₂(B₂₁ − B₁₁)
- T = (A₁₁ + A₁₂)B₂₂
- U = (A₂₁ − A₁₁)(B₁₁ + B₁₂)
- V = (A₁₂ − A₂₂)(B₂₁ + B₂₂)

Then C₁₁ = P + S − T + V, C₁₂ = R + T, C₂₁ = Q + S, C₂₂ = P + R − Q + U.

**Analysis.** T(n) = 7T(n/2) + Θ(n²). By the master theorem (case 1, n^(log₂ 7)), T(n) = **Θ(n^2.81)**.

**Worked 2 × 2 example.** A = [1 3; 7 5], B = [6 8; 4 2].

- P = (1 + 5)(6 + 2) = 48; Q = (7 + 5)·6 = 72; R = 1·(8 − 2) = 6; S = 5·(4 − 6) = −10; T = (1 + 3)·2 = 8; U = (7 − 1)(6 + 8) = 84; V = (3 − 5)(4 + 2) = −12.
- C₁₁ = 48 − 10 − 8 − 12 = 18; C₁₂ = 6 + 8 = 14; C₂₁ = 72 − 10 = 62; C₂₂ = 48 + 6 − 72 + 84 = 66.
- Check directly: 1·6 + 3·4 = 18, 1·8 + 3·2 = 14, 7·6 + 5·4 = 62, 7·8 + 5·2 = 66. ✓

**Practical notes.** Large constants and extra additions make it worthwhile only for large matrices (switch to the ordinary method below a cut-off, often n ≈ 64–512). It is less numerically stable. Later algorithms reach about O(n^2.37) but are impractical.

**Exam tip.** Write all seven products and four combinations, derive the recurrence, and do one 2 × 2 example with a check.

@topic Convex hull | c2:Q9 (A); e:Q14 (B); e2:Q4; e2:Q9 (B)
**Problem.** Given n points in the plane, find the smallest convex polygon that contains all of them; its vertices are a subset of the points. Think of a rubber band stretched around nails.

**Orientation test** (used by every method). For points p, q, r compute the cross product
cross = (q.x − p.x)(r.y − p.y) − (q.y − p.y)(r.x − p.x).
Positive means a left (counter-clockwise) turn, negative a right turn, zero collinear.

**Divide and conquer: QuickHull** (the method in Horowitz–Sahni).

1. Find the leftmost point A and the rightmost point B; they are on the hull. The line AB splits the points into an upper and a lower set.
2. For the upper set, find the point C farthest from line AB. C is on the hull.
3. Points inside triangle ABC cannot be on the hull; discard them.
4. Recurse on the points left of AC and the points left of CB.
5. Do the same for the lower set. The hull is A, upper chain, B, lower chain.

Time: O(n log n) on average, O(n²) worst case (like quicksort).

**Merge-based divide and conquer.** Sort by x, split into halves, build each hull recursively, and merge them by finding the upper and lower tangent lines: T(n) = 2T(n/2) + O(n) = O(n log n).

**Graham scan** (O(n log n), the lab experiment): take the lowest point, sort the others by polar angle, then push points on a stack, popping while the last three make a right turn.

**Jarvis march / gift wrapping** (O(nh), h = hull size): from the leftmost point, repeatedly choose the point that makes the smallest counter-clockwise angle.

**Uses.** Collision detection, pattern recognition, GIS, image processing, finding the farthest pair of points.

**Diagram.**

*Merging two hulls*

```plot
L=np.array([[1,2],[2,4],[3.2,3.6],[3.5,1.5],[2.2,0.6],[1,2]]);R=np.array([[6,1],[5.5,3.2],[7,4.6],[8.5,3],[8,1.2],[6,1]])
ax.fill(L[:,0],L[:,1],alpha=.15);ax.plot(L[:,0],L[:,1],'o-');ax.fill(R[:,0],R[:,1],alpha=.15);ax.plot(R[:,0],R[:,1],'o-')
ax.plot([2,7],[4,4.6],'r--');ax.plot([2.2,6],[0.6,1],'r--')
ax.text(4,4.55,'upper tangent',color='r',fontsize=9);ax.text(3.6,0.45,'lower tangent',color='r',fontsize=9);ax.text(1.6,2.6,'Hull(L)');ax.text(6.6,2.6,'Hull(R)')
ax.set_xticks([]);ax.set_yticks([]);ax.spines['left'].set_visible(False);ax.spines['bottom'].set_visible(False)
```

**Exam tip.** Define the hull, give the orientation test, explain QuickHull with a figure, and state the complexities of the other methods.

@topic Tree-vertex splitting | c2:Q9 (A); e:Q9 (A); e2:Q9 (A); e2:Q14 (B)
**Problem (TVSP).** A directed tree T models a signal distribution network (for example, power or data flowing from the root). Each edge (u, v) has weight w(u, v), the loss along it. Placing a **booster** at a node resets the signal to full strength. Given a tolerance δ, place the **minimum number of boosters** so that no node receives a signal with total loss greater than δ. Splitting a vertex means placing a booster there.

**Greedy idea.** Work bottom-up (post-order). For every node u compute d(u), the largest loss from u down to any leaf in its subtree, assuming no booster below:

d(u) = max over children v of { d(v) + w(u, v) } (d(leaf) = 0).

At node u with parent p, if d(u) + w(p, u) > δ, then u **must** get a booster (otherwise the signal from p cannot reach all of u's subtree within δ); set d(u) = 0 after placing it.

**Algorithm.**

```
procedure TVS(T, δ)
  if T ≠ null then
    d[T] := 0
    for each child v of T do
      TVS(v, δ)
      d[T] := max(d[T], d[v] + w(T, v))
    if T is not the root and d[T] + w(parent(T), T) > δ then
      write T          // place a booster at T
      d[T] := 0
```

**Why greedy works.** A booster is placed only when unavoidable, and placing it as low as possible covers the largest part of the tree above; this gives the minimum number. Time **O(n)**, one post-order traversal.

**Worked idea.** If δ = 5 and a node u has children with d + w equal to 3 and 4, then d(u) = 4. If the edge from u's parent has weight 2, 4 + 2 = 6 > 5, so u gets a booster and d(u) becomes 0.

**Exam tip.** State the problem with a small figure, give the recurrence for d(u) and the booster condition, write the algorithm and run it on a tree of 8–10 nodes.

@topic Job sequencing with deadlines | c2:Q3; c2:Q9 (B); a3:A-III Q1; e:Q4; e:Q9 (B)
**Problem.** n jobs; job i has deadline dᵢ and profit pᵢ, earned only if the job is finished by its deadline. Each job takes one unit of time on a single machine. Choose a **feasible** subset (all chosen jobs can meet their deadlines) with **maximum total profit**.

**Greedy method.**

1. Sort jobs in non-increasing order of profit.
2. Consider jobs in that order; add a job if the set stays feasible.
3. Feasibility check: schedule each chosen job in the **latest free slot** ≤ its deadline. If no free slot exists, reject it.

**Worked example.** n = 5; profits (20, 15, 10, 5, 1); deadlines (2, 2, 1, 3, 3).

- J1 (20, d 2): slot 2 free → take; slots [_, J1, _].
- J2 (15, d 2): slot 2 taken, slot 1 free → take; [J2, J1, _].
- J3 (10, d 1): slot 1 taken → reject.
- J4 (5, d 3): slot 3 free → take; [J2, J1, J4].
- J5 (1, d 3): no free slot → reject.
- Selected {J1, J2, J4}, profit **40**, order J2, J1, J4.

**Second example (classic Horowitz–Sahni).** n = 4; p = (100, 10, 15, 27); d = (2, 1, 2, 1). Sorted: J1 100, J4 27, J3 15, J2 10. Take J1 (slot 2), J4 (slot 1), reject J3 and J2. Profit **127**, order J4, J1.

**Correctness.** Exchange argument: if an optimal solution omits a higher-profit job the greedy took, swapping it in never lowers the profit and keeps feasibility.

**Complexity.** Sorting O(n log n); slot search O(n) per job, so O(n²) simply, or near O(n) per job with a disjoint-set (union-find) structure for the latest free slot.

**Exam tip.** State the problem, write the greedy steps, show the slot table at each step and the final profit.

@topic Optimal storage on tapes | c2:Q9 (B); a3:A-III Q2
**Problem.** n programs of lengths l₁ … lₙ are stored one after another on a tape. Reading program j requires reading every program before it. If all programs are retrieved equally often, the **mean retrieval time** is

MRT = (1/n) Σⱼ tⱼ, where tⱼ = Σ_{k ≤ j} l_{i_k} (lengths of programs stored up to and including j).

Find the order that minimises MRT (equivalently the total retrieval time).

**Greedy solution.** Store programs in **non-decreasing order of length** (shortest first).

**Example.** Lengths l = (5, 10, 3).

| Order | Retrieval times | Total |
|---|---|---|
| 1, 2, 3 (5, 10, 3) | 5, 15, 18 | 38 |
| 3, 1, 2 (3, 5, 10) | 3, 8, 18 | **29** (minimum) |
| 2, 1, 3 (10, 5, 3) | 10, 15, 18 | 43 |

So MRT = 29/3 ≈ 9.67 with shortest first.

**Why it works.** The total equals Σ (n − k + 1)·l_{i_k}: the k-th program's length is counted for itself and every later program. The largest multiplier n goes to the first position, so it should get the smallest length. Any order with a longer program before a shorter one can be improved by swapping them (exchange argument).

**Multiple tapes (m tapes).** Sort by length and distribute programs round-robin: program i goes to tape (i mod m). This minimises the total retrieval time across tapes.

**Complexity.** O(n log n) for sorting.

**Exam tip.** Define MRT with the formula, prove the shortest-first rule by the exchange argument, and work a 3–5 program example with a table.

@unit DYNAMIC PROGRAMMING AND BACKTRACKING
@topic Multistage graphs | a3:A-III Q3; e:Q10 (A)
**Dynamic programming** solves a problem by combining solutions of overlapping subproblems, storing each result once. It applies when the **principle of optimality** holds: an optimal sequence of decisions has optimal sub-sequences.

**Multistage graph.** A directed graph whose vertices are partitioned into k stages V₁ … Vₖ; every edge goes from stage i to stage i + 1; V₁ = {s} (source), Vₖ = {t} (sink). Find the minimum-cost path from s to t. Models resource allocation over stages.

**Forward approach** (work from the sink backwards): cost(i, j) is the minimum cost from vertex j in stage i to t.

cost(i, j) = min over edges (j, l), l ∈ V_{i+1} of { c(j, l) + cost(i + 1, l) }, with cost(k, t) = 0.

**Backward approach**: bcost(i, j) is the minimum cost from s to j.

bcost(i, j) = min over edges (l, j), l ∈ V_{i−1} of { bcost(i − 1, l) + c(l, j) }, with bcost(1, s) = 0.

**Worked example** (stages {1}, {2, 3}, {4, 5}, {6}). Edges: 1→2 = 2, 1→3 = 1, 2→4 = 2, 2→5 = 3, 3→4 = 6, 3→5 = 7, 4→6 = 4, 5→6 = 2.

- cost(4) = 4, cost(5) = 2.
- cost(2) = min(2 + 4, 3 + 2) = 5 (via 5); cost(3) = min(6 + 4, 7 + 2) = 9 (via 5).
- cost(1) = min(2 + 5, 1 + 9) = **7**, path 1 → 2 → 5 → 6.

Store the choice d(i, j) at each vertex to recover the path.

**Complexity.** Each edge is examined once: **Θ(V + E)**. Compare with brute force over all paths, which is exponential in the number of stages.

**Exam tip.** State the principle of optimality, write the forward recurrence, show the cost and d tables for a 5-stage graph and trace the path back.

@topic 0/1 knapsack using dynamic programming | a3:A-III Q3; e:Q5; e2:Q10 (B)
**Problem.** n items with weights wᵢ and profits pᵢ; knapsack capacity m. Choose xᵢ ∈ {0, 1} to maximise Σ pᵢxᵢ subject to Σ wᵢxᵢ ≤ m. (Items cannot be broken, so the greedy ratio method that works for the fractional knapsack fails here.)

**Recurrence.** Let V[i, w] be the best profit using items 1 … i with capacity w:

- V[0, w] = 0 and V[i, 0] = 0.
- If wᵢ > w: V[i, w] = V[i − 1, w].
- Else: V[i, w] = max( V[i − 1, w], pᵢ + V[i − 1, w − wᵢ] ).

**Worked example.** m = 5; items (w, p) = (2, 3), (3, 4), (4, 5), (5, 6).

| i \ w | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (2, 3) | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 (3, 4) | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 (4, 5) | 0 | 0 | 3 | 4 | 5 | 7 |
| 4 (5, 6) | 0 | 0 | 3 | 4 | 5 | 7 |

Answer **7**. Trace back: V[4,5] = V[3,5] so item 4 out; V[3,5] = V[2,5] so item 3 out; V[2,5] ≠ V[1,5] so item 2 in, capacity 2 left; V[1,2] ≠ V[0,2] so item 1 in. Items {1, 2}, weight 5.

**Set-of-pairs method (Horowitz–Sahni).** Keep for each stage a list Sⁱ of (profit, weight) pairs; Sⁱ⁺¹ = Sⁱ ∪ (Sⁱ shifted by (pᵢ₊₁, wᵢ₊₁)); remove pairs over capacity and **dominated** pairs (a pair with more weight and less profit than another). Often much smaller than the full table.

**Complexity.** Table method O(nm) time and space (pseudo-polynomial: polynomial in m's value, not its number of bits). Space can be cut to O(m) with one row updated right to left. The problem is NP-hard in general.

**Exam tip.** Give the recurrence, fill the table fully, and trace back the chosen items.

@topic Flow shop scheduling | a3:A-III Q4; e2:Q10 (A)
**Problem.** n jobs must each be processed on m machines in the same order (machine 1, then 2, …, then m). tᵢⱼ is the time of job i on machine j. A machine handles one job at a time. Find the job order that minimises the **makespan** (finish time of the last job on the last machine).

**Two machines: Johnson's rule** (optimal, O(n log n)).

1. List all times aᵢ (machine 1) and bᵢ (machine 2).
2. Pick the smallest time overall. If it is on machine 1, put that job as **early** as possible; if on machine 2, as **late** as possible.
3. Remove the job and repeat. Ties can be broken either way.

Equivalently: jobs with aᵢ ≤ bᵢ come first in increasing order of aᵢ; the rest come last in decreasing order of bᵢ.

**Worked example.** Jobs 1–4 with (a, b): (3, 6), (7, 2), (4, 4), (5, 8).

- Smallest is b₂ = 2 → job 2 last: _ _ _ 2.
- Next smallest a₁ = 3 → job 1 first: 1 _ _ 2.
- Next 4 (job 3, a = b = 4) → place early: 1 3 _ 2.
- Job 4 fills the gap: order **1, 3, 4, 2**.

Times: M1 finishes jobs at 3, 7, 12, 19. M2 starts job 1 at 3 → ends 9; job 3 starts max(9, 7) = 9 → 13; job 4 starts max(13, 12) = 13 → 21; job 2 starts max(21, 19) = 21 → **23**. Makespan 23.

**DP formulation (as in Horowitz–Sahni).** Let g(S) be the minimum time to finish a set S of jobs on machine 2 after machine 1 is free; the recurrence over subsets leads to Johnson's rule as its optimal solution.

**Three or more machines.** The general problem is NP-hard for m ≥ 3. Johnson's rule extends to three machines when min a ≥ max b or min c ≥ max b (form a' = a + b, b' = b + c); otherwise use branch and bound or heuristics such as CDS or NEH.

**Exam tip.** State the problem and Johnson's rule, apply it to 5–6 jobs, and draw a Gantt chart computing the makespan.

@topic 8-queens problem | a3:A-III Q4; e:Q15 (A); e2:Q15 (B)
**Backtracking** builds a solution one component at a time and abandons ("backtracks") a partial solution as soon as it cannot possibly lead to a valid complete one. It searches a **state-space tree** depth first, using a **bounding function** to prune.

**Problem.** Place 8 queens on an 8 × 8 chessboard so that no two attack each other (no two in the same row, column or diagonal). Generalises to n-queens.

**Formulation.** Put queen i in row i; the solution is a tuple (x₁ … x₈) where xᵢ is queen i's column. Constraints:

- all xᵢ distinct (columns);
- |xᵢ − xⱼ| ≠ |i − j| (diagonals).

This reduces the space from C(64, 8) ≈ 4.4 × 10⁹ placements to 8! = 40 320 permutations, and pruning explores far fewer.

**Algorithm.**

```
Place(k, i): // can queen k go in column i?
  for j := 1 to k − 1 do
    if x[j] = i or |x[j] − i| = |j − k| then return false
  return true

NQueens(k, n):
  for i := 1 to n do
    if Place(k, i) then
      x[k] := i
      if k = n then print x[1..n]
      else NQueens(k + 1, n)
```

**4-queens trace.** Queen 1 at column 1 → queen 2 at column 3 → queen 3 has no safe column → backtrack; queen 2 at 4 → queen 3 at 2 → queen 4 no column → backtrack to queen 1. Queen 1 at 2 → queen 2 at 4 → queen 3 at 1 → queen 4 at 3: solution **(2, 4, 1, 3)**. The other solution is (3, 1, 4, 2).

**Results.** 8-queens has **92** solutions (12 distinct up to rotation and reflection); one is (1, 5, 8, 6, 3, 7, 2, 4).

**Diagram.**

*One solution of 8-queens*

```plot
q=[4,6,8,2,7,1,3,5]
for r in range(8):
    for c in range(8): ax.add_patch(plt.Rectangle((c,7-r),1,1,color='#e2e8f0' if (r+c)%2 else 'white'))
for r,c in enumerate(q): ax.text(c-0.5,7-r+0.5,'♛',ha='center',va='center',fontsize=18,color='#2b6cb0')
ax.set_xlim(0,8);ax.set_ylim(0,8);ax.set_xticks([i+0.5 for i in range(8)]);ax.set_xticklabels(range(1,9));ax.set_yticks([i+0.5 for i in range(8)]);ax.set_yticklabels(range(8,0,-1));ax.set_aspect('equal');ax.set_title('Solution (4, 6, 8, 2, 7, 1, 3, 5)',fontsize=10)
```

**Exam tip.** Explain backtracking and the state-space tree, give the Place test and algorithm, and draw the pruned tree for 4-queens.

@topic Graph colouring | a3:A-III Q5; e:Q10 (B); e2:Q5; e2:Q15 (A)
**Problem (m-colourability).** Given a graph G and m colours, colour the vertices so that no two adjacent vertices share a colour. The smallest such m is the **chromatic number** χ(G). Deciding whether χ(G) ≤ m is NP-complete for m ≥ 3.

**Applications.** Timetable/exam scheduling (courses are vertices, a shared student is an edge, colours are time slots), register allocation in compilers, frequency assignment, map colouring (four colours suffice for planar maps).

**Backtracking algorithm.** Colour vertices 1 … n in order; x[k] is the colour of vertex k (1 … m).

```
NextValue(k):
  repeat
    x[k] := (x[k] + 1) mod (m + 1)     // try the next colour
    if x[k] = 0 then return              // no colour left
    for j := 1 to n do
      if G[k, j] and x[k] = x[j] then break   // conflict
    if no conflict then return
  until false

mColoring(k):
  repeat
    NextValue(k)
    if x[k] = 0 then return
    if k = n then print x[1..n]
    else mColoring(k + 1)
  until false
```

**Example.** A 4-cycle a–b–c–d–a with m = 3. a = 1; b ≠ 1 → 2; c ≠ 2 → 1; d ≠ 1 (from c) and ≠ 1 (from a) → 2. Colouring (1, 2, 1, 2). In fact 2 colours suffice, χ = 2. A triangle needs 3.

**Complexity.** The state-space tree has up to mⁿ leaves, and each check is O(n), so the worst case is O(n·mⁿ); pruning makes it far faster in practice. Heuristics like greedy colouring or Welsh–Powell (colour vertices in decreasing degree order) give good, though not always optimal, results quickly.

**Exam tip.** Define the problem and χ(G), give NextValue and mColoring, and draw the state-space tree for a 4- or 5-vertex graph with m = 3.

@topic Knapsack using backtracking | a3:A-III Q5; e:Q15 (B)
**Idea.** Explore the binary state-space tree where level i decides xᵢ ∈ {1, 0} (take item i or not). Use a **bounding function** to prune any node that cannot beat the best profit found so far.

**Setup.** Sort items by profit/weight ratio pᵢ/wᵢ in non-increasing order; this makes the bound tight.

**Bound.** At a node with current profit cp and weight cw, after deciding items 1 … k, the upper bound is the greedy **fractional** knapsack value of the remaining items:

```
Bound(cp, cw, k):
  b := cp; c := cw
  for i := k + 1 to n do
    c := c + w[i]
    if c ≤ m then b := b + p[i]
    else return b + (1 − (c − m)/w[i]) · p[i]
  return b
```

**Backtracking procedure.**

- **Left child (xₖ = 1)**: go only if cw + wₖ ≤ m (feasibility).
- **Right child (xₖ = 0)**: go only if Bound(cp, cw, k) > best profit found so far (promise).
- At a leaf, update the best profit and solution if cp is larger.

**Worked example.** m = 10; items in ratio order (w, p): (4, 40), (7, 42), (5, 25), (3, 12) with ratios 10, 6, 5, 4.

- Take item 1: cw = 4, cp = 40. Item 2 (w 7) does not fit (11 > 10): skip, bound = 40 + 25 + 12·(1/3) = 69 > 0, continue.
- Take item 3: cw = 9, cp = 65. Item 4 does not fit; leaf profit 65 → best = 65.
- Back at item 3 = 0: bound = 40 + 12 = 52 < 65 → prune.
- Back at item 1 = 0: bound = 42 + 25·(3/5) = 57 < 65 → prune.
- Optimum **65** with items 1 and 3 (weight 9).

**Comparison with DP.** DP costs O(nm) regardless of data; backtracking with a good bound often explores only a small part of the 2ⁿ tree, but its worst case is still exponential. Branch and bound is the breadth-first/best-first variant with the same bound.

**Exam tip.** Explain the state-space tree, write the bound function, and trace a 4-item example showing which nodes are pruned and why.
