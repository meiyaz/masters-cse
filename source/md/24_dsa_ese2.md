<div class="pb"></div>

## DSA - Semester Exam Dec 2026 Question Paper - Max. Marks 100

<div class="paper">M.E./M.Tech Degree Examinations, Dec 2026 · 45125C03 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. How do you measure the efficiency of an algorithm? <span class="m">2 Marks</span>

By the resources it uses as the input size n grows:

- **Time complexity:** number of basic steps, f(n).
- **Space complexity:** memory needed.

Both are written in **O, Ω, Θ** for the worst, best and average case. *Example:* linear search takes O(n) time and O(1) extra space.

### Q2. Why is a Max Heap usually implemented using an array? <span class="m">2 Marks</span>

A heap is a **complete binary tree**, so its keys fill an array **without gaps**.
For index i: **parent = ⌊i/2⌋, children = 2i and 2i + 1**. No pointers are needed, so it saves memory, is fast to move around in and uses the cache well.

### Q3. State the properties of Binary Search Trees. <span class="m">2 Marks</span>

1. Each node has at most two children.
2. All keys in the **left** subtree are **smaller** than the node; all keys in the **right** subtree are **larger**.
3. Both subtrees are also BSTs.
4. **Inorder** traversal gives the keys in **sorted order**; search takes O(h), where h = height.

### Q4. What is a convex hull? <span class="m">2 Marks</span>

The **convex hull** of a set of points is the **smallest convex polygon that contains all the points**, like a rubber band stretched around nails. Its corners are some of the given points. *Use:* collision detection, image processing.

### Q5. Name two applications of graph coloring. <span class="m">2 Marks</span>

1. **Exam timetable:** subjects are vertices, a common student is an edge, and colours are time slots.
2. **Register allocation** in a compiler: variables in use at the same time get different registers.

(Also map colouring and mobile tower frequencies.)

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Distinguish between time complexity and space complexity of the algorithm with suitable example. <span class="m">6 Marks</span>

| Basis | Time complexity | Space complexity |
|-------------|---------------------------|----------------------------------------|
| Meaning | time needed as n grows | memory needed as n grows |
| Measured by | number of steps | memory cells used |
| Formula | T(n) = sum of step counts | S(n) = c + S<sub>p</sub>(n) (fixed + variable part) |
| Depends on | loops, recursive calls | arrays, recursion stack |
| Can be reused | no, time once spent is gone | yes, memory can be used again |
| Usually | more important | less important, memory is cheap |

**Example: sum of n numbers**

```
Sum1(a, n)                      Sum2(a, n)
  s = 0                           if n == 0 return 0
  for i = 1 to n                  return Sum2(a, n-1) + a[n]
     s = s + a[i]
  return s
```

| Method | Time | Extra space |
|----------------|-----------------|-------------------------------|
| Sum1 (loop) | n additions: **O(n)** | only s and i: **O(1)** |
| Sum2 (recursion) | n additions: **O(n)** | n calls wait on the stack: **O(n)** |

Both take the same time, but recursion needs more space.

**Trade-off:** we can often save time by using more memory. *Example:* merge sort takes O(n log n) time with O(n) extra space; bubble sort takes O(n²) time with O(1) space.

### Q6 (B). Explain the recursion tree method with an example. <span class="m">6 Marks</span>

<div class="ref">Write <b>Jan 2026 Q6 (B)</b>.</div>

### Q7 (A). Insert the keys: 10, 20, 30, 5 into an empty binomial heap and show the resulting structure. <span class="m">6 Marks</span>

**Binomial heap:** a set of min-heap-ordered binomial trees with **at most one tree of each degree**. B<sub>k</sub> has 2<sup>k</sup> nodes.

**Insert:** add the key as a new B₀. While two trees have the same degree, **link** them: the root with the **larger key becomes the leftmost child** of the smaller.

| Insert | Action | Trees |
|---------|----------------------------------------------|---------|
| 10 | new B₀ | B₀ |
| 20 | two B₀: link, 10 < 20, so 20 goes under 10 | B₁ |
| 30 | new B₀, no other B₀ | B₀, B₁ |
| 5 | two B₀ (5, 30): link → B₁ with root 5; two B₁ (5, 10): link → B₂ with root 5 | **B₂** |

```dot
graph{ nodesep=0.25; node[shape=circle,width=0.45,fixedsize=true];
subgraph cluster_a{label="Insert 10";style=rounded; a1[label="10"]}
subgraph cluster_b{label="Insert 20";style=rounded; b1[label="10"];b2[label="20"]; b1--b2}
subgraph cluster_c{label="Insert 30";style=rounded; c0[label="30"];c1[label="10"];c2[label="20"]; c1--c2}
subgraph cluster_d{label="Insert 5: link 5 and 30";style=rounded; d1[label="5",fillcolor="#fefcbf"];d2[label="30"];d3[label="10"];d4[label="20"]; d1--d2; d3--d4}
subgraph cluster_e{label="Link 5 and 10: final B2";style=rounded; e1[label="5",fillcolor="#c6f6d5"];e2[label="10"];e3[label="30"];e4[label="20"]; e1--e2; e1--e3; e2--e4}
}
```

**Result:** one tree **B₂** with root 5, children 10 and 30, and 20 under 10. **Minimum = 5.**

**Check:** n = 4 = 100₂, so only B₂ is present ✔. It works like binary addition with carry.
**Time:** O(log n) worst case, O(1) amortized for one insert.

### Q7 (B). Construct a skew heap by inserting the keys: 10, 5, 15, 3. <span class="m">6 Marks</span>

**Skew heap:** a min heap (parent ≤ children) with no balance rule. **Insert = merge** with a one-node heap.

**Merge(h1, h2):** keep the smaller root; merge the other heap with its **right** subtree; then **always swap** its left and right children.

