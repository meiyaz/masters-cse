@unit FUNDAMENTALS OF COMPUTER DESIGN AND PIPELINING
@topic Fundamentals of computer design | a1:A-I Q1
**What computer architecture covers** (Hennessy and Patterson):

- **Instruction set architecture (ISA)**: the boundary between software and hardware, the programmer-visible instruction set (registers, instructions, addressing modes, memory model). Examples: x86-64, ARMv8, RISC-V, MIPS.
- **Organisation (microarchitecture)**: high-level design such as pipeline depth, caches, number of cores, memory system. Two processors with the same ISA can have very different organisations (e.g. Intel and AMD x86 cores).
- **Hardware**: detailed logic design, circuit technology and packaging.

**Classes of computers.**

| Class | Main design goals | Examples |
|---|---|---|
| Personal mobile devices (PMD) | cost, energy, responsiveness, size | phones, tablets |
| Desktop | price-performance, graphics | PCs, laptops |
| Server | availability, scalability, throughput | web and database servers |
| Clusters / warehouse-scale computers | price-performance, energy proportionality, availability | data centres (search, cloud) |
| Embedded | price, energy, real-time performance | cars, appliances, IoT |

**Kinds of parallelism.** Data-level parallelism (DLP) and task-level parallelism (TLP) in applications; exploited in hardware by instruction-level parallelism (ILP, pipelining and multiple issue), vector/SIMD/GPU architectures (DLP), thread-level parallelism (multicore), and request-level parallelism (warehouse-scale computers). **Flynn's taxonomy**: SISD, SIMD, MISD, MIMD.

**Technology trends.**

- **Moore's law** (transistor count doubling about every two years) has slowed; **Dennard scaling** (power density constant as transistors shrink) ended around 2004, causing the **power wall**: clock rates stopped rising and designers moved to multicore.
- **Bandwidth improves much faster than latency**: over decades, bandwidth of processors, memory, disks and networks grew by factors of hundreds to thousands while latency improved by far less.
- DRAM capacity grows slowly; flash replaces disk in many uses.

**Power and energy.** Dynamic energy ∝ ½ × capacitive load × voltage², dynamic power ∝ ½ × capacitive load × voltage² × frequency switched. Lowering voltage is the most effective lever. Techniques: clock gating, dynamic voltage-frequency scaling (DVFS), low-power modes, overclocking briefly (Turbo mode). Static power ∝ static current × voltage (leakage).

**Cost trends.** Learning curve lowers cost over time; die cost depends on wafer cost, dies per wafer and **die yield**, which falls sharply as die area grows.

**Dependability.** Measured by MTTF (mean time to failure), MTTR (mean time to repair), availability = MTTF / (MTTF + MTTR), FIT (failures per billion hours).

**Exam tip.** Define ISA versus organisation, give the classes table, and explain the power wall and "bandwidth over latency" trends.

@topic Measuring and reporting performance | c1:Q5 (B); a1:A-I Q1
**What "faster" means.**

- **Execution time (response time, latency)**: time from start to finish of a task. Matters to a single user.
- **Throughput (bandwidth)**: work completed per unit time. Matters to servers.
- "X is n times faster than Y" means Execution time(Y) / Execution time(X) = n = Performance(X) / Performance(Y), where performance = 1 / execution time.

**CPU time.** Measured excluding I/O and other programs: **CPU time = Instruction count × CPI × Clock cycle time = IC × CPI / Clock rate**.

**Benchmarks** (real programs are the best measure):

| Kind | Examples |
|---|---|
| Real applications / suites | **SPEC CPU** (SPECint, SPECfp: compilers, compression, physics, AI programs) |
| Servers | **SPECweb**, **SPECjbb**, SPECpower (energy), **TPC** benchmarks (TPC-C order processing, TPC-H decision support) |
| Embedded | **EEMBC** (automotive, networking, consumer kernels) |
| Kernels and toy benchmarks (less reliable) | Linpack, Dhrystone, Whetstone |

Pitfalls: benchmarks tuned to specific programs, compiler flags tuned for benchmarks, small kernels that fit in caches.

**Reporting results.**

- Report enough detail (hardware, software, compiler flags) so results are reproducible.
- **SPECRatio** = reference machine time / measured time for each program.
- Summarise with the **geometric mean** of SPECRatios: (Π SPECRatioᵢ)^(1/n). The ratio of geometric means of two machines equals the geometric mean of their performance ratios, so the result **does not depend on the choice of reference machine**. (Arithmetic means of ratios do not have this property.)

**Worked example.** Machine A has SPECRatios 2, 8, 4 on three programs: geometric mean = (2 × 8 × 4)^(1/3) = 64^(1/3) = **4**.

**Weighted arithmetic mean** of times can be used when the workload mix (weights) is known.

**Exam tip.** Define execution time versus throughput, state the CPU time equation, describe SPEC/TPC/EEMBC, and explain why the geometric mean of SPECRatios is used.

@topic Quantitative principles of computer design | c1:Q2; c1:Q5 (A); e:Q1; e:Q11 (A)
**Principles.**

1. **Take advantage of parallelism**: at system level (many servers, disks), processor level (pipelining, multiple issue), and digital design level (carry-lookahead adders, set-associative caches checked in parallel).
2. **Principle of locality**: programs reuse data and instructions they used recently (**temporal locality**) and use items close to recently used ones (**spatial locality**). A rule of thumb: a program spends 90% of its time in 10% of its code. Basis for caches.
3. **Focus on the common case**: make the frequent case fast, even at some cost to rare cases (e.g. optimise instruction fetch and decode more than rarely used operations).

**Amdahl's Law.** The speedup from improving part of a system is limited by the fraction of time that part is used:

Speedup_overall = 1 / ((1 − Fraction_enhanced) + Fraction_enhanced / Speedup_enhanced)

**Example 1.** A web server's processor is replaced by one 10 times faster on computation; the server spends 40% of time computing and 60% waiting for I/O. Speedup = 1 / (0.6 + 0.4/10) = 1 / 0.64 ≈ **1.56**.

**Example 2.** Even with an infinitely fast enhancement for 40%, speedup ≤ 1/0.6 ≈ 1.67. The unimproved part dominates.

**Processor performance equation.**

CPU time = IC × CPI × Clock cycle time.

- IC (instruction count): depends on ISA and compiler.
- CPI (clock cycles per instruction): depends on organisation and ISA.
- Clock cycle time: depends on hardware technology and organisation.
- With instruction classes: CPU clock cycles = Σ ICᵢ × CPIᵢ, so CPI = Σ (ICᵢ / IC) × CPIᵢ.

**Example 3.** Instruction mix: ALU 50% (CPI 1), load 20% (CPI 2), store 10% (CPI 2), branch 20% (CPI 2). CPI = 0.5 × 1 + 0.2 × 2 + 0.1 × 2 + 0.2 × 2 = **1.5**. At 2 GHz with 10⁹ instructions, CPU time = 10⁹ × 1.5 / (2 × 10⁹) = **0.75 s**.

**Exam tip.** State the three principles with examples, write Amdahl's Law and the CPU time equation, and work at least one numeric example for each.

@topic Instruction set principles: classifying ISA, design issues | c1:Q6 (A); c1:Q6 (B); a1:A-I Q2; e:Q6 (A)
**Classifying ISAs by where operands are held.**

| Class | Operands | Code for C = A + B |
|---|---|---|
| **Stack** | implicit, top of stack | Push A; Push B; Add; Pop C |
| **Accumulator** | one implicit accumulator | Load A; Add B; Store C |
| **Register-memory** | one operand may be in memory | Load R1,A; Add R3,R1,B; Store R3,C |
| **Register-register (load-store)** | ALU operands only in registers; only loads and stores touch memory | Load R1,A; Load R2,B; Add R3,R1,R2; Store R3,C |

Almost all modern ISAs are **load-store** (general-purpose registers are faster than memory, easier for compilers to allocate, and give simple fixed-length encodings that pipeline well). x86 is register-memory but decodes to load-store micro-operations internally.

**Design issues.**

1. **Memory addressing**: byte addressing; **alignment** (an object of s bytes at address A is aligned if A mod s = 0; misaligned accesses are slower or illegal); **endianness** (little-endian x86, big-endian network order).
2. **Addressing modes**:

| Mode | Example | Meaning |
|---|---|---|
| Register | Add R4,R3 | R4 ← R4 + R3 |
| Immediate | Add R4,#3 | R4 ← R4 + 3 |
| Displacement | Add R4,100(R1) | R4 ← R4 + Mem[100 + R1] |
| Register indirect | Add R4,(R1) | Mem[R1] |
| Indexed | Add R3,(R1+R2) | Mem[R1 + R2] |
| Direct (absolute) | Add R1,(1001) | Mem[1001] |
| Memory indirect | Add R1,@(R3) | Mem[Mem[R3]] |
| Autoincrement / autodecrement | (R2)+ / −(R2) | access then change R2 by the size |
| Scaled | 100(R2)[R3] | Mem[100 + R2 + R3 × d] |

Measurements show displacement, immediate and register indirect dominate; a 12–16-bit displacement and 8–16-bit immediate cover most uses.
3. **Type and size of operands**: byte, half-word, word, double-word; integers, single and double precision floating point (IEEE 754), characters.
4. **Operations**: arithmetic/logical, data transfer, control, system, floating point, decimal, string, graphics/SIMD. Simple operations (load, add, branch, compare, store) dominate executed instructions.
5. **Control flow**: conditional branches (most frequent), jumps, procedure calls and returns; PC-relative branch addressing; condition codes versus condition registers versus compare-and-branch.
6. **Encoding**: **fixed length** (MIPS, ARM, RISC-V: simple decode, easy pipelining), **variable length** (x86, VAX: compact code), or **hybrid** (ARM Thumb, RISC-V compressed). A trade-off between code size and decode simplicity.
7. **Role of compilers**: ISA should provide regularity (orthogonality), primitives not solutions, and simple trade-offs among alternatives.

**Example ISA: MIPS64/RISC-V style.** 32 general-purpose registers, load-store, displacement addressing, fixed 32-bit instructions with three formats (R, I, J).

**Diagram.**

*Where operands are held*

```dot
rankdir=TB; node[shape=record]; {rank=same; s;a;r;l}
s[label="{Stack|TOS (top of stack)|…|memory}"]; a[label="{Accumulator|ACC|memory}"]; r[label="{Register-memory|R1 … Rn|memory operands\nallowed}"]; l[label="{Load-store|R1 … Rn|memory only\nvia LD / ST}"];
```

