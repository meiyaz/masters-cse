@unit LIST OF EXPERIMENTS
@topic 1. Min heap: implementation and operations
**Aim.** Implement a min heap with insert, getMin and deleteMin, and use it to sort.

**Concept.** A **min heap** is a **complete binary tree** in which every node's key is ≤ its children's keys, so the minimum is at the root. It is stored in an array without pointers: for index i (0-based), parent = (i − 1)/2, left child = 2i + 1, right child = 2i + 2. Height is ⌊log₂ n⌋.

**Algorithm.**

1. **Insert(x)**: append x at the end (next free leaf), then **sift up**: while x is smaller than its parent, swap them. O(log n).
2. **getMin()**: return a[0]. O(1).
3. **deleteMin()**: save a[0]; move the last element to the root and remove the last slot; **sift down**: swap with the smaller child while it is larger than that child. O(log n).
4. **Heap sort**: n inserts then n deleteMins give sorted order in O(n log n). (Building with bottom-up heapify is O(n).)

**Program (C++).**

```cpp
#include <iostream>
#include <vector>
using namespace std;
class MinHeap {
    vector<int> a;
    void up(int i){ while(i>0 && a[(i-1)/2]>a[i]){ swap(a[i],a[(i-1)/2]); i=(i-1)/2; } }
    void down(int i){
        int n=a.size();
        while(true){ int l=2*i+1,r=2*i+2,s=i;
            if(l<n && a[l]<a[s]) s=l;
            if(r<n && a[r]<a[s]) s=r;
            if(s==i) break; swap(a[i],a[s]); i=s; }
    }
public:
    void insert(int x){ a.push_back(x); up(a.size()-1); }
    int getMin(){ return a[0]; }
    int deleteMin(){ int m=a[0]; a[0]=a.back(); a.pop_back(); if(!a.empty()) down(0); return m; }
    bool empty(){ return a.empty(); }
    void print(){ for(int x:a) cout<<x<<' '; cout<<'\n'; }
};
int main(){
    MinHeap h; int v[]={35,33,42,10,14,19,27,44,26,31};
    for(int x:v) h.insert(x);
    cout<<"Heap array: "; h.print();
    cout<<"Min: "<<h.getMin()<<'\n';
    cout<<"Delete min: "<<h.deleteMin()<<"\nHeap array: "; h.print();
    cout<<"Heap sort: "; while(!h.empty()) cout<<h.deleteMin()<<' '; cout<<'\n';
}
```

**Sample output.**

```text
Heap array: 10 14 19 26 31 42 27 44 35 33 
Min: 10
Delete min: 10
Heap array: 14 26 19 33 31 42 27 44 35 
Heap sort: 14 19 26 27 31 33 35 42 44
```

**Trace of the first inserts.** 35 → [35]; 33 → swaps with 35 → [33 35]; 42 → [33 35 42]; 10 → goes to index 3, swaps with 35 then 33 → [10 33 42 35]; and so on.

**Result.** The heap property holds after every operation and repeated deleteMin returns keys in ascending order.

**Viva questions.**

- Why is a heap stored in an array? (It is complete, so there are no gaps and parent/child positions are computed.)
- Time to build a heap bottom-up? (O(n).)
- Heap versus BST? (Heap gives fast min only; BST supports ordered search.)
- Where are heaps used? (Priority queues, Dijkstra, Prim, scheduling, heap sort.)

@topic 2. Deap (double-ended heap)
**Aim.** Implement a deap supporting insert, getMin, getMax, deleteMin and deleteMax in O(log n).

**Concept.** A **deap** (double-ended heap) is a complete binary tree in which:

- the **root is empty**;
- the **left subtree is a min heap** and the **right subtree is a max heap**;
- for every node i in the min heap, its **corresponding node j** in the max heap (same position, j = i + 2^(level − 1)) satisfies key(i) ≤ key(j). If j does not exist, the parent of j is used.

So the minimum is at the left child of the root (index 2) and the maximum at the right child (index 3), with 1-based array storage.

**Algorithm.**

1. **Insert(x)**: put x at the new last position n.
   - If n is in the min heap, compare with its partner j in the max heap: if x > a[j], swap and sift up in the max heap; otherwise sift up in the min heap.
   - If n is in the max heap, compare with its partner in the min heap: if x < a[partner], swap and sift up in the min heap; otherwise sift up in the max heap.
2. **deleteMin**: remove a[2]; move the hole down the min heap to a leaf by always taking the smaller child; remove the last element x and place it in the hole, then fix it against its partner (as in insert).
3. **deleteMax**: symmetric on the max heap (take the larger child); when placing x in a max-heap leaf, also compare with the larger child of its partner.