| Insert | Merge | After the swap |
|---------|----------------------------------------------|-------------------------|
| 10 | empty heap | 10 |
| 5 | 5 < 10: 10 goes to the right of 5 | 10 moves to the left |
| 15 | 5 < 15: the right of 5 is empty, 15 goes there | left = 15, right = 10 |
| 3 | 3 < 5: the whole heap goes to the right of 3 | it moves to the left of 3 |

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=1.00,height=2.28,color="#4a5568",penwidth=1,pos="0.50,-0.43!"];
t0[shape=plaintext,style="",fixedsize=false,label="Insert 10",pos="0.50,0.48!"];
a0n[label="10",pos="0.50,0.00!"];
b1[shape=box,style="rounded",label="",width=1.18,height=2.28,color="#4a5568",penwidth=1,pos="1.71,-0.43!"];
t1[shape=plaintext,style="",fixedsize=false,label="Insert 5",pos="1.71,0.48!"];
b0n[label="10",pos="1.48,-0.62!"];
b1n[label="5",fillcolor="#fefcbf",pos="1.94,0.00!"];
b2[shape=box,style="rounded",label="",width=1.64,height=2.28,color="#4a5568",penwidth=1,pos="3.24,-0.43!"];
t2[shape=plaintext,style="",fixedsize=false,label="Insert 15",pos="3.24,0.48!"];
c0n[label="15",fillcolor="#fefcbf",pos="2.78,-0.62!"];
c1n[label="5",pos="3.24,0.00!"];
c2n[label="10",pos="3.70,-0.62!"];
b3[shape=box,style="rounded",label="",width=2.10,height=2.28,color="#4a5568",penwidth=1,pos="5.23,-0.43!"];
t3[shape=plaintext,style="",fixedsize=false,label="Insert 3: final",pos="5.23,0.48!"];
d0n[label="15",pos="4.54,-1.24!"];
d1n[label="5",pos="5.00,-0.62!"];
d2n[label="10",pos="5.46,-1.24!"];
d3n[label="3",fillcolor="#c6f6d5",pos="5.92,0.00!"];
b1n--b0n;c1n--c0n;c1n--c2n;d1n--d0n;d1n--d2n;d3n--d1n;
}
```

**Result:** root 3; left child 5; children of 5 are 15 (left) and 10 (right). Every parent is smaller than its children ✔.

**Time:** O(log n) amortized for each insert; one insert may take O(n).

### Q8 (A). Explain the steps involved in inserting a key into an AVL tree. <span class="m">6 Marks</span>

**AVL tree:** a BST in which **BF = height(left) − height(right)** is −1, 0 or +1 at every node.

**Steps:**

1. **Insert as in a BST:** go left if the key is smaller, right if larger; add it as a leaf.
2. **Go back up** to the root and update the height and BF of each node.
3. Find the **first node z with BF = +2 or −2**. If there is none, stop.
4. **Rotate** at z according to the case:

| Case | New key is in | Rotation |
|---|---|---|
| LL | left of left child | right at z |
| RR | right of right child | left at z |
| LR | right of left child | left at child, then right at z |
| RL | left of right child | right at child, then left at z |

5. Update the heights. **One** single or double rotation is enough for an insertion.

**Example:** insert **35** into the tree 20, 10, 40, 30, 50.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=3.02,height=2.90,color="#4a5568",penwidth=1,pos="1.51,-0.74!"];
t0[shape=plaintext,style="",fixedsize=false,label="35 added: BF(20) = -2",pos="1.51,0.48!"];
a0n[label="10",pos="0.36,-0.62!"];
a1n[label="20",fillcolor="#fed7d7",pos="0.82,0.00!"];
a2n[label="30",pos="1.28,-1.24!"];
a3n[label="35",fillcolor="#fefcbf",pos="1.74,-1.86!"];
a4n[label="40",pos="2.20,-0.62!"];
a5n[label="50",pos="2.66,-1.24!"];
b1[shape=box,style="rounded",label="",width=3.02,height=2.90,color="#4a5568",penwidth=1,pos="4.65,-0.74!"];
t1[shape=plaintext,style="",fixedsize=false,label="Right rotation at 40",pos="4.65,0.48!"];
b0n[label="10",pos="3.50,-0.62!"];
b1n[label="20",fillcolor="#fed7d7",pos="3.96,0.00!"];
b2n[label="30",pos="4.42,-0.62!"];
b3n[label="35",pos="4.88,-1.86!"];
b4n[label="40",pos="5.34,-1.24!"];
b5n[label="50",pos="5.80,-1.86!"];
b2[shape=box,style="rounded",label="",width=3.02,height=2.90,color="#4a5568",penwidth=1,pos="7.79,-0.74!"];
t2[shape=plaintext,style="",fixedsize=false,label="Left rotation at 20",pos="7.79,0.48!"];
c0n[label="10",pos="6.64,-1.24!"];
c1n[label="20",pos="7.10,-0.62!"];
c2n[label="30",fillcolor="#c6f6d5",pos="7.56,0.00!"];
c3n[label="35",pos="8.02,-1.24!"];
c4n[label="40",pos="8.48,-0.62!"];
c5n[label="50",pos="8.94,-1.24!"];
a1n--a0n;a1n--a4n;a2n--a3n;a4n--a2n;a4n--a5n;b1n--b0n;b1n--b2n;b2n--b4n;b4n--b3n;b4n--b5n;c1n--c0n;c2n--c1n;c2n--c4n;c4n--c3n;c4n--c5n;
}
```

35 went to the **left** of the **right** child of 20, so it is the **RL** case.

**Time:** O(log n) to go down and up, O(1) for the rotation.

### Q8 (B). Compare AVL trees with Red-Black Trees. <span class="m">6 Marks</span>

Both are **self-balancing BSTs** with O(log n) search, insert and delete.

| Basis | AVL tree | Red-black tree |
|--------------|----------------------------------------------|----------------------------------------------|
| Balance rule | heights of the two subtrees differ by at most 1 | colour rules; no two reds in a row; equal black height |
| Extra data | height or balance factor | 1 bit for colour |
| Balance | strict | looser |
| Maximum height | about 1.44 log₂ n | 2 log₂(n + 1) |
| Search | faster | slightly slower |
| Insertion | at most 1 single or double rotation | recolouring, at most 2 rotations |
| Deletion | up to O(log n) rotations | at most 3 rotations |
| Best for | many searches, few updates | many insertions and deletions |
| Used in | look-up tables, dictionaries | Java TreeMap, C++ map, Linux kernel |

**Same keys 10, 20, 30, 40 in both:**

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.62,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=2.72,height=2.48,color="#4a5568",penwidth=1,pos="1.36,-0.43!"];
t0[shape=plaintext,style="",fixedsize=false,label="AVL (BF beside the key)",pos="1.36,0.58!"];
a0n[label="10: 0",pos="0.46,-0.62!"];
a1n[label="20: -1",pos="1.06,0.00!"];
a2n[label="30: -1",pos="1.66,-0.62!"];
a3n[label="40: 0",pos="2.26,-1.24!"];
b1[shape=box,style="rounded",label="",width=2.72,height=2.48,color="#4a5568",penwidth=1,pos="4.20,-0.43!"];
t1[shape=plaintext,style="",fixedsize=false,label="Red-black",pos="4.20,0.58!"];
b0n[label="10",fillcolor="black",fontcolor="white",pos="3.30,-0.62!"];
b1n[label="20",fillcolor="black",fontcolor="white",pos="3.90,0.00!"];
b2n[label="30",fillcolor="black",fontcolor="white",pos="4.50,-0.62!"];
b3n[label="40",fillcolor="#c53030",fontcolor="white",pos="5.10,-1.24!"];
a1n--a0n;a1n--a2n;a2n--a3n;b1n--b0n;b1n--b2n;b2n--b3n;
}
```

**Conclusion:** choose **AVL** when the data is mostly read, and **red-black** when it changes often.

### Q9 (A). Illustrate the need for vertex splitting in tree balancing operations. <span class="m">6 Marks</span>

**Vertex splitting:** dividing one overloaded node of a tree into two nodes. The **middle key moves up** to the parent.

**Why it is needed:**

1. **A node has a limit.** A 2-3 tree node holds 2 keys, a 2-3-4 node 3 keys, a B-tree node m − 1 keys. One more key makes it overflow.
2. **Keeps all leaves on the same level.** The tree grows from the top, not at one side.
3. **Keeps the height O(log n),** so search stays fast.
4. **Small local change:** each split is O(1), with at most one split on each level.

**Illustration (2-3 tree):** insert 10, 20, 30, 40, 50.

```dot
graph{ node[shape=record,style="filled",fillcolor="#e8f4fd",color="#2b6cb0"];
subgraph cluster_a{label="30 added: overflow";style=rounded; a[label="10 | 20 | 30",fillcolor="#fed7d7"]}
subgraph cluster_b{label="Split: 20 moves up";style=rounded; b[label="20",fillcolor="#c6f6d5"];b1[label="10"];b2[label="30"]; b--{b1;b2}}
subgraph cluster_c{label="40, 50 added: overflow";style=rounded; c[label="20"];c1[label="10"];c2[label="30 | 40 | 50",fillcolor="#fed7d7"]; c--{c1;c2}}
subgraph cluster_d{label="Split: 40 moves up";style=rounded; d[label="20 | 40",fillcolor="#c6f6d5"];d1[label="10"];d2[label="30"];d3[label="50"]; d--{d1;d2;d3}}
}
```

| | Without splitting (plain BST) | With splitting (2-3 tree) |
|---|---|---|
| Shape for 10 to 50 | a chain | balanced |
| Levels | 5 | 2 |

**In weighted trees (tree-vertex splitting problem):** a node is split by placing a **booster** when the path delay goes above the limit δ. This keeps the delay on every path within δ with the fewest splits.

### Q9 (B). Explain how sorting affects the efficiency of convex hull computation. <span class="m">6 Marks</span>

**Without sorting:** we do not know which points are neighbours, so each pair of points must be tested against all others: **O(n³)**. Gift wrapping takes O(nh), which is O(n²) in the worst case (h = hull points).

**With sorting:** neighbours are next to each other, so **one pass** finds the hull.

**Graham scan:**

1. Take the lowest point P₀.
2. **Sort** the other points by angle around P₀: **O(n log n)**.
3. Go through them with a stack. While the last three points do not make a left turn, pop the middle one: **O(n)**, as each point is pushed and popped at most once.

```plot
P=np.array([[4,0.5],[8,1.5],[6,2],[7.5,4.5],[4.6,3],[4,5.5],[2.6,3],[1,4],[1.2,1.6]])
H=[0,1,3,5,7,8,0]
for i in range(1,9): ax.plot([P[0,0],P[i,0]],[P[0,1],P[i,1]],':',color='#a0aec0',lw=1)
ax.plot(P[H,0],P[H,1],'-',color='#2b6cb0',lw=2);ax.plot(P[:,0],P[:,1],'o',color='#2d3748')
for i in range(1,9): ax.annotate(str(i),P[i],xytext=(6,4),textcoords='offset points',fontsize=10)
ax.annotate('P₀',P[0],xytext=(6,-10),textcoords='offset points',fontsize=10)
ax.set_title('Points numbered in sorted order of angle; 2, 4 and 6 are popped',fontsize=9)
ax.set_xticks([]);ax.set_yticks([]);ax.set_xlim(0,9);ax.set_ylim(0,6);ax.spines['left'].set_visible(False);ax.spines['bottom'].set_visible(False)
```

**Total = O(n log n) + O(n) = O(n log n).** So **sorting takes most of the time**.

| Case | Time |
|---|---|
| No sorting, brute force | O(n³) |
| Merge sort or heap sort + scan | O(n log n) |
| Bubble sort + scan | O(n²): a slow sort spoils it |
| Points already sorted | **O(n)** |

- **Merge hull** also sorts by x once at the start, so each merge is only O(n).
- For n = 1000: n³ = 10⁹ steps, but n log₂ n ≈ 10⁴ steps.
- No method can be faster than O(n log n) in general, because sorting itself can be done with a convex hull.

### Q10 (A). Summarize the basic characteristics of a flow shop scheduling. <span class="m">6 Marks</span>

**Flow shop scheduling:** n jobs are processed on m machines, and **every job goes through the machines in the same order** (machine 1, then 2, ... then m).

**Characteristics:**

1. **Same machine order** for all jobs (in a job shop the order differs).
2. A machine does **one job at a time**; a job is on one machine at a time.
3. Processing times t<sub>ij</sub> are **known** in advance.
4. **Non-preemptive** normally: a job once started is finished.
5. A job may **wait** between machines, and a machine may be **idle**.
6. **Aim:** least **makespan** (total finishing time) or least mean flow time.
7. n jobs give **n!** possible orders.
8. **Two machines:** Johnson's rule gives the best order in O(n log n). **Three or more:** NP-hard.

**Example (time on P₁, P₂):** J1 (3, 6), J2 (5, 2), J3 (1, 2)

**Johnson's rule:** smallest time on P₁ → put the job first; smallest on P₂ → put it last. Order: **J3, J1, J2**.

```plot
A=[('J3',0,1),('J1',1,3),('J2',4,5)];B=[('J3',1,2),('J1',4,6),('J2',10,2)];C={'J1':'#90cdf4','J2':'#9ae6b4','J3':'#fbd38d'}
for y,R in ((1,A),(0,B)):
    for n,s,d in R: ax.barh(y,d,left=s,color=C[n],edgecolor='#2d3748',height=0.55);ax.text(s+d/2,y,n,ha='center',va='center',fontsize=10)