**Exam tip.** Draw the four ISA classes with code for C = A + B, then cover addressing modes (table), operand types, operations, control flow and encoding.

@topic Pipelining: basic concepts, hazards, implementation | c1:Q1; c1:Q8 (A); c1:Q8 (B); a1:A-I Q3; e:Q6 (B)
**Basic idea.** Overlap the execution of instructions, like an assembly line. Each instruction still takes the same time (latency), but a new one starts every cycle, so **throughput** rises.

**Classic five-stage RISC pipeline.**

| Stage | Work |
|---|---|
| IF | instruction fetch from memory; PC ← PC + 4 |
| ID | decode, read registers, sign-extend immediate, compare for branches |
| EX | ALU operation or effective address calculation |
| MEM | load or store memory access |
| WB | write result to the register file |

Pipeline registers (IF/ID, ID/EX, EX/MEM, MEM/WB) hold values between stages.

**Ideal speedup** ≈ number of stages. Real speedup = Pipeline depth / (1 + pipeline stall cycles per instruction), assuming balanced stages. Limits: unbalanced stages, pipeline register overhead, clock skew, and hazards.

**Example.** Five 200 ps stages; unpipelined each instruction takes 1000 ps; pipelined, one completes every 200 ps (plus about 20 ps register overhead) → speedup ≈ 1000/220 ≈ 4.5.

**Hazards** prevent the next instruction executing in its cycle:

1. **Structural hazards**: two instructions need the same hardware at once (e.g. one memory port for both instruction fetch and data access). Fix: duplicate resources (separate instruction and data caches), or stall.
2. **Data hazards**: an instruction depends on the result of an earlier one still in the pipeline.
   - **RAW** (read after write): true dependence, e.g. `DADD R1,R2,R3` then `DSUB R4,R1,R5`. Only RAW occurs in the simple in-order 5-stage pipeline.
   - **WAR** (write after read) and **WAW** (write after write): name dependences; occur in pipelines with out-of-order completion or multicycle operations.
   - **Forwarding (bypassing)**: send the ALU result from EX/MEM or MEM/WB pipeline registers straight to the ALU input, removing most stalls.
   - **Load-use hazard**: `LD R1,0(R2)` followed by `DSUB R4,R1,R5` still needs **one stall** even with forwarding, because the data is ready only after MEM. A hazard detection unit inserts a bubble; the compiler can schedule another instruction into the slot.
3. **Control hazards**: branches change the PC; the next instructions fetched may be wrong.
   - **Stall** until the branch resolves (simple, costly).
   - **Predict not taken** (continue fetching; flush if taken) or **predict taken**.
   - **Delayed branch**: the instruction after the branch (delay slot) always executes; the compiler fills it with useful work.
   - Move branch resolution to ID (compute target and compare early) to reduce the penalty to one cycle.
   - Dynamic **branch prediction** (Unit II).

Branch penalty effect: pipeline speedup = depth / (1 + branch frequency × branch penalty).

**Implementation (MIPS).** Datapath with control signals carried in pipeline registers; hazard detection unit for load-use stalls; forwarding unit comparing destination registers in EX/MEM and MEM/WB with source registers in ID/EX; branch logic in ID.

**Exceptions** make pipelining harder: a pipeline must be able to stop, save state and restart (**precise exceptions**: all earlier instructions complete, none later change state).

**Diagrams.**

*Five-stage pipeline*

```dot
rankdir=LR; node[shape=box]; pc[label="PC",shape=circle];
IF[label="IF\nI-cache"];ID[label="ID\nregister read"];EX[label="EX\nALU"];MEM[label="MEM\nD-cache"];WB[label="WB\nregister write"];
r1[label="IF/ID",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];r2[label="ID/EX",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];r3[label="EX/MEM",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];r4[label="MEM/WB",shape=rect,style=filled,fillcolor="#4a5568",fontcolor=white,width=0.2,height=1.2,fontsize=9];
pc->IF->r1->ID->r2->EX->r3->MEM->r4->WB;
```

| Cycle | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| LOAD | IF | ID | EX | **MEM** | WB | | | |
| I+1 | | IF | ID | EX | MEM | WB | | |
| I+2 | | | IF | ID | EX | MEM | WB | |
| I+3 | | | | **stall** | IF | ID | EX | MEM |

*Structural hazard: with one memory port, I+3's fetch (IF) clashes with LOAD's MEM in cycle 4, so I+3 waits one cycle.*

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| ADD R1, R2, R3 | IF | ID | **EX** → | MEM | WB | |
| SUB R4, R1, R5 | | IF | ID | **EX** (R1 forwarded) | MEM | WB |

*Forwarding: ADD's ALU result goes from the EX/MEM register straight into SUB's EX stage, with no stall.*

| Instruction | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| LD R1, 0(R2) | IF | ID | EX | **MEM** → | WB | | |
| DSUB R4, R1, R5 | | IF | ID | **stall** | EX | MEM | WB |

*Load-use hazard: the loaded value is ready only after MEM, so one stall is needed even with forwarding.*

**Exam tip.** Draw the pipeline timing diagram, classify hazards with code examples, show forwarding paths and the load-use stall, and list branch-handling techniques.

@topic Multicycle operations | c1:Q8 (B); a1:A-I Q4; e:Q11 (B)
**Problem.** Floating-point (FP) operations cannot finish in one short cycle. Making every instruction take as long as an FP divide would be wasteful, so the pipeline gets **several functional units with different latencies**.

**MIPS FP pipeline (H&P example).**

| Unit | Latency (cycles until result usable by the next instruction) | Initiation interval |
|---|---|---|
| Integer ALU | 0 | 1 |
| Data memory (integer and FP loads) | 1 | 1 |
| FP add | 3 | 1 (pipelined) |
| FP and integer multiply | 6 | 1 (pipelined) |
| FP and integer divide | 24 | 25 (not pipelined) |

**Latency** = number of intervening cycles between an instruction producing a result and one using it. **Initiation interval** = cycles that must pass between issuing two operations of the same type.

**New problems this creates.**

1. **Structural hazards**: the divider is not pipelined, so back-to-back divides stall; several instructions may reach **WB in the same cycle** but there is one register write port. Fix: track write-port use in ID (a shift register) and stall issue, or stall at entry to MEM/WB.
2. **More frequent RAW stalls**: long latencies mean dependent instructions wait longer.
3. **WAW hazards** become possible, because instructions no longer reach WB in order: e.g. `DIV.D F0,...` (long) followed by `ADD.D F0,...` (short) could write F0 first. Fix: detect in ID and stall the later instruction, or cancel the earlier write.
4. **Out-of-order completion → imprecise exceptions**: a later instruction can finish before an earlier one raises an exception. Solutions: accept imprecise exceptions (some old machines), buffer results (history file, future file), allow imprecise but keep enough state for software to recover, or wait (issue only when earlier instructions cannot cause exceptions). In modern machines, the **reorder buffer** gives precise exceptions.

**Hazard checks at issue (ID)** in this pipeline: structural (functional unit free, write port free), RAW (sources not pending writes), WAW (destination not written later-than by an earlier instruction).

**Diagram.**

*Pipeline with multicycle FP units*

```dot
rankdir=LR; IF->ID; ID->EX[label=""]; ID->M[label=""]; ID->A; ID->D;
EX[label="EX (integer, 1 cycle)"];M[label="M1 … M7 (FP multiply)"];A[label="A1 … A4 (FP add)"];D[label="DIV (24 cycles, not pipelined)",fillcolor="#fff5f5",color="#c53030"];
{EX;M;A;D}->MEM->WB;
```

**Exam tip.** Give the latency/initiation-interval table, define both terms, and explain the extra hazards (WB port conflicts, WAW) and the imprecise exception problem with solutions.

@unit ILP WITH DYNAMIC APPROACHES
@topic ILP concepts | a1:A-I Q5
**Instruction-level parallelism (ILP)** is the potential overlap among instructions. Pipeline CPI = ideal CPI + structural stalls + data hazard stalls + control stalls. ILP techniques reduce these terms.

**Basic blocks are small.** A basic block is a straight-line code sequence with no branches in except at the entry and none out except at the exit. Branches are typically 15–25% of instructions, so blocks hold only about 3–6 instructions: too little parallelism within a block. ILP must be found **across** blocks, especially across loop iterations (**loop-level parallelism**).

**Dependences** (properties of the program) and **hazards** (properties of the pipeline):

1. **Data (true) dependence**: instruction j uses a result of instruction i, directly or through a chain. Causes RAW hazards. Example: `L.D F0,0(R1)` → `ADD.D F4,F0,F2` → `S.D F4,0(R1)`.
2. **Name dependence**: two instructions use the same register or memory location without passing data:
   - **Antidependence**: j writes a name i reads (WAR).
   - **Output dependence**: both write the same name (WAW).
   - Removed by **register renaming** (statically by the compiler or dynamically by hardware).
3. **Control dependence**: an instruction's execution depends on a branch outcome. Instructions control-dependent on a branch cannot be moved before it (unless safely speculated), and those not dependent cannot be moved after it. What matters is preserving **exception behaviour** and **data flow**.

**Data hazards.** RAW (true), WAW (output), WAR (anti). RAR is not a hazard.

**Loop-level parallelism example.** `for (i=999; i>=0; i--) x[i] = x[i] + s;` has no dependence between iterations, so iterations can overlap. Loop unrolling (static) or dynamic scheduling with renaming (dynamic) exposes it.

**Exam tip.** Define ILP and basic blocks, explain the three kinds of dependence with code examples and the hazards each can cause, and note how renaming removes name dependences.

@topic Dynamic scheduling | c1:Q3; c1:Q9 (A); a1:A-I Q5; e:Q2; e:Q7 (A)
**Idea.** Hardware rearranges instruction execution at run time to reduce stalls, while preserving data flow and exception behaviour. Instructions **issue in order** but can **execute and complete out of order**. Benefits: handles dependences unknown at compile time (memory, cache misses), lets code compiled for one pipeline run well on another, and tolerates unpredictable delays.

The ID stage splits into **Issue** (decode, check for structural hazards) and **Read operands** (wait until no data hazards, then read).

**Scoreboarding (CDC 6600, 1964).** A central **scoreboard** tracks instruction status, functional unit status and register result status. Four stages:

1. **Issue**: if the functional unit is free and no other active instruction has the same destination register (prevents WAW), issue; otherwise stall.
2. **Read operands**: wait until both sources are available (resolves RAW dynamically).
3. **Execution**.
4. **Write result**: wait until no earlier instruction still needs to read the destination's old value (resolves WAR), then write.

