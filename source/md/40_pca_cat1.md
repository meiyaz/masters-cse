
<div class="pb"></div>

# 4. Parallel Computing Architecture (45125C04)

## CAT-I Question Paper — Max. Marks 50

<div class="paper">Date: 12-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: design fundamentals, ISA, pipelining · CO2: ILP and dynamic scheduling</div>

<div class="part">PART A — Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. List the different types of pipeline hazards. <span class="m">2 Marks</span>

1. **Structural hazards** — two instructions need the same hardware resource in the same clock cycle (e.g., single memory port for instruction fetch and data access).
2. **Data hazards** — an instruction depends on the result of a previous instruction still in the pipeline: **RAW** (read after write — true dependence), **WAR** (write after read) and **WAW** (write after write).
3. **Control hazards** — caused by branches/jumps that change the PC; the next instruction to fetch is not known.

### Q2. State Amdahl's Law and write its speedup formula. <span class="m">2 Marks</span>

**Amdahl's Law:** the performance improvement gained by using a faster mode of execution is **limited by the fraction of time** that faster mode can be used.

**Speedup<sub>overall</sub> = 1 / [ (1 − F<sub>enhanced</sub>) + F<sub>enhanced</sub> / S<sub>enhanced</sub> ]**

Example: F = 0.4, S = 10 → speedup = 1/(0.6 + 0.04) = **1.56**. Even with S → ∞, speedup ≤ 1/(1 − F).

### Q3. Define dynamic scheduling. Mention one advantage. <span class="m">2 Marks</span>

