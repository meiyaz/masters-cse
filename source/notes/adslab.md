@unit LIST OF EXPERIMENTS
@topic 1. Min heap: implementation and operations
- Array-based complete binary tree; parent i, children 2i + 1 and 2i + 2. Insert at end and sift up; delete-min: move last to root and sift down. O(log n). Test with insert, getMin, deleteMin, heap sort.

@topic 2. Deap (double-ended heap)
- Root empty, left min-heap, right max-heap; insert by comparing with the corresponding node (DSA CAT-I Q9 B). Support insert, deleteMin, deleteMax.

@topic 3. Leftist heap and merge
- Node with key, left, right, npl; recursive merge on right paths, swap children if npl(left) < npl(right); insert = merge with one node; deleteMin = merge(left, right).

@topic 4. AVL tree with rotations
- Store height per node; after insert/delete update heights and apply LL, RR, LR, RL rotations; print in-order and level order to verify balance.

@topic 5. B-tree construction and search
- Order m node with keys[] and children[]; insert with split of a full node (median up); search descends by comparing keys; print level by level.

@topic 6. Trie for string storage and search
- Node with children[26] and isEnd flag; insert, search, startsWith(prefix); O(length of word).

@topic 7. Quick sort
- Lomuto or Hoare partition; recursive sort; count comparisons for sorted vs random input to show worst vs average case.

@topic 8. Convex hull (Graham scan or Jarvis march)
- Graham: pick lowest point, sort others by polar angle, scan with a stack removing non-left turns (cross product ≤ 0); O(n log n). Jarvis: gift wrapping, O(nh).

@topic 9. 0/1 knapsack by dynamic programming
- Table K[i][w] = max(K[i−1][w], K[i−1][w − wᵢ] + pᵢ); trace back chosen items; O(nW).

@topic 10. Graph colouring by backtracking
- Adjacency matrix, colours 1..m; isSafe(v, c) checks neighbours; recursive assign; print all colourings or report failure.