Limits: no forwarding (results go through registers), stalls on WAW and WAR, limited by number of functional units and buses.

**Tomasulo's algorithm (IBM 360/91, 1967).** Key ideas:

- **Reservation stations (RS)** at each functional unit buffer instructions and their operands. Operands are fetched as soon as available.
- **Register renaming**: register specifiers are replaced by RS tags, which removes WAR and WAW hazards.
- **Common data bus (CDB)**: results are broadcast to all reservation stations and registers waiting for them (distributed hazard detection and forwarding).
- Load and store buffers hold memory addresses and values.

Three steps:

1. **Issue**: take the next instruction from the queue; if an RS is free, send it there with operand values if available, or the tags (Qj, Qk) of the RSs that will produce them. Set the destination register's Qi to this RS (renaming).
2. **Execute**: when all operands are available, execute (RAW resolved). Loads/stores compute addresses in order.
3. **Write result**: put the result on the CDB with its tag; all waiting RSs and registers with that tag take the value.

RS fields: Op, Vj, Vk (values), Qj, Qk (producing RS tags), A (address), Busy. Register status: Qi.

**Scoreboard versus Tomasulo.**

| Scoreboard | Tomasulo |
|---|---|
| centralised control | distributed in reservation stations |
| stalls on WAR and WAW | removes them by renaming |
| results via register file | results broadcast on the CDB |
| limited by registers | renaming with more RS than registers |

**Diagram.**

*Tomasulo organisation*

```dot
rankdir=TB; iq[label="Instruction queue (in-order issue)"];
lb[label="Load buffers"];ra[label="Reservation stations\nFP add (Add1–3)"];rm[label="Reservation stations\nFP mult (Mult1–2)"];sb[label="Store buffers"];
fa[label="FP adders",shape=invhouse,fillcolor="#fefcbf",color="#b7791f"];fm[label="FP multipliers",shape=invhouse,fillcolor="#fefcbf",color="#b7791f"];
cdb[label="Common Data Bus (CDB)",shape=box,style=filled,fillcolor="#2b6cb0",fontcolor=white,width=6];
rf[label="FP registers (with Qi tags)",fillcolor="#e6fffa",color="#2c7a7b"];mem[label="Memory",shape=cylinder];
iq->{lb;ra;rm;sb}; rf->{ra;rm;sb}[style=dashed]; ra->fa; rm->fm; {fa;fm}->cdb; mem->lb; lb->cdb; sb->mem; cdb->{rf}[penwidth=2]; cdb->{ra;rm;sb}[style=dotted,color="#2b6cb0"];
```

**Exam tip.** Give the steps of both methods, show the RS fields with a short example table, and compare them. Explain why renaming removes WAR/WAW.

@topic Dynamic hardware prediction | c1:Q4; c1:Q9 (B); e:Q12 (A)
**Why.** With deep and wide pipelines, branch stalls are very costly. Hardware predicts branches using past behaviour.

**1-bit branch history table (BHT / branch prediction buffer).** A small table indexed by low-order bits of the branch address, each entry a bit saying whether the branch was last taken. Problem: a loop branch taken 9 times then not taken mispredicts **twice** per loop execution (at the exit and on re-entry).

**2-bit saturating counter.** Four states (strongly taken, weakly taken, weakly not taken, strongly not taken). The prediction changes only after **two** mispredictions in a row, so a loop exit causes only one misprediction. Typical accuracy on SPEC: 82–99%. Larger tables (beyond 4K entries) help little.

**Correlating (two-level) predictors.** Behaviour of one branch often depends on recent branches. An **(m, n) predictor** uses the outcomes of the last **m** branches (a global history register) to select among 2^m sets of n-bit counters for each branch.

- Example: (2,2) predictor: 2 bits of global history, 2-bit counters; with the same number of state bits it beats a simple 2-bit table.
- Number of bits = 2^m × n × number of entries indexed by the branch address.
- **gshare**: XORs global history with branch address to index one table.

**Tournament predictors.** Combine a global predictor and a local predictor (history of the same branch), with a **selector** (2-bit counters) choosing which to trust for each branch. Used in Alpha 21264 and many later processors. Modern designs use TAGE (tagged geometric history lengths) and perceptron predictors.

**Branch target buffer (BTB).** A cache of branch addresses and their **predicted target addresses**, accessed in IF. If the fetched PC hits in the BTB and the branch is predicted taken, fetch continues at the target in the next cycle: **zero-cycle** penalty for correctly predicted taken branches. Variants store target instructions (branch folding).

**Return address stack.** Returns have many targets (one per call site) so the BTB predicts them badly. A small hardware stack pushes the return address on a call and pops it on return; very accurate with 8–16 entries.

**Integrated instruction fetch units** combine prediction, prefetching and instruction buffering to supply several instructions per cycle.

**Diagram.**

*2-bit predictor*

```dot
rankdir=LR; node[shape=circle,width=1,fixedsize=true,fontsize=11];
s11[label="11\nstrong T",fillcolor="#c6f6d5",color="#2f855a"];s10[label="10\nweak T",fillcolor="#c6f6d5",color="#2f855a"];s01[label="01\nweak NT",fillcolor="#fed7d7",color="#c53030"];s00[label="00\nstrong NT",fillcolor="#fed7d7",color="#c53030"];
s11->s11[label="T"]; s11->s10[label="NT"]; s10->s11[label="T"]; s10->s01[label="NT"]; s01->s10[label="T"]; s01->s00[label="NT"]; s00->s01[label="T"]; s00->s00[label="NT"];
```
*Green states predict taken, red states predict not taken. Two wrong guesses in a row are needed to change the prediction.*

**Exam tip.** Draw the 2-bit state diagram, explain why it beats 1-bit on loops, define (m,n) correlating predictors with the bit-count formula, and describe tournament predictors, BTB and the return stack.

@topic Multiple issue | c1:Q7 (A)
**Goal: CPI < 1** (IPC > 1) by issuing several instructions per clock.

**Approaches.**

| Approach | Issue | Hazard detection | Scheduling | Examples |
|---|---|---|---|---|
| Superscalar (static) | dynamic, in order | hardware | static (compiler) | embedded MIPS, ARM Cortex-A53 |
| Superscalar (dynamic) | dynamic | hardware | dynamic, out of order | rare without speculation |
| Superscalar (speculative) | dynamic | hardware | dynamic with speculation | Intel Core i7, AMD Zen, Apple M-series, IBM POWER |
| VLIW / LIW | static | mostly software | static | TI C6x DSPs |
| EPIC | mostly static | mostly software | mostly static | Intel Itanium |

**Superscalar processors** issue a varying number of instructions per cycle (e.g. up to 4–8), chosen by hardware from the instruction stream. Need wider fetch, decode, more register ports, more functional units, and complex dependence checking among instructions issued together (the issue logic grows roughly with the square of the width).

**VLIW processors** issue a fixed number of operations packed by the compiler into one long instruction (see Unit III). Simpler hardware, but relies on the compiler.

**Dynamic scheduling with multiple issue.** Issue logic must handle dependences among instructions in the same issue bundle in one cycle, e.g. by pipelining the issue stage or widening it with dependence checks across the bundle. Tomasulo-style reservation stations and multiple CDBs support out-of-order execution.

**Limits.** Available ILP in programs, hardware cost of wide issue, branch prediction accuracy, memory bandwidth, and power.

**Exam tip.** Give the comparison table, then contrast superscalar (hardware chooses) and VLIW (compiler chooses) with their trade-offs.

@topic Hardware-based speculation | c1:Q9 (B)
**Idea.** Predict branch outcomes and **execute instructions beyond the branch before it is resolved**, as if the prediction were right, then undo the work if it was wrong. Combines dynamic branch prediction, speculative execution, and dynamic scheduling.

**Key mechanism: separate execution from commit.** Instructions execute out of order but update registers and memory **in program order**, only when they are no longer speculative. Results wait in a **reorder buffer (ROB)**.

**ROB entry fields.** Instruction type (branch, store, register operation), destination (register or memory address), value, ready bit. The ROB also supplies operands to later instructions (renaming through ROB entries rather than reservation stations).

**Four steps (Tomasulo with speculation).**

1. **Issue (dispatch)**: if a reservation station and a ROB slot are free, issue; send available operands (from registers or ROB) to the RS; record the ROB entry number as the destination tag.
2. **Execute**: when operands are available, execute; otherwise watch the CDB (RAW).
3. **Write result**: broadcast on the CDB with the ROB tag; waiting RSs and the ROB entry take the value.
4. **Commit (graduation)**: when the instruction at the ROB head has its result:
   - Normal: write the value to the register (or memory for a store) and remove the entry.
   - **Mispredicted branch** at the head: **flush the ROB** and restart fetching at the correct target.
   - Instruction that caused an exception: handle the exception only now, when it reaches the head, so exceptions are **precise**.

**Benefits.** Precise exceptions, recovery from misprediction, more ILP across branches, memory loads can be speculated (with checks for conflicts with earlier stores). **Costs**: complex hardware, energy wasted on wrong-path work, large ROB and register files.

Modern processors replace the ROB-as-data store with a large **physical register file** and a rename map; the ROB keeps order.

**Diagram.**

*Speculation with a reorder buffer*

```dot
rankdir=LR; q[label="Instruction\nqueue"];rs[label="Reservation\nstations"];fu[label="Functional\nunits",fillcolor="#fefcbf",color="#b7791f"];cdb[label="CDB"];rob[label="Reorder buffer\n(in order, head = commit)",fillcolor="#e6fffa",color="#2c7a7b"];rm[label="Registers /\nmemory",shape=cylinder];
q->rs->fu->cdb->rob->rm[label=""]; cdb->rs[style=dashed];
```

**Exam tip.** Draw the Tomasulo-plus-ROB block diagram, list the ROB fields and the four steps, and explain how in-order commit gives precise exceptions and misprediction recovery.

@topic Limitations of ILP and case studies | c1:Q7 (B); e:Q7 (B); e:Q12 (B)
**Ideal processor study (H&P).** Assume perfect register renaming (infinite registers), perfect branch prediction, perfect memory alias analysis, unlimited issue width, and single-cycle latencies. Even then, available ILP in SPEC programs ranges from about **18 to 150** instructions per cycle (integer programs lower, FP loops higher). Real limits bring this down to a few.

**Limiting factors.**