ax.set_yticks([0,1]);ax.set_yticklabels(['P₂','P₁']);ax.set_xticks([0,1,3,4,9,10,12]);ax.set_xlabel('Time');ax.figure.set_size_inches(5.4,1.9)
```

**Makespan = 12.** The order J2, J1, J3 would take 16.

### Q10 (B). Describe how backtracking can be used to reconstruct the selected items in 0/1 Knapsack. <span class="m">6 Marks</span>

The DP table gives only the **best profit**. To know **which items** were taken, we **go back through the table** from the last cell.

**Idea:** if V[i, w] = V[i − 1, w], the profit did not change, so item i was **not taken**. If they differ, item i **was taken**.

```
i = n;  w = m
while i > 0 and w > 0
   if V[i][w] != V[i-1][w]
        print item i           // selected
        w = w - weight[i]
   i = i - 1
```

**Example:** m = 5; items (weight, profit) = 1 (2, 3), 2 (3, 4), 3 (4, 5), 4 (5, 6)

| i \ w | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | **0** | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | **3** | 3 | 3 | 3 |
| 2 | 0 | 0 | 3 | 4 | 4 | **7** |
| 3 | 0 | 0 | 3 | 4 | 5 | **7** |
| 4 | 0 | 0 | 3 | 4 | 5 | **7** |

**Going back from V[4, 5] = 7:**

| Step | Compare | Decision | w left |
|---------|--------------------------------|----------------|---------|
| i = 4 | V[4, 5] = 7, V[3, 5] = 7: same | item 4 not taken | 5 |
| i = 3 | V[3, 5] = 7, V[2, 5] = 7: same | item 3 not taken | 5 |
| i = 2 | V[2, 5] = 7, V[1, 5] = 3: differ | **item 2 taken** | 5 − 3 = 2 |
| i = 1 | V[1, 2] = 3, V[0, 2] = 0: differ | **item 1 taken** | 2 − 2 = 0 |

**Selected items: 1 and 2.** Weight 2 + 3 = 5, profit 3 + 4 = 7 ✔.

**Time:** filling the table O(nm), going back only **O(n)**. The full table must be kept in memory for this.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). Discuss in detail about different asymptotic notation with appropriate example. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b>.</div>

### Q11 (B). Explain how the height of a recursion tree method in data structure is determined. Why is it important for calculating the total time complexity? <span class="m">12 Marks</span>

**Recursion tree:** a picture of the recursive calls. Each node holds the cost of one call without its sub-calls. The **height** is the number of levels from the root down to the base case.

**A. How the height is determined**

For **T(n) = aT(n/b) + f(n)**, the problem size becomes 1/b at each level:

- Level 0: n, level 1: n/b, level 2: n/b², ... level i: **n/bⁱ**
- The tree stops when the size is 1: n/b<sup>h</sup> = 1, so b<sup>h</sup> = n
- **Height h = log<sub>b</sub> n**, and the number of levels = h + 1

*The height depends on b (how fast the size falls), not on a (the number of children).*

| Recurrence | Size at level i | Height |
|---------------------------|---------------------|---------------------------|
| T(n) = 2T(n/2) + n | n/2ⁱ | log₂ n |
| T(n) = 3T(n/4) + n² | n/4ⁱ | log₄ n |
| T(n) = T(n − 1) + n | n − i | n |
| T(n) = T(n/3) + T(2n/3) + n | longest path: n(2/3)ⁱ | log<sub>3/2</sub> n (shortest: log₃ n) |

When the parts are unequal, the **longest path** gives the height.

**B. Example:** T(n) = 3T(n/4) + n²

```dot
rankdir=TB; node[shape=box];
a[label="n²"];b1[label="(n/4)²"];b2[label="(n/4)²"];b3[label="(n/4)²"];c1[label="(n/16)²"];c2[label="(n/16)²"];c3[label="(n/16)²"];d1[label="T(1)"];d2[label="T(1)"];d3[label="T(1)"];
a->{b1,b2,b3}; b1->{c1,c2,c3}; c1->d1[style=dashed,arrowhead=none]; c2->d2[style=dashed,arrowhead=none]; c3->d3[style=dashed,arrowhead=none];
r0[label="level 0: n²",shape=plaintext,style=""];r1[label="level 1: (3/16) n²",shape=plaintext,style=""];r2[label="level 2: (3/16)² n²",shape=plaintext,style=""];r3[label="level log₄ n: 3^(log₄ n) leaves",shape=plaintext,style=""];
{rank=same;a;r0} {rank=same;b1;b2;b3;r1} {rank=same;c1;c2;c3;r2} {rank=same;d1;d2;d3;r3}
r0->r1->r2->r3[style=invis];
```

- Size at level i = n/4ⁱ = 1 → **h = log₄ n**
- Nodes at level i = 3ⁱ, cost of level i = (3/16)ⁱ n²
- Leaves = 3<sup>log₄ n</sup> = n<sup>log₄ 3</sup> ≈ n<sup>0.79</sup>

T(n) = n² [1 + 3/16 + (3/16)² + ...] + n<sup>0.79</sup> ≤ (16/13) n² + n<sup>0.79</sup> = **Θ(n²)**

*Check with n = 64:* levels have sizes 64, 16, 4, 1, so h = 3 = log₄ 64 ✔.

**C. Why the height is important**

Total cost = **sum of the costs of all levels, from level 0 to level h**. So the height decides:

1. **Number of terms to add.** If every level costs the same, total = level cost × (h + 1).
*Example:* 2T(n/2) + n: each level costs n, h = log₂ n → n(log₂ n + 1) = **Θ(n log n)**.
2. **Number of leaves:** a<sup>h</sup> = n<sup>log<sub>b</sub> a</sup>. This is the cost of the base cases.
3. **Which part is biggest:** the root, the leaves or all levels equally (the three cases of the master theorem).
4. **Stack space:** the depth of recursion = height, so space is O(h).
5. **Effect of a bad split:** the same work per level gives different totals.

**Quick sort shows this clearly (each level costs about n):**

| Split | Height | Total time |
|---|---|---|
| Equal halves | log₂ n | n log₂ n → **O(n log n)** |
| 1 and n − 1 | n | n × n → **O(n²)** |

```plot
n=np.linspace(1,64,200);ax.plot(n,n,label='height n (bad split)',color='#c53030');ax.plot(n,np.log2(n),label='height log₂ n (equal split)',color='#2f855a')
ax.set_xlabel('n');ax.set_ylabel('Height of the tree');ax.legend(frameon=False)
```

**Conclusion:** find the height first. A wrong height gives a wrong number of levels and leaves, and so a wrong time complexity.

### Q12 (A). What is a Max Heap? State its properties and Construct a Max Heap from the following array: {10, 20, 5, 6, 1, 8, 9, 4}. <span class="m">12 Marks</span>

**Max heap:** a **complete binary tree** in which every parent is **greater than or equal to** its children. So the **largest key is at the root**.

**Properties:**

1. **Shape:** all levels are full except perhaps the last, which is filled from the left.
2. **Order:** A[parent] ≥ A[child] at every node.
3. The root is the maximum; the smallest key is in a leaf.
4. Stored in an array: for index i, **parent = ⌊i/2⌋, left = 2i, right = 2i + 1**.
5. Height = ⌊log₂ n⌋.
6. Nodes ⌊n/2⌋ + 1 to n are leaves.
7. Left and right children have no fixed order between them (unlike a BST).

**Method (build heap, bottom up):** start at the last parent i = ⌊n/2⌋ and go up to the root. At each node, swap with the **larger child** until the parent is bigger (heapify).

Here n = 8, so i goes 4, 3, 2, 1.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=3.94,height=2.90,color="#4a5568",penwidth=1,pos="1.97,-0.74!"];
t0[shape=plaintext,style="",fixedsize=false,label="Given array as a tree",pos="1.97,0.48!"];
a0n[label="4",pos="0.36,-1.86!"];
a1n[label="6",pos="0.82,-1.24!"];
a2n[label="20",pos="1.28,-0.62!"];
a3n[label="1",pos="1.74,-1.24!"];
a4n[label="10",pos="2.20,0.00!"];
a5n[label="8",pos="2.66,-1.24!"];
a6n[label="5",pos="3.12,-0.62!"];
a7n[label="9",pos="3.58,-1.24!"];
b1[shape=box,style="rounded",label="",width=3.94,height=2.90,color="#4a5568",penwidth=1,pos="6.03,-0.74!"];
t1[shape=plaintext,style="",fixedsize=false,label="i = 3: swap 5 and 9",pos="6.03,0.48!"];
b0n[label="4",pos="4.42,-1.86!"];
b1n[label="6",pos="4.88,-1.24!"];
b2n[label="20",pos="5.34,-0.62!"];
b3n[label="1",pos="5.80,-1.24!"];
b4n[label="10",pos="6.26,0.00!"];
b5n[label="8",pos="6.72,-1.24!"];
b6n[label="9",fillcolor="#fefcbf",pos="7.18,-0.62!"];
b7n[label="5",fillcolor="#fefcbf",pos="7.64,-1.24!"];
b2[shape=box,style="rounded",label="",width=3.94,height=2.90,color="#4a5568",penwidth=1,pos="10.09,-0.74!"];
t2[shape=plaintext,style="",fixedsize=false,label="i = 1: swap 10 and 20 (final)",pos="10.09,0.48!"];
c0n[label="4",pos="8.48,-1.86!"];
c1n[label="6",pos="8.94,-1.24!"];
c2n[label="10",fillcolor="#fefcbf",pos="9.40,-0.62!"];
c3n[label="1",pos="9.86,-1.24!"];
c4n[label="20",fillcolor="#c6f6d5",pos="10.32,0.00!"];
c5n[label="8",pos="10.78,-1.24!"];
c6n[label="9",pos="11.24,-0.62!"];
c7n[label="5",pos="11.70,-1.24!"];
a1n--a0n;a2n--a1n;a2n--a3n;a4n--a2n;a4n--a6n;a6n--a5n;a6n--a7n;b1n--b0n;b2n--b1n;b2n--b3n;b4n--b2n;b4n--b6n;b6n--b5n;b6n--b7n;c1n--c0n;c2n--c1n;c2n--c3n;c4n--c2n;c4n--c6n;c6n--c5n;c6n--c7n;
}
```

