<div class="pb"></div>

# 4. Parallel Computing Architecture (45125C04)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 12-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: design fundamentals, ISA, pipelining · CO2: ILP and dynamic scheduling</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. List the different types of pipeline hazards. <span class="m">2 Marks</span>

1. **Structural** - two instructions need the same hardware in one cycle.
2. **Data** - an instruction needs a result not yet produced: RAW, WAR, WAW.
3. **Control** - branches change the PC, so the next instruction is unknown.

### Q2. State Amdahl's Law and write its speedup formula. <span class="m">2 Marks</span>

The gain from a faster mode is **limited by the fraction of time it can be used**.
**Speedup = 1 / [(1 − F) + F/S]**. E.g. F = 0.4, S = 10 → 1.56.

### Q3. Define dynamic scheduling. Mention one advantage. <span class="m">2 Marks</span>

**Dynamic scheduling:** hardware reorders instruction execution at run time to cut stalls (in-order issue, out-of-order execution), e.g. Tomasulo.
**Advantage:** independent instructions keep running during cache misses and unknown dependences.

### Q4. Define branch prediction. Name one dynamic scheme. <span class="m">2 Marks</span>

**Branch prediction:** guessing a branch's outcome and target before it is resolved so fetching continues; wrong guesses are flushed.
**Dynamic scheme:** 2-bit saturating counter branch history table.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the quantitative principles of computer design. <span class="m">6 Marks</span>

1. **Use parallelism** - at system level (many processors), processor level (pipelining, multiple issue) and circuit level (carry-lookahead).
2. **Principle of locality** - temporal (reuse soon) and spatial (nearby addresses); 90% of time in 10% of code; basis of caches.
3. **Make the common case fast.**
4. **Amdahl's law:** Speedup = 1 / [(1 − F) + F/S]. Web server 40% compute, CPU 10× faster → 1.56.
5. **CPU time = IC × CPI × clock cycle time**; CPI = Σ (ICᵢ/IC) × CPIᵢ.
   *Example:* 25% FP with CPI 4, others 1.33 → CPI 2.0; FP CPI cut to 2.5 → CPI 1.625 → speedup 1.23.

### Q5 (B). Explain how computer performance is measured and reported using benchmarks. <span class="m">6 Marks</span>

**Measures:** execution time (latency) and throughput. "X is n times faster than Y" means Time<sub>Y</sub>/Time<sub>X</sub> = n. Real program time is the only reliable measure; MIPS can mislead.

**Benchmarks (best to worst):** real applications → scripted applications → kernels (Linpack) → toy and synthetic programs (Dhrystone).

**Suites:** SPEC CPU (SPECint, SPECfp), SPECpower, TPC-C, EEMBC, MLPerf.

**Reporting:** must be reproducible (hardware, OS, compiler flags). Summaries: arithmetic or weighted mean of times; **SPECRatio** = reference time / measured time, combined by the **geometric mean** (independent of the reference machine). E.g. ratios 2 and 8 → √16 = **4**.

### Q6 (A). Explain the classification of Instruction Set Architectures (ISA) with suitable examples. <span class="m">6 Marks</span>

Classified by where operands are held. Code for C = A + B:

1. **Stack:** PUSH A; PUSH B; ADD; POP C - JVM, B5500.
2. **Accumulator:** LOAD A; ADD B; STORE C - 8085, PDP-8.
3. **General-purpose registers:**
   - **Register-memory:** LOAD R1, A; ADD R3, R1, B; STORE R3, C - x86, IBM 360.
   - **Load-store:** LOAD R1, A; LOAD R2, B; ADD R3, R1, R2; STORE R3, C - MIPS, ARM, RISC-V.
   - **Memory-memory:** ADD C, A, B - VAX.

```dot
rankdir=TB; node[shape=record]; {rank=same; s;a;r;l}
s[label="{Stack|TOS (top of stack)|…|memory}"]; a[label="{Accumulator|ACC|memory}"]; r[label="{Register-memory|R1 … Rn|memory operands\nallowed}"]; l[label="{Load-store|R1 … Rn|memory only\nvia LD / ST}"];
```

Modern ISAs are **load-store**: registers are fast, easy for compilers and suit pipelining.

### Q6 (B). Compare Stack, Accumulator and GPR architectures. <span class="m">6 Marks</span>