| Factor | Effect |
|---|---|
| **Window size and issue width** | finding independent instructions needs comparing many instructions per cycle; window sizes of tens to a few hundred greatly reduce available parallelism |
| **Realistic branch prediction** | mispredictions throw away work; parallelism drops a lot with imperfect predictors, especially on integer code |
| **Finite renaming registers** | too few registers cause WAR/WAW stalls again |
| **Imperfect alias analysis** | the hardware/compiler cannot always tell whether loads and stores refer to the same address, so memory operations are serialised |
| **Memory latency and bandwidth** | cache misses stall the pipeline for hundreds of cycles |
| **Power and complexity** | wide, deep out-of-order cores use much more energy per instruction; issue logic and register files grow faster than linearly |

**Conclusion.** Around 2005 the industry moved from bigger single cores toward **multicore and thread-level parallelism**, because further ILP gains cost too much power.

**Case studies.**

- **Intel Pentium 4 (NetBurst)**: very deep pipeline (20, later 31 stages) for high clock rates, trace cache, aggressive speculation. Gained clock speed but had high misprediction penalties and very high power, leading Intel to abandon it.
- **Intel Core / Core i7**: shorter pipeline (about 14 stages), 4-wide issue (later wider), micro-op fusion, large ROB (128+ entries), sophisticated branch prediction, simultaneous multithreading, multicore. Better performance per watt.
- **IBM POWER** series: wide out-of-order cores with SMT (up to 8 threads per core in later versions), large caches, high memory bandwidth, aimed at servers.
- **ARM Cortex-A** series: range from in-order dual-issue (A53) to wide out-of-order (A7x/X), balancing efficiency and performance.

**Exam tip.** Describe the ideal study, list the limitations in a table, and use Pentium 4 versus Core as the case study of ILP versus power.

@unit ILP WITH SOFTWARE APPROACHES
@topic Compiler techniques for exposing ILP | a2:A-II Q1; e:Q13 (B)
**Pipeline scheduling.** The compiler reorders instructions to separate dependent ones by their latency, avoiding stalls.

**Example loop (H&P).** `for (i=999; i>=0; i--) x[i] = x[i] + s;` in MIPS:

```
Loop: L.D    F0,0(R1)     ; F0 = x[i]
      ADD.D  F4,F0,F2     ; add scalar in F2
      S.D    F4,0(R1)     ; store
      DADDUI R1,R1,#-8    ; decrement pointer
      BNE    R1,R2,Loop
```

Latencies: FP ALU → FP ALU 3, FP ALU → store 2, load → FP ALU 1, load → store 0; one delay after an integer op used by a branch.

- **Unscheduled**: stalls after L.D (1), after ADD.D (2), after DADDUI (1) → **9 cycles per element**.
- **Scheduled** (move DADDUI up, adjust the S.D offset to 8(R1)): **7 cycles per element** (only 3 of them are real work: load, add, store; the rest are overhead and stalls).

**Loop unrolling.** Replicate the loop body several times, adjust the loop end condition, and use different registers for each copy (renaming) so copies are independent.

- **Unrolled 4 times without scheduling**: 14 instructions, still with stalls → 27 cycles, **6.75 cycles per element**.
- **Unrolled 4 times and scheduled** (all four loads first, then adds, then stores, one pointer update and branch): **14 cycles for 4 elements = 3.5 cycles per element**.

**Steps for unrolling and scheduling.**

1. Check that iterations are independent (no loop-carried dependence).
2. Use different registers for each copy to avoid name conflicts.
3. Remove extra tests and branches; adjust loop termination and offsets.
4. Check that loads and stores from different iterations can be interchanged (different addresses).
5. Schedule the code, preserving dependences.

**Limits of unrolling.** Diminishing returns as overhead is already amortised; **code size growth** (instruction cache misses); **register pressure** (running out of registers).

**Exam tip.** Show the loop, the stall-annotated schedule (9 → 7 cycles), and the unrolled scheduled version (3.5 cycles/element), then list the steps and limits.

@topic Static branch prediction | a2:A-II Q1
**Why.** Compilers can schedule better (e.g. fill delay slots, move instructions across branches) if they know which way branches usually go. Also used in simple processors with no dynamic predictor.

**Methods.**

1. **Predict always taken**: misprediction rate on SPEC averages about 34% (with a wide range).
2. **Predict always not taken**: usually worse because loops branch backward and are taken often.
3. **Backward taken, forward not taken (BTFN)**: backward branches are usually loop branches (taken); forward branches are often error checks (not taken). Uses only the branch direction, decided by hardware or compiler.
4. **Profile-based prediction**: run the program with sample inputs, record each branch's behaviour, and set a hint bit in the instruction for its usual direction. Branches are often **bimodal** (strongly biased), so profiling is quite accurate: misprediction rates are often about 5–22% depending on the program (FP programs better than integer).
5. **Heuristics** from program structure (e.g. pointer comparisons, loop exits, calls).

**Measure.** Instructions between mispredictions is a better metric than misprediction rate alone, because it shows how much work is done between pipeline flushes.

**Exam tip.** List the methods with their reasoning, explain why profile-based works (bimodal branches), and mention the metric of instructions per misprediction.

@topic VLIW | c1:Q7 (A); a2:A-II Q1; e:Q3; e:Q8 (A)
**Very Long Instruction Word (VLIW).** The compiler packs several independent operations into one long instruction, with a fixed **slot** for each functional unit (e.g. 2 memory ops, 2 FP ops, 1 integer/branch op). The hardware issues the whole bundle each cycle with **no dynamic dependence checking**, so it is simpler and can be wider.

**Example (H&P).** The loop `x[i] = x[i] + s` unrolled **7 times** and scheduled on a 5-slot VLIW (2 memory, 2 FP, 1 integer/branch):

- 23 operations in **9 cycles** for 7 elements → about **1.29 cycles per element** (versus 3.5 on the scalar pipeline).
- Slot usage is about 23/45 ≈ 51% (2.5 operations per cycle); many slots stay empty (no-ops).

**Problems.**

1. **Code size**: unrolling plus unused slots (no-ops) make code large; solutions include compressing instructions in memory and expanding at fetch.
2. **Lock-step operation**: in early VLIWs, a stall in any unit (e.g. a cache miss) stalls all; newer designs let units operate more independently.
3. **Binary compatibility**: code is scheduled for specific slot counts and latencies, so it may need recompiling for each new implementation; solutions include object code translation and emulation.
4. **Compiler complexity**: finding enough parallelism requires aggressive techniques (unrolling, software pipelining, trace scheduling); unpredictable events (cache misses) cannot be planned statically.

**EPIC** (Explicitly Parallel Instruction Computing, Intel IA-64/Itanium) extended VLIW ideas: instruction groups with stop bits (flexible width), predication, speculation support, large register files, and templates that encode which units the instructions in a bundle need, to address compatibility.

**Where VLIW succeeds.** DSPs and media processors (TI C6x, some GPUs historically) with regular, predictable code.

**Diagram.**

*VLIW processor*

```dot
rankdir=TB; im[label="Instruction memory",shape=cylinder];
w[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="0" cellpadding="8"><tr><td port="a" bgcolor="#e8f4fd">Mem op 1</td><td port="b" bgcolor="#e8f4fd">Mem op 2</td><td port="c" bgcolor="#e6fffa">FP op 1</td><td port="d" bgcolor="#e6fffa">FP op 2</td><td port="e" bgcolor="#fefcbf">Int / branch</td></tr></table>>];
u1[label="LD / ST"];u2[label="LD / ST"];u3[label="FP add"];u4[label="FP mul"];u5[label="ALU / BR"];
rf[label="Large multi-ported register file",fillcolor="#edf2f7",color="#4a5568",width=5];
im->w[label=" one long instruction word per cycle"]; w:a->u1; w:b->u2; w:c->u3; w:d->u4; w:e->u5; {u1;u2;u3;u4;u5}->rf[dir=both];
```

**Exam tip.** Draw the VLIW instruction format with slots, give the 7-iteration in 9-cycle example, and list the four problems and EPIC's responses.

@topic Advanced compiler support | a2:A-II Q2
**1. Detecting loop-carried dependences.** A dependence between iterations is **loop-carried**. Example:

```
for (i=0; i<100; i++) {
  A[i+1] = A[i] + C[i];    /* S1: uses A[i] computed by S1 in the previous iteration */
  B[i+1] = B[i] + A[i+1];  /* S2 */
}
```

S1 and S2 both have loop-carried dependences on themselves, so iterations must run in order. If a dependence is loop-carried but **not circular**, the loop can be transformed to become parallel.

**GCD test.** For array accesses X[a·i + b] (written) and X[c·i + d] (read) in a loop, a dependence can exist only if **GCD(c, a) divides (d − b)**.

Example: `X[2*i+3] = X[2*i] * 5.0;` → a = 2, b = 3, c = 2, d = 0. GCD(2,2) = 2, d − b = −3; 2 does not divide −3, so **no dependence is possible**. (The test can say a dependence *may* exist when it actually does not, since it ignores loop bounds.)

**Eliminating dependent computations.** Copy propagation, tree-height reduction (re-associating additions to increase parallelism), and recurrence transformation.

**2. Software pipelining (symbolic loop unrolling).** Reorganise the loop so each new iteration contains instructions taken from **different original iterations**, overlapping them like a hardware pipeline. Example for the `x[i] + s` loop: each iteration stores x[i], adds to x[i−1], and loads x[i−2]:

```
Loop: S.D    F4,16(R1)   ; store into M[i]
      ADD.D  F4,F0,F2    ; add to M[i-1]
      L.D    F0,0(R1)    ; load M[i-2]
      DADDUI R1,R1,#-8
      BNE    R1,R2,Loop
```

Needs start-up code (prologue) and finish-up code (epilogue). Advantages over unrolling: less code growth, and the pipeline fill/drain overhead happens only once per loop instead of once per unrolled iteration.

**3. Global code scheduling** (moving code across branches):

- **Trace scheduling**: select a likely path through the code (a **trace**) using profile data, schedule it as one large block (trace selection and trace compaction), and add **compensation code** on the paths into and out of the trace to keep the program correct. Off-trace paths become slower.
- **Superblocks**: a trace with **one entry and multiple exits**; side entrances are removed by **tail duplication** (copying the code after the entry point), simplifying compensation code at the cost of code size.

**Diagram.**

*Software pipelining*

| Cycle | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Iteration 0 | L | A | **S** | | |
| Iteration 1 | | L | **A** | S | |
| Iteration 2 | | | **L** | A | S |

