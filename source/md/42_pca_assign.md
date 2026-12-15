
<div class="pb"></div>

## PCA — Assignment I (Long Answers)

### A-I Q1. Explain the fundamentals of computer design. Discuss methods for measuring and reporting computer performance and the quantitative principles of computer design. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (B)</b> (measuring and reporting) and <b>CAT-I Q5 (A)</b> (quantitative principles). Begin with the fundamentals below.</div>

**Task of the computer designer:** determine the important attributes of a new computer and design it to **maximise performance while staying within cost, power and availability constraints**. "Computer architecture" covers **ISA design**, **organisation** (memory system, interconnect, CPU internals — *microarchitecture*) and **hardware** (logic design, packaging).

**Classes of computers:** personal mobile devices (cost, energy, responsiveness), desktops (price-performance), servers (availability, scalability, throughput), clusters/warehouse-scale computers (price-performance, energy, availability), embedded systems (price, energy, application-specific performance).

**Trends that designers must track:** technology (transistor density ~ doubling every 2–3 years, DRAM capacity, flash, disk, network bandwidth), **bandwidth improves much faster than latency**, power and energy (dynamic power ∝ ½ × C × V² × f — the **power wall** ended the clock-rate race), cost (yield, learning curve, volume), dependability.

**Kinds of parallelism:** data-level (DLP) and task-level (TLP) in applications, exploited by ILP, vector/GPU (SIMD), thread-level and request-level parallelism in hardware. **Flynn's taxonomy:** SISD, SIMD, MISD, MIMD.

### A-I Q2. Explain instruction set principles. Discuss the classification of ISA and various issues involved in instruction set design. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (A)</b> (classification) and <b>CAT-I Q6 (B)</b> (comparison). Add the design issues below.</div>

**Issues in instruction set design**

1. **Memory addressing** — byte addressing; **endianness** (little vs big endian); **alignment** of accesses (aligned accesses are faster).
2. **Addressing modes** — register, immediate, displacement (most used), register indirect, indexed, direct/absolute, memory indirect, auto-increment/decrement, scaled. Measurements: displacement and immediate cover ~75–99% of uses; 12–16-bit displacement and 8–16-bit immediate fields suffice.
3. **Type and size of operands** — byte, half-word, word, double word; single and double precision IEEE 754 floating point; packed decimal; vectors (SIMD).
4. **Operations** — arithmetic/logical, data transfer, control, system, floating point, decimal, string, graphics; simple operations (load, branch, compare, add, and, store, move) account for ~95% of executed instructions → favour simple ops.
5. **Control flow instructions** — conditional branches (PC-relative), jumps, procedure call/return; condition evaluation by condition codes, condition registers or compare-and-branch; branch distance mostly within a few hundred instructions.
6. **Encoding** — **variable** (x86: compact code, complex decoding), **fixed** (MIPS/RISC-V: 32-bit, easy decoding and pipelining), **hybrid** (ARM Thumb, RISC-V compressed).
7. **Role of compilers** — regular, orthogonal ISA; provide primitives, not solutions; enough registers (≥ 16 GPRs) for register allocation.

**Example ISA — MIPS/RISC-V:** 32 GPRs, load-store, displacement and immediate addressing, fixed 32-bit instructions in three formats (R, I, J/U).

### A-I Q3. Explain the basic concepts of pipelining. Discuss pipeline hazards, their types, and techniques for pipeline implementation. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b> (hazards and solutions) and part A of <b>CAT-I Q8 (B)</b> (five-stage implementation). Begin with the concepts below.</div>

**Pipelining** — an implementation technique where multiple instructions are **overlapped** in execution, like an assembly line. Each stage completes part of an instruction; throughput = one instruction per cycle ideally, though each instruction's latency is not reduced (it slightly increases due to pipeline register overhead).

**Speedup:** for k stages and n instructions, time = (k + n − 1) cycles vs. n × k unpipelined → speedup → k for large n.
*Example:* unpipelined machine with 1 ns clock; ALU (40%) and branch (20%) instructions take 4 cycles, memory instructions (40%) take 5 cycles → average = 1 ns × (0.6 × 4 + 0.4 × 5) = 4.4 ns. Pipelining adds 0.2 ns overhead → clock 1.2 ns, one instruction per cycle → speedup = 4.4/1.2 = **3.7**.