| Stack | Accumulator | Register-memory | Load-store |
|---|---|---|---|
| PUSH A | LOAD A | LOAD R1, A | LOAD R1, A |
| PUSH B | ADD B | ADD R3, R1, B | LOAD R2, B |
| ADD | STORE C | STORE R3, C | ADD R3, R1, R2 |
| POP C | | | STORE R3, C |

| Basis | Stack | Accumulator | GPR |
|---|---|---|---|
| Operands | top of stack | ACC + memory | explicit registers |
| Instruction size | shortest | short | longer |
| Memory traffic | high | high | **low** |
| Compiler optimisation | hard | hard | best |
| Pipelining | poor | poor | **good** |
| Examples | JVM | 8085 | x86, MIPS, ARM |

GPR (load-store) wins because registers cut memory traffic and allow parallel execution.

### Q7 (A). Explain multiple issue processors (Superscalar and VLIW) and their working. <span class="m">6 Marks</span>

**Goal:** CPI < 1 by issuing several instructions per cycle.

**Superscalar:** hardware issues a **variable number** of instructions each cycle; static (in-order) or dynamic (out-of-order with renaming, reservation stations, ROB). Flow: fetch several → decode/rename → dispatch → execute on many units → commit in order.

**VLIW:** the **compiler** packs independent operations into one long word; hardware issues it without checks.

```stack
# One VLIW instruction word (empty slots hold NOPs)
Memory op 1 | Memory op 2 | FP op 1 | FP op 2 | Integer / branch
```

| Basis | Superscalar | VLIW |
|---|---|---|
| Scheduling | hardware | compiler |
| Width | variable | fixed |
| Hardware | complex | simple |
| Code size | normal | larger |
| Compatibility | good | poor |
| Examples | Intel Core, ARM | TI C6x, Itanium |

### Q7 (B). Explain the limitations of Instruction Level Parallelism (ILP). <span class="m">6 Marks</span>

Even an **ideal processor** (unlimited renaming, perfect prediction and alias analysis, unlimited issue) finds limited ILP; real limits are:

1. **Window size and issue width** - checking cost grows as n²; realistic IPC 4–10.
2. **Branch mispredictions** flush work.
3. **Finite rename registers** bring back WAR/WAW.
4. **Memory aliasing** - loads cannot pass unknown stores.
5. **True dependence chains** cannot be removed.
6. **Memory latency** (memory wall).
7. **Power and complexity** (power wall).
8. Deeper pipelines raise misprediction cost.

So after about 2005 designers turned to **multicore, multithreading and SIMD/GPUs**.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain pipeline hazards and the techniques used to resolve them in detail. <span class="m">12 Marks</span>

Stages IF, ID, EX, MEM, WB overlap; hazards cause stalls. Speedup = depth / (1 + stalls per instruction).

**1. Structural hazards** - e.g. one memory for instructions and data:

| Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| LOAD | IF | ID | EX | **MEM** | WB | | | |
| I+1 | | IF | ID | EX | MEM | WB | | |
| I+2 | | | IF | ID | EX | MEM | WB | |
| I+3 | | | | **stall** | IF | ID | EX | MEM |

*Structural hazard: with one memory port, I+3's fetch (IF) clashes with LOAD's MEM in cycle 4, so I+3 waits one cycle.*

Fixes: separate instruction and data caches, split-cycle register file, more or pipelined units.

**2. Data hazards** - RAW (true), WAR and WAW (names).

- **Forwarding:** feed results from EX/MEM or MEM/WB straight to the ALU.

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| ADD R1, R2, R3 | IF | ID | **EX** → | MEM | WB | |
| SUB R4, R1, R5 | | IF | ID | **EX** (R1 forwarded) | MEM | WB |

*Forwarding: ADD's ALU result goes from the EX/MEM register straight into SUB's EX stage, with no stall.*

- **Stall (interlock)** for load-use:

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| LD R1, 0(R2) | IF | ID | EX | **MEM** → | WB | | |
| DSUB R4, R1, R5 | | IF | ID | **stall** | EX | MEM | WB |

*Load-use hazard: the loaded value is ready only after MEM, so one stall is needed even with forwarding.*

- **Compiler scheduling** fills the delay slot.
- **Register renaming** removes WAR/WAW.
- **Dynamic scheduling** (scoreboard, Tomasulo).

**3. Control hazards:**