| i | Node | Children | Action | Array |
|---|---|---|---|---|
| 4 | 6 | 4 | 6 > 4, no change | 10 20 5 6 1 8 9 4 |
| 3 | 5 | 8, 9 | swap with 9 | 10 20 **9** 6 1 8 **5** 4 |
| 2 | 20 | 6, 1 | no change | 10 20 9 6 1 8 5 4 |
| 1 | 10 | 20, 9 | swap with 20 | **20 10** 9 6 1 8 5 4 |
| then 2 | 10 | 6, 1 | 10 > 6, stop | 20 10 9 6 1 8 5 4 |

**Final max heap: {20, 10, 9, 6, 1, 8, 5, 4}**

**Check:** 20 ≥ 10, 9; 10 ≥ 6, 1; 9 ≥ 8, 5; 6 ≥ 4 ✔.

```
BuildMaxHeap(A, n)
  for i = n/2 down to 1: Heapify(A, i, n)

Heapify(A, i, n)
  big = i
  if 2i <= n and A[2i] > A[big]: big = 2i
  if 2i+1 <= n and A[2i+1] > A[big]: big = 2i+1
  if big != i: swap A[i], A[big]; Heapify(A, big, n)
```

**Other way:** insert the keys one by one and move each up. This gives {20, 10, 9, 6, 1, 5, 8, 4}. It is also a correct max heap, as a set of keys can have more than one heap.

| Operation | Time |
|---|---|
| Build heap (bottom up) | O(n) |
| Build by n insertions | O(n log n) |
| Find maximum | O(1) |
| Insert, delete maximum | O(log n) |

**Uses:** priority queue, heap sort, finding the k largest items.

### Q12 (B). Explain the concept of Fibonacci Heap and draw a Fibonacci Heap formed after successive insertions of values: 10, 2, 8, 15, 7, 3. <span class="m">12 Marks</span>

**Fibonacci heap:** a **collection of min-heap-ordered trees**. It is "lazy": it does very little work at insertion and tidies up only when the minimum is removed.

**Structure:**

- The roots are in a **circular doubly linked list** (root list).
- A pointer **min** points to the smallest root.
- Each node has: key, parent, one child, left and right brother, **degree** (number of children) and **mark** (has lost a child).
- Trees may have any shape. A node of degree k has at least F<sub>k+2</sub> nodes under it (a **Fibonacci number**), which gives the name.

**Insertion:** make a one-node tree, add it to the root list, and move min if the new key is smaller. **No linking is done**, so it takes **O(1)**.

**Inserting 10, 2, 8, 15, 7, 3:**