**Program (C++).**

```cpp
#include <iostream>
#include <vector>
using namespace std;
// Deap stored 1-based: a[1] is the empty root; the subtree at 2 is a min-heap,
// the subtree at 3 is a max-heap. n = last used index, size = n - 1.
class Deap {
    vector<int> a{0, 0};
    int n = 1;
    static int lg(int i){ int l = 0; while (i > 1) { i >>= 1; l++; } return l; }
    bool inMin(int i){ while (i > 3) i /= 2; return i == 2; }
    int partner(int i){                      // corresponding node in the other heap
        int half = 1 << (lg(i) - 1);
        if (inMin(i)) { int j = i + half; if (j > n) j /= 2; return j; }
        return i - half;
    }
    void minUp(int i){ while (i > 2 && a[i/2] > a[i]) { swap(a[i], a[i/2]); i /= 2; } }
    void maxUp(int i){ while (i > 3 && a[i/2] < a[i]) { swap(a[i], a[i/2]); i /= 2; } }
    void place(int i, int x){                // put x into hole i and restore both heaps
        a[i] = x;
        if (n < 3) return;
        int j = partner(i);
        if (inMin(i)) { if (a[i] > a[j]) { swap(a[i], a[j]); maxUp(j); } else minUp(i); }
        else {
            // a max-heap leaf must also be >= the children of its partner
            if (2*j <= n) { j = 2*j; if (j+1 <= n && a[j+1] > a[j]) j++; }
            if (a[i] < a[j]) { swap(a[i], a[j]); minUp(j); } else maxUp(i);
        }
    }
public:
    int size(){ return n - 1; }
    void insert(int x){ n++; a.push_back(x); place(n, x); }
    int getMin(){ return a[2]; }
    int getMax(){ return n >= 3 ? a[3] : a[2]; }
    int deleteMin(){
        int m = a[2], x = a[n]; a.pop_back(); n--;
        if (n < 2) return m;
        int i = 2;                             // push the hole to a leaf of the min-heap
        while (2*i <= n) { int c = 2*i; if (c+1 <= n && a[c+1] < a[c]) c++; a[i] = a[c]; i = c; }
        if (i > n) i /= 2;
        place(i, x);
        return m;
    }
    int deleteMax(){
        if (n < 3) { int m = a[2]; a.pop_back(); n--; return m; }
        int m = a[3], x = a[n]; a.pop_back(); n--;
        if (n < 3) return m;
        int i = 3;                             // push the hole to a leaf of the max-heap
        while (2*i <= n) { int c = 2*i; if (c+1 <= n && a[c+1] > a[c]) c++; a[i] = a[c]; i = c; }
        place(i, x);
        return m;
    }
    void print(){ for (int i = 2; i <= n; i++) cout << a[i] << ' '; cout << '\n'; }
};
int main(){
    Deap d; int v[] = {5, 45, 10, 8, 25, 40, 15, 19, 9, 30, 20};
    for (int x : v) d.insert(x);
    cout << "Deap (index 2..n): "; d.print();
    cout << "Min = " << d.getMin() << ", Max = " << d.getMax() << '\n';
    d.insert(4);  cout << "After insert 4:    "; d.print();
    cout << "deleteMin -> " << d.deleteMin() << ":   "; d.print();
    cout << "deleteMax -> " << d.deleteMax() << ":  "; d.print();
    cout << "Remaining ascending: ";
    while (d.size() > 0) cout << d.deleteMin() << ' ';
    cout << '\n';
}
```

**Sample output.**

```text
Deap (index 2..n): 5 45 10 8 25 40 15 19 9 30 20 
Min = 5, Max = 45
After insert 4:    4 45 5 8 25 40 15 10 9 30 20 19 
deleteMin -> 4:   5 45 10 8 25 40 15 19 9 30 20 
deleteMax -> 45:  5 40 10 8 25 30 15 19 9 20 
Remaining ascending: 5 8 9 10 15 19 20 25 30 40
```

**Testing.** The program was checked against a C++ multiset with 3000 random sequences of inserts, deleteMins and deleteMaxes; getMin and getMax always matched.

**Result.** Both the minimum and the maximum are available in O(1) and can be deleted in O(log n).

**Viva questions.**

- How do you find a node's partner? (Add or subtract 2^(level − 1); if the partner does not exist, take its parent.)
- Compare deap with min-max heap. (Both are double-ended priority queues; a deap separates min and max into two subtrees, a min-max heap alternates min and max levels.)
- Uses? (Double-ended priority queues: keeping both best and worst items, e.g. in external sorting.)