*L = load, A = add, S = store. The kernel in cycle 3 runs S(i), A(i+1) and L(i+2) together, overlapping three iterations.*

**Exam tip.** Show a loop-carried dependence, do the GCD test example, show the software-pipelined loop, and explain trace scheduling versus superblocks.

@topic Hardware support for exposing more parallelism | a2:A-II Q2; e:Q8 (B)
**Why.** Compilers cannot safely move instructions across branches or past memory operations when it might cause wrong results or exceptions. Hardware support makes such moves safe.

**1. Conditional or predicated instructions.** An instruction carries a **condition (predicate)**; if false, it becomes a no-op. This converts **control dependence into data dependence** (if-conversion), removing branches.

Example: `if (A == 0) S = T;` with A in R1, S in R2, T in R3:

- With a branch: `BNEZ R1,L ; ADDU R2,R3,R0 ; L:`
- With a conditional move: `CMOVZ R2,R3,R1` (move R3 to R2 if R1 is zero).

Full predication (IA-64, ARM) allows any instruction to be predicated. **Limits**: annulled instructions still use resources; predicates must be evaluated early; best for short branches; complex conditions need more predicates.

**2. Compiler speculation with hardware support.** The compiler moves instructions (especially loads) above branches; hardware must make sure that **exceptions from speculated instructions only happen if the instruction would really have executed**. Methods:

- **Ignore exceptions** for speculative instructions (return an undefined value); acceptable only for correct programs.
- **Poison bits**: a register written by a speculative instruction that faulted gets a poison bit; a later normal instruction using that register raises the exception, so the exception happens only if the value is actually used.
- **Speculative instructions marked by software** with a later **check instruction** (e.g. IA-64 `ld.s` speculative load and `chk.s` check): if an exception was deferred, the check jumps to recovery code that re-executes.
- **Hardware buffering** of speculative results until they are known to be needed (like a reorder buffer).

**3. Memory reference speculation.** Moving loads above stores that might alias. An **advanced load** (IA-64 `ld.a`) records its address in a table (ALAT); any later store to the same address removes the entry; a **check** instruction (`ld.c`/`chk.a`) at the load's original position re-executes the load or jumps to recovery if a conflict happened.

**Exam tip.** Give a predication example (CMOVZ), explain if-conversion, then describe poison bits, speculative loads with checks, and advanced loads for memory speculation.

@topic Hardware versus software speculation; case studies | a2:A-II Q3; e:Q13 (A)
**Comparison.**

| Aspect | Hardware speculation (dynamic) | Software speculation (static, compiler) |
|---|---|---|
| Memory disambiguation | done at run time with real addresses; very effective | must be conservative, or use special hardware (advanced loads) |
| Branch prediction | dynamic predictors adapt to actual behaviour | static or profile-based; less accurate on data-dependent branches |
| Precise exceptions | maintained naturally by in-order commit | needs extra support (poison bits, check instructions) |
| Code compatibility | old binaries benefit from new hardware | code often tuned or recompiled for each implementation |
| Hardware complexity and power | high (ROB, rename, wide issue logic) | lower; simpler, potentially faster clock |
| Compiler complexity | simpler | very complex compilers |
| Scope | limited window of a few hundred instructions | can look at large regions of code |
| Unpredictable events (cache misses) | tolerated dynamically | hard to plan for |

**Conclusion.** Hardware speculation has generally won in general-purpose processors; software approaches remain important in DSPs and embedded processors, and the two are combined (compilers still schedule, unroll and use predication).

**Case study: Intel Itanium (IA-64, EPIC).**

- 128 general registers (with register rotation for software pipelining), 128 FP registers, 64 predicate registers.
- Instructions in **128-bit bundles** of three 41-bit instructions plus a 5-bit **template** that identifies the execution units used and **stop** boundaries between independent groups.
- Predication, speculative loads with deferred exceptions (NaT bits, `chk.s`), advanced loads (ALAT).
- Itanium 2 issued up to 6 instructions per cycle, in order.
- Outcome: compilers struggled to find enough parallelism in integer code; performance on general workloads was disappointing compared with out-of-order x86 processors, and the line was discontinued (2021).

**Case study: out-of-order x86 (Intel Core i7, AMD Zen).** Translate x86 instructions into RISC-like micro-ops, then use deep speculation, register renaming, large ROBs (hundreds of entries), multiple issue (4–8 wide), sophisticated predictors, and SMT. They achieve high single-thread performance on unmodified code at the cost of power and complexity.

**Exam tip.** Give the comparison table and use Itanium versus out-of-order x86 to illustrate the conclusion.

@unit MULTIPROCESSORS AND MULTICORE ARCHITECTURES
@topic Symmetric and distributed shared memory architectures | c2:Q1; c2:Q8 (A); a2:A-II Q4; e:Q14 (A)
**Two organisations for shared-memory multiprocessors.**

1. **Symmetric (centralised) shared memory (SMP), UMA**: a few processors (usually up to about 8–32 cores) share one memory over a bus or switch; access time is uniform. Typical of multicore chips.
2. **Distributed shared memory (DSM), NUMA**: memory is physically distributed among nodes; each processor has local memory (fast) and can access remote memory (slow) through an interconnection network. Scales to more processors.

**The cache coherence problem.** With private caches, two caches may hold different values for the same memory location. Example: P1 and P2 read X = 1; P1 writes X = 0 in its write-back cache; P2 still reads its stale X = 1.

A memory system is **coherent** if:

1. A read by P of X after P's write to X (with no other writes in between) returns P's value (program order).
2. A read by P of X after another processor's write to X returns the new value if the read and write are sufficiently separated in time (write propagation).
3. Writes to the same location are **serialised**: all processors see them in the same order.

**Schemes.** Coherent caches provide **migration** (data moves to the cache using it) and **replication** (shared data copied to several caches).

**Snooping protocols (for SMPs).** Each cache controller monitors (snoops) a shared bus or broadcast medium.

- **Write invalidate** (most common): before writing, a processor broadcasts an invalidate; other copies are invalidated, so the writer has exclusive access. **Write update (broadcast)**: send the new value to all copies (more bandwidth).
- **MSI protocol** states per block: **Modified** (dirty, exclusive), **Shared** (clean, possibly in other caches), **Invalid**.
  - Read miss → fetch block, state S (others in M must write back and go to S).
  - Write to S or I → broadcast invalidate/write miss, state M.
  - Another processor's write miss → go to I (write back if M).
- **MESI** adds **Exclusive** (clean, only copy) so a later write needs no bus transaction; **MOESI** adds **Owned** (dirty but shared; this cache supplies the data). Intel uses MESIF, AMD MOESI.

**Directory-based protocols (for DSM).** A **directory** at each node records, for every memory block it holds, the **state** (uncached, shared, modified/exclusive) and which processors have copies (a **bit vector** of sharers). Messages go point-to-point to only the caches involved, rather than broadcast, so it scales.

- Node roles: **local node** (requesting processor), **home node** (where the memory and directory entry live), **remote node** (has a copy).
- Messages: read miss, write miss, invalidate, fetch, fetch/invalidate, data value reply, data write-back.
- Example: a write miss to a shared block → home node sends invalidates to all sharers, replies with data, and records the requester as owner.

**Diagrams.**

*Symmetric shared memory (UMA)*

```dot
rankdir=TB; node[shape=box];
p0[label="P0"];p1[label="P1"];p2[label="P2"];p3[label="P3"];
c0[label="Cache",fillcolor="#fefcbf",color="#b7791f"];c1[label="Cache",fillcolor="#fefcbf",color="#b7791f"];c2[label="Cache",fillcolor="#fefcbf",color="#b7791f"];c3[label="Cache",fillcolor="#fefcbf",color="#b7791f"];
bus[label="Shared bus (snooping)",style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];m[label="Main memory",shape=cylinder];io[label="I/O"];
p0->c0;p1->c1;p2->c2;p3->c3; {c0;c1;c2;c3}->bus[dir=both]; bus->{m;io}[dir=both];
```

*Distributed shared memory (NUMA)*

```dot
rankdir=TB;
subgraph cluster_n1{label="Node 1";style=rounded; a1[label="P + cache"];m1[label="Memory",shape=cylinder];d1[label="Directory",fillcolor="#fefcbf",color="#b7791f"]}
subgraph cluster_n2{label="Node 2";style=rounded; a2[label="P + cache"];m2[label="Memory",shape=cylinder];d2[label="Directory",fillcolor="#fefcbf",color="#b7791f"]}
subgraph cluster_n3{label="Node n";style=rounded; a3[label="P + cache"];m3[label="Memory",shape=cylinder];d3[label="Directory",fillcolor="#fefcbf",color="#b7791f"]}
net[label="Interconnection network",style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];
{d1;d2;d3}->net[dir=both];
```

**Exam tip.** Draw both architectures, explain the coherence problem with an example, the MSI state diagram, and the directory structure and messages.

@topic Performance issues | c2:Q5 (A); a2:A-II Q4
**Sources of cache misses in multiprocessors.** The usual 3 Cs (compulsory, capacity, conflict) plus a fourth: **coherence misses** caused by invalidations from other processors.

- **True sharing misses**: a word is written by one processor and then read by another; the communication is real and unavoidable.
- **False sharing misses**: different processors write and read **different words that happen to be in the same cache block**. The block bounces between caches although no data is actually shared. Larger blocks increase false sharing. Fix: pad and align data so each processor's variables sit in separate blocks.

**Example (H&P).** x1 and x2 are in the same block, initially shared by P1 and P2. Time 1: P1 writes x1 → true sharing miss (P2 had read x1 earlier). Time 2: P2 reads x2 → false sharing miss (x2 was not changed by P1 but the block was invalidated). Classifying each access this way shows which misses are avoidable.

**Effects shown by workload studies** (commercial OLTP, scientific codes):

- Increasing cache size reduces capacity and conflict misses but **not** true sharing misses, which become dominant; the OLTP workload's coherence misses stay significant.
- Increasing the processor count increases true and false sharing misses.
- Larger blocks reduce true sharing misses for some programs but increase false sharing.
- Instruction misses matter in commercial workloads (large code).

**Other performance issues.**

- **Bus or interconnect contention** in SMPs: limits scalability as all coherence traffic is broadcast.
- **Remote memory latency** in DSM (hundreds of cycles): programs and operating systems must place data near the processor using it (NUMA-aware allocation).
- **Directory overhead**: storage for bit vectors grows with processors × memory blocks; solutions include limited pointers, coarse vectors and sparse directories.
- **Synchronisation overhead** and load imbalance.
- **Communication-to-computation ratio** of the application.