**Limits:** pipeline register overhead, clock skew, imbalance between stages, hazards.

### A-I Q4. Explain multicycle operations in pipelined processors. Discuss the challenges involved in handling multicycle operations. <span class="m a">Assignment</span>

<div class="ref">Write part B of <b>CAT-I Q8 (B)</b> (FP pipeline, latencies, structural/WAW hazards, imprecise exceptions). Add the example stall diagram below.</div>

```
MUL.D F0, F4, F6     IF ID M1 M2 M3 M4 M5 M6 M7 MEM WB
ADD.D F2, F0, F8        IF ID st st st st st st A1 A2 A3 A4 MEM WB
S.D   F2, 0(R2)            IF st st st st st st ID EX st st st MEM
```

ADD.D waits for F0 (RAW, 6 stalls with forwarding); S.D waits for F2. Compiler scheduling and loop unrolling place independent instructions in these stall slots.

### A-I Q5. Explain Instruction Level Parallelism with dynamic approaches. Discuss dynamic scheduling and dynamic hardware prediction techniques. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q3</b>, <b>CAT-I Q9 (A)</b> (Tomasulo) and part A of <b>CAT-I Q9 (B)</b> (dynamic branch prediction). Add the ILP concepts and scoreboard note below.</div>

**ILP concepts:** a basic block (straight-line code without branches) has only 3–6 instructions, so ILP must be found **across basic blocks**, e.g., loop-level parallelism. **Dependences:** *data* (true), *name* (anti, output — removed by renaming) and *control* dependences. Hazards arise when dependent instructions are close enough to overlap.

**Scoreboarding (CDC 6600):** centralised table tracking functional unit status, instruction status and register result status; four stages — issue (check structural & WAW), read operands (wait for RAW), execute, write result (wait for WAR). Allows out-of-order execution but **no renaming** — stalls on WAR/WAW. Tomasulo improves on it with reservation stations and CDB.

<div class="pb"></div>

## PCA — Assignment II (Long Answers)

### A-II Q1. Explain the compiler techniques used for exposing ILP. Discuss Static Branch Prediction and VLIW architecture with suitable examples. <span class="m a">Assignment</span>

**1. Basic pipeline scheduling and loop unrolling**

```
Loop: L.D    F0, 0(R1)      ; F0 = array element
      ADD.D  F4, F0, F2     ; add scalar
      S.D    F4, 0(R1)
      DADDUI R1, R1, #-8
      BNE    R1, R2, Loop
```

Latencies: FP ALU → FP ALU 3 cycles, FP ALU → store 2, load → FP ALU 1.

- *Unscheduled:* 9 cycles per iteration (stalls after L.D, two after ADD.D, one after DADDUI, branch).
- *Scheduled* (move DADDUI up, adjust S.D offset): **7 cycles** per iteration (3 for the work, 4 overhead/stalls).
- *Unrolled 4 times + scheduled:* use different registers (F0, F6, F10, F14…) for each copy, remove 3 branches and 3 DADDUIs → 14 cycles for 4 elements = **3.5 cycles per element**.

Steps of unrolling: determine iterations are independent; use different registers (renaming); remove extra tests and branches; adjust offsets; check that loads and stores of different iterations are independent; schedule.
Limits: code size growth, register pressure, unknown loop counts (need a cleanup loop).

**2. Static branch prediction**

- *Predict taken / not taken* for all branches (misprediction 34% avg for SPEC with "always taken").
- *Direction-based:* backward branches taken (loops), forward branches not taken.
- **Profile-based prediction** — run the program with sample input, record branch behaviour, encode a hint bit; misprediction 5–22% across SPEC (FP programs better).
- Helps the compiler schedule instructions from the likely path into delay slots or speculative positions.

**3. VLIW (Very Long Instruction Word)**

- Compiler packs **multiple independent operations** into one long instruction; e.g., 5 slots: 2 memory, 2 FP, 1 integer/branch.
- **Example — unroll the loop 7 times:**