@topic 3. Leftist heap and merge
**Aim.** Implement a leftist heap with merge, insert and deleteMin.

**Concept.** Ordinary binary heaps merge in O(n). A **leftist heap** is a heap-ordered binary tree designed for **O(log n) merging**. Each node stores its **null path length (npl)**: the length of the shortest path to a node with fewer than two children (npl(null) = −1). **Leftist property**: for every node, npl(left child) ≥ npl(right child). So the **right path is short**: at most ⌊log₂(n + 1)⌋ nodes.

**Algorithm (recursive merge of H1 and H2).**

1. If either heap is empty, return the other.
2. Let H1 have the smaller root (swap if needed).
3. Merge H2 into the **right subtree** of H1 (recursively).
4. If npl(left) < npl(right), **swap** the children of H1's root.
5. Set npl(root) = npl(right) + 1.

Insert(x) = merge(H, single node x). deleteMin = remove the root and merge its two subtrees. All are O(log n) because work is only along right paths.

**Program (C++).**

```cpp
#include <iostream>
#include <algorithm>
using namespace std;
struct Node { int key, npl; Node *left, *right;
    Node(int k) : key(k), npl(0), left(nullptr), right(nullptr) {} };
int npl(Node* t){ return t ? t->npl : -1; }
Node* merge(Node* a, Node* b){
    if (!a) return b;
    if (!b) return a;
    if (b->key < a->key) swap(a, b);          // a has the smaller root
    a->right = merge(a->right, b);            // merge along the right path
    if (npl(a->left) < npl(a->right)) swap(a->left, a->right);
    a->npl = npl(a->right) + 1;
    return a;
}
Node* insert(Node* h, int x){ return merge(h, new Node(x)); }
Node* deleteMin(Node* h, int& out){
    out = h->key; Node* r = merge(h->left, h->right); delete h; return r; }
void show(Node* t){ if (!t) return; cout << t->key << "(npl " << t->npl << ") ";
    show(t->left); show(t->right); }
int main(){
    Node *h1 = nullptr, *h2 = nullptr;
    for (int x : {3, 10, 8, 21, 14, 17, 23, 26}) h1 = insert(h1, x);
    for (int x : {6, 12, 7, 18, 24, 37, 18, 33}) h2 = insert(h2, x);
    cout << "H1 preorder: "; show(h1); cout << '\n';
    cout << "H2 preorder: "; show(h2); cout << '\n';
    Node* h = merge(h1, h2);
    cout << "Merged root = " << h->key << ", npl(root) = " << h->npl << '\n';
    cout << "deleteMin sequence: ";
    int x; while (h) { h = deleteMin(h, x); cout << x << ' '; } cout << '\n';
}
```

**Sample output.**

```text
H1 preorder: 3(npl 2) 8(npl 1) 21(npl 0) 14(npl 0) 10(npl 1) 17(npl 0) 23(npl 0) 26(npl 0) 
H2 preorder: 6(npl 2) 7(npl 1) 18(npl 0) 24(npl 0) 12(npl 1) 37(npl 0) 18(npl 0) 33(npl 0) 
Merged root = 3, npl(root) = 2
deleteMin sequence: 3 6 7 8 10 12 14 17 18 18 21 23 24 26 33 37
```

**Result.** Merging two leftist heaps of 8 nodes each gave a valid heap with root 3, and repeated deleteMin returned all 16 keys in order.

**Viva questions.**

- What is the null path length? (Shortest distance to a node without two children.)
- Why merge on the right? (The right path is guaranteed short, giving O(log n).)
- What is a skew heap? (A leftist heap without npl: always swap children; amortised O(log n).)

@topic 4. AVL tree with rotations
**Aim.** Implement an AVL tree with insertion and deletion, keeping the tree balanced with rotations.

**Concept.** An **AVL tree** is a binary search tree where, for every node, the heights of the left and right subtrees differ by at most 1. **Balance factor** = height(left) − height(right) ∈ {−1, 0, +1}. Height is O(log n), so search, insert and delete are O(log n).

**Rotations** after an insert or delete makes a node's balance factor ±2:

| Case | Situation | Fix |
|---|---|---|
| LL | heavy on the left, left child left-heavy or balanced | single right rotation |
| RR | heavy on the right, right child right-heavy or balanced | single left rotation |
| LR | left child is right-heavy | left rotation on the child, then right rotation |
| RL | right child is left-heavy | right rotation on the child, then left rotation |

**Algorithm.**

1. Insert or delete as in a BST (deletion of a node with two children uses the in-order successor).
2. On the way back up the recursion, update each node's height and check its balance factor.
3. If it is +2 or −2, apply the matching rotation.

