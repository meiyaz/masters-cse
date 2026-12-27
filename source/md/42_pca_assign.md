<div class="pb"></div>

## PCA - Assignment I (Long Answers)

### A-I Q1. Explain the fundamentals of computer design. Discuss methods for measuring and reporting computer performance and the quantitative principles of computer design. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (B)</b> and <b>CAT-I Q5 (A)</b>. Start with the points below.</div>

- **Designer's task:** maximise performance within cost, power and availability limits. Architecture = ISA + organisation (microarchitecture) + hardware.
- **Classes:** mobile devices, desktops, servers, warehouse-scale computers, embedded systems.
- **Trends:** transistor density, bandwidth improving faster than latency, power (P ∝ ½CV²f - the **power wall**), cost, dependability.
- **Parallelism:** data-level and task-level; Flynn's SISD, SIMD, MISD, MIMD.

### A-I Q2. Explain instruction set principles. Discuss the classification of ISA and various issues involved in instruction set design. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (A)</b> and <b>CAT-I Q6 (B)</b>. Add the design issues below.</div>

1. **Memory addressing:** byte addresses, endianness, alignment.
2. **Addressing modes:** register, immediate, displacement (most used), indirect, indexed, auto-increment, scaled.
3. **Operand types:** byte to double word, IEEE 754 floats, vectors.
4. **Operations:** simple ones (load, store, add, branch) are about 95% of use.
5. **Control flow:** PC-relative branches, jumps, call/return; condition codes or compare-and-branch.
6. **Encoding:** variable (x86), fixed (MIPS, RISC-V), hybrid (ARM Thumb).
7. **Compiler needs:** regular ISA, enough registers.

### A-I Q3. Explain the basic concepts of pipelining. Discuss pipeline hazards, their types, and techniques for pipeline implementation. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b> and part A of <b>CAT-I Q8 (B)</b>. Start with the points below.</div>

**Pipelining** overlaps instructions like an assembly line: throughput rises to one per cycle, latency does not fall. k stages, n instructions: k + n − 1 cycles instead of nk.

*Example:* unpipelined average 4.4 ns (1 ns clock, 4–5 cycles); pipelined clock 1.2 ns → speedup **3.7**.

**Limits:** register overhead, clock skew, unbalanced stages, hazards.

### A-I Q4. Explain multicycle operations in pipelined processors. Discuss the challenges involved in handling multicycle operations. <span class="m a">Assignment</span>

<div class="ref">Write part B of <b>CAT-I Q8 (B)</b>. Add the stall example below.</div>

```
MUL.D F0, F4, F6   IF ID M1 M2 M3 M4 M5 M6 M7 MEM WB
ADD.D F2, F0, F8      IF ID st st st st st st A1 A2 A3 A4 MEM WB
```

ADD.D waits 6 cycles for F0 (RAW); scheduling and unrolling fill these slots.

### A-I Q5. Explain Instruction Level Parallelism with dynamic approaches. Discuss dynamic scheduling and dynamic hardware prediction techniques. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q3</b>, <b>CAT-I Q9 (A)</b> and part A of <b>CAT-I Q9 (B)</b>. Add the points below.</div>

- **ILP:** basic blocks hold only 3–6 instructions, so parallelism must be found across blocks (loops). Dependences: data, name (removed by renaming), control.
- **Scoreboarding (CDC 6600):** central table; issue → read operands → execute → write result; out-of-order execution but **no renaming**, so it stalls on WAR/WAW. Tomasulo improves on it.

<div class="pb"></div>

## PCA - Assignment II (Long Answers)

### A-II Q1. Explain the compiler techniques used for exposing ILP. Discuss Static Branch Prediction and VLIW architecture with suitable examples. <span class="m a">Assignment</span>

**1. Scheduling and loop unrolling:**

```
Loop: L.D    F0, 0(R1)
      ADD.D  F4, F0, F2
      S.D    F4, 0(R1)
      DADDUI R1, R1, #-8
      BNE    R1, R2, Loop
```

- Unscheduled: 9 cycles per iteration.
- Scheduled: **7 cycles**.
- Unrolled 4 times and scheduled (new registers per copy, one branch): 14 cycles for 4 elements = **3.5 per element**.

Limits: code growth, register pressure, unknown loop counts.

**2. Static branch prediction:** always taken (34% misses on SPEC); backward taken / forward not taken; **profile-based** hint bits (5–22% misses).

**3. VLIW:** the compiler packs operations into slots (2 memory, 2 FP, 1 integer/branch). Unrolling 7 times:

| Mem 1 | Mem 2 | FP 1 | FP 2 | Int/branch |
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

7 elements in 9 cycles = **1.29 cycles per element**. Problems: code size, lock-step stalls, binary compatibility. EPIC (Itanium) added predication and speculative loads.