| Mem ref 1 | Mem ref 2 | FP op 1 | FP op 2 | Int/branch |
|---|---|---|---|---|
| L.D F0 | L.D F6 | | | |
| L.D F10 | L.D F14 | | | |
| L.D F18 | L.D F22 | ADD.D F4 | ADD.D F8 | |
| L.D F26 | | ADD.D F12 | ADD.D F16 | |
| | | ADD.D F20 | ADD.D F24 | DADDUI |
| S.D F4 | S.D F8 | ADD.D F28 | | |
| S.D F12 | S.D F16 | | | |
| S.D F20 | S.D F24 | | | BNE |
| S.D F28 | | | | |

  7 iterations in 9 cycles → **1.29 cycles per element**; 23 operations in 45 slots (51% efficiency).
- **Problems:** code size (unrolling + empty slots), **lock-step** execution (a stall in one unit stalls all), binary compatibility across implementations, need for large register files. **EPIC (Itanium)** added predication, speculative loads and instruction groups to address these.

### A-II Q2. Describe the advanced compiler support and hardware techniques used to expose more parallelism in modern processors. Explain their importance. <span class="m a">Assignment</span>

**Compiler support**

1. **Detecting and enhancing loop-level parallelism** — dependence analysis: a **loop-carried dependence** exists if an iteration uses a value from an earlier one. **GCD test:** for accesses X[a·i + b] and X[c·i + d], a dependence may exist only if GCD(c, a) divides (d − b).
   *Example:* `for i: X[2i+3] = X[2i] * 5;` a = 2, b = 3, c = 2, d = 0 → GCD = 2 does not divide −3 → **no dependence**; iterations can run in parallel.
2. **Eliminating dependent computations** — copy propagation, tree-height reduction (`(a+b)+(c+d)` instead of `((a+b)+c)+d`), recurrence transformations.
3. **Software pipelining** — reorganise loops so each new iteration takes instructions from different original iterations (symbolic loop unrolling); less code growth than unrolling.

<pre>
 Iter 0: L  A  S
 Iter 1:    L  A  S          steady-state kernel: S(i) A(i+1) L(i+2)
 Iter 2:       L  A  S
</pre>

4. **Global code scheduling** — move code across branches: **trace scheduling** (select likely path — trace, schedule it as one block, add compensation code on off-trace paths), **superblocks** (single entry, multiple exits; tail duplication).
5. **Hardware support for compiler speculation** — **predicated/conditional instructions** (convert control dependence to data dependence, e.g., `CMOVZ R1, R2, R3`), **poison bits / speculative loads** with check instructions (Itanium ld.s / chk.s), **memory reference speculation** (advanced loads with ALAT).

**Hardware techniques**

1. Dynamic scheduling with register renaming (Tomasulo).
2. Hardware speculation with reorder buffer.
3. Advanced branch prediction (tournament, TAGE) and BTB, return address stack.
4. **Multiple issue** (superscalar 4–8 wide), **integrated instruction fetch unit** (prefetch, multiple branch prediction per cycle).
5. **Value prediction, address aliasing prediction**, memory disambiguation.
6. **Multithreading (SMT)** to use idle issue slots.

**Importance:** ILP gives higher performance **without changing source programs**; compiler and hardware techniques complement each other — compiler sees the whole program but lacks run-time information; hardware sees run-time behaviour (cache misses, branch outcomes) but only a small window.

### A-II Q3. Compare Hardware and Software Speculation mechanisms. Explain their working principles, advantages and limitations with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write part B of <b>CAT-I Q9 (B)</b> (hardware speculation with ROB) and item 5 of <b>A-II Q2</b> (compiler speculation support). Finish with this comparison.</div>

**Software speculation example:**

```
if (A == 0) A = B; else A = A + 4;
```

Compiler moves the load of B above the branch (speculatively) and uses predicated/conditional moves; if the load would cause an exception it is deferred with a poison bit and only raised if the value is actually used.