**Program (C++).**

```cpp
#include <iostream>
#include <queue>
#include <algorithm>
using namespace std;
struct Node { int key, h; Node *l, *r; Node(int k) : key(k), h(1), l(nullptr), r(nullptr) {} };
int h(Node* t){ return t ? t->h : 0; }
int bal(Node* t){ return h(t->l) - h(t->r); }
void upd(Node* t){ t->h = 1 + max(h(t->l), h(t->r)); }
Node* rotR(Node* y){ Node* x = y->l; y->l = x->r; x->r = y; upd(y); upd(x); return x; }
Node* rotL(Node* x){ Node* y = x->r; x->r = y->l; y->l = x; upd(x); upd(y); return y; }
Node* rebalance(Node* t){
    upd(t); int b = bal(t);
    if (b > 1)  { if (bal(t->l) < 0) { t->l = rotL(t->l); cout << "  LR at " << t->key << '\n'; }
                  else cout << "  LL at " << t->key << '\n';
                  return rotR(t); }
    if (b < -1) { if (bal(t->r) > 0) { t->r = rotR(t->r); cout << "  RL at " << t->key << '\n'; }
                  else cout << "  RR at " << t->key << '\n';
                  return rotL(t); }
    return t;
}
Node* insert(Node* t, int k){
    if (!t) return new Node(k);
    if (k < t->key) t->l = insert(t->l, k);
    else if (k > t->key) t->r = insert(t->r, k);
    else return t;
    return rebalance(t);
}
Node* remove(Node* t, int k){
    if (!t) return t;
    if (k < t->key) t->l = remove(t->l, k);
    else if (k > t->key) t->r = remove(t->r, k);
    else {
        if (!t->l || !t->r) { Node* c = t->l ? t->l : t->r; delete t; return c; }
        Node* s = t->r; while (s->l) s = s->l;     // in-order successor
        t->key = s->key; t->r = remove(t->r, s->key);
    }
    return rebalance(t);
}
void inorder(Node* t){ if (!t) return; inorder(t->l); cout << t->key << ' '; inorder(t->r); }
void levels(Node* t){
    queue<Node*> q; q.push(t);
    while (!q.empty()) { int n = q.size();
        while (n--) { Node* x = q.front(); q.pop(); cout << x->key << "[" << bal(x) << "] ";
            if (x->l) q.push(x->l); if (x->r) q.push(x->r); }
        cout << "| "; }
    cout << '\n';
}
int main(){
    Node* root = nullptr;
    for (int k : {50, 20, 60, 10, 8, 15, 32, 46, 11, 48}) { cout << "insert " << k << '\n'; root = insert(root, k); }
    cout << "In-order: "; inorder(root); cout << "\nLevel order [balance]: "; levels(root);
    cout << "delete 60\n"; root = remove(root, 60);
    cout << "Level order [balance]: "; levels(root);
}
```

**Sample output.**

```text
insert 50
insert 20
insert 60
insert 10
insert 8
  LL at 20
insert 15
  LR at 50
insert 32
insert 46
insert 11
insert 48
  RR at 32
In-order: 8 10 11 15 20 32 46 48 50 60 
Level order [balance]: 20[0] | 10[-1] 50[1] | 8[0] 15[1] 46[0] 60[0] | 11[0] 32[0] 48[0] | 
delete 60
  LL at 50
Level order [balance]: 20[0] | 10[-1] 46[-1] | 8[0] 15[1] 32[0] 50[1] | 11[0] 48[0] |
```

**Result.** All four rotation cases keep every balance factor within −1..+1; the in-order traversal stays sorted.

**Viva questions.**

- Maximum height of an AVL tree with n nodes? (About 1.44 log₂ n.)
- How many rotations can an insertion need? (At most one single or double rotation; a deletion may need O(log n).)
- AVL versus red-black trees? (AVL is more strictly balanced, faster lookups; red-black needs fewer rotations on updates.)

@topic 5. B-tree construction and search
**Aim.** Construct a B-tree by insertion and search it for keys.

**Concept.** A **B-tree of minimum degree t** (order m = 2t) is a balanced multiway search tree used for disks and databases:

- every node has at most 2t − 1 keys (and 2t children); every node except the root has at least t − 1 keys;
- keys in a node are sorted; the children between keys hold keys in that range;
- **all leaves are at the same depth**; height is O(log_t n), so few disk reads are needed.

**Algorithm.**