1. Freeze the pipeline until the branch resolves.
2. Resolve the branch in ID (1-cycle penalty).
3. Predict not taken / taken.
4. **Delayed branch** - compiler fills the delay slot.
5. **Dynamic prediction** - 2-bit BHT, correlating predictors, BTB.
6. **Speculation** with in-order commit.

**Example:** 30% loads, 20% of them with a dependent next instruction, 15% branches with 1-cycle penalty → CPI = 1 + 0.06 + 0.15 = **1.21**.

| Hazard | Solutions |
|---|---|
| Structural | duplicate or split resources |
| RAW | forwarding, stall, scheduling |
| WAR/WAW | renaming |
| Control | early resolution, prediction, delayed branch, speculation |

### Q8 (B). Describe the implementation of the basic five-stage pipeline and explain how multicycle (floating-point) operations are handled in the pipeline. <span class="m">12 Marks</span>

**A. Five-stage pipeline:**

```dot
rankdir=LR; node[shape=box]; pc[label="PC",shape=circle];
IF[label="IF\nI-cache"];ID[label="ID\nregister read"];EX[label="EX\nALU"];MEM[label="MEM\nD-cache"];WB[label="WB\nregister write"];
r1[label="IF/ID",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];r2[label="ID/EX",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];r3[label="EX/MEM",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];r4[label="MEM/WB",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];
pc->IF->r1->ID->r2->EX->r3->MEM->r4->WB;
```

1. **IF:** IR ← Mem[PC]; NPC ← PC + 4.
2. **ID:** read registers, sign-extend immediate, resolve branches.
3. **EX:** ALU operation or address = A + Imm.
4. **MEM:** load or store.
5. **WB:** write the result to the register file.

Pipeline registers carry data and control between stages; a **hazard detection unit** stalls load-use cases and a **forwarding unit** picks ALU inputs. Ideal CPI = 1.

**B. Multicycle FP operations** - EX is replaced by several units:

| Unit | Latency | Initiation interval |
|---|---|---|
| Integer ALU | 0 | 1 |
| FP add (A1–A4) | 3 | 1 |
| Multiply (M1–M7) | 6 | 1 |
| Divide (unpipelined) | 24 | 25 |
| Load | 1 | 1 |

```dot
rankdir=LR; IF->ID; ID->EX[label=""]; ID->M[label=""]; ID->A; ID->D;
EX[label="EX (integer, 1 cycle)"];M[label="M1 … M7 (FP multiply)"];A[label="A1 … A4 (FP add)"];D[label="DIV (24 cycles, not pipelined)",fillcolor="#fff5f5",color="#c53030"];
{EX;M;A;D}->MEM->WB;
```

**Problems and solutions:**

1. **Divider busy** → structural stall in ID.
2. **Several writes in one cycle** → reserve the WB port with a shift register; stall at issue.
3. **Longer RAW stalls** → forwarding and scheduling.
4. **WAW** (short op finishing before a long one to the same register) → stall the later one or cancel the earlier write.
5. **Imprecise exceptions** from out-of-order completion → history/future file, **reorder buffer**, or issue only when safe.

Checks in ID: unit and WB port free, no RAW, no WAW.

### Q9 (A). Explain Tomasulo's algorithm for dynamic scheduling. <span class="m">12 Marks</span>

Designed for the IBM 360/91: **out-of-order execution**, RAW handled by waiting for operands, WAR/WAW removed by **register renaming**.

```dot
rankdir=TB; iq[label="Instruction queue (in-order issue)"];
lb[label="Load buffers"];ra[label="Reservation stations\nFP add (Add1–3)"];rm[label="Reservation stations\nFP mult (Mult1–2)"];sb[label="Store buffers"];
fa[label="FP adders",shape=invhouse,fillcolor="#fefcbf",color="#b7791f"];fm[label="FP multipliers",shape=invhouse,fillcolor="#fefcbf",color="#b7791f"];
cdb[label="Common Data Bus (CDB)",shape=box,style=filled,fillcolor="#2b6cb0",fontcolor=white,width=6];
rf[label="FP registers (with Qi tags)",fillcolor="#e6fffa",color="#2c7a7b"];mem[label="Memory",shape=cylinder];
iq->{lb;ra;rm;sb}; rf->{ra;rm;sb}[style=dashed]; ra->fa; rm->fm; {fa;fm}->cdb; mem->lb; lb->cdb; sb->mem; cdb->{rf}[penwidth=2]; cdb->{ra;rm;sb}[style=dotted,color="#2b6cb0"];
```

