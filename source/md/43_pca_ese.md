<div class="pb"></div>

## PCA - Semester Exam Question Paper - Max. Marks 100

<div class="paper">M.E. Degree Examinations, Jan 2026 · 45125C04 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. List any two quantitative principles of computer design <span class="m">2 Marks</span>

1. **Make the common case fast** (with Amdahl's law: Speedup = 1/[(1 − F) + F/S]).
2. **Principle of locality** - temporal and spatial (basis of caches).

(Also: take advantage of parallelism; processor performance equation CPU time = IC × CPI × T.)

### Q2. What is the need for dynamic scheduling in processors? <span class="m">2 Marks</span>

In-order pipelines stall the whole pipeline when one instruction waits (cache miss, long FP operation). **Dynamic scheduling** lets later **independent** instructions execute meanwhile, handles dependences unknown at compile time, and runs the same code well on different pipelines.

### Q3. Write any two advantages of VLIW. <span class="m">2 Marks</span>

1. **Simple hardware** - no dynamic dependence checking or issue logic; the compiler schedules.
2. **Wide issue at low power and cost** - many operations per cycle (good for DSPs, media).

### Q4. How does SMT allow execution of multiple threads? <span class="m">2 Marks</span>

An SMT core keeps **several thread contexts** (PC, registers) and, using register renaming and dynamic scheduling, **issues instructions from different threads in the same cycle** to its shared functional units, filling slots one thread would leave empty.

### Q5. Why is DRAM slower than SRAM? <span class="m">2 Marks</span>

DRAM stores a bit as charge on a **capacitor** (1 transistor): reading is destructive and needs sensing, rewriting, row/column address multiplexing and periodic **refresh**. SRAM uses a **6-transistor latch** that drives the bit line directly, with no refresh.

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Describe in detail about the various design issues of instruction set architecture. <span class="m">6 Marks</span>

1. **Class of ISA** - stack, accumulator, register-memory or **load-store** (modern choice).
2. **Memory addressing** - byte addressing, **alignment**, little/big endian.
3. **Addressing modes** - register, immediate, displacement (most used), register indirect, indexed, absolute, auto-increment, scaled.
4. **Type and size of operands** - byte, half word, word, double word; IEEE 754 single/double; vectors.
5. **Operations** - ALU, data transfer, control, system, floating point, SIMD; simple ones (load, add, branch, store) dominate.
6. **Control flow** - conditional branches, jumps, call/return; PC-relative addressing; condition codes vs compare-and-branch.
7. **Encoding** - fixed length (MIPS, RISC-V: easy decode and pipelining), variable (x86: compact), hybrid (ARM Thumb).
8. **Number of registers and compiler support** - enough registers, regular (orthogonal) instructions.

### Q6 (B). Define data hazards? Explain the different categories of data hazards with examples. <span class="m">6 Marks</span>

A **data hazard** occurs when an instruction depends on the result of an earlier instruction still in the pipeline, so overlapping them could read or write data in the wrong order.

**1. RAW (read after write)** - true dependence; j reads before i writes.

```
ADD R1, R2, R3
SUB R4, R1, R5    ; needs new R1
```

Fix: forwarding; stall for load-use; scheduling.

**2. WAR (write after read)** - antidependence; j writes before i reads.

```
DIV.D F0, F2, F4
ADD.D F6, F0, F8   ; reads F8
SUB.D F8, F10, F14 ; writes F8 - must not finish before ADD.D reads it
```

Occurs with out-of-order execution. Fix: register renaming.

**3. WAW (write after write)** - output dependence; j writes before i.

```
MUL.D F2, F4, F6   ; long latency
ADD.D F2, F8, F10  ; short - could finish first
```

Fix: renaming or stalling.

(**RAR** is not a hazard.) In the simple 5-stage in-order pipeline only RAW occurs.

### Q7 (A). Explain in detail about the need and advantages of dynamic scheduling. <span class="m">6 Marks</span>

**Need:**

- In-order issue: one stalled instruction blocks all later ones, even independent ones.
- Some dependences (memory addresses) are known only at run time.
- Cache miss latency is unpredictable.

```
DIV.D F0, F2, F4    ; long
ADD.D F10, F0, F8   ; waits for F0
SUB.D F12, F8, F14  ; independent - should not wait
```

**Dynamic scheduling** splits ID into **issue** (in order, check structural hazards) and **read operands** (wait for data), allowing **out-of-order execution and completion**. Methods: **scoreboarding** (CDC 6600) and **Tomasulo's algorithm** (renaming with reservation stations).

**Advantages:**

1. Hides stalls from cache misses and long operations.
2. Handles dependences not known at compile time (memory aliasing).
3. Code compiled for one pipeline runs well on another (less dependence on the compiler).
4. Removes WAR/WAW stalls with renaming (Tomasulo).
5. Basis for hardware speculation (with a reorder buffer).

**Cost:** complex hardware; imprecise exceptions unless a ROB is used.

### Q7 (B). What are the limitations of ILP? Discuss in detail. <span class="m">6 Marks</span>

<div class="ref">Write <b>CAT-I Q7 (B)</b>.</div>

### Q8 (A). Draw the VLIW architecture and explain its characteristics. <span class="m">6 Marks</span>

```dot
rankdir=TB; im[label="Instruction memory",shape=cylinder];
w[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="0" cellpadding="8"><tr><td port="a" bgcolor="#e8f4fd">Mem op 1</td><td port="b" bgcolor="#e8f4fd">Mem op 2</td><td port="c" bgcolor="#e6fffa">FP op 1</td><td port="d" bgcolor="#e6fffa">FP op 2</td><td port="e" bgcolor="#fefcbf">Int / branch</td></tr></table>>];
u1[label="LD / ST"];u2[label="LD / ST"];u3[label="FP add"];u4[label="FP mul"];u5[label="ALU / BR"];
rf[label="Large multi-ported register file",fillcolor="#edf2f7",color="#4a5568",width=5];
im->w[label=" one long instruction word per cycle"]; w:a->u1; w:b->u2; w:c->u3; w:d->u4; w:e->u5; {u1;u2;u3;u4;u5}->rf[dir=both];
```

**Characteristics:**

1. One instruction = several **independent operations**, one per functional unit slot.
2. **Static scheduling by the compiler** (loop unrolling, software pipelining, trace scheduling).
3. **No dynamic hazard checking** - hardware issues the whole word.
4. Empty slots are filled with **NOPs** → code size grows.
5. Large register file with many ports.
6. Often **lock-step**: a stall in one unit stalls all.
7. **Binary compatibility problem** - code tied to slot count and latencies.
8. *Example:* 7 unrolled iterations of x[i] = x[i] + s in 9 cycles (1.29 cycles per element). Used in DSPs (TI C6x) and Itanium (EPIC).

### Q8 (B). Give details about the compiler and hardware interaction in ILP exploitation. <span class="m">6 Marks</span>

Compiler and hardware share the work: the compiler sees the **whole program**, hardware sees **run-time behaviour**.

| Compiler does | Hardware does |
|---|---|
| instruction scheduling, loop unrolling | dynamic scheduling (Tomasulo) |
| register allocation and renaming at compile time | register renaming at run time |
| static branch prediction, profile hints | dynamic branch prediction, BTB |
| software pipelining, trace scheduling | out-of-order execution across branches |
| if-conversion with **predicated instructions** | executes/annuls predicated instructions |
| speculative loads with **check** instructions | poison bits, ALAT, deferred exceptions |
| dependence analysis (GCD test) | memory disambiguation at run time |

**Interaction examples:**

- Compiler marks a load as speculative and moves it above a branch; hardware defers any fault until the check instruction.
- Compiler uses conditional moves to remove branches; hardware avoids misprediction penalties.
- Compiler schedules for typical latencies; out-of-order hardware hides the unpredictable ones (cache misses).

**Result:** more ILP than either alone; VLIW/EPIC lean on the compiler, superscalar on the hardware.

### Q9 (A). Enlighten in detail about the CMP architecture and its characteristics. <span class="m">6 Marks</span>

**CMP (chip multiprocessor / multicore):** several complete processor cores on one chip.

```dot
rankdir=TB; node[shape=record];
c0[label="{Core 0|L1 I / D|L2}"];c1[label="{Core 1|L1 I / D|L2}"];c2[label="{Core 2|L1 I / D|L2}"];c3[label="{Core 3|L1 I / D|L2}"];
r[label="Ring / mesh interconnect",shape=box,style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];l3[label="Shared L3 cache",shape=box,fillcolor="#e6fffa",color="#2c7a7b",width=4];
mc[label="Memory controllers",shape=box];io[label="I/O links",shape=box];
{c0;c1;c2;c3}->r[dir=both]; r->l3[dir=both]; l3->{mc;io}[dir=both];
```

**Characteristics:**

1. **Thread-level parallelism** - each core runs its own thread; throughput scales with cores.
2. Private L1 (and often L2), **shared last-level cache**; on-chip **cache coherence** (snooping or directory).
3. **Fast on-chip communication** between cores.
4. Better **performance per watt** than one very wide core (answer to the power wall).
5. Simpler design reuse - copy the core.
6. Can be **homogeneous** or **heterogeneous** (big.LITTLE).
7. Often combined with SMT in each core.
8. **Limits:** software must be parallel (Amdahl's law), memory bandwidth, shared-cache contention.

*Examples:* Intel Core i7, AMD Ryzen, Sun Niagara, Apple M-series.

### Q9 (B). What are the major design considerations in multithreaded processor design? Explain in detail. <span class="m">6 Marks</span>

<div class="ref">Write section 3 of <b>CAT-II Q8 (A)</b>.</div>

### Q10 (A). How can cache miss rate be reduced? Explain different techniques. <span class="m">6 Marks</span>

Misses: **compulsory, capacity, conflict** (+ coherence).

1. **Larger block size** - cuts compulsory misses (spatial locality); too large raises conflict misses and miss penalty.
2. **Larger cache** - cuts capacity misses; longer hit time, more cost and power.
3. **Higher associativity** - cuts conflict misses; 2:1 rule: direct-mapped size N ≈ 2-way size N/2; 8-way ≈ fully associative.
4. **Way prediction / pseudo-associative caches.**
5. **Compiler optimisations:**
   - **Loop interchange** - access arrays in memory order.
   - **Loop fusion** - reuse data while in cache.
   - **Blocking** - work on sub-matrices that fit in the cache.
   - **Merging arrays.**
6. **Hardware prefetching** - fetch the next block on a miss; stream buffers.
7. **Compiler-controlled prefetch** instructions.
8. **Victim cache** - small buffer of recently evicted blocks (reduces conflict misses).

### Q10 (B). Why is DRAM commonly used as main memory while SRAM is used in cache? Explain. <span class="m">6 Marks</span>

| Basis | SRAM | DRAM |
|---|---|---|
| Cell | 6-transistor flip-flop | 1 transistor + capacitor |
| Refresh | not needed | needed every few ms |
| Speed | very fast (~1 ns) | slower (~50–100 ns) |
| Density | low (≈ 4–8× bigger cell) | high |
| Cost per bit | high | low |
| Power | higher static power per bit | refresh power, lower per bit |
| Addressing | full address at once | row (RAS) then column (CAS) |

**Why:**

- **Cache** must match the processor speed but is small (KB–MB), so the **fast but expensive and large-cell SRAM** is used, on the processor chip.
- **Main memory** must be large (GB) and cheap, so the **dense, cheap DRAM** is used; its slowness is hidden by the cache hierarchy (locality).
- DRAM performance is improved with SDRAM, **DDR**, banks and open rows; SRAM's speed keeps the average memory access time low.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). Explain in detail the quantitative principles of computer design and their impact on performance. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-I Q5 (A)</b>. Add the impacts below.</div>

| Principle | Impact on performance |
|---|---|
| Parallelism | pipelining gives up to k× throughput; multiple issue, multicore and SIMD multiply it further; RAID and server clusters scale throughput |
| Locality | caches with 95%+ hit rates make memory look nearly as fast as SRAM; TLBs and branch predictors rely on it too |
| Common case fast | optimising frequent instructions (load, add, branch) gives most of the gain; rare cases can be slower |
| Amdahl's law | shows the limit: if 10% is serial, even infinite parallel speedup gives ≤ 10×; guides where to spend effort |
| Performance equation | trade-offs between IC (ISA, compiler), CPI (organisation) and clock (technology); e.g. RISC raises IC but cuts CPI and cycle time |

**Example:** a program spends 80% in a loop sped up 4× → speedup = 1/(0.2 + 0.8/4) = **2.5**; improving the other 20% 2× as well → 1/(0.1 + 0.2) = 3.33.

### Q11 (B). With suitable examples, explain multicycle operations in a pipeline processor. <span class="m">12 Marks</span>

<div class="ref">Write part B of <b>CAT-I Q8 (B)</b>. Add the examples below.</div>

**Example 1 - RAW stall with a long multiply:**

```
MUL.D F0, F4, F6   IF ID M1 M2 M3 M4 M5 M6 M7 MEM WB
ADD.D F2, F0, F8      IF ID st st st st st st A1 A2 A3 A4 MEM WB
```

ADD.D waits until the multiply result can be forwarded.

**Example 2 - WB port conflict:**

```
MUL.D F0, F4, F6  IF ID M1 M2 M3 M4 M5 M6 M7 MEM WB
...  (two integer instructions)
ADD.D F2, F4, F6           IF ID A1 A2 A3 A4 MEM WB   <- same WB cycle as MUL.D
L.D   F8, 0(R2)               IF ID EX  MEM WB         <- also same cycle
```

Three instructions want the register write port in one cycle → stall later ones in ID.

**Example 3 - WAW:** `ADD.D F2,…` issued after a `DIV.D F2,…` would write F2 first; the later instruction is stalled (or the earlier write cancelled).

### Q12 (A). Explain the role of hardware in dynamic branch prediction. Describe the techniques used. <span class="m">12 Marks</span>

<div class="ref">Write part A of <b>CAT-I Q9 (B)</b>. Add the role and extra techniques below.</div>

**Role of hardware:**

1. Predict direction and target **in the IF stage**, every cycle, without compiler help.
2. **Learn** from actual outcomes (update counters, history registers).
3. Keep the pipeline full - essential for deep and wide pipelines where a misprediction costs 10–20 cycles.
4. Recover: flush wrong-path instructions (with speculation/ROB).

**Extra techniques:**

- **(2,2) predictor size:** bits = 2<sup>m</sup> × n × entries; e.g. (2,2) with 1K entries = 8K bits.
- **TAGE / perceptron predictors** in modern CPUs (multiple history lengths, > 95% accuracy).
- **Integrated instruction fetch unit** - prediction + prefetch + buffering to supply several instructions per cycle.

### Q12 (B). Write in detail about case studies of ILP processors, such as: Intel Pentium / Core series, MIPS R10000, ARM superscalar processors <span class="m">12 Marks</span>

**1. Intel Pentium / Core series:**

- **Pentium (P5):** 2-way in-order superscalar (U and V pipes).
- **Pentium Pro / II / III (P6):** x86 instructions decoded into RISC-like **micro-ops**; out-of-order with register renaming, reservation stations and a **reorder buffer**; 3-wide; speculative execution.
- **Pentium 4 (NetBurst):** very deep pipeline (20–31 stages), **trace cache**, high clock; high misprediction cost and power → abandoned.
- **Core / Core i7:** ~14-stage pipeline, 4-wide (later 6–8), micro-op fusion, large ROB (128–500 entries), advanced predictors, **Hyper-Threading (SMT)**, multicore.

**2. MIPS R10000 (1996):**

- 4-way superscalar, **out-of-order** RISC.
- **Explicit register renaming** with 64 physical integer and 64 FP registers and a map table.
- **Active list** (reorder buffer, 32 entries) for in-order graduation and precise exceptions.
- Separate integer, FP and address **instruction queues** (16 entries each).
- 2-bit branch prediction with up to 4 outstanding speculative branches; branch stack for fast recovery.
- Non-blocking caches.

**3. ARM superscalar processors:**

- **Cortex-A8:** 2-way in-order superscalar, 13-stage pipeline.
- **Cortex-A53/A55:** 2-way in-order, very power-efficient (LITTLE cores).
- **Cortex-A9/A15/A57/A7x, Cortex-X:** out-of-order, 3–8 wide decode, register renaming, large ROB, advanced branch prediction (big cores).
- **big.LITTLE / DynamIQ:** mixes both for performance and battery life.
- Apple M-series (ARM ISA): very wide (8-wide decode) out-of-order cores.

| Feature | Core i7 | MIPS R10000 | ARM Cortex-A7x |
|---|---|---|---|
| Issue width | 4–8 | 4 | 3–5 |
| Execution | out of order | out of order | out of order |
| Renaming | physical register file | 64 + 64 physical registers | physical register file |
| Reorder | ROB | active list | ROB |
| SMT | yes | no | no |

**Lesson:** ILP gains have flattened because of power and complexity, so all three families moved to multicore.

### Q13 (A). Discuss in detail about the hardware and software speculation mechanisms. Compare their design, implementation issues, and performance impact. <span class="m">12 Marks</span>

**Hardware speculation:**

- Dynamic branch prediction + Tomasulo + **reorder buffer (ROB)**.
- Steps: issue → execute → write result → **commit in order**; a wrong branch flushes the ROB; exceptions taken at commit (precise).

```dot
rankdir=LR; f[label="Fetch\n(predicted path)"];rs[label="Reservation\nstations"];fu[label="Functional\nunits"];cdb[label="CDB"];rob[label="ROB",fillcolor="#e6fffa",color="#2c7a7b"];reg[label="Registers /\nmemory",shape=cylinder];fl[label="Flush on\nmispredict",shape=note,fillcolor="#fff5f5",color="#c53030"];
f->rs->fu->cdb->rob; rob->reg[label="in-order\ncommit"]; rob->fl[style=dashed,color="#c53030"];
```

**Software (compiler) speculation:**

- Compiler moves instructions (especially loads) above branches and stores.
- Needs hardware help:
  - **Poison bits** - a faulting speculative instruction marks its result; the fault is raised only if used.
  - **Speculative load + check** (IA-64 `ld.s` / `chk.s`).
  - **Advanced loads** (`ld.a`, ALAT) to move loads above possibly aliasing stores.
  - **Predicated instructions** (if-conversion).

**Example:** `if (A == 0) A = B; else A = A + 4;` - the load of B is moved above the branch; if it faults, the fault is deferred.

**Comparison:**

| Basis | Hardware speculation | Software speculation |
|---|---|---|
| Design | branch predictor, rename, ROB | compiler code motion, predication, special instructions |
| Memory disambiguation | dynamic, exact addresses | conservative, needs ALAT |
| Exceptions | precise at commit | deferred via poison bits / checks |
| Recovery | flush ROB | fix-up code |
| Hardware cost and power | high | lower |
| Compiler complexity | low | very high |
| Code compatibility | old binaries benefit | code tuned per implementation |
| Unpredictable events | tolerated | hard to plan for |
| Performance | high on general code (Core, Zen) | good on regular code (DSP, Itanium); weaker on integer code |

**Conclusion:** hardware speculation dominates general-purpose CPUs; software speculation is used in VLIW/EPIC and embedded processors; modern systems combine both.

### Q13 (B). Explain in detail the role of compilers in detecting and eliminating data and control dependencies to expose ILP. Illustrate with examples. <span class="m">12 Marks</span>

**1. Detecting data dependences:**

- **Loop-carried dependence:** `A[i+1] = A[i] + C[i]` - each iteration needs the previous one.
- **GCD test:** for X[a·i + b] and X[c·i + d], a dependence is possible only if GCD(c, a) divides d − b. `X[2i+3] = X[2i] * 5` → GCD 2 does not divide −3 → no dependence; iterations can run in parallel.

**2. Eliminating name dependences - renaming:**

```
DIV.D F0, F2, F4          DIV.D F0, F2, F4
ADD.D F6, F0, F8    -->   ADD.D S, F0, F8
S.D   F6, 0(R1)           S.D   S, 0(R1)
SUB.D F8, F10, F14        SUB.D T, F10, F14   (WAR on F8 removed)
MUL.D F6, F10, F8         MUL.D F6, F10, T    (WAW on F6 removed)
```

**3. Eliminating dependent computations:** copy propagation (`R1 = R1 + 4; R1 = R1 + 4` → `R1 = R1 + 8`); tree-height reduction (`((a+b)+c)+d` → `(a+b)+(c+d)`).

**4. Scheduling and loop unrolling:** `x[i] = x[i] + s` - 9 cycles unscheduled → 7 scheduled → **3.5 cycles per element** unrolled 4× and scheduled.

**5. Software pipelining:** each loop iteration does the store of i, add of i+1 and load of i+2, overlapping iterations.

**6. Reducing control dependences:**

- **Static/profile branch prediction** guides scheduling.
- **If-conversion with predication:** `if (A==0) S = T;` → `CMOVZ R2, R3, R1` (no branch).
- **Trace scheduling:** schedule the most likely path as one block, add compensation code.
- **Superblocks:** one entry, several exits (tail duplication).
- **Speculative code motion** with poison bits / check instructions.

**Result:** larger blocks of independent instructions for pipelined, superscalar and VLIW processors.

### Q14 (A). Illuminate in detail about the symmetric and distributed shared memory architectures with diagrams, advantages, and disadvantages. <span class="m">12 Marks</span>

<div class="ref">Write sections 1–2 of <b>CAT-II Q8 (A)</b>. Add the table below.</div>

| | SMP (centralised) | DSM (distributed) |
|---|---|---|
| **Advantages** | uniform, simple memory model; easy programming and OS; snooping is simple; fast sharing | scales to many processors; local memory is fast; more total memory bandwidth; no single bus bottleneck |
| **Disadvantages** | bus/memory bandwidth limits it to tens of cores; snooping traffic grows with cores | non-uniform access (remote access slow); directory storage and protocol complexity; data placement matters for performance |
| Typical use | multicore chips, small servers | large servers (multi-socket NUMA), supercomputers |

### Q14 (B). Discuss in detail about the cache coherence problem and various memory consistency models in shared memory multiprocessors. <span class="m">12 Marks</span>

**Cache coherence problem:** private caches can hold different values of the same location.

| Time | Event | P1 cache | P2 cache | Memory X |
|---|---|---|---|---|
| 1 | P1 reads X | 1 | - | 1 |
| 2 | P2 reads X | 1 | 1 | 1 |
| 3 | P1 writes X = 0 (write-back) | 0 | 1 | 1 |
| 4 | P2 reads X | 0 | **1 (stale)** | 1 |

**Coherence requires:** program order for one processor; writes become visible to others (write propagation); writes to one location seen in the same order by all (serialisation).

**Protocols:**

- **Snooping (SMP):** caches watch a shared bus; **write-invalidate** (MSI, MESI, MOESI) or write-update.

```dot
rankdir=LR; node[shape=circle,width=0.9,fixedsize=true];
I[label="I\nInvalid"];S[label="S\nShared"];M[label="M\nModified",fillcolor="#fefcbf",color="#b7791f"];
I->S[label="read miss"]; S->M[label="write\n(send invalidate)"]; I->M[label="write miss"]; M->S[label="other's read\n(write back)"]; S->I[label="other's write"]; M->I[label="other's write\n(write back)"];
```

- **Directory (DSM):** per-block state and sharer bit vector at the home node; point-to-point invalidations.

**Memory consistency models:**

<div class="ref">Write <b>CAT-II Q5 (B)</b>.</div>

**Coherence vs consistency:** coherence is about one location; consistency is about the order of accesses to different locations.

### Q15 (A). How and why RAID is used to improve performance and reliability? Explain in detail. <span class="m">12 Marks</span>

**Why:** one disk is slow and fails eventually; an array of N disks with **striping** gives up to N times the bandwidth, but its MTTF is N times worse, so **redundancy** is added.

**How:**

- **Performance:** **striping** spreads data across disks so large transfers use all disks in parallel and small requests go to different disks concurrently.
- **Reliability:** **mirroring** or **parity** lets data be rebuilt after a disk failure; hot spares speed rebuilding.

<div class="ref">Write section 2 of <b>CAT-II Q9 (A)</b>. Add the reliability example below.</div>

**Reliability example:** 100 disks, MTTF 1 000 000 h each → array without redundancy MTTF = 10 000 h (about 14 months). With RAID 5 (MTTR 24 h, groups of 10), MTTF<sub>group</sub> ≈ MTTF² / (N(N−1) × MTTR) = 10¹² / (90 × 24) ≈ 4.6 × 10⁸ h - data loss becomes extremely unlikely.

**Choosing a level:** RAID 0 for speed only; RAID 1/10 for databases (fast writes, high cost); RAID 5 for read-heavy file servers; RAID 6 for large disks with long rebuilds.

### Q15 (B). Why multiple cache levels (L1/L2/L3) are used in modern processors and how do they improve performance? Explain. <span class="m">12 Marks</span>

**Why:** a single cache cannot be both **fast** (small, close to the core) and **large** (low miss rate). The gap between processor and DRAM speed (~200+ cycles) is too big for one level.

```dot
rankdir=LR; c[label="Core"];l1[label="L1 I / D\n32–64 KB\n~4 cycles"];l2[label="L2\n256 KB–2 MB\n~12 cycles"];l3[label="L3 (shared)\n8–64 MB\n~40 cycles"];d[label="DRAM\nGBs\n~200+ cycles",shape=cylinder];
c->l1->l2->l3->d;
```
*Moving right: slower, larger and cheaper per bit.*

| Level | Size | Latency | Design goal |
|---|---|---|---|
| L1 | 32–64 KB, split I and D | 1–4 cycles | lowest hit time; keeps up with the clock |
| L2 | 256 KB – 2 MB, per core | ~10–15 cycles | catches most L1 misses |
| L3 | 8–64 MB, shared | ~30–50 cycles | large capacity; shared data between cores; coherence filter |

**How they improve performance:**

AMAT = Hit<sub>L1</sub> + MR<sub>L1</sub> × (Hit<sub>L2</sub> + MR<sub>L2</sub> × (Hit<sub>L3</sub> + MR<sub>L3</sub> × Mem)).

**Example:** L1 hit 4, miss 5%; L2 hit 12, local miss 30%; L3 hit 40, local miss 20%; memory 200.

- With all levels: 4 + 0.05 × (12 + 0.3 × (40 + 0.2 × 200)) = 4 + 0.05 × 36 = **5.8 cycles**.
- L1 only: 4 + 0.05 × 200 = **14 cycles**.

**Other benefits:**

1. L1 can stay small and fast (sets the clock), while lower levels give capacity.
2. Split L1 I/D removes the structural hazard of one memory port.
3. Shared L3 lets cores share data without going to DRAM and filters coherence traffic (inclusive L3).
4. Lower energy - fewer DRAM accesses.
5. Lower levels can use higher associativity and larger blocks.

**Policies:** inclusive vs exclusive levels; write-back with write buffers; prefetching into L2/L3.