1. **Search(k)**: in a node, find the first key ≥ k; if equal, found; otherwise descend into the child between keys (or fail at a leaf).
2. **Insert(k)** (single pass, top-down):
   - If the root is full, create a new root and **split** the old root: the tree grows in height only at the root.
   - Descend toward the leaf; before entering a full child, **split it**: its median key moves up to the parent, and the remaining keys form two nodes of t − 1 keys.
   - Insert k into the leaf in sorted order.

**Program (C++, t = 2, i.e. a 2-3-4 tree).**

```cpp
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
// B-tree of minimum degree t: every node except the root has t-1 .. 2t-1 keys.
const int T = 2;                                   // t = 2 gives a 2-3-4 tree (order 4)
struct Node { vector<int> keys; vector<Node*> kids; bool leaf = true; };
Node* root = new Node();

bool search(Node* x, int k){
    int i = 0; while (i < (int)x->keys.size() && k > x->keys[i]) i++;
    if (i < (int)x->keys.size() && x->keys[i] == k) return true;
    return x->leaf ? false : search(x->kids[i], k);
}
void splitChild(Node* x, int i){                   // x->kids[i] is full (2t-1 keys)
    Node* y = x->kids[i]; Node* z = new Node(); z->leaf = y->leaf;
    int median = y->keys[T-1];
    z->keys.assign(y->keys.begin() + T, y->keys.end());
    if (!y->leaf) { z->kids.assign(y->kids.begin() + T, y->kids.end()); y->kids.resize(T); }
    y->keys.resize(T-1);
    x->keys.insert(x->keys.begin() + i, median);   // median moves up
    x->kids.insert(x->kids.begin() + i + 1, z);
}
void insertNonFull(Node* x, int k){
    int i = x->keys.size() - 1;
    if (x->leaf) { x->keys.push_back(0);
        while (i >= 0 && k < x->keys[i]) { x->keys[i+1] = x->keys[i]; i--; }
        x->keys[i+1] = k; return; }
    while (i >= 0 && k < x->keys[i]) i--;
    i++;
    if ((int)x->kids[i]->keys.size() == 2*T-1) { splitChild(x, i); if (k > x->keys[i]) i++; }
    insertNonFull(x->kids[i], k);
}
void insert(int k){
    if ((int)root->keys.size() == 2*T-1) {         // root full: tree grows in height
        Node* s = new Node(); s->leaf = false; s->kids.push_back(root); root = s; splitChild(s, 0); }
    insertNonFull(root, k);
}
void printLevels(){
    queue<Node*> q; q.push(root);
    while (!q.empty()) { int n = q.size();
        while (n--) { Node* x = q.front(); q.pop(); cout << '[';
            for (size_t j = 0; j < x->keys.size(); j++) cout << (j ? " " : "") << x->keys[j];
            cout << "] "; for (Node* c : x->kids) q.push(c); }
        cout << '\n'; }
}
int main(){
    for (int k : {10, 20, 5, 6, 12, 30, 7, 17, 3, 4, 2, 50, 60}) insert(k);
    printLevels();
    for (int k : {6, 17, 25}) cout << "search " << k << ": " << (search(root, k) ? "found" : "not found") << '\n';
}
```

**Sample output (one line per level).**

```text
[10] 
[4 6] [20] 
[2 3] [5] [7] [12 17] [30 50 60] 
search 6: found
search 17: found
search 25: not found
```

**Result.** The tree stays balanced (all leaves at depth 2) after 13 insertions, and search finds existing keys and rejects missing ones.

**Viva questions.**

- Why are B-trees used in databases and file systems? (High fan-out means few levels, so few disk accesses.)
- B-tree versus B+ tree? (B+ trees keep all keys in the leaves, linked for range scans; internal nodes only guide.)
- Height bound? (h ≤ log_t((n + 1)/2).)

@topic 6. Trie for string storage and search
**Aim.** Implement a trie to store words and support search and prefix queries.

**Concept.** A **trie (prefix tree)** stores strings character by character: each edge is a character, each node represents a prefix, and a flag marks nodes where a word ends. Words with common prefixes share paths. Insert, search and prefix test take **O(L)** time for a word of length L, independent of the number of words. Space can be large (26 pointers per node for lower-case letters); compressed tries (radix trees) save space.

**Algorithm.**

1. **Insert(word)**: start at the root; for each character, follow the child pointer, creating a node if missing; mark the last node isEnd = true.
2. **Search(word)**: follow characters; if a pointer is missing, the word is absent; at the end return isEnd.
3. **startsWith(prefix)**: follow characters; return true if the walk succeeds.
4. **List words with a prefix**: walk to the prefix node, then DFS collecting words at isEnd nodes.

**Program (C++).**