**Diagram.**

*MSI coherence states*

```dot
rankdir=LR; node[shape=circle,width=0.9,fixedsize=true];
I[label="I\nInvalid"];S[label="S\nShared"];M[label="M\nModified",fillcolor="#fefcbf",color="#b7791f"];
I->S[label="read miss"]; S->M[label="write\n(send invalidate)"]; I->M[label="write miss"]; M->S[label="other's read\n(write back)"]; S->I[label="other's write"]; M->I[label="other's write\n(write back)"];
```

**Exam tip.** Define the 4th C, explain true versus false sharing with the H&P example, and summarise how cache size, block size and processor count affect each miss type.

@topic Synchronisation issues | c2:Q8 (B); a2:A-II Q4
**Why hardware primitives are needed.** Processes must coordinate (locks, barriers). Building these from ordinary loads and stores is slow and complex, so hardware provides **atomic read-modify-write** operations.

**Basic hardware primitives.**

- **Atomic exchange (swap)**: exchange a register value with a memory value atomically. Lock: 0 = free, 1 = locked; swap 1 in; if you get 0 back, you have the lock.
- **Test-and-set**: test a value and set it if the test passes.
- **Fetch-and-increment**: return the value of a memory location and increment it atomically (useful for counters and ticket locks).
- **Load linked / store conditional (LL/SC)**: LL loads a value and remembers its address; SC stores only if no other write to that address occurred since the LL (returns 1 for success, 0 for failure). Simpler to pipeline because it is two instructions; used in MIPS, ARM, RISC-V, POWER. Example atomic exchange:

```
try: MOV  R3,R4      ; value to store
     LL   R2,0(R1)   ; load linked
     SC   R3,0(R1)   ; store conditional
     BEQZ R3,try     ; retry if SC failed
     MOV  R4,R2      ; old value
```

- **Compare-and-swap (CAS)**: x86 `CMPXCHG`.

**Spin locks.** A processor loops trying to get the lock.

- Naive: repeatedly do an atomic exchange. Each attempt is a write, causing invalidations and heavy bus traffic.
- **Test-and-test-and-set**: spin on an ordinary **read** of the lock in the local cache (no bus traffic while it is held); only when it reads 0 (released) try the atomic exchange:

```
lockit: LD    R2,0(R1)    ; read lock (spins in cache)
        BNEZ  R2,lockit   ; not free, spin
        DADDUI R2,R0,#1
        EXCH  R2,0(R1)    ; atomic swap
        BNEZ  R2,lockit   ; someone else got it
```

When the lock is released, all spinners miss and race; contention is still a problem with many processors.

- Better scalable locks: **exponential back-off**, **ticket locks** (fetch-and-increment), **queuing locks** (e.g. MCS), where each waiter spins on its own location.

**Barriers.** All processes must arrive before any proceeds.

- **Simple centralised barrier**: a counter protected by a lock; the last to arrive sets a release flag. Problem: a fast process can re-enter the barrier before others have left it.
- **Sense-reversing barrier**: each process keeps a local sense that flips each time; processes wait until the global release flag equals their local sense, so consecutive barriers do not interfere.
- **Tree (combining) barriers**: processes combine in a tree, reducing contention on a single counter from O(n) to O(log n) levels.

**Exam tip.** Describe each primitive with LL/SC code, explain why test-and-test-and-set reduces traffic, and describe sense-reversing and tree barriers.

@topic Models of memory consistency | c2:Q2; c2:Q5 (B); a2:A-II Q5; e:Q14 (B)
**Coherence versus consistency.** Coherence defines the behaviour of reads and writes to the **same** location. **Consistency** defines **when a write becomes visible** to other processors relative to reads and writes of **other** locations, i.e. the allowed order of memory operations.

**Example.**

```
P1: A = 0; ... A = 1; L1: if (B == 0) ...
P2: B = 0; ... B = 1; L2: if (A == 0) ...
```

Under intuitive ordering, both ifs cannot be true. But if writes are buffered (writes delayed while reads proceed), both P1 and P2 might read the old 0 values: both conditions true.

**Sequential consistency (SC, Lamport).** The result of any execution is the same as if all processors' accesses were executed in **some sequential order**, and each processor's accesses appear in **program order**. Simple to reason about, but forbids many hardware optimisations: a processor must delay each access until the previous one completes (e.g. wait for invalidations to finish before continuing after a write).

**Relaxed consistency models** allow some reordering, identified by which orders are relaxed:

| Model | Relaxes | Notes |
|---|---|---|
| **Total store order (TSO) / processor consistency** | W → R (a read may bypass an earlier write to another address, e.g. through a write buffer) | x86, SPARC TSO |
| **Partial store order (PSO)** | W → R and W → W | writes to different locations may complete out of order |
| **Weak ordering** | all orders (R → R, R → W, W → R, W → W) between synchronisation points | ordering enforced only at synchronisation operations (fences) |
| **Release consistency** | as weak ordering, but distinguishes **acquire** (before entering a critical section) and **release** (on leaving); accesses after acquire wait for it, release waits for earlier accesses | ARM, POWER, RISC-V-style models with acquire/release |

**Fences (memory barriers)** force ordering where needed in relaxed models.

**The programmer's view: data-race-free programs.** If a program is **synchronised** (every access to shared data is ordered by synchronisation operations, i.e. there are no data races), then on a relaxed machine it behaves as if **sequentially consistent** ("SC for DRF"). So most programmers just use locks properly; only those writing synchronisation libraries need to know the model in detail. Language memory models (C++11, Java) follow this idea.

**Exam tip.** Distinguish coherence and consistency, use the two-processor example, define SC, give the table of relaxed models, and state the DRF guarantee.

@topic Software and hardware multithreading; SMT and CMP | c2:Q6 (A); c2:Q6 (B); a3:A-III Q1; e:Q4; e:Q9 (A)
**Software multithreading.** Programs are divided into threads (by the programmer, compiler or runtime, e.g. POSIX threads, OpenMP). The operating system schedules threads onto cores and switches between them on time slices or blocking events; a switch costs thousands of cycles. This gives **thread-level parallelism (TLP)**.

**Hardware multithreading.** The processor keeps **multiple thread contexts** (separate PCs, register files, page table pointers) so it can switch between threads very quickly or run them together, hiding stalls such as cache misses. Functional units and caches are shared.

| Type | How | Pros | Cons |
|---|---|---|---|
| **Fine-grained** | switch threads **every cycle** (interleave, skipping stalled threads) | hides short and long stalls | slows each single thread |
| **Coarse-grained** | switch only on **costly stalls** (e.g. L2/L3 miss) | single thread runs at full speed | pipeline start-up cost on each switch; does not hide short stalls |
| **Simultaneous multithreading (SMT)** | in a multiple-issue out-of-order core, **issue instructions from several threads in the same cycle** | fills empty issue slots (both vertical and horizontal waste) | more complex; threads compete for caches and queues |

Examples: Sun Niagara (fine-grained), early IBM RS64 (coarse-grained), Intel Hyper-Threading and IBM POWER (SMT, 2–8 threads per core).

**Issue-slot picture.** In a superscalar running one thread, many slots are empty. Coarse-grained fills empty cycles after long stalls; fine-grained fills cycles with other threads but still leaves horizontal waste; SMT fills both.

**Chip multiprocessors (CMP, multicore).** Several complete cores on one chip, each possibly with SMT, sharing a last-level cache and memory controllers.

**SMT versus CMP.**

| SMT | CMP (multicore) |
|---|---|
| one core shared by threads | separate cores |
| low extra hardware (about 5–10% area) | duplicates whole cores |
| throughput gains of about 10–30% typical | near-linear throughput scaling for parallel workloads |
| threads interfere in caches and queues | less interference, more total resources |
| helps when single thread leaves resources idle | helps when there are many threads |

Modern processors combine both: multicore chips with 2-way SMT per core.

**Diagrams.**

*Issue slots in each kind of multithreading*

```plot
fig.set_size_inches(6.2,2.6)
cols={'A':'#3182ce','B':'#dd6b20','C':'#38a169','D':'#805ad5','.':'#ffffff'}
grids={'Superscalar':['AA..','A...','....','AA.A'],'Coarse MT':['AA..','A...','BBB.','BB..'],'Fine MT':['AA..','BB..','C...','D.D.'],'SMT':['AABC','ABBD','CCAD','DBAC']}
for gi,(name,g) in enumerate(grids.items()):
    for r,row in enumerate(g):
        for c,ch in enumerate(row):
            ax.add_patch(plt.Rectangle((gi*5+c,3-r),0.9,0.9,facecolor=cols[ch],edgecolor='#a0aec0'))
    ax.text(gi*5+1.9,4.2,name,ha='center',fontsize=10)
ax.set_xlim(-0.3,19.5);ax.set_ylim(-0.3,4.8);ax.axis('off');ax.text(0,-0.25,'Columns = issue slots, rows = cycles, colour = thread, white = idle slot',fontsize=8.5)
```

*SMT and CMP*

```dot
rankdir=TB;
subgraph cluster_s{label="SMT core";style=rounded; t[shape=record,label="{T0|T1|T2}",fillcolor="#fefcbf",color="#b7791f"]; sp[label="Shared pipeline, ROB,\nfunctional units, caches"]; t->sp}
subgraph cluster_c{label="CMP (4 cores)";style=rounded; c3[label="Core 3\nL1"];c2[label="Core 2\nL1"];c1[label="Core 1\nL1"];c0[label="Core 0\nL1"]; l2[label="Shared L2 / L3",fillcolor="#e6fffa",color="#2c7a7b",width=3]; {c0;c1;c2;c3}->l2}
```

**Exam tip.** Define software and hardware multithreading, compare fine, coarse and SMT with the issue-slot diagram, and contrast SMT and CMP in a table.

@topic Design issues and case studies | c2:Q8 (A); a3:A-III Q2; e:Q9 (B)
**Design issues for SMT and multicore processors.**