| Insert | Root list | min |
|---|---|---|
| 10 | 10 | 10 |
| 2 | 10, 2 | **2** |
| 8 | 10, 2, 8 | 2 |
| 15 | 10, 2, 8, 15 | 2 |
| 7 | 10, 2, 8, 15, 7 | 2 |
| 3 | 10, 2, 8, 15, 7, 3 | 2 |

**Fibonacci heap after all the insertions:** six trees, each with one node.

```dot
digraph{ rankdir=LR; node[shape=circle,width=0.5,fixedsize=true]; edge[dir=both,arrowsize=0.6];
m[label="min",shape=plaintext,style="",fixedsize=false];
a[label="10"];b[label="2",fillcolor="#c6f6d5"];c[label="8"];d[label="15"];e[label="7"];f[label="3"];
a->b->c->d->e->f; f->a[constraint=false,style=dashed]; {rank=same;m;b} m->b[dir=forward];
}
```

*Solid and dashed lines together form the circular root list.* Number of trees t(H) = 6, marked nodes m(H) = 0, so potential Φ = t(H) + 2m(H) = **6**.

**What happens at the next Extract-min (2 is removed):** now the heap **consolidates**: roots of equal degree are linked, the larger key going under the smaller.

- 10 and 8 (degree 0) → 10 under 8
- 15 and 7 (degree 0) → 15 under 7
- 8 and 7 (degree 1) → 8 under 7
- 3 remains alone; min = 3

```dot
graph{ nodesep=0.3; node[shape=circle,width=0.5,fixedsize=true];
m[label="min",shape=plaintext,style="",fixedsize=false];
a[label="7"];b[label="8"];c[label="15"];d[label="10"];e[label="3",fillcolor="#c6f6d5"];
a--b; a--c; b--d; {rank=same;a--e[style=dashed];e--m[dir=back]}
}
```

**Operations and amortized cost:**

| Operation | What it does | Fibonacci heap | Binary heap |
|------------|----------------------------------------------|--------------|-----------|
| Insert | add to the root list | **O(1)** | O(log n) |
| Find-min | look at min | O(1) | O(1) |
| Union | join the two root lists | **O(1)** | O(n) |
| Extract-min | remove min, consolidate | O(log n) | O(log n) |
| Decrease-key | cut the node, move it to the root list; cut marked parents too | **O(1)** | O(log n) |
| Delete | decrease to −∞, extract-min | O(log n) | O(log n) |

**Merits:** fast insert, union and decrease-key; Dijkstra and Prim run in O(E + V log V).
**Demerits:** many pointers in each node, hard to code, large constants.

### Q13 (A). Discuss about the various operation on AVL Tree with suitable example. <span class="m">12 Marks</span>

**AVL tree** (Adelson-Velsky and Landis): a BST in which, at every node, **BF = height(left) − height(right)** is −1, 0 or +1. So the height is always O(log n).

**Rotations** (used when BF becomes +2 or −2 at a node z):

| Case | Rotation |
|------------------------------------|------------------------------|
| LL: left child's left side is tall | right rotation at z |
| RR: right child's right side is tall | left rotation at z |
| LR: left child's right side is tall | left at child, then right at z |
| RL: right child's left side is tall | right at child, then left at z |

**1. Search:** same as in a BST. Compare with the root; go left if smaller, right if larger.

*Example:* search 25 in the tree below: 30 → 20 → **25 found**, 3 comparisons.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=2.56,height=2.28,color="#4a5568",penwidth=1,pos="1.28,-0.43!"];
t0[shape=plaintext,style="",fixedsize=false,label="Tree for the examples",pos="1.28,0.48!"];
a0n[label="10",pos="0.36,-1.24!"];
a1n[label="20",pos="0.82,-0.62!"];
a2n[label="25",fillcolor="#fefcbf",pos="1.28,-1.24!"];
a3n[label="30",pos="1.74,0.00!"];
a4n[label="40",pos="2.20,-0.62!"];
a1n--a0n;a1n--a2n;a3n--a1n;a3n--a4n;
}
```

**2. Insertion**

1. Insert the key as a leaf, as in a BST.
2. Go up, updating the heights and BF.
3. At the first node with BF ±2, do the right rotation. One is enough.

*Example:* insert **5**. BF(30) = 3 − 1 = +2 and 5 is on the left-left side → **LL**, right rotation at 30.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=3.02,height=2.90,color="#4a5568",penwidth=1,pos="1.51,-0.74!"];
t0[shape=plaintext,style="",fixedsize=false,label="After adding 5: BF(30) = +2",pos="1.51,0.48!"];
a0n[label="5",fillcolor="#fefcbf",pos="0.36,-1.86!"];
a1n[label="10",pos="0.82,-1.24!"];
a2n[label="20",pos="1.28,-0.62!"];
a3n[label="25",pos="1.74,-1.24!"];
a4n[label="30",fillcolor="#fed7d7",pos="2.20,0.00!"];
a5n[label="40",pos="2.66,-0.62!"];
b1[shape=box,style="rounded",label="",width=3.02,height=2.90,color="#4a5568",penwidth=1,pos="4.65,-0.74!"];
t1[shape=plaintext,style="",fixedsize=false,label="After the right rotation",pos="4.65,0.48!"];
b0n[label="5",pos="3.50,-1.24!"];
b1n[label="10",pos="3.96,-0.62!"];
b2n[label="20",fillcolor="#c6f6d5",pos="4.42,0.00!"];
b3n[label="25",pos="4.88,-1.24!"];
b4n[label="30",pos="5.34,-0.62!"];
b5n[label="40",pos="5.80,-1.24!"];
a1n--a0n;a2n--a1n;a2n--a3n;a4n--a2n;a4n--a5n;b1n--b0n;b2n--b1n;b2n--b4n;b4n--b3n;b4n--b5n;
}
```

25 was the right child of 20; it becomes the left child of 30.

**3. Deletion**

1. Delete as in a BST: a **leaf** is removed; a node with **one child** is replaced by the child; a node with **two children** is replaced by its **inorder successor**.
2. Go up and rebalance. **More than one** node may need a rotation.

*Example:* delete **5** and then **10**. After removing 10, BF(20) = 0 − 2 = −2 and BF(30) = 0 → **RR** case, left rotation at 20.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=2.56,height=2.28,color="#4a5568",penwidth=1,pos="1.28,-0.43!"];
t0[shape=plaintext,style="",fixedsize=false,label="After deleting 5",pos="1.28,0.48!"];
a0n[label="10",pos="0.36,-0.62!"];
a1n[label="20",pos="0.82,0.00!"];
a2n[label="25",pos="1.28,-1.24!"];
a3n[label="30",pos="1.74,-0.62!"];
a4n[label="40",pos="2.20,-1.24!"];
b1[shape=box,style="rounded",label="",width=2.64,height=2.28,color="#4a5568",penwidth=1,pos="4.00,-0.43!"];
t1[shape=plaintext,style="",fixedsize=false,label="After deleting 10: BF(20) = -2",pos="4.00,0.48!"];
b0n[label="20",fillcolor="#fed7d7",pos="3.31,0.00!"];
b1n[label="25",pos="3.77,-1.24!"];
b2n[label="30",pos="4.23,-0.62!"];
b3n[label="40",pos="4.69,-1.24!"];
b2[shape=box,style="rounded",label="",width=2.10,height=2.28,color="#4a5568",penwidth=1,pos="6.49,-0.43!"];
t2[shape=plaintext,style="",fixedsize=false,label="After the left rotation",pos="6.49,0.48!"];
c0n[label="20",pos="5.80,-0.62!"];
c1n[label="25",pos="6.26,-1.24!"];
c2n[label="30",fillcolor="#c6f6d5",pos="6.72,0.00!"];
c3n[label="40",pos="7.18,-0.62!"];
a1n--a0n;a1n--a3n;a3n--a2n;a3n--a4n;b0n--b2n;b2n--b1n;b2n--b3n;c0n--c1n;c2n--c0n;c2n--c3n;
}
```

**4. Traversal:** inorder gives the sorted keys. The last tree gives 20, 25, 30, 40.

**5. Find minimum or maximum:** go left (or right) as far as possible. Minimum = 20, maximum = 40.

```
Insert(t, k)
  if t is empty return new node(k)
  if k < t.key: t.left = Insert(t.left, k)
  else:         t.right = Insert(t.right, k)
  update height of t;  b = BF(t)
  if b == +2: if k > t.left.key:  t.left = RotateLeft(t.left)
              return RotateRight(t)
  if b == -2: if k < t.right.key: t.right = RotateRight(t.right)
              return RotateLeft(t)
  return t