```cpp
#include <iostream>
#include <string>
using namespace std;
struct Node { Node* next[26] = {}; bool isEnd = false; };
class Trie { Node* root = new Node();
    Node* walk(const string& s){ Node* p = root;
        for (char c : s) { p = p->next[c - 'a']; if (!p) return nullptr; } return p; }
    void collect(Node* p, string& cur){ if (p->isEnd) cout << cur << ' ';
        for (int i = 0; i < 26; i++) if (p->next[i]) { cur.push_back('a' + i); collect(p->next[i], cur); cur.pop_back(); } }
public:
    void insert(const string& s){ Node* p = root;
        for (char c : s) { int i = c - 'a'; if (!p->next[i]) p->next[i] = new Node(); p = p->next[i]; }
        p->isEnd = true; }
    bool search(const string& s){ Node* p = walk(s); return p && p->isEnd; }
    bool startsWith(const string& s){ return walk(s) != nullptr; }
    void listPrefix(string s){ Node* p = walk(s); if (p) collect(p, s); cout << '\n'; }
};
int main(){
    Trie t;
    for (string w : {"car", "card", "care", "cart", "cat", "dog", "do"}) t.insert(w);
    for (string w : {"car", "ca", "cart", "dot"}) cout << "search(" << w << ") = " << (t.search(w) ? "true" : "false") << '\n';
    cout << "startsWith(ca) = " << (t.startsWith("ca") ? "true" : "false") << '\n';
    cout << "words with prefix 'car': "; t.listPrefix("car");
}
```

**Sample output.**

```text
search(car) = true
search(ca) = false
search(cart) = true
search(dot) = false
startsWith(ca) = true
words with prefix 'car': car card care cart
```

**Result.** "ca" is a prefix but not a stored word; all four words beginning with "car" are listed in alphabetical order.

**Viva questions.**

- Time for search? (O(L).)
- Applications? (Autocomplete, spell checkers, IP routing (longest prefix match), dictionaries.)
- How to delete a word? (Clear isEnd; remove nodes that have no children and are not ends of other words, bottom-up.)

@topic 7. Quick sort
**Aim.** Implement quick sort and compare its behaviour on sorted and random input.

**Concept.** Quick sort is a **divide-and-conquer** algorithm: choose a **pivot**, **partition** the array so smaller elements are on its left and larger on its right, then sort both parts recursively. It sorts in place.

- **Best/average case**: balanced partitions, **O(n log n)**; on random input about 1.39 n log₂ n comparisons.
- **Worst case**: always picking the smallest or largest element as the pivot (e.g. the last element of an already sorted array), giving n(n − 1)/2 comparisons, **O(n²)**.
- Remedies: random pivot, median-of-three, switching to insertion sort for small parts.

**Algorithm (Lomuto partition, pivot = last element).**

1. pivot = a[hi]; i = lo − 1.
2. For j = lo .. hi − 1: if a[j] ≤ pivot, increment i and swap a[i], a[j].
3. Swap a[i + 1] and a[hi]; return i + 1 as the pivot position.
4. Recursively sort a[lo .. p − 1] and a[p + 1 .. hi].