1. **Resource sharing policies in SMT**: which structures are shared (caches, functional units, issue queues, ROB) and which are duplicated (PCs, architectural registers, return stacks); partitioning to prevent one thread hogging resources.
2. **Fetch policy**: which thread to fetch from each cycle. **ICOUNT** (favour threads with the fewest instructions in the front-end/queues) improves throughput and fairness. A **preferred thread** approach favours one thread for single-thread performance.
3. **Register file**: needs physical registers for all threads' architectural state plus renaming, so it grows; larger files are slower and may need extra pipeline stages.
4. **Caches**: shared caches suffer conflicts between threads; need larger caches or partitioning; coherence among cores' private caches.
5. **Interconnect**: buses (simple, poor scaling), rings (Intel), meshes (many-core chips), crossbars (Niagara).
6. **Memory bandwidth**: more cores need more bandwidth; multiple memory controllers, high-bandwidth memory.
7. **Power and thermal limits**: not all cores can run at full speed (dark silicon); DVFS per core, turbo modes.
8. **Heterogeneity**: mixing big and small cores for efficiency.

**Case studies.**

- **Sun UltraSPARC T1 (Niagara, 2005)**: 8 simple in-order cores, each with **4 threads, fine-grained multithreading**, sharing an L2 via a crossbar; one FPU for the chip. Designed for **throughput** on server workloads with many threads and frequent cache misses, at low power. T2 doubled to 8 threads per core.
- **Intel Core i7**: 4–8+ wide out-of-order cores, each with **2-way SMT (Hyper-Threading)**, private L1 and L2, a shared L3 on a ring, integrated memory controller; turbo boost. Balances single-thread and multithread performance.
- **IBM POWER7/8/9**: 8–12+ cores, SMT up to 4 then **8 threads per core**, large eDRAM caches, very high memory bandwidth, for enterprise servers.
- **ARM big.LITTLE / DynamIQ**: heterogeneous multicore: high-performance "big" cores and energy-efficient "little" cores with the same ISA; the scheduler moves tasks between them based on load, saving battery in phones. Apple's performance and efficiency cores are a similar idea.

**Diagram.**

*A four-core CMP*

```dot
rankdir=TB; node[shape=record];
c0[label="{Core 0|L1 I / D|L2}"];c1[label="{Core 1|L1 I / D|L2}"];c2[label="{Core 2|L1 I / D|L2}"];c3[label="{Core 3|L1 I / D|L2}"];
r[label="Ring / mesh interconnect",shape=box,style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];l3[label="Shared L3 cache",shape=box,fillcolor="#e6fffa",color="#2c7a7b",width=4];
mc[label="Memory controllers",shape=box];io[label="I/O links",shape=box];
{c0;c1;c2;c3}->r[dir=both]; r->l3[dir=both]; l3->{mc;io}[dir=both];
```

**Exam tip.** List the design issues with one line each, then describe two or three case studies and what each optimises for.

@unit MEMORY AND I/O
@topic Cache performance; reducing miss penalty and miss rate | c2:Q3; c2:Q7 (A); a3:A-III Q3; e:Q10 (A); e:Q15 (B)
**Average memory access time (AMAT).** AMAT = Hit time + Miss rate × Miss penalty.

**Example.** Hit time 1 cycle, miss rate 5%, miss penalty 100 cycles: AMAT = 1 + 0.05 × 100 = **6 cycles**.

**The 3 Cs of misses** (plus coherence in multiprocessors):

- **Compulsory (cold)**: first access to a block.
- **Capacity**: the cache cannot hold all blocks needed.
- **Conflict (collision)**: too many blocks map to the same set.

**Reducing miss penalty.**

1. **Multilevel caches**: a small fast L1 plus a larger L2 (and L3). AMAT = Hit time_L1 + Miss rate_L1 × (Hit time_L2 + Miss rate_L2 × Miss penalty_L2).
   - **Example**: L1 hit 1 cycle, L1 miss rate 4%, L2 hit 10 cycles, L2 **local** miss rate 50%, memory 200 cycles: AMAT = 1 + 0.04 × (10 + 0.5 × 200) = 1 + 0.04 × 110 = **5.4 cycles**. **Global** L2 miss rate = 0.04 × 0.5 = 2%.
   - Multilevel **inclusion** versus **exclusion** policies.
2. **Critical word first and early restart**: send the requested word first (or restart as soon as it arrives) rather than waiting for the whole block.
3. **Giving priority to read misses over writes**: with a write buffer, reads need not wait for pending writes (check the buffer for conflicts).
4. **Merging write buffer**: combine writes to the same block into one buffer entry, using memory bandwidth better.
5. **Victim cache**: a small fully associative cache holding recently discarded blocks; checked on a miss; very effective against conflict misses in direct-mapped caches.

**Reducing miss rate.**

1. **Larger block size**: fewer compulsory misses (spatial locality) but more conflict misses and higher miss penalty; best block size depends on cache size and memory latency.
2. **Larger caches**: fewer capacity misses but longer hit time and higher cost and power.
3. **Higher associativity**: fewer conflict misses; "2:1 rule of thumb": a direct-mapped cache of size N has about the same miss rate as a 2-way cache of size N/2; 8-way is nearly as good as fully associative. Costs: longer hit time.
4. **Way prediction and pseudo-associative caches** (also hit-time techniques).
5. **Compiler optimisations**: loop interchange (access arrays in memory order), blocking (work on sub-blocks that fit in the cache, e.g. blocked matrix multiplication), merging arrays, loop fusion.
6. **Hardware prefetching** (fetch the next block(s) on a miss, stream buffers) and **compiler-controlled prefetching** (prefetch instructions inserted ahead of use).

**Reducing miss penalty or miss rate via parallelism**: **non-blocking (lockup-free) caches** that continue serving hits during a miss ("hit under miss", "miss under miss").

**Diagram.**

*Memory hierarchy*

```dot
rankdir=LR; c[label="Core"];l1[label="L1 I / D\n32–64 KB\n~4 cycles"];l2[label="L2\n256 KB–2 MB\n~12 cycles"];l3[label="L3 (shared)\n8–64 MB\n~40 cycles"];d[label="DRAM\nGBs\n~200+ cycles",shape=cylinder];
c->l1->l2->l3->d;
```
*Moving right: slower, larger and cheaper per bit.*

**Exam tip.** Write the AMAT formula with a numeric multilevel example, define the 3 Cs, and list techniques for miss penalty and miss rate with one line each.

@topic Reducing hit time | c2:Q7 (B); a3:A-III Q3
**Why hit time matters.** L1 hit time often sets the processor clock rate or adds pipeline stages; it is paid on every access.

**Techniques.**

1. **Small and simple first-level caches**: smaller caches are faster (shorter wires, smaller decoders); direct-mapped or low-associativity caches overlap the tag check with data transmission. L1 caches have stayed at about 32–64 KB for years.
2. **Avoiding address translation during indexing**:
   - Using a physical address requires the TLB first, adding delay.
   - **Virtual caches** (indexed and tagged with virtual addresses) avoid translation but have problems: process switches (flush or add process ID tags), **aliases/synonyms** (two virtual addresses for the same physical address), I/O uses physical addresses.
   - **Virtually indexed, physically tagged (VIPT)**: index the cache with the page-offset bits (identical in virtual and physical addresses) while the TLB translates in parallel; compare with the physical tag. Limits cache size per way to the page size (size ≤ page size × associativity), one reason L1 caches are associative.
3. **Way prediction**: extra bits predict which way of a set-associative cache will hit, so only that way is accessed first, giving direct-mapped speed most of the time (accuracy about 85–90%+). Saves energy too.
4. **Pipelined cache access**: spread the cache access over several pipeline stages, allowing a faster clock; increases latency in cycles (larger branch and load penalties) but not bandwidth.
5. **Trace cache** (Pentium 4): stores dynamic sequences of decoded instructions (including taken branches) rather than static memory blocks, to deliver more instructions per cycle; complex and less space-efficient. Modern processors use **micro-op caches** with a similar purpose.
6. **Multibanked caches** increase bandwidth (independent banks accessed in parallel).

**Exam tip.** Explain each technique with its trade-off, especially VIPT and the size constraint, and way prediction.

@topic Main memory performance and memory technology | c2:Q7 (B); a3:A-III Q4; e:Q5; e:Q10 (B)
**Main memory performance measures.**

- **Latency**: access time (from request to data) and cycle time (minimum time between requests).
- **Bandwidth**: bytes per second.

**Basic organisation example.** 4 cycles to send the address, 56 cycles access time per word, 4 cycles to send a word; block of 4 words, one word wide: miss penalty = 4 × (4 + 56 + 4) = **256 cycles**, bandwidth = 16 bytes / 256 cycles = 1/16 byte per cycle.

**Improving memory performance.**

1. **Wider memory**: fetch several words at once. For a 4-word-wide memory: 4 + 56 + 4 = 64 cycles; bandwidth 1/4 byte per cycle. Costs: wider bus, multiplexer on the cache side, larger minimum memory increment.
2. **Interleaved memory (banks)**: words spread across banks (word i in bank i mod 4); send one address, all banks access in parallel, then send words one at a time: 4 + 56 + 4 × 4 = **76 cycles**, about 0.2 bytes per cycle, without a wide bus.
3. **Independent memory banks**: multiple memory controllers, allowing several independent accesses (useful for non-blocking caches and multiprocessors).
4. Avoiding bank conflicts (prime number of banks, address mapping).

**Memory technologies.**

| Technology | Features |
|---|---|
| **SRAM** | 6 transistors per bit; no refresh; fast; used in caches; low density, high cost |
| **DRAM** | 1 transistor + capacitor per bit; dense and cheap; must be **refreshed** (every few ms); address multiplexed into row (RAS) and column (CAS); row buffer allows faster repeated access to an open row |
| **SDRAM** | synchronous DRAM with a clock, burst transfers |
| **DDR SDRAM** (DDR3, DDR4, DDR5) | transfers on both clock edges; higher bandwidth, lower voltage over generations; DIMMs and banks |
| **GDDR** | graphics DRAM with wide, fast interfaces |
| **HBM (high-bandwidth memory)** | DRAM dies stacked in 3D with through-silicon vias, very wide interface next to the processor on an interposer; used in GPUs and AI accelerators |
| **Flash (NAND)** | non-volatile EEPROM; reads fast, writes slower, must erase in blocks; limited write endurance (wear levelling); used in SSDs and phones |
| **Emerging non-volatile memories** | phase-change memory, 3D XPoint (Optane, discontinued), MRAM, ReRAM |

**Dependability of memory.** Soft errors from cosmic rays are handled by **ECC** (e.g. SEC-DED Hamming codes); **Chipkill** survives the failure of a whole DRAM chip.

**Exam tip.** Work the basic, wide and interleaved miss-penalty example, and give the memory technology table with SRAM versus DRAM differences.