**Reservation station fields:** Op, **Vj, Vk** (values), **Qj, Qk** (producer tags, 0 = ready), A (address), Busy. **Register status Qi:** station that will write the register.

**Steps:**

1. **Issue:** if a station is free, send the instruction; copy ready values to Vj/Vk or producer tags to Qj/Qk; set the destination's Qi to this station (renaming).
2. **Execute:** when Qj = Qk = 0, run (RAW resolved here).
3. **Write result:** broadcast value and tag on the CDB; all waiting stations and registers take it.

**Example:**

```
L.D   F6, 32(R2)
L.D   F2, 44(R3)
MUL.D F0, F2, F4
SUB.D F8, F2, F6
DIV.D F10, F0, F6
ADD.D F6, F8, F2
```

| Station | Op | Vj | Vk | Qj |
|---|---|---|---|---|
| Add2 | ADD | M(A2)−M(A1) | M(A2) | - |
| Mult1 | MUL | M(A2) | Regs[F4] | - |
| Mult2 | DIV | | M(A1) | Mult1 |

- **WAR on F6:** DIV copied old F6 at issue, so ADD can write F6 first.
- **RAW:** DIV waits for Mult1 on the CDB.

**Pros:** distributed hazard detection, no WAR/WAW stalls, hides latency. **Cons:** complex, one CDB, imprecise exceptions (fixed by a **reorder buffer**).

### Q9 (B). Discuss hardware-based speculation and dynamic branch prediction techniques with suitable examples. <span class="m">12 Marks</span>

**A. Dynamic branch prediction:**

1. **1-bit BHT** - remembers the last outcome; a loop branch mispredicts twice per loop.
2. **2-bit counter** - changes prediction only after two misses.

```dot
rankdir=LR; node[shape=circle,width=1,fixedsize=true,fontsize=11];
s11[label="11\nstrong T",fillcolor="#c6f6d5",color="#2f855a"];s10[label="10\nweak T",fillcolor="#c6f6d5",color="#2f855a"];s01[label="01\nweak NT",fillcolor="#fed7d7",color="#c53030"];s00[label="00\nstrong NT",fillcolor="#fed7d7",color="#c53030"];
s11->s11[label="T"]; s11->s10[label="NT"]; s10->s11[label="T"]; s10->s01[label="NT"]; s01->s10[label="T"]; s01->s00[label="NT"]; s00->s01[label="T"]; s00->s00[label="NT"];
```
*Green states predict taken, red states predict not taken. Two wrong guesses in a row are needed to change the prediction.*

   A 10-iteration loop mispredicts once. Accuracy 82–99%.
3. **Correlating (m, n) predictors** - the last m branch outcomes select an n-bit counter; catches `if (aa==2)…; if (bb==2)…; if (aa!=bb)…`. gshare XORs history with PC.
4. **Tournament predictors** - a selector chooses between global and local predictors (Alpha 21264).
5. **Branch target buffer** - PC → target, so the target is fetched next cycle; **return address stack** for returns.

**B. Hardware speculation:** execute instructions along the predicted path and undo if wrong, using dynamic scheduling plus a **reorder buffer (ROB)** that holds finished, uncommitted results.

```dot
rankdir=LR; q[label="Instruction\nqueue"];rs[label="Reservation\nstations"];fu[label="Functional\nunits",fillcolor="#fefcbf",color="#b7791f"];cdb[label="CDB"];rob[label="Reorder buffer\n(in order, head = commit)",fillcolor="#e6fffa",color="#2c7a7b"];rm[label="Registers /\nmemory",shape=cylinder];
q->rs->fu->cdb->rob->rm[label=""]; cdb->rs[style=dashed];
```

**Steps:** issue (needs a station and a ROB slot) → execute → write result → **commit** at the ROB head. A mispredicted branch at commit **flushes** the ROB; exceptions are taken at commit, so they are **precise**.

**Example:**

```
Loop: L.D    F0, 0(R1)
      MUL.D  F4, F0, F2
      S.D    F4, 0(R1)
      DADDIU R1, R1, #-8
      BNE    R1, R2, Loop
```

The next iteration's L.D and MUL.D run before BNE resolves; if the guess was wrong, their ROB entries are discarded.

**Benefits:** more ILP across branches, precise exceptions, speculative loads. **Costs:** complexity and wasted power on wrong paths.