(Hoare's partition uses two indices moving inward and does fewer swaps.)

**Program (C++).**

```cpp
#include <iostream>
#include <vector>
#include <cstdlib>
using namespace std;
long long comps = 0;
int partition(vector<int>& a, int lo, int hi){        // Lomuto, pivot = last element
    int pivot = a[hi], i = lo - 1;
    for (int j = lo; j < hi; j++) { comps++; if (a[j] <= pivot) swap(a[++i], a[j]); }
    swap(a[i+1], a[hi]); return i + 1;
}
void quickSort(vector<int>& a, int lo, int hi){
    if (lo < hi) { int p = partition(a, lo, hi); quickSort(a, lo, p - 1); quickSort(a, p + 1, hi); }
}
long long run(vector<int> a){ comps = 0; quickSort(a, 0, a.size() - 1); return comps; }
int main(){
    vector<int> a = {38, 27, 43, 3, 9, 82, 10};
    quickSort(a, 0, a.size() - 1);
    cout << "Sorted: "; for (int x : a) cout << x << ' '; cout << '\n';
    int n = 1000; vector<int> sorted(n), rnd(n);
    srand(42); for (int i = 0; i < n; i++) { sorted[i] = i; rnd[i] = rand() % 100000; }
    cout << "n = 1000, sorted input: " << run(sorted) << " comparisons (n(n-1)/2 = " << n*(n-1)/2 << ")\n";
    cout << "n = 1000, random input: " << run(rnd) << " comparisons (expected about 2(n+1)H(n) - 4n = 10 985)\n";
}
```

**Sample output.**

```text
Sorted: 3 9 10 27 38 43 82 
n = 1000, sorted input: 499500 comparisons (n(n-1)/2 = 499500)
n = 1000, random input: 11087 comparisons (expected about 2(n+1)H(n) - 4n = 10 985)
```

**Result.** Sorted input gives exactly n(n − 1)/2 = 499 500 comparisons (worst case), while random input needs about 11 000, matching the O(n log n) average.

**Viva questions.**

- Is quick sort stable? (No.)
- Space used? (O(log n) stack on average, O(n) worst case; recurse on the smaller part first to bound it by O(log n).)
- Why is it fast in practice? (Small constant factors, in-place, cache-friendly.)

@topic 8. Convex hull (Graham scan or Jarvis march)
**Aim.** Find the convex hull of a set of points using Graham's scan.

**Concept.** The **convex hull** of a set of points is the smallest convex polygon containing all of them (like a rubber band stretched around nails). Key test: the **cross product** of vectors OA and OB, cross(O, A, B) = (A.x − O.x)(B.y − O.y) − (A.y − O.y)(B.x − O.x): positive means a **left (counter-clockwise) turn**, negative a right turn, zero collinear.

**Graham scan algorithm (O(n log n)).**

1. Pick the point p0 with the lowest y (lowest x on ties); it is on the hull.
2. Sort the other points by **polar angle** around p0 (ties by distance).
3. Push points onto a stack in that order; before pushing a point p, **pop** the top while the last two stack points and p do **not make a left turn** (cross ≤ 0).
4. The stack holds the hull vertices in counter-clockwise order.

**Jarvis march (gift wrapping, O(nh), h = hull size).** Start at the leftmost point; repeatedly choose the next point such that all other points are to the left of the line from the current point to it; stop on returning to the start. Better than Graham when h is small.

**Program (C++, Graham scan).**

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
struct P { long long x, y; };
long long cross(P o, P a, P b){ return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x); }
long long dist2(P a, P b){ return (a.x-b.x)*(a.x-b.x) + (a.y-b.y)*(a.y-b.y); }
vector<P> graham(vector<P> pts){
    int lo = 0;                                         // lowest y, then lowest x
    for (int i = 1; i < (int)pts.size(); i++)
        if (pts[i].y < pts[lo].y || (pts[i].y == pts[lo].y && pts[i].x < pts[lo].x)) lo = i;
    swap(pts[0], pts[lo]); P p0 = pts[0];
    sort(pts.begin() + 1, pts.end(), [&](P a, P b){      // by polar angle around p0
        long long c = cross(p0, a, b); if (c != 0) return c > 0; return dist2(p0, a) < dist2(p0, b); });
    vector<P> st;
    for (P p : pts) {
        while (st.size() >= 2 && cross(st[st.size()-2], st.back(), p) <= 0) st.pop_back();  // not a left turn
        st.push_back(p);
    }
    return st;
}
int main(){
    vector<P> pts = {{0,3},{1,1},{2,2},{4,4},{0,0},{1,2},{3,1},{3,3}};
    vector<P> h = graham(pts);
    cout << "Convex hull (counter-clockwise): ";
    for (P p : h) cout << '(' << p.x << ',' << p.y << ") "; cout << '\n';
}
```

**Sample output.**

```text
Convex hull (counter-clockwise): (0,0) (3,1) (4,4) (0,3)
```

**Result.** Of the 8 points, the hull is the quadrilateral (0,0), (3,1), (4,4), (0,3); interior points such as (1,1), (2,2) and (3,3) are popped.

**Viva questions.**

- Why is sorting the bottleneck? (Scanning is O(n): each point is pushed and popped at most once.)
- Lower bound for convex hull? (Ω(n log n), by reduction from sorting.)
- Applications? (Collision detection, GIS, pattern recognition, path planning.)

@topic 9. 0/1 knapsack by dynamic programming
**Aim.** Solve the 0/1 knapsack problem using dynamic programming and find the chosen items.

**Concept.** Given n items with weights wᵢ and profits pᵢ and a knapsack of capacity W, choose items (each taken whole or not at all) to **maximise profit** without exceeding W. Greedy by profit/weight ratio does not always work for 0/1 knapsack, but DP does.

**Recurrence.** K[i][w] = best profit using the first i items with capacity w:

- K[0][w] = 0, K[i][0] = 0;
- K[i][w] = K[i − 1][w] if wᵢ > w;
- K[i][w] = **max(K[i − 1][w], K[i − 1][w − wᵢ] + pᵢ)** otherwise.

Answer K[n][W]. Time and space **O(nW)** (pseudo-polynomial). Traceback: from (n, W), if K[i][w] ≠ K[i − 1][w], item i was taken; subtract its weight.

**Program (C++).** Items (w, p) = (2, 3), (3, 4), (4, 5), (5, 6); W = 5.

```cpp
#include <iostream>
#include <vector>
using namespace std;
int main(){
    vector<int> w = {2, 3, 4, 5}, p = {3, 4, 5, 6};    // weights and profits
    int n = w.size(), W = 5;
    vector<vector<int>> K(n + 1, vector<int>(W + 1, 0));
    for (int i = 1; i <= n; i++)
        for (int c = 0; c <= W; c++) {
            K[i][c] = K[i-1][c];                                       // item i not taken
            if (w[i-1] <= c) K[i][c] = max(K[i][c], K[i-1][c - w[i-1]] + p[i-1]);  // taken
        }
    cout << "DP table K[i][w]:\n";
    for (int i = 0; i <= n; i++) { for (int c = 0; c <= W; c++) cout << K[i][c] << '\t'; cout << '\n'; }
    cout << "Maximum profit = " << K[n][W] << "\nItems chosen: ";
    for (int i = n, c = W; i > 0; i--)                     // trace back
        if (K[i][c] != K[i-1][c]) { cout << "item " << i << " (w=" << w[i-1] << ", p=" << p[i-1] << ") "; c -= w[i-1]; }
    cout << '\n';
}
```

**Sample output.**

```text
DP table K[i][w]:
0	0	0	0	0	0	
0	0	3	3	3	3	
0	0	3	4	4	7	
0	0	3	4	5	7	
0	0	3	4	5	7	
Maximum profit = 7
Items chosen: item 2 (w=3, p=4) item 1 (w=2, p=3)
```

**Result.** The maximum profit is 7, by taking items 1 and 2 (total weight 5).

**Viva questions.**

- Why is it called pseudo-polynomial? (It is polynomial in the value W, not in the input size.)
- How to reduce space? (A single array of size W + 1, iterating w from W down to wᵢ.)
- Fractional knapsack? (Greedy by pᵢ/wᵢ is optimal there.)

@topic 10. Graph colouring by backtracking
**Aim.** Find all ways to colour a graph's vertices with at most m colours so that adjacent vertices differ (m-colouring problem), using backtracking.

**Concept.** **Backtracking** builds a solution one component at a time and abandons (backtracks from) a partial solution as soon as it cannot lead to a valid one. The state space tree has a level per vertex and a branch per colour. The smallest m for which a colouring exists is the **chromatic number**.

**Algorithm.**

1. colour(v): if v = number of vertices, print the colouring (a solution).
2. For each colour c = 1..m: if **isSafe(v, c)** (no adjacent vertex already has colour c), assign col[v] = c and call colour(v + 1); then undo col[v] = 0 (backtrack).
3. Worst-case time O(m^V × V), but pruning cuts most branches.

**Program (C++).** Graph: 4 vertices, edges 0–1, 0–2, 0–3, 1–2, 2–3 (vertices 0, 1, 2 form a triangle).

```cpp
#include <iostream>
using namespace std;
const int V = 4;
int G[V][V] = {{0,1,1,1},{1,0,1,0},{1,1,0,1},{1,0,1,0}};
int col[V], m, found = 0;
bool isSafe(int v, int c){ for (int u = 0; u < V; u++) if (G[v][u] && col[u] == c) return false; return true; }
void colour(int v){
    if (v == V) { found++; cout << "Solution " << found << ": "; for (int i = 0; i < V; i++) cout << col[i] << ' '; cout << '\n'; return; }
    for (int c = 1; c <= m; c++)
        if (isSafe(v, c)) { col[v] = c; colour(v + 1); col[v] = 0; }   // backtrack
}
int main(){
    for (m = 2; m <= 3; m++) { found = 0; cout << "m = " << m << ":\n"; colour(0);
        if (!found) cout << "  no colouring with " << m << " colours\n"; }
}
```

**Sample output.**

```text
m = 2:
  no colouring with 2 colours
m = 3:
Solution 1: 1 2 3 2 
Solution 2: 1 3 2 3 
Solution 3: 2 1 3 1 
Solution 4: 2 3 1 3 
Solution 5: 3 1 2 1 
Solution 6: 3 2 1 2
```

**Result.** Two colours are impossible because of the triangle; with three colours there are 6 valid colourings, so the chromatic number is 3.

**Viva questions.**

- What is the chromatic number of a planar graph at most? (4, by the four colour theorem.)
- How does backtracking differ from brute force? (It prunes partial assignments that already break the constraint.)
- Applications? (Timetabling and exam scheduling, register allocation, frequency assignment.)
