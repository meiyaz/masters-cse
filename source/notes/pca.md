@unit FUNDAMENTALS OF COMPUTER DESIGN AND PIPELINING
@topic Fundamentals of computer design | a1:A-I Q1
- Architecture = ISA + organisation + hardware. Classes: mobile, desktop, server, warehouse-scale, embedded. Trends: bandwidth beats latency, power wall.

@topic Measuring and reporting performance | c1:Q5 (B); a1:A-I Q1
- Execution time and throughput; benchmarks (SPEC, TPC, EEMBC); SPECRatio with geometric mean.

@topic Quantitative principles of computer design | c1:Q2; c1:Q5 (A)
- Parallelism, locality, common case; Amdahl's Law; CPU time = IC × CPI × cycle time.

@topic Instruction set principles: classifying ISA, design issues | c1:Q6 (A); c1:Q6 (B); a1:A-I Q2
- Stack, accumulator, register-memory, load-store; addressing modes, operand types, operations, control flow, encoding.

@topic Pipelining: basic concepts, hazards, implementation | c1:Q1; c1:Q8 (A); c1:Q8 (B); a1:A-I Q3
- Five stages IF ID EX MEM WB; structural, data (RAW/WAR/WAW) and control hazards; forwarding, stalls, branch prediction.

@topic Multicycle operations | c1:Q8 (B); a1:A-I Q4
- FP units with latencies and initiation intervals; WB port conflicts, WAW hazards, imprecise exceptions.

@unit ILP WITH DYNAMIC APPROACHES
@topic ILP concepts | a1:A-I Q5
- Basic blocks are small; dependences: data, name (anti/output), control.

@topic Dynamic scheduling | c1:Q3; c1:Q9 (A); a1:A-I Q5
- Scoreboard (CDC 6600) and Tomasulo (reservation stations, CDB, register renaming).

@topic Dynamic hardware prediction | c1:Q4; c1:Q9 (B)
- 1-bit and 2-bit BHT, correlating (m, n) predictors, tournament predictors, BTB, return address stack.

@topic Multiple issue | c1:Q7 (A)
- Superscalar (static/dynamic) vs VLIW; CPI < 1.

@topic Hardware-based speculation | c1:Q9 (B)
- Reorder buffer; issue, execute, write result, commit in order; precise exceptions.

@topic Limitations of ILP and case studies | c1:Q7 (B)
- Window size, branch prediction, renaming registers, alias analysis, memory latency, power. Case studies: Intel Pentium 4 / Core (deep pipelines, speculation), IBM POWER.

@unit ILP WITH SOFTWARE APPROACHES
@topic Compiler techniques for exposing ILP | a2:A-II Q1
- Pipeline scheduling and loop unrolling (9 → 7 → 3.5 cycles per element in the textbook loop).

@topic Static branch prediction | a2:A-II Q1
- Always taken/not taken, backward-taken forward-not-taken, profile-based.

@topic VLIW | c1:Q7 (A); a2:A-II Q1
- Compiler packs operations into slots; unrolled loop 7 iterations in 9 cycles; code size and compatibility problems; EPIC.

@topic Advanced compiler support | a2:A-II Q2
- Loop-carried dependence and GCD test, software pipelining, trace scheduling, superblocks.

@topic Hardware support for exposing more parallelism | a2:A-II Q2
- Predicated instructions, poison bits, speculative loads with checks.

@topic Hardware versus software speculation; case studies | a2:A-II Q3
- Hardware: dynamic, precise, costly; software: simpler hardware, static knowledge. Case study: Intel Itanium (EPIC) vs out-of-order x86.

@unit MULTIPROCESSORS AND MULTICORE ARCHITECTURES
@topic Symmetric and distributed shared memory architectures | c2:Q1; c2:Q8 (A); a2:A-II Q4
- SMP/UMA with snooping (MSI/MESI); DSM/NUMA with directories.

@topic Performance issues | c2:Q5 (A); a2:A-II Q4
- Coherence misses (true and false sharing), bus contention, remote latency, directory overhead.

@topic Synchronisation issues | c2:Q8 (B); a2:A-II Q4
- Atomic exchange, test-and-set, fetch-and-increment, LL/SC; spin locks with test-and-test-and-set; sense-reversing and tree barriers.

@topic Models of memory consistency | c2:Q2; c2:Q5 (B); a2:A-II Q5
- Sequential consistency; TSO, PSO, weak ordering, release consistency; SC for data-race-free programs.

@topic Software and hardware multithreading; SMT and CMP | c2:Q6 (A); c2:Q6 (B); a3:A-III Q1
- Fine-grained, coarse-grained, SMT; SMT vs multicore.

@topic Design issues and case studies | c2:Q8 (A); a3:A-III Q2
- Sharing policies, fetch policy, register file, caches, interconnect, memory bandwidth, power; Niagara, Core i7, POWER, big.LITTLE.

@unit MEMORY AND I/O
@topic Cache performance; reducing miss penalty and miss rate | c2:Q3; c2:Q7 (A); a3:A-III Q3
- AMAT = hit time + miss rate × miss penalty; 3 Cs; multilevel caches, critical word first, victim cache, larger blocks, associativity, compiler optimisations, prefetching.

@topic Reducing hit time | c2:Q7 (B); a3:A-III Q3
- Small simple L1, VIPT caches, way prediction, pipelined access, trace cache.

@topic Main memory performance and memory technology | c2:Q7 (B); a3:A-III Q4
- Wider and interleaved memory, banks; SRAM, DRAM, SDRAM, DDR, HBM, flash.

@topic Types of storage devices | c2:Q9 (A); a3:A-III Q4
- HDD (seek + rotation + transfer), SSD, optical, tape.

@topic Buses, RAID, reliability, availability, dependability | c2:Q4; c2:Q9 (A); c2:Q9 (B); a3:A-III Q5
- RAID 0–6, 10; MTTF, MTTR, availability = MTTF/(MTTF + MTTR); buses, arbitration, DMA.

@topic I/O performance measures and designing an I/O system | c2:Q9 (B); a3:A-III Q5
- Throughput, response time, queuing; seven design steps and bottleneck analysis.
