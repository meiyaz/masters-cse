<div class="cover">

# M.E. Computer Science & Engineering - Semester I

### Checked & Corrected Solutions: CAT-I, CAT-II and Assignment Papers

<p>Computer Networks and Management (45125C02) · Data Structures and Algorithms (45125C03) · IoT Architecture (45125C09) · Parallel Computing Architecture (45125C04) · Object-Oriented Software Engineering (45125C01) · Operations Research</p>

<p class="small">Every paper starts on a new page. Each question carries a mark badge: <span class="m">2 Marks</span> <span class="m">6 Marks</span> <span class="m">12 Marks</span> <span class="m a">Assignment</span>. Answer length follows the marks: 2-mark = definition + key points; 6-mark = explanation + diagram/table (about 1.5 pages handwritten); 12-mark = full essay with diagram, table and example (3 to 4 pages handwritten). Where an assignment question is the same as a CAT question, the assignment entry points to that answer and adds the extra points the assignment asks for.</p>

</div>

<div class="pb"></div>

## Checking Report - What Was Wrong in the Original Solutions PDF

The theory answers for CNM, DSA, IoT, PCA and OOSE were mostly **correct but too short**: many 6-mark and 12-mark questions got only 3–5 lines, and several questions were not answered at all. The **Operations Research numericals had real errors**. Summary:

| # | Paper / Question | Original answer | Correct answer |
|---|---|---|---|
| 1 | OR CAT-I 7A (VAM) | Cost = 115 (wrong allocation at step 3) | **Cost = 114** |
| 2 | OR CAT-I 7B & Assignment-1 Q6 | Treated as balanced (demand of D4 read as 200); cost 11,825 | Demand of D4 = **250** → total demand 950, supply 900 → **unbalanced**; add dummy origin (50). VAM cost = **11,425** |
| 3 | OR CAT-I 8B | Said RHS of 3rd constraint is 68 | RHS is **6** (same as Assignment-1 Q5). Max Z = 10 at (0, 4, 2) |
| 4 | OR CAT-I 9A | Labelled "Assignment-1 Q8"; initial VAM cost 116 | It is Assignment-1 **Q9**. Proper VAM gives **112** (already optimal) |
| 5 | OR CAT-I 9B | Invented data (supply 11, 13, 19), no solution | Real data: supply 4, 8, 9; demand 3, 3, 4, 5, 6. **NWCR = 153, LCM = 78, VAM = 68** |
| 6 | OR CAT-I 5A, 5B, 6A, 6B | Not answered | Solved in this file (6A: Max Z = 1 at (5, 2); 6B: **unbounded**) |
| 7 | OR Assignment-1 Q1, Q2, Q3, Q7, Q8, Q10 | Not answered | Solved in this file (Q8 is **unbalanced** - 195 vs 215) |
| 8 | OR Assignment-3 Q2 | Wrong matrix copied | Matrix [1 3 1; 0 −4 −3; 1 5 −1] → saddle point, **v = 1** |
| 9 | OR Assignment-3 Q3 | Not answered | v = **−1/13**, A = (6/13, 3/13, 4/13), B = (6/13, 4/13, 3/13) |
| 10 | OR Assignment-3 Q4 | Wrong matrix (2 rows × 5 cols) | Real matrix is 3×4 → saddle at (2, III), **v = 4** |
| 11 | OR Assignment-3 Q5 (oddments) | Strategies swapped, v = −71/45 | A = (20/45, 11/45, 14/45), B = (14/45, 11/45, 20/45), **v = −29/45** |
| 12 | OR Assignment-3 Q6 | Wrong job data and sequence 3-1-2-5-4 | Data M1 = 3, 8, 5, 7, 4; M2 = 4, 10, 6, 5, 8 → sequence **1-5-3-2-4**, T = 36 h (totals matched only by chance) |
| 13 | OR Assignment-3 Q7 | Sequence only, no time | T = **61 h**, idle M1 = 11 h, idle M2 = 2 h |
| 14 | OR CAT-II (almost all) & Assignment-2 Q1–Q8 | Not answered | CPM: 25 weeks (1-2-4-6), 31 days (1-2-4-5-6); PERT: 29 weeks, σ² = 5/3; P(T ≤ 27) ≈ **0.637**; DP LP Max Z = 42 |
| 15 | CNM CAT-II Q3 (IntServ components) | Listed "policy control" as a core component | Stallings: Background functions - reservation protocol, admission control, management agent, routing protocol; Forwarding functions - classifier & route selection, packet scheduler |
| 16 | DSA Assignment-III Q3, Q4, Q5 | Not answered (multistage graph, 0/1 knapsack, flow shop, 8-queens, graph colouring) | Added |
| 17 | PCA, IoT, OOSE several CAT 6/12-mark questions | Missing or one-line answers | Written in full below |

<div class="ok">All numerical answers in this file were re-checked by computer (linear-programming solver, exhaustive search for sequencing/assignment, and exact fractions for PERT/games).</div>