```

| Operation | Time | Rotations |
|---|---|---|
| Search, minimum, maximum | O(log n) | 0 |
| Insertion | O(log n) | at most 1 (single or double) |
| Deletion | O(log n) | up to O(log n) |
| Traversal | O(n) | 0 |

**Merits:** never becomes a chain, so search is always fast. **Demerits:** height must be stored, more rotations when data changes often.
**Uses:** dictionaries, database indexes in memory, look-up tables.

### Q13 (B). Describe the various operations on Red Black Tree. <span class="m">12 Marks</span>

**Red-black tree:** a BST in which each node has a colour, red or black, and:

1. The root is black.
2. Every empty leaf (NIL) is black.
3. A **red node has only black children** (no two reds in a row).
4. Every path from a node down to NIL has the **same number of black nodes** (black height).

So the height is at most 2 log₂(n + 1).

**1. Search:** same as in a BST; colours are not used. O(log n).

**2. Rotation:** left or right rotation at a node changes the shape and keeps the BST order. O(1).

**3. Insertion**

Insert as in a BST and colour the new node z **red**. If its parent is also red, repair:

| Case | Uncle of z | Action |
|---------|--------------------------|----------------------------------------------|
| 1 | red | parent and uncle become black, grandparent red; continue from the grandparent |
| 2 | black, z is an inner child | rotate at the parent → becomes case 3 |
| 3 | black, z is an outer child | rotate at the grandparent, exchange the colours of parent and grandparent |

At the end, colour the root black.

*Example:* insert 10, 20, 30, 15, 12

- **30:** the parent 20 is red, no uncle, outer child → **case 3**: rotate left at 10, 20 becomes the black root.
- **15:** the parent 10 is red, the uncle 30 is red → **case 1**: 10 and 30 become black.
- **12:** the parent 15 is red, no uncle, inner child → **case 2** (rotate right at 15), then **case 3** (rotate left at 10).

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=1.64,height=2.90,color="#4a5568",penwidth=1,pos="0.82,-0.74!"];
t0[shape=plaintext,style="",fixedsize=false,label="After 30",pos="0.82,0.48!"];
a0n[label="10",fillcolor="#c53030",fontcolor="white",pos="0.36,-0.62!"];
a1n[label="20",fillcolor="black",fontcolor="white",pos="0.82,0.00!"];
a2n[label="30",fillcolor="#c53030",fontcolor="white",pos="1.28,-0.62!"];
b1[shape=box,style="rounded",label="",width=2.10,height=2.90,color="#4a5568",penwidth=1,pos="2.81,-0.74!"];
t1[shape=plaintext,style="",fixedsize=false,label="After 15",pos="2.81,0.48!"];
b0n[label="10",fillcolor="black",fontcolor="white",pos="2.12,-0.62!"];
b1n[label="15",fillcolor="#c53030",fontcolor="white",pos="2.58,-1.24!"];
b2n[label="20",fillcolor="black",fontcolor="white",pos="3.04,0.00!"];
b3n[label="30",fillcolor="black",fontcolor="white",pos="3.50,-0.62!"];
b2[shape=box,style="rounded",label="",width=2.56,height=2.90,color="#4a5568",penwidth=1,pos="5.26,-0.74!"];
t2[shape=plaintext,style="",fixedsize=false,label="12 added: two reds",pos="5.26,0.48!"];
c0n[label="10",fillcolor="black",fontcolor="white",pos="4.34,-0.62!"];
c1n[label="12",fillcolor="#c53030",fontcolor="white",pos="4.80,-1.86!"];
c2n[label="15",fillcolor="#c53030",fontcolor="white",pos="5.26,-1.24!"];
c3n[label="20",fillcolor="black",fontcolor="white",pos="5.72,0.00!"];
c4n[label="30",fillcolor="black",fontcolor="white",pos="6.18,-0.62!"];
b3[shape=box,style="rounded",label="",width=2.56,height=2.90,color="#4a5568",penwidth=1,pos="7.94,-0.74!"];
t3[shape=plaintext,style="",fixedsize=false,label="After the repair",pos="7.94,0.48!"];
d0n[label="10",fillcolor="#c53030",fontcolor="white",pos="7.02,-1.24!"];
d1n[label="12",fillcolor="black",fontcolor="white",pos="7.48,-0.62!"];
d2n[label="15",fillcolor="#c53030",fontcolor="white",pos="7.94,-1.24!"];
d3n[label="20",fillcolor="black",fontcolor="white",pos="8.40,0.00!"];
d4n[label="30",fillcolor="black",fontcolor="white",pos="8.86,-0.62!"];
a1n--a0n;a1n--a2n;b0n--b1n;b2n--b0n;b2n--b3n;c0n--c2n;c2n--c1n;c3n--c0n;c3n--c4n;d1n--d0n;d1n--d2n;d3n--d1n;d3n--d4n;
}
```

**4. Deletion**

Delete as in a BST. If the removed node was **red**, nothing more is needed. If it was **black**, that path has one black less (**double black**). Repair it using the **brother w**:

| Case | Brother w | Action |
|---------|-------------------------------|----------------------------------------------|
| 1 | red | exchange colours of w and the parent, rotate at the parent; go to case 2, 3 or 4 |
| 2 | black, both its children black | colour w red, move the problem up to the parent |
| 3 | black, only the inner child red | rotate at w → becomes case 4 |
| 4 | black, outer child red | w takes the parent's colour, parent and outer child become black, rotate at the parent. Finished |