@topic Types of storage devices | c2:Q9 (A); a3:A-III Q4
**Magnetic disks (HDD).** Platters coated with magnetic material rotate at 5400–15000 RPM; read/write heads on an arm move across **tracks**; each track is divided into **sectors** (512 bytes or 4 KB); the set of tracks under all heads is a **cylinder**.

**Disk access time** = seek time + rotational latency + transfer time + controller overhead (+ queuing delay).

- **Seek time**: move the arm to the track (average quoted around 3–10 ms; real average often less due to locality).
- **Rotational latency**: average half a rotation = 0.5 / (RPM/60).
- **Transfer time**: size / transfer rate.

**Example.** Read a 512-byte sector: average seek 5 ms, 10 000 RPM, transfer rate 100 MB/s, controller overhead 0.1 ms.

- Rotational latency = 0.5 / (10 000/60) s = **3.0 ms**.
- Transfer = 512 B / 100 MB/s ≈ 0.005 ms.
- Total ≈ 5 + 3 + 0.005 + 0.1 ≈ **8.1 ms**.

Features: zoned bit recording (more sectors on outer tracks), caches in the drive, command queuing and scheduling (shortest seek first, elevator).

**Solid-state drives (SSD).** NAND flash with a controller (flash translation layer, wear levelling, garbage collection, error correction). No moving parts: access times of tens of microseconds, much higher random I/O rates, lower power, more resistant to shock; higher cost per GB than HDD; limited write endurance. Interfaces SATA and NVMe (PCIe) for high bandwidth.

**Optical disks.** CD, DVD, Blu-ray: data stored as pits read by a laser; cheap, removable, used for distribution and archiving; slow.

**Magnetic tape.** Sequential access, very high capacity and lowest cost per GB, long life; used for backup and archives (LTO tapes, tape libraries).

**Comparison.**

| Device | Access time | Cost per GB | Use |
|---|---|---|---|
| DRAM | ~50–100 ns | highest | main memory |
| SSD | ~25–100 µs | medium | primary storage |
| HDD | ~5–10 ms | low | bulk storage |
| Tape | seconds to minutes | lowest | archive |

**Exam tip.** Describe disk structure, give the access time formula with a worked example, and compare HDD, SSD, optical and tape.

@topic Buses, RAID, reliability, availability, dependability | c2:Q4; c2:Q9 (A); c2:Q9 (B); a3:A-III Q5; e:Q15 (A)
**Buses (I/O interconnects).** Shared communication paths with **data lines** and **control lines** (address, commands, timing).

- Types: processor-memory buses (short, fast, design-specific), I/O buses (long, standard, many devices), backplane buses.
- **Synchronous** buses use a clock (fast, but limited length and all devices at the same rate); **asynchronous** buses use a handshaking protocol (any speed, any length).
- **Bus arbitration** (who becomes master): daisy chain (priority by position, simple but unfair), centralised parallel arbitration, distributed arbitration by self-selection (each device has a priority code) or collision detection.
- **Split transactions** release the bus while waiting for a slow response, improving bandwidth.
- Modern systems use point-to-point serial links (PCI Express, SATA, USB) and switches rather than shared parallel buses.

**I/O to processor interfaces.**

- **Polling**: the processor checks device status repeatedly (simple, wastes cycles).
- **Interrupt-driven I/O**: the device interrupts the processor when ready.
- **DMA (direct memory access)**: a DMA controller transfers blocks between device and memory without the processor, interrupting only at the end; the processor sets up address, count and direction.

**Dependability terms.**

- **Fault** (defect), **error** (wrong internal state caused by a fault), **failure** (the service deviates from its specification).
- **Reliability**: continuous service without failure, measured by **MTTF**. **Failure rate** = 1/MTTF; FIT = failures per 10⁹ hours.
- **Availability** = **MTTF / (MTTF + MTTR)** (MTTF + MTTR = MTBF).
- Example: MTTF 1 000 000 h, MTTR 24 h: availability = 1 000 000 / 1 000 024 ≈ **0.999976** (about 99.998%).
- A system of n independent components fails at the sum of their failure rates: MTTF_system = 1 / Σ(1/MTTFᵢ).
- Improving dependability: fault avoidance, fault tolerance (redundancy), error removal, error forecasting.

**RAID (redundant arrays of inexpensive/independent disks).** Use many disks for bandwidth and add redundancy for dependability.

| Level | Method | Redundancy overhead | Notes |
|---|---|---|---|
| RAID 0 | striping, no redundancy | 0 | high performance, no protection |
| RAID 1 | mirroring | 100% (2 copies) | simple, fast reads, high cost |
| RAID 2 | bit-level with Hamming ECC | several check disks | not used |
| RAID 3 | bit/byte-interleaved parity on one disk | 1 disk | good for large sequential transfers; one access at a time |
| RAID 4 | block-interleaved parity on one disk | 1 disk | small reads independent; parity disk is a write bottleneck |
| RAID 5 | block-interleaved **distributed** parity | 1 disk's capacity | parity spread across disks removes the bottleneck; very common |
| RAID 6 | distributed double parity (P + Q) | 2 disks' capacity | survives two failures (important with large disks and long rebuilds) |
| RAID 10 (1+0) | stripe across mirrored pairs | 100% | high performance and protection |

**Small write in RAID 4/5.** New parity = old parity ⊕ old data ⊕ new data: read old data and old parity, write new data and new parity (4 disk accesses) rather than reading the whole stripe.

**Diagrams.**

*RAID levels*

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="0" cellspacing="14"><tr>
<td><table border="0" cellborder="1" cellspacing="0" cellpadding="6"><tr><td colspan="3" bgcolor="#2b6cb0"><font color="white">RAID 0 (striping)</font></td></tr><tr><td bgcolor="#e8f4fd">D0</td><td bgcolor="#e8f4fd">D1</td><td bgcolor="#e8f4fd">D2</td></tr><tr><td bgcolor="#e8f4fd">D3</td><td bgcolor="#e8f4fd">D4</td><td bgcolor="#e8f4fd">D5</td></tr><tr><td>Disk 1</td><td>Disk 2</td><td>Disk 3</td></tr></table></td>
<td><table border="0" cellborder="1" cellspacing="0" cellpadding="6"><tr><td colspan="2" bgcolor="#2b6cb0"><font color="white">RAID 1 (mirroring)</font></td></tr><tr><td bgcolor="#e8f4fd">D0</td><td bgcolor="#e6fffa">D0 copy</td></tr><tr><td bgcolor="#e8f4fd">D1</td><td bgcolor="#e6fffa">D1 copy</td></tr><tr><td>Disk 1</td><td>Disk 2</td></tr></table></td>
<td><table border="0" cellborder="1" cellspacing="0" cellpadding="6"><tr><td colspan="4" bgcolor="#2b6cb0"><font color="white">RAID 5 (distributed parity)</font></td></tr><tr><td bgcolor="#e8f4fd">D0</td><td bgcolor="#e8f4fd">D1</td><td bgcolor="#e8f4fd">D2</td><td bgcolor="#fefcbf">P0</td></tr><tr><td bgcolor="#e8f4fd">D3</td><td bgcolor="#e8f4fd">D4</td><td bgcolor="#fefcbf">P1</td><td bgcolor="#e8f4fd">D5</td></tr><tr><td>Disk 1</td><td>Disk 2</td><td>Disk 3</td><td>Disk 4</td></tr></table></td>
</tr></table>>];
```

*Buses*

```dot
rankdir=TB; cpu[label="CPU"];mem[label="Memory",shape=cylinder];pm[label="Processor–memory bus",style=filled,fillcolor="#2b6cb0",fontcolor=white];br[label="Bridge",fillcolor="#fefcbf",color="#b7791f"];io[label="I/O bus (PCIe, USB, SATA)",style=filled,fillcolor="#2c7a7b",fontcolor=white];
cpu->pm[dir=both]; mem->pm[dir=both]; pm->br->io[dir=both]; io->{d[label="Disks"];n[label="Network"];g[label="Graphics"]}[dir=both];
{rank=same;cpu;pm;mem}
```

**Exam tip.** Define the dependability terms with the availability formula and a numeric example, give the RAID table, and explain the RAID 5 small-write update and why RAID 6 exists.

@topic I/O performance measures and designing an I/O system | c2:Q9 (B); a3:A-III Q5
**I/O performance measures.**

- **Throughput (I/O bandwidth)**: data per second, or **I/Os per second (IOPS)** for transaction workloads.
- **Response time (latency)**: time from request to completion, including queuing.
- There is a **trade-off**: as throughput (utilisation) approaches the maximum, response time rises sharply because of queuing.

**Benchmarks.** TPC-C/TPC-H (transaction and decision support), SPECsfs (file servers), SPECWeb, and I/O microbenchmarks.

**Queuing theory for I/O (M/M/1).** With arrival rate λ and service time Tₛ:

- Utilisation **ρ = λ × Tₛ**.
- Time in queue **T_q = Tₛ × ρ / (1 − ρ)**; response time = T_q + Tₛ.
- Length of queue = λ × T_q (Little's law).
- **Example**: a disk with average service time 20 ms receives 40 I/Os per second: ρ = 40 × 0.02 = 0.8; T_q = 20 × 0.8/0.2 = 80 ms; response time = **100 ms**; average queue length = 40 × 0.08 = 3.2 requests.

**Designing an I/O system (seven steps, H&P).**

1. List the **types of I/O devices** and buses to be connected (or a choice of them).
2. List the **physical requirements** of each device (size, power, connectors, slots).
3. List the **cost** of each device, including its controller.
4. List the **reliability** of each device.
5. Record the **processor resource demands** of each device (instructions and clock cycles to start an I/O, handle interrupts, complete it; also memory stalls from DMA).
6. List the **memory and I/O bus resource demands** of each device.
7. Assess performance and availability of the different organisations: compute throughput by finding the **bottleneck** (the weakest link: processor, memory, bus, controllers or devices), and check response time with queuing models; choose the organisation meeting cost, performance and availability goals.

**Bottleneck analysis example.** A processor can handle 10 000 I/Os per second (OS overhead); the bus carries 50 000; each disk supports 200 I/Os per second and there are 30 disks (6 000 IOPS). The maximum system rate is min(10 000, 50 000, 6 000) = **6 000 IOPS**: the disks are the bottleneck, so adding disks (and controllers) raises throughput until the processor becomes the limit.

**Exam tip.** Define throughput and response time with their trade-off, work an M/M/1 example, list the seven design steps, and show a bottleneck calculation.