### A-II Q2. Describe the advanced compiler support and hardware techniques used to expose more parallelism in modern processors. Explain their importance. <span class="m a">Assignment</span>

**Compiler support:**

1. **Loop-carried dependence analysis** - **GCD test:** for X[a·i + b] and X[c·i + d], a dependence needs GCD(c, a) to divide d − b. `X[2i+3] = X[2i] * 5` → GCD 2 does not divide −3 → **no dependence**.
2. **Removing dependent computations:** copy propagation, tree-height reduction.
3. **Software pipelining:** each loop iteration mixes steps of different original iterations.

| Cycle | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Iteration 0 | L | A | **S** | | |
| Iteration 1 | | L | **A** | S | |
| Iteration 2 | | | **L** | A | S |

*L = load, A = add, S = store. The kernel in cycle 3 runs S(i), A(i+1) and L(i+2) together, overlapping three iterations.*

4. **Global scheduling:** trace scheduling (schedule the likely path, add compensation code); superblocks.
5. **Hardware help for compiler speculation:** predicated instructions (`CMOVZ`), poison bits and speculative loads with checks, advanced loads.

**Hardware techniques:** Tomasulo with renaming; speculation with ROB; advanced predictors and BTB; 4–8-wide issue; memory disambiguation; SMT.

**Importance:** more speed without changing programs; compiler sees the whole program, hardware sees run-time behaviour - they complement each other.

### A-II Q3. Compare Hardware and Software Speculation mechanisms. Explain their working principles, advantages and limitations with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write part B of <b>CAT-I Q9 (B)</b> and item 5 of <b>A-II Q2</b>. Finish with the points below.</div>

**Software example:** in `if (A == 0) A = B; else A = A + 4;` the compiler moves the load of B above the branch; a fault is deferred by a poison bit and raised only if the value is used.

| Basis | Hardware | Software |
|---|---|---|
| Decides | processor at run time | compiler |
| Mechanism | prediction + Tomasulo + ROB | code motion, predication, speculative loads |
| Memory disambiguation | exact, dynamic | conservative |
| Exceptions | precise at commit | poison bits |
| Recovery | flush ROB | fix-up code |
| Hardware cost | high | low |
| Compatibility | same binary everywhere | tuned per machine |
| Examples | Intel Core, AMD Zen | Itanium, DSPs |

### A-II Q4. Explain Symmetric Shared Memory and Distributed Shared Memory architectures. Compare their features and discuss the performance and synchronisation issues. <span class="m a">Assignment</span>

<div class="ref">Write sections 1–2 of <b>CAT-II Q8 (A)</b>, <b>CAT-II Q1</b>, <b>CAT-II Q5 (A)</b> and <b>CAT-II Q8 (B)</b>.</div>

### A-II Q5. Explain different models of memory consistency in multiprocessor and multicore architectures. Discuss their importance in parallel processing with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b>. Add the points below.</div>

**Importance:**

1. Defines correct results of parallel programs on every machine.
2. Decides allowed hardware optimisations (write buffers, out-of-order loads) - relaxed models are 10–40% faster.
3. Tells programmers where fences or atomics are needed (C++11, Java models).
4. Affects portability - flag-based messaging works on x86 TSO but needs fences on ARM.

<div class="pb"></div>

## PCA - Assignment III (Long Answers)

### A-III Q1. Explain Software and Hardware Multithreading. Describe SMT and CMP architectures with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (A)</b> and <b>CAT-II Q6 (B)</b>.</div>

### A-III Q2. Explain the major design issues in multithreading architectures with suitable case studies. <span class="m a">Assignment</span>

<div class="ref">Write sections 3 and 4 of <b>CAT-II Q8 (A)</b>.</div>

### A-III Q3. What is Cache Performance? Explain the techniques used to reduce Cache Miss Penalty, Miss Rate and Hit Time. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> and the first part of <b>CAT-II Q7 (B)</b>. Add the example below.</div>

**Example:** L1 hit 1, miss rate 4%; L2 hit 10, local miss rate 50%; memory 200.
AMAT = 1 + 0.04 × (10 + 0.5 × 200) = **5.4 cycles** (9 cycles without L2).

### A-III Q4. Explain Main Memory Performance, Memory Technologies and different types of Storage Devices. <span class="m a">Assignment</span>

<div class="ref">Write the second part of <b>CAT-II Q7 (B)</b> and section 1 of <b>CAT-II Q9 (A)</b>.</div>

### A-III Q5. Explain Buses, RAID, Reliability, Availability and Dependability. Also discuss I/O performance measures and the design of an I/O system. <span class="m a">Assignment</span>

<div class="ref">Write sections 2–3 of <b>CAT-II Q9 (A)</b> and <b>CAT-II Q9 (B)</b>.</div>