*Example:* delete **30** (black leaf). The brother 12 is black and its outer child 10 is red → **case 4**: rotate right at 20.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=2.56,height=2.28,color="#4a5568",penwidth=1,pos="1.28,-0.43!"];
t0[shape=plaintext,style="",fixedsize=false,label="Before: delete 30",pos="1.28,0.48!"];
a0n[label="10",fillcolor="#c53030",fontcolor="white",pos="0.36,-1.24!"];
a1n[label="12",fillcolor="black",fontcolor="white",pos="0.82,-0.62!"];
a2n[label="15",fillcolor="#c53030",fontcolor="white",pos="1.28,-1.24!"];
a3n[label="20",fillcolor="black",fontcolor="white",pos="1.74,0.00!"];
a4n[label="30",fillcolor="black",fontcolor="white",pos="2.20,-0.62!"];
b1[shape=box,style="rounded",label="",width=2.10,height=2.28,color="#4a5568",penwidth=1,pos="3.73,-0.43!"];
t1[shape=plaintext,style="",fixedsize=false,label="After case 4",pos="3.73,0.48!"];
b0n[label="10",fillcolor="black",fontcolor="white",pos="3.04,-0.62!"];
b1n[label="12",fillcolor="black",fontcolor="white",pos="3.50,0.00!"];
b2n[label="15",fillcolor="#c53030",fontcolor="white",pos="3.96,-1.24!"];
b3n[label="20",fillcolor="black",fontcolor="white",pos="4.42,-0.62!"];
a1n--a0n;a1n--a2n;a3n--a1n;a3n--a4n;b1n--b0n;b1n--b3n;b3n--b2n;
}
```

*Check:* every path from the root to NIL has 2 black nodes ✔.

| Operation | Time | Rotations |
|---|---|---|
| Search, minimum, maximum | O(log n) | 0 |
| Insertion | O(log n) | at most 2 |
| Deletion | O(log n) | at most 3 |

**Merits:** few rotations, so it is good when data changes often; only 1 extra bit in a node.
**Uses:** Java TreeMap, C++ map and set, Linux kernel.

### Q14 (A). What is Quick sort? Explain its procedure by sorting the following elements 12, 11, 4, 2, 100, 5. <span class="m">12 Marks</span>

**Quick sort** (C.A.R. Hoare) is a **divide and conquer** sorting method. It puts one key, the **pivot**, in its final place and then sorts the two sides in the same way.

**Procedure:**

1. **Choose a pivot** (here, the last key).
2. **Partition:** move the keys ≤ pivot to the left and the larger keys to the right. The pivot goes between them.
3. **Repeat** for the left part and the right part.
4. Stop when a part has 0 or 1 key. No combining is needed.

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

**Pass 1:** 12, 11, 4, 2, 100, **5** (pivot = 5)

| j | A[j] ≤ 5? | Action | Array |
|---|---|---|---|
| 1 | 12, no | - | 12 11 4 2 100 5 |
| 2 | 11, no | - | 12 11 4 2 100 5 |
| 3 | 4, yes | i = 1, swap 12 and 4 | 4 11 12 2 100 5 |
| 4 | 2, yes | i = 2, swap 11 and 2 | 4 2 12 11 100 5 |
| 5 | 100, no | - | 4 2 12 11 100 5 |
| end | - | swap 12 and the pivot 5 | **4 2 [5] 11 100 12** |

5 is now in its final place.

**Pass 2, left part:** 4, **2** (pivot = 2). 4 > 2, so swap 4 and the pivot → **[2] 4**

**Pass 3, right part:** 11, 100, **12** (pivot = 12). 11 stays; 100 > 12; swap 100 and the pivot → **11 [12] 100**

```dot
rankdir=TB; node[shape=box]; edge[arrowsize=0.7];
a[label="12  11  4  2  100  [5]"];b[label="4  [2]"];p[label="5",fillcolor="#c6f6d5"];c[label="11  100  [12]"];b0[label="2",fillcolor="#c6f6d5"];b1[label="4",fillcolor="#c6f6d5"];c1[label="11",fillcolor="#c6f6d5"];c2[label="12",fillcolor="#c6f6d5"];c3[label="100",fillcolor="#c6f6d5"];
a->{b;p;c}; b->{b0;b1}; c->{c1;c2;c3};
```

**Sorted list: 2, 4, 5, 11, 12, 100**

**Analysis:** one partition of n keys takes O(n).

| Case | When | Recurrence | Time |
|---------|--------------------------------|-------------------|----------|
| Best | pivot always in the middle | T(n) = 2T(n/2) + n | **O(n log n)** |
| Average | random order | - | **O(n log n)** |
| Worst | already sorted, pivot at the end | T(n) = T(n − 1) + n | **O(n²)** |

**Space:** O(log n) for the recursion stack on average.

**Merits:** sorts in place, very fast in practice. **Demerits:** not stable, slow in the worst case.
**Improvement:** choose a random pivot or the median of three keys.

### Q14 (B). Explain how vertex splitting helps in converting general trees to binary trees. <span class="m">12 Marks</span>

**Problem:** in a **general tree** a vertex can have any number of children. In a **binary tree** a vertex can have at most **two**. So a vertex with more than two children must be changed.

**Vertex splitting:** a vertex with k > 2 children is **split into a chain of copies**. Each copy keeps one child on the left and passes the rest to the next copy on the right. The edge between two copies has **weight 0**, as they are the same vertex.

**Steps:**

1. Visit every vertex v of the tree.
2. If v has 0, 1 or 2 children, leave it.
3. If v has children c₁, c₂, ..., c<sub>k</sub> (k > 2): keep **c₁ as the left child** and create a **copy v′ as the right child**, joined by an edge of weight 0.
4. Give c₂, ..., c<sub>k</sub> to v′.
5. Repeat for v′ until the last copy has exactly two children.

```
Split(v)
  if v has more than 2 children
     create v'                          // copy of v
     move children 2..k of v to v'
     right child of v = v', weight 0
     Split(v')
  for each real child c of v: Split(c)
```

**Example:** A has 4 children, D has 3.

```dot
graph{ nodesep=0.22;ranksep=0.35; node[shape=circle,width=0.45,fixedsize=true];
subgraph cluster_a{label="General tree";style=rounded; a[label="A",fillcolor="#fed7d7"];b[label="B"];c[label="C"];d[label="D",fillcolor="#fed7d7"];e[label="E"];f[label="F"];g[label="G"];h[label="H"];i[label="I"];j[label="J"]; a--{b;c;d;e}; b--{f;g}; d--{h;i;j}}
}
```

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=6.24,height=4.14,color="#4a5568",penwidth=1,pos="3.12,-1.36!"];
t0[shape=plaintext,style="",fixedsize=false,label="Binary tree after vertex splitting (yellow = copies)",pos="3.12,0.48!"];
a0n[label="F",pos="0.36,-1.24!"];
a1n[label="B",pos="0.82,-0.62!"];
a2n[label="G",pos="1.28,-1.24!"];
a3n[label="A",pos="1.74,0.00!"];
a4n[label="C",pos="2.20,-1.24!"];
a5n[label="A′",fillcolor="#fefcbf",pos="2.66,-0.62!"];
a6n[label="H",pos="3.12,-2.48!"];
a7n[label="D",pos="3.58,-1.86!"];
a8n[label="I",pos="4.04,-3.10!"];
a9n[label="D′",fillcolor="#fefcbf",pos="4.50,-2.48!"];
a10n[label="J",pos="4.96,-3.10!"];
a11n[label="A″",fillcolor="#fefcbf",pos="5.42,-1.24!"];
a12n[label="E",pos="5.88,-1.86!"];
a1n--a0n;a1n--a2n;a3n--a1n;a3n--a5n[style=dashed,label="0"];a5n--a4n;a5n--a11n[style=dashed,label="0"];a7n--a6n;a7n--a9n[style=dashed,label="0"];a9n--a8n;a9n--a10n;a11n--a7n;a11n--a12n;
}
```

- A (4 children) needs 4 − 2 = **2 copies**: A′, A″.
- D (3 children) needs 3 − 2 = **1 copy**: D′.
- Vertices: 10 + 3 = **13**.

**Number of copies:** a vertex with k children needs **k − 2** copies. In total there are fewer than n copies, so the new tree has **fewer than 2n vertices**, and the conversion takes **O(n)**.

**How it helps:**

1. **Every vertex has at most two children,** so a node needs only two pointers.
2. **Path lengths do not change,** because the new edges have weight 0.
3. **Parent and child relations are kept:** B, C, D, E are still below A.
4. **Order of children is kept.**
5. **Binary tree methods can be used:** traversal, tree DP and the tree-vertex splitting (booster) problem need to combine only two results at a time.

**Other method: left child, right sibling.** Each node's left pointer goes to its **first child**, and the right pointer to its **next brother**. No new vertex is needed.

```dot
graph{ layout=neato; outputorder=edgeslast; splines=line; node[shape=circle,width=0.42,fixedsize=true,fontsize=11];
b0[shape=box,style="rounded",label="",width=4.86,height=4.76,color="#4a5568",penwidth=1,pos="2.43,-1.67!"];
t0[shape=plaintext,style="",fixedsize=false,label="The same tree by left child, right sibling",pos="2.43,0.48!"];
a0n[label="F",pos="0.36,-1.24!"];
a1n[label="G",pos="0.82,-1.86!"];
a2n[label="B",pos="1.28,-0.62!"];
a3n[label="C",pos="1.74,-1.24!"];
a4n[label="H",pos="2.20,-2.48!"];
a5n[label="I",pos="2.66,-3.10!"];
a6n[label="J",pos="3.12,-3.72!"];
a7n[label="D",pos="3.58,-1.86!"];
a8n[label="E",pos="4.04,-2.48!"];
a9n[label="A",pos="4.50,0.00!"];
a0n--a1n;a2n--a0n;a2n--a3n;a3n--a7n;a4n--a5n;a5n--a6n;a7n--a4n;a7n--a8n;a9n--a2n;
}
```

| Point | Vertex splitting | Left child, right sibling |
|-------------------------|-----------------------|---------------------------------|
| New vertices | up to n − 3 | none |
| Parent and child relation | kept | changed (right pointer = brother) |
| Path lengths | kept | changed |
| Use | weighted trees, tree DP | storing a general tree |

**Limit:** a vertex with many children becomes a long chain of k − 2 copies. If the copies are arranged as a balanced tree, only about log₂ k extra levels are needed.

### Q15 (A). State and explain the Graph Coloring method with suitable example. <span class="m">12 Marks</span>

**Statement:** given a graph G and m colours, give a colour to every vertex so that **no two adjacent vertices have the same colour**.

- **m-colouring decision problem:** can it be done with m colours?
- **Optimisation problem:** find the smallest m. It is called the **chromatic number χ(G)**.

**Method: backtracking.** The graph is stored as an adjacency matrix G[i, j]. x[k] = colour of vertex k (1 to m, 0 = no colour).

1. Take the vertices one by one.
2. Give vertex k the next colour that **none of its coloured neighbours** has.
3. If there is no such colour, **go back** to vertex k − 1 and change its colour.
4. When all n vertices are coloured, print the solution.

```
mColoring(k)
  repeat
     NextValue(k)                       // gives a legal colour
     if x[k] == 0 return                // none left: backtrack
     if k == n print x[1..n]
     else mColoring(k + 1)

NextValue(k)
  repeat
     x[k] = (x[k] + 1) mod (m + 1)      // next colour
     if x[k] == 0 return                // all colours tried
     for j = 1 to n
        if G[k, j] and x[k] == x[j] break
     if j == n + 1 return               // no clash
```

**Example:** 5 vertices, edges 1-2, 1-3, 2-3, 2-4, 3-4, 4-5, and m = 3 (Red, Green, Blue)

```dot
graph{ layout=neato; node[shape=circle,width=0.6,fixedsize=true];
1[pos="0,0.6!",label="1: R",fillcolor="#fed7d7"];2[pos="1.4,1.2!",label="2: G",fillcolor="#c6f6d5"];3[pos="1.4,0!",label="3: B",fillcolor="#bee3f8"];4[pos="2.8,0.6!",label="4: R",fillcolor="#fed7d7"];5[pos="4.1,0.6!",label="5: G",fillcolor="#c6f6d5"];
1--2;1--3;2--3;2--4;3--4;4--5;
}
```

| Vertex | Coloured neighbours | Colour given |
|---|---|---|
| 1 | none | Red |
| 2 | 1 (Red) | Green |
| 3 | 1 (Red), 2 (Green) | Blue |
| 4 | 2 (Green), 3 (Blue) | Red |
| 5 | 4 (Red) | Green |

**Solution: (R, G, B, R, G).**

**With only 2 colours (shows backtracking):**

```dot
rankdir=TB; node[shape=box,fontsize=11]; edge[arrowsize=0.6];
s[label="start"];a[label="1 = R"];b[label="1 = G"];a2[label="2 = G"];b2[label="2 = R"];a3[label="3: no colour, go back",fillcolor="#fed7d7"];b3[label="3: no colour, go back",fillcolor="#fed7d7"];
s->a;s->b;a->a2;b->b2;a2->a3;b2->b3;
```

Vertices 1, 2, 3 form a triangle, so they need three different colours. Hence 2 colours fail and **χ(G) = 3**.

**Time complexity:** the state-space tree has at most mⁿ leaves and each check takes O(n), so **O(n·mⁿ)** in the worst case. Backtracking cuts wrong branches early, so it is much faster in practice.

**Applications:**

1. **Exam timetable:** subjects = vertices, common student = edge, colours = time slots.
2. **Map colouring:** neighbouring states get different colours (4 colours are enough for any map).
3. **Register allocation** in compilers.
4. **Frequency allotment** to mobile towers.
5. **Sudoku:** 9 colours.

### Q15 (B). Explain why backtracking is considered the most suitable method for solving the 8-Queens problem. <span class="m">12 Marks</span>

**8-Queens problem:** place 8 queens on an 8 × 8 chessboard so that **no two are in the same row, column or diagonal**.

**Backtracking:** build the solution one step at a time. If the partial solution breaks a rule, undo the last step and try the next choice. It is a **depth-first search with pruning**.

**Representation:** one queen in each row; x[i] = column of the queen in row i. Queens i and j attack if **x[i] = x[j]** or **|x[i] − x[j]| = |i − j|**.

```
Place(k, i)                       // is column i safe for row k?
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

**Why backtracking is the most suitable:**

1. **The solution is built step by step:** one queen per row, so it is natural to extend a partial answer.
2. **Mistakes are seen early:** two queens that attack each other can be found at once. There is no need to fill the board.
3. **Large pruning:** one bad position removes all the boards below it. *Example:* queens in (1, 1) and (2, 2) attack, so all 8⁶ = 262,144 ways of placing the other six are skipped.
4. **Little memory:** only the array x[1..8] is stored, O(n).
5. **Finds all solutions:** all 92 are found by going on after each solution.
6. **Simple code** that works for any n.

**Number of boards to check:**

| Method | Boards or nodes |
|---|---|
| Any 8 of the 64 squares | 4,426,165,368 |
| One queen in each row | 8⁸ = 16,777,216 |
| One in each row and column | 8! = 40,320 |
| **Backtracking** | **2,057 nodes** |

```plot
v=[4426165368,16777216,40320,2057];l=['any 8 squares','one per row','one per row\nand column','backtracking']
ax.barh(range(4),v,color=['#cbd5e0','#cbd5e0','#cbd5e0','#48bb78']);ax.set_xscale('log');ax.set_yticks(range(4));ax.set_yticklabels(l);ax.invert_yaxis();ax.set_xlabel('Boards or nodes (log scale)');ax.figure.set_size_inches(5.6,2.4)
```

**Why other methods do not suit:**

| Method | Problem |
|-------------------|----------------------------------------------|
| Brute force | checks complete boards, far too many |
| Greedy | a queen that looks safe now may block later rows; it cannot undo |
| Divide and conquer | the two halves of the board are not independent, as queens attack across them |
| Dynamic programming | no repeated sub-problems to store; there is nothing to maximise |
| Branch and bound | meant for finding the best value; here every solution is equal |

**How it works, with 4 queens:**

```dot
rankdir=TB; node[shape=box,fontsize=11]; edge[arrowsize=0.6]; nodesep=0.25;
r[label="start"];a[label="x1 = 1"];b[label="x1 = 2"];a3[label="x2 = 3"];a4[label="x2 = 4"];a42[label="x3 = 2"];b4[label="x2 = 4"];b41[label="x3 = 1"];b413[label="x4 = 3\nsolution",fillcolor="#c6f6d5"];
d1[label="no safe place:\ngo back",shape=plaintext,style="",fontcolor="#c53030"];d2[label="no safe place:\ngo back",shape=plaintext,style="",fontcolor="#c53030"];
r->a;r->b;a->a3;a->a4;a4->a42;b->b4;b4->b41;b41->b413;a3->d1[style=dashed];a42->d2[style=dashed];
```

**One solution for 8 queens: (4, 6, 8, 2, 7, 1, 3, 5)**

```plot
q=[4,6,8,2,7,1,3,5]
for r in range(8):
    for c in range(8): ax.add_patch(plt.Rectangle((c,7-r),1,1,color='#e2e8f0' if (r+c)%2 else 'white'))
for r,c in enumerate(q): ax.text(c-0.5,7-r+0.5,'♛',ha='center',va='center',fontsize=18,color='#2b6cb0')
ax.set_xlim(0,8);ax.set_ylim(0,8);ax.set_xticks([i+0.5 for i in range(8)]);ax.set_xticklabels(range(1,9));ax.set_yticks([i+0.5 for i in range(8)]);ax.set_yticklabels(range(8,0,-1));ax.set_aspect('equal');ax.set_title('Solution (4, 6, 8, 2, 7, 1, 3, 5)',fontsize=10)
```

**Limit:** the worst-case time is still O(n!), so for very large n other methods (such as local search) are used.

**Conclusion:** backtracking tests each queen as it is placed and rejects a wrong path at once, so it reaches the answer after about 2,000 nodes instead of millions of boards.