**Dynamic scheduling** — the hardware **rearranges the order of instruction execution at run time** to reduce stalls, while keeping data flow and exception behaviour correct (in-order issue, **out-of-order execution and completion**; e.g., scoreboarding, Tomasulo's algorithm).

**Advantage:** handles dependences not known at compile time (e.g., memory references) and tolerates unpredictable delays such as **cache misses** — other independent instructions continue to execute; code compiled for one pipeline also runs well on another.

### Q4. Define branch prediction. Name one dynamic scheme. <span class="m">2 Marks</span>

**Branch prediction** — guessing the **outcome (taken / not taken) and target** of a branch before it is resolved, so the pipeline can keep fetching instructions along the predicted path and avoid control stalls; wrong guesses are flushed.

**Dynamic schemes:** **2-bit saturating counter Branch History Table (BHT)**; also correlating (two-level) predictors, tournament predictors, Branch Target Buffer (BTB).

<div class="part">PART B — Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the quantitative principles of computer design. <span class="m">6 Marks</span>

1. **Take advantage of parallelism** — at system level (multiple processors, disks), at processor level (pipelining, multiple issue — ILP), at circuit level (carry-lookahead adders, set-associative caches searching in parallel).

2. **Principle of locality** — programs reuse data and instructions used recently: **temporal locality** (recently accessed items likely to be accessed again soon) and **spatial locality** (items with nearby addresses likely to be accessed soon). Rule of thumb: 90% of execution time in 10% of the code. Basis for caches and memory hierarchies.

3. **Focus on the common case** — favour the frequent case over the rare one (e.g., optimise the adder for the no-overflow case); improvement in the common case gives most gain.

4. **Amdahl's Law** — quantifies 3: Speedup = 1 / [(1 − F) + F/S].
   *Example:* a web server spends 40% of time on computation; new CPU is 10× faster → speedup = 1/(0.6 + 0.4/10) = 1.56.

5. **Processor performance equation**

   **CPU time = Instruction Count × CPI × Clock cycle time = IC × CPI / Clock rate**

   - IC — depends on ISA and compiler; CPI — on organisation and ISA; clock cycle — on hardware technology and organisation.
   - With instruction classes: CPU clock cycles = Σ ICᵢ × CPIᵢ.
   *Example:* FP instructions 25%, CPI<sub>FP</sub> = 4; others CPI 1.33. Average CPI = 0.25×4 + 0.75×1.33 = 2.0. If CPI<sub>FP</sub> is reduced to 2.5 → CPI = 1.625 → speedup 2.0/1.625 = 1.23.

### Q5 (B). Explain how computer performance is measured and reported using benchmarks. <span class="m">6 Marks</span>

**Performance measures:** **execution time (response time / latency)** — time to complete one task (wall-clock or CPU time); **throughput** — tasks completed per unit time. "X is n times faster than Y" ⟺ Execution time<sub>Y</sub> / Execution time<sub>X</sub> = n. Only the time of **real programs** is a reliable measure; MIPS and MFLOPS can mislead.

**Benchmarks (in decreasing order of accuracy):**

1. **Real applications** (e.g., compilers, office software).
2. **Modified/scripted applications** — real programs with I/O removed or scripted.
3. **Kernels** — small key pieces of real programs (Livermore Loops, Linpack).
4. **Toy benchmarks** (Quicksort, Sieve) and **synthetic benchmarks** (Whetstone, Dhrystone) — easy to "game", now discredited.

**Benchmark suites:** **SPEC CPU** (SPECint, SPECfp — integer and floating-point programs), **SPECpower**, **TPC** (TPC-C, TPC-E for transaction processing), **EEMBC** (embedded), **MLPerf** (machine learning), desktop suites (SYSmark), graphics (SPECviewperf).

**Reporting results:** must be **reproducible** — list hardware, OS, compiler and flags, input data. **Summarising:** 

- Arithmetic mean of times: (1/n) Σ Timeᵢ — weighted by programs' running time.
- Weighted arithmetic mean: Σ wᵢ Timeᵢ.
- **SPECRatio** = Time on reference machine / Time on measured machine; summarise with the **geometric mean** (ⁿ√Π SPECRatioᵢ) — ratio of geometric means is independent of the reference machine.

**Example:** SPECRatios 2.0, 8.0 → geometric mean = √16 = **4.0**.

### Q6 (A). Explain the classification of Instruction Set Architectures (ISA) with suitable examples. <span class="m">6 Marks</span>

The main basis of classification is the **type of internal storage** used for operands:

**1. Stack architecture** — operands implicitly on top of stack (0-address).
`C = A + B` → `PUSH A; PUSH B; ADD; POP C`. Examples: Burroughs B5500, JVM, HP 3000.

**2. Accumulator architecture** — one operand is the implicit accumulator (1-address).
`LOAD A; ADD B; STORE C`. Examples: EDSAC, early Intel 8085, PDP-8.

**3. General-Purpose Register (GPR) architecture** — explicit register operands:

- **(a) Register-memory** — one operand may be in memory: `LOAD R1, A; ADD R3, R1, B; STORE R3, C`. Examples: IBM 360, Intel 80x86, Motorola 68000.
- **(b) Register-register (load-store)** — ALU operations only on registers; memory accessed only by load/store: `LOAD R1, A; LOAD R2, B; ADD R3, R1, R2; STORE R3, C`. Examples: MIPS, RISC-V, ARM, SPARC, PowerPC.
- **(c) Memory-memory** — all operands may be in memory: `ADD C, A, B`. Example: VAX (not used today).

<pre>
  Stack        Accumulator      Reg-Memory        Load-Store
  [TOS]        [ACC]            [R1..Rn] + Mem    [R1..Rn]  Mem only via LD/ST
   ALU          ALU               ALU               ALU
</pre>

**Further classification by number of operands of ALU instructions (2 or 3) and number of memory operands (0–3):** (0, 3) load-store — MIPS, ARM; (1, 2) register-memory — x86; (2, 2)/(3, 3) memory-memory — VAX.

**Trend:** since 1980 almost all new ISAs are **load-store GPR** because registers are faster than memory, easier for compilers to allocate, and give fixed-length simple instructions ideal for pipelining.

### Q6 (B). Compare Stack, Accumulator and GPR architectures. <span class="m">6 Marks</span>

Code for **C = A + B**:

| Stack | Accumulator | Register-memory | Load-store |
|---|---|---|---|
| PUSH A | LOAD A | LOAD R1, A | LOAD R1, A |
| PUSH B | ADD B | ADD R3, R1, B | LOAD R2, B |
| ADD | STORE C | STORE R3, C | ADD R3, R1, R2 |
| POP C | | | STORE R3, C |

| Basis | Stack | Accumulator | GPR |
|---|---|---|---|
| Operand location | Implicit — top of stack | One implicit (ACC) + one memory | Explicit registers (and memory in reg-mem) |
| Instruction size | Short (0-address) — high code density | Short (1-address) | Longer (2/3-address) — lower density |
| Number of instructions | More | Moderate | Fewer per operation (reg-mem); more in load-store but simpler |
| Memory traffic | High (stack in memory) | High (ACC is the only temporary) | **Low** — values kept in registers |
| Compiler | Simple code generation, but cannot reuse values easily | Hard to optimise | Registers allocated by compiler; best optimisation |
| Pipelining / ILP | Poor — every instruction uses TOS → bottleneck | Poor — single ACC | **Good** — independent registers allow parallel execution |
| Speed | Slow | Slow | Fast (registers fastest storage) |
| Examples | JVM, B5500 | 8085, PDP-8 | x86 (reg-mem), MIPS/ARM/RISC-V (load-store) |

**Conclusion:** GPR (especially load-store) dominates modern design because registers reduce memory traffic, are faster, and enable pipelining and instruction-level parallelism; stack machines survive in virtual machines (JVM, .NET) where code density matters.

### Q7 (A). Explain multiple issue processors (Superscalar and VLIW) and their working. <span class="m">6 Marks</span>

**Goal:** CPI < 1 by **issuing more than one instruction per clock cycle** (IPC > 1).

**1. Superscalar processors** — issue a **variable number** of instructions per cycle (e.g., 2–8), chosen **dynamically by hardware**.

- *Statically scheduled superscalar:* in-order issue; hardware checks dependences among the instructions in the issue packet and issues as many as possible.
- *Dynamically scheduled superscalar:* out-of-order execution with Tomasulo/reservation stations, register renaming, reorder buffer and speculation (Intel Core, AMD Zen, ARM Cortex-A).
- Working: fetch several instructions → decode → check dependences/rename → dispatch to reservation stations → execute in multiple functional units → commit in order.

**2. VLIW (Very Long Instruction Word)** — the **compiler** packs several independent operations into one long instruction (e.g., 2 integer + 2 FP + 1 memory + 1 branch slot). Hardware issues the whole word without dependence checks.

<pre>
  VLIW instruction (fixed format)
 +--------+--------+--------+--------+--------+
 | Mem op | Mem op | FP op  | FP op  | Int/Br |
 +--------+--------+--------+--------+--------+
   compiler fills slots by loop unrolling, trace/software pipelining;
   empty slots = NOPs
</pre>

| Basis | Superscalar | VLIW |
|---|---|---|
| Scheduling | Dynamic (hardware) or static | Static (compiler) |
| Issue width | Variable | Fixed per instruction word |
| Hardware complexity | High (dependence check, renaming) | Low |
| Code size | Normal | Larger (NOPs, unrolling) |
| Binary compatibility | Yes across generations | Poor — code tied to machine width |
| Examples | Intel Core, ARM Cortex-A, IBM POWER | TI C6x DSPs, Intel Itanium (EPIC) |

**Limits:** dependences, branch mispredictions, memory latency, and the cost of hardware for wide issue.

### Q7 (B). Explain the limitations of Instruction Level Parallelism (ILP). <span class="m">6 Marks</span>

**Ideal processor (upper limit study):** infinite registers for renaming, perfect branch and jump prediction, perfect memory alias analysis, unlimited issue width, one-cycle latency, perfect caches. Even this processor finds only limited ILP in real programs (SPEC: about 18–150 IPC for ideal; realistic far less).

**Practical limitations**

1. **Window size and issue width** — the processor can examine only a limited number of instructions (window of 32–256) to find independent ones; dependence checking cost grows as n²; realistic windows give IPC of 4–10 at most.
2. **Branch prediction accuracy** — mispredictions flush many instructions; with realistic predictors parallelism falls sharply (integer programs especially).
3. **Finite registers for renaming** — WAR/WAW hazards reappear when rename registers run out.
4. **Memory alias analysis** — without knowing whether two memory addresses are the same, loads cannot be moved above stores.
5. **True data dependences (RAW)** — cannot be removed; long dependence chains limit IPC.
6. **Memory latency and cache misses** — the **memory wall**; long-latency loads stall dependent instructions.
7. **Power and complexity** — wide issue, large windows and speculation consume much power and area; diminishing returns per transistor (**power wall**).
8. **Clock rate vs. pipeline depth** — deeper pipelines increase misprediction penalty.

**Consequence:** after ~2005 designers shifted from exploiting more ILP to **thread-level parallelism (multithreading)** and **data-level parallelism** (SIMD, GPUs) — multicore processors.

<div class="part">PART C — Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain pipeline hazards and the techniques used to resolve them in detail. <span class="m">12 Marks</span>

**Pipelining** overlaps execution of instructions (IF, ID, EX, MEM, WB). Hazards prevent the next instruction from executing in its clock cycle, causing **stalls**.
Pipeline speedup = pipeline depth / (1 + stall cycles per instruction).

**1. Structural hazards** — resource conflicts.

*Example:* single memory for instructions and data: a load in MEM and a fetch in IF in the same cycle.

<pre>
 Cycle:      1   2   3   4   5   6   7   8
 LOAD        IF  ID  EX  MEM WB
 Instr i+1       IF  ID  EX  MEM WB
 Instr i+2           IF  ID  EX  MEM WB
 Instr i+3              stall IF  ID  EX  MEM   (memory busy in cycle 4)
</pre>

*Solutions:* separate **instruction and data caches** (Harvard), register file written in first half and read in second half of the cycle, duplicate or pipelined functional units.

**2. Data hazards**

- **RAW** (true dependence): `ADD R1, R2, R3` → `SUB R4, R1, R5` — SUB reads R1 before ADD writes it.
- **WAR** (anti-dependence) and **WAW** (output dependence) — only in pipelines with out-of-order completion or late reads.

*Techniques:*

1. **Forwarding (bypassing):** results from EX/MEM and MEM/WB pipeline registers are fed back directly to ALU inputs.

<pre>
 ADD R1,R2,R3   IF ID EX MEM WB
                         |--forward--+
 SUB R4,R1,R5      IF ID EX MEM WB   (R1 taken from EX/MEM register)
</pre>

2. **Pipeline interlock (stall)** for the **load-use hazard** — a loaded value is available only after MEM:

<pre>
 LD  R1,0(R2)   IF ID EX MEM WB
 DSUB R4,R1,R5     IF ID stall EX MEM WB
</pre>

3. **Compiler (static) scheduling** — reorder independent instructions to fill the load delay slot.
4. **Register renaming** (hardware or compiler) — removes WAR and WAW.
5. **Dynamic scheduling** (scoreboard, Tomasulo) — execute independent instructions while dependent ones wait.

**3. Control hazards** — branch outcome known late (MIPS: at end of ID after optimisation; otherwise in MEM). Branch penalty = stall cycles × branch frequency.

*Techniques:*

1. **Freeze/flush** the pipeline until the branch is resolved (simple, 1–3 cycle penalty).
2. **Move branch decision earlier** — compute target address and test condition in ID → 1-cycle penalty.
3. **Predict not taken** — continue fetching sequentially; flush if taken.
4. **Predict taken** — useful when target known early.
5. **Delayed branch** — instruction in the delay slot always executes; compiler fills it with an instruction from before the branch, from the target, or from the fall-through path.
6. **Dynamic branch prediction** — 1-bit/2-bit BHT, correlating predictors, **BTB** for target address, return address stack.
7. **Speculation** — execute along the predicted path and commit only when correct.

**Performance example:** 30% loads, 20% of loads followed by dependent instruction (1 stall), branches 15% with 1-cycle penalty → CPI = 1 + 0.3×0.2×1 + 0.15×1 = **1.21**.

| Hazard | Cause | Main solutions |
|---|---|---|
| Structural | Resource conflict | Duplicate/split resources, pipelined units |
| Data (RAW) | True dependence | Forwarding, stall, compiler scheduling, dynamic scheduling |
| Data (WAR/WAW) | Name dependence | Register renaming, in-order write |
| Control | Branches | Early resolution, prediction, delayed branch, speculation |

### Q8 (B). Describe the implementation of the basic five-stage pipeline and explain how multicycle (floating-point) operations are handled in the pipeline. <span class="m">12 Marks</span>

**A. Five-stage MIPS/RISC pipeline**

<pre>
     +-----+   IF/ID  +-----+  ID/EX  +-----+  EX/MEM  +-----+  MEM/WB  +-----+
 PC->| IF  |--[reg]-->| ID  |--[reg]->| EX  |--[reg]-->| MEM |--[reg]-->| WB  |
     |Icache        |  |Regs |         | ALU |          |Dcache|         |Regs |
     +-----+          +-----+         +-----+          +-----+          +-----+
       ^ PC+4 / branch target from ID
</pre>

1. **IF (Instruction Fetch):** IR ← Mem[PC]; NPC ← PC + 4.
2. **ID (Decode / Register fetch):** A ← Regs[rs]; B ← Regs[rt]; Imm ← sign-extended immediate; branch condition and target computed here (optimised design).
3. **EX (Execute / effective address):** ALU operation — memory reference: ALUOutput ← A + Imm; register-register: A op B; register-immediate: A op Imm.
4. **MEM (Memory access):** load: LMD ← Mem[ALUOutput]; store: Mem[ALUOutput] ← B.
5. **WB (Write back):** Regs[rd] ← ALUOutput or LMD.

**Pipeline registers** (IF/ID, ID/EX, EX/MEM, MEM/WB) carry data and control signals from one stage to the next, so each stage works on a different instruction. Control is decoded in ID and passed along. **Hazard detection unit** in ID inserts stalls for load-use; **forwarding unit** selects ALU inputs from EX/MEM or MEM/WB.

<pre>
 Clock:    1   2   3   4   5   6   7   8   9
 I1        IF  ID  EX  MEM WB
 I2            IF  ID  EX  MEM WB
 I3                IF  ID  EX  MEM WB
 I4                    IF  ID  EX  MEM WB
 I5                        IF  ID  EX  MEM WB     (ideal CPI = 1)
</pre>

**B. Multicycle (floating-point) operations**

FP operations cannot finish in one short clock cycle. The EX stage is replaced by several functional units:

| Unit | Latency | Initiation interval |
|---|---|---|
| Integer ALU | 0 (result next cycle) | 1 |
| FP adder (pipelined, A1–A4) | 3 | 1 |
| FP/integer multiplier (pipelined, M1–M7) | 6 | 1 |
| FP divider (not pipelined) | 24 | 25 |
| Data memory (loads) | 1 | 1 |

<pre>
              +--> EX (integer) ------------------+
 IF -> ID ----+--> M1 M2 M3 M4 M5 M6 M7 (FP mul) -+--> MEM -> WB
              +--> A1 A2 A3 A4 (FP add) ----------+
              +--> DIV (24 cycles, unpipelined) --+
</pre>

**New problems and how they are handled**

1. **Structural hazards on the unpipelined divider** — a new divide must wait; detected in ID.
2. **Varying latencies → several register writes in the same cycle** (WB port conflict). Solution: track use of the write port with a **shift register (reservation bit vector)** in ID; stall the instruction at issue if its WB cycle is taken.
3. **More RAW stalls** — longer latencies (e.g., `MUL.D F0,…` then `ADD.D F2,F0,…` waits 6 cycles). Solved by forwarding and compiler scheduling.
4. **WAW hazards** — instructions complete out of order: e.g., `DIV.D F0,…` (long) followed by `L.D F0,…` (short) — the load could write first, then be overwritten. Solution: detect in ID and stall the later instruction, or cancel the earlier write.
5. **Out-of-order completion → imprecise exceptions** — an earlier long instruction may raise an exception after a later one has finished. Solutions: (a) accept imprecise exceptions (old FP units); (b) buffer results until all earlier instructions complete — **history file / future file**; (c) **reorder buffer** — commit in order (used with speculation); (d) issue only when earlier instructions are known not to cause exceptions.

**Hazard checks in ID (before issue):** structural (unit and WB port free?), RAW (source registers not destinations of instructions in the FP pipelines?), WAW (no earlier instruction still writing the same destination?).

**Example — MIPS R4000** uses an 8-stage pipeline with these FP units.

### Q9 (A). Explain Tomasulo's algorithm for dynamic scheduling. <span class="m">12 Marks</span>

Developed by Robert Tomasulo for the IBM 360/91 FP unit. Goals: **out-of-order execution**, minimise **RAW** stalls by tracking when operands are available, and eliminate **WAR and WAW** hazards by **register renaming** in hardware.

**Hardware structure**

<pre>
               Instruction queue (FIFO, in-order issue)
                         |
     +-------------------+-------------------+
     v                   v                   v
 Load buffers     Reservation stations   Reservation stations
 (Load1..3)        FP Add (Add1..3)       FP Mult (Mult1..2)     Store buffers
     |                   |                   |                       ^
     |                FP adders          FP multipliers              |
     |                   |                   |                       |
 ====+===================+===================+===== Common Data Bus (CDB) ===
                                                       |
                                              FP register file (with Qi tags)
</pre>

**Reservation station fields:** **Op** (operation), **Vj, Vk** (values of source operands), **Qj, Qk** (tags of the reservation stations that will produce the operands; 0 = value ready), **A** (address for loads/stores), **Busy**. **Register status Qi:** tag of the station that will write the register (0 = none).

**Three steps**

1. **Issue** — take the next instruction from the queue (in order). If a matching reservation station is free, put it there; if source operands are in registers, copy their **values** to Vj/Vk; otherwise record the **producing station tag** in Qj/Qk. Set the destination register's Qi to this station → **renaming** (later instructions refer to the station, not the register name — removes WAR/WAW). If no station is free → structural stall.
2. **Execute** — when both operands are available (Qj = Qk = 0), start execution. Loads/stores: compute address, wait for memory. RAW hazards are resolved by waiting here.
3. **Write result** — when finished, broadcast result and tag on the **CDB**; every reservation station and register whose Qj/Qk/Qi equals that tag picks up the value at once; the station is freed.

**Example**

```
L.D   F6, 32(R2)
L.D   F2, 44(R3)
MUL.D F0, F2, F4
SUB.D F8, F2, F6
DIV.D F10, F0, F6
ADD.D F6, F8, F2
```

State when MUL.D is still executing:

| Station | Busy | Op | Vj | Vk | Qj | Qk |
|---|---|---|---|---|---|---|
| Add1 | no (SUB done) | | | | | |
| Add2 | yes | ADD | M(A2)−M(A1) | M(A2) | — | — |
| Mult1 | yes | MUL | M(A2) | Regs[F4] | — | — |
| Mult2 | yes | DIV | | M(A1) | **Mult1** | — |

Register status: F0 ← Mult1, F6 ← Add2, F10 ← Mult2.

- **WAR on F6:** ADD.D writes F6 while DIV.D needs old F6 — DIV.D already copied the value M(A1) at issue, so ADD.D can finish first. Hazard removed by renaming.
- **RAW:** DIV.D waits in Mult2 for Mult1's result via CDB.

**Advantages:** distributed hazard detection (reservation stations), elimination of WAR/WAW, out-of-order execution hides latencies, dynamic loop unrolling (iterations overlap using different stations). **Drawbacks:** complex hardware, single CDB is a bottleneck, imprecise exceptions — fixed by adding a **reorder buffer (ROB)** for speculation and in-order commit.

### Q9 (B). Discuss hardware-based speculation and dynamic branch prediction techniques with suitable examples. <span class="m">12 Marks</span>

**A. Dynamic branch prediction**

1. **1-bit Branch History Table (BHT)** — a small table indexed by low-order PC bits; each entry records last outcome. Problem: a loop branch mispredicts **twice** per loop execution (at exit and at re-entry).

2. **2-bit saturating counter** — prediction changes only after two consecutive mispredictions.

<pre>
        T             T             T
  +-----------+ --> +-----------+     +-----------+ --> +-----------+
  | 11 Strong |     | 10 Weak   | NT  | 01 Weak   |     | 00 Strong |
  |  Taken    | <-- |  Taken    |---->| Not taken | <-- | Not taken |
  +-----------+ NT  +-----------+ <-- +-----------+ NT  +-----------+
   predict T         predict T    T   predict NT        predict NT
</pre>

   Loop of 10 iterations: only 1 misprediction per execution (the exit). Accuracy 82–99% on SPEC.

3. **Correlating (two-level) predictors (m, n)** — use the outcome of the last m branches (global history register) to select one of 2<sup>m</sup> n-bit predictors. Captures relations like:
   `if (aa == 2) aa = 0; if (bb == 2) bb = 0; if (aa != bb) …` — third branch depends on the first two.
   A (2, 2) predictor with 1K entries outperforms a 2-bit BHT with unlimited entries. **gshare** XORs global history with PC.

4. **Tournament predictors** — combine a global predictor and a local predictor; a selector (2-bit counter per entry) chooses the one that has been more accurate (Alpha 21264). **TAGE** predictors in modern CPUs use several history lengths.

5. **Branch Target Buffer (BTB)** — cache of PC → predicted target, looked up in IF so the target is fetched in the next cycle with zero penalty when correct. **Return address stack** predicts procedure returns.

**B. Hardware-based speculation** — fetch, issue **and execute** instructions along the predicted path as if the prediction were correct, then undo if wrong. Combines (1) dynamic branch prediction, (2) speculation, (3) dynamic scheduling (Tomasulo).

**Key addition: Reorder Buffer (ROB)** — holds results of instructions that have finished but not yet **committed**. Fields: instruction type, destination, value, ready. Register renaming now uses ROB entries.

**Four steps**

1. **Issue** — if a reservation station and a ROB slot are free, issue; operands from registers or ROB.
2. **Execute** — when operands are ready.
3. **Write result** — broadcast on CDB to reservation stations and ROB.
4. **Commit** — when the instruction reaches the **head of the ROB** and its result is ready: write register/memory and remove. If it is a **mispredicted branch**, **flush the ROB** and restart at the correct address. Exceptions are taken only at commit → **precise exceptions**.

<pre>
 Instr queue -> [Reservation stations] -> FUs -> CDB -> [ ROB (in-order) ] -> Registers/Memory
                                                          head = commit point
</pre>

**Example:**

```
Loop: L.D    F0, 0(R1)
      MUL.D  F4, F0, F2
      S.D    F4, 0(R1)
      DADDIU R1, R1, #-8
      BNE    R1, R2, Loop    ; predicted taken
```

With speculation, instructions of the **next iteration** (L.D, MUL.D) are issued and executed before BNE resolves. If the prediction was correct, they commit in order; if BNE was actually not taken, the ROB entries after BNE are discarded and fetching resumes after the loop — no register or memory has been wrongly changed.

**Benefits:** more ILP (crossing branches), precise exceptions, memory disambiguation (loads speculatively bypass stores). **Costs:** complex hardware, power used by wrongly executed instructions, need for accurate predictors. Used in all modern high-performance processors (Intel Core, AMD Zen, ARM Cortex-A7x).