| Basis | Hardware speculation | Software (compiler) speculation |
|---|---|---|
| Who decides | Processor at run time | Compiler at compile time |
| Mechanism | Branch prediction + Tomasulo + **ROB**, commit in order | Instruction movement across branches, predication, speculative loads, check/fix-up code |
| Disambiguation of memory | Dynamic, exact addresses known | Static, conservative (or advanced loads with checks) |
| Branch prediction | Dynamic, adapts to run-time behaviour | Static/profile-based |
| Exceptions | **Precise**, handled at commit | Need poison bits, sentinel instructions |
| Recovery from misprediction | Flush ROB entries | Compensation/fix-up code |
| Hardware cost | High (ROB, rename registers, complex control, power) | Low hardware; more compiler complexity |
| Code compatibility | Same binary on all implementations | Code tuned for a specific machine |
| Code size | Unchanged | Larger (duplication, compensation) |
| Examples | Intel Core, AMD Zen, ARM Cortex-A | Intel Itanium (EPIC), TI DSPs, Transmeta |

**Advantages of hardware:** handles unpredictable events (cache misses), precise exceptions, compatibility. **Limitations:** power, complexity, limited window. **Advantages of software:** simpler hardware, sees large code regions. **Limitations:** lacks run-time knowledge, code bloat, recompilation needed.

### A-II Q4. Explain Symmetric Shared Memory and Distributed Shared Memory architectures. Compare their features and discuss the performance and synchronisation issues. <span class="m a">Assignment</span>

<div class="ref">Write sections 1–2 of <b>CAT-II Q8 (A)</b> (architectures with snooping and directory protocols), <b>CAT-II Q1</b> (comparison table), <b>CAT-II Q5 (A)</b> (performance issues) and <b>CAT-II Q8 (B)</b> (synchronisation).</div>

### A-II Q5. Explain different models of memory consistency in multiprocessor and multicore architectures. Discuss their importance in parallel processing with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b>. Add the importance points below.</div>

**Importance in parallel processing:** (1) defines correctness of parallel programs — without a clear model the same program could give different results on different machines; (2) determines which hardware optimisations are allowed (write buffers, out-of-order loads, non-blocking caches) — relaxed models give 10–40% higher performance; (3) defines what programmers and compilers must do — insert fences/barriers or use language-level atomics (C++11/Java memory models); (4) affects portability of lock-free algorithms (e.g., a flag-based message passing works on x86 TSO but needs fences on ARM).

<div class="pb"></div>

## PCA — Assignment III (Long Answers)

### A-III Q1. Explain Software and Hardware Multithreading. Describe SMT and CMP architectures with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (A)</b> and <b>CAT-II Q6 (B)</b>.</div>

### A-III Q2. Explain the major design issues in multithreading architectures with suitable case studies. <span class="m a">Assignment</span>

<div class="ref">Write sections 3 and 4 of <b>CAT-II Q8 (A)</b> (design issues + Niagara, Core i7, POWER, big.LITTLE case studies).</div>

### A-III Q3. What is Cache Performance? Explain the techniques used to reduce Cache Miss Penalty, Miss Rate and Hit Time. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> (performance, miss penalty, miss rate) and the first part of <b>CAT-II Q7 (B)</b> (hit time). Add the multilevel cache example below.</div>

**Example:** L1 hit 1 cycle, L1 miss rate 4%; L2 hit 10 cycles, local L2 miss rate 50%; memory 200 cycles.
AMAT = 1 + 0.04 × (10 + 0.5 × 200) = 1 + 0.04 × 110 = **5.4 cycles** (vs 1 + 0.04 × 200 = 9 cycles without L2).

### A-III Q4. Explain Main Memory Performance, Memory Technologies and different types of Storage Devices. <span class="m a">Assignment</span>

<div class="ref">Write the second part of <b>CAT-II Q7 (B)</b> (main memory performance and technology) and section 1 of <b>CAT-II Q9 (A)</b> (storage devices).</div>

### A-III Q5. Explain Buses, RAID, Reliability, Availability and Dependability. Also discuss I/O performance measures and the design of an I/O system. <span class="m a">Assignment</span>

<div class="ref">Write sections 2–3 of <b>CAT-II Q9 (A)</b> (RAID, dependability) and <b>CAT-II Q9 (B)</b> (I/O measures, buses, design steps).</div>
