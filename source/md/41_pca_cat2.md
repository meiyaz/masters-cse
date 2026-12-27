<div class="pb"></div>

## PCA - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 21-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: multiprocessors & multithreading · CO4: memory hierarchy & storage</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Distinguish between symmetric and distributed shared memory architectures. <span class="m">2 Marks</span>

| Symmetric (SMP, UMA) | Distributed (DSM, NUMA) |
|---|---|
| one central shared memory | memory spread over nodes, one address space |
| uniform access time | local faster than remote |
| snooping coherence | directory coherence |
| tens of cores | hundreds or more |

### Q2. What is memory consistency? Name two memory consistency models. <span class="m">2 Marks</span>

A **consistency model** defines the order in which one processor's reads and writes to **different locations** appear to other processors.
**Models:** sequential consistency; relaxed models (TSO, weak ordering, release consistency).

### Q3. List any two techniques to reduce the cache miss rate. <span class="m">2 Marks</span>

1. **Larger block size** (fewer compulsory misses).
2. **Higher associativity** (fewer conflict misses).

### Q4. What is RAID? List any two RAID levels. <span class="m">2 Marks</span>

**RAID** uses many disks as one, with **striping** for speed and **redundancy** (mirroring or parity) to survive disk failures.
**Levels:** RAID 1 (mirroring), RAID 5 (distributed parity).

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the performance issues in symmetric and distributed shared memory architectures. <span class="m">6 Marks</span>

**A. SMP:**

```dot
rankdir=TB; node[shape=box];
p0[label="P0"];p1[label="P1"];p2[label="P2"];p3[label="P3"];
c0[label="Cache",fillcolor="#fefcbf",color="#b7791f"];c1[label="Cache",fillcolor="#fefcbf",color="#b7791f"];c2[label="Cache",fillcolor="#fefcbf",color="#b7791f"];c3[label="Cache",fillcolor="#fefcbf",color="#b7791f"];
bus[label="Shared bus (snooping)",style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];m[label="Main memory",shape=cylinder];io[label="I/O"];
p0->c0;p1->c1;p2->c2;p3->c3; {c0;c1;c2;c3}->bus[dir=both]; bus->{m;io}[dir=both];
```

1. **Coherence misses** (the 4th C): true sharing (data really shared) and **false sharing** (different words in the same block); false sharing grows with block size.
2. **Bus contention** - every miss and invalidation uses the bus, limiting SMPs to tens of cores.
3. **Snooping overhead** in every cache.
4. Bigger caches cut capacity misses but not true-sharing misses (seen in OLTP workloads).

**B. DSM:**

```dot
rankdir=TB;
subgraph cluster_n1{label="Node 1";style=rounded; a1[label="P + cache"];m1[label="Memory",shape=cylinder];d1[label="Directory",fillcolor="#fefcbf",color="#b7791f"]}
subgraph cluster_n2{label="Node 2";style=rounded; a2[label="P + cache"];m2[label="Memory",shape=cylinder];d2[label="Directory",fillcolor="#fefcbf",color="#b7791f"]}
subgraph cluster_n3{label="Node n";style=rounded; a3[label="P + cache"];m3[label="Memory",shape=cylinder];d3[label="Directory",fillcolor="#fefcbf",color="#b7791f"]}
net[label="Interconnection network",style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];
{d1;d2;d3}->net[dir=both];
```

1. **Remote misses** cost hundreds of cycles; data placement matters.
2. **Directory overhead** - memory for sharer bits; 3-hop misses.
3. Network latency and contention.
4. Costly synchronisation.

**Remedies:** pad data against false sharing, locality-aware allocation, prefetching, relaxed consistency.

### Q5 (B). Explain the models of memory consistency with suitable examples. <span class="m">6 Marks</span>

**Example:** A = B = 0.

```
P1: A = 1;  if (B == 0) ...
P2: B = 1;  if (A == 0) ...
```

**1. Sequential consistency:** all operations appear in one global order with each processor's in program order; both ifs cannot be true. Simple but slow (each access waits for the previous one).

**2. Relaxed models:**

| Model | Relaxes | Example |
|---|---|---|
| TSO / processor consistency | W → R (store buffer) | x86 - both ifs can be true without a fence |
| Partial store order | W → R, W → W | SPARC PSO |
| Weak ordering | all, except at sync operations | PowerPC |
| Release consistency | like weak, with acquire and release | ARM, RISC-V, C++11 |

**Release consistency example:**

```
P1: data = 42; release(flag = 1);
P2: acquire(flag == 1); print(data);   // prints 42
```

For data-race-free programs, relaxed models give the same results as SC but run faster.

### Q6 (A). Explain software and hardware multithreading. <span class="m">6 Marks</span>

A **thread** has its own PC, registers and stack and shares the process's memory.

**Software multithreading:** the OS or runtime creates and time-slices threads (Pthreads, Java, OpenMP); a context switch costs thousands of cycles. Gives concurrency, overlap of I/O and parallel speedup on multicore.

**Hardware multithreading:** the processor holds several thread contexts and switches in 0–few cycles to hide stalls.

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

1. **Fine-grained:** switch every cycle; hides all stalls; slows single threads (Sun Niagara, GPUs).
2. **Coarse-grained:** switch only on long stalls; small slowdown but refill cost.
3. **SMT:** several threads issue in the same cycle on a wide out-of-order core (Intel Hyper-Threading, IBM POWER8).

Hardware cost: extra PCs and registers, thread ids; caches and units shared.

### Q6 (B). Compare SMT and CMP architectures. <span class="m">6 Marks</span>

```dot
rankdir=TB;
subgraph cluster_s{label="SMT core";style=rounded; t[shape=record,label="{T0|T1|T2}",fillcolor="#fefcbf",color="#b7791f"]; sp[label="Shared pipeline, ROB,\nfunctional units, caches"]; t->sp}
subgraph cluster_c{label="CMP (4 cores)";style=rounded; c3[label="Core 3\nL1"];c2[label="Core 2\nL1"];c1[label="Core 1\nL1"];c0[label="Core 0\nL1"]; l2[label="Shared L2 / L3",fillcolor="#e6fffa",color="#2c7a7b",width=3]; {c0;c1;c2;c3}->l2}
```

| Basis | SMT | CMP |
|---|---|---|
| Resources | threads share one core | each core has its own pipeline and L1 |
| Parallelism | fills empty issue slots | one thread per core |
| Extra hardware | about 5–10% | whole cores |
| Single thread | may slow down | unaffected |
| Throughput | limited by one core | scales with cores |
| Interference | high | low (shared cache only) |
| Examples | Hyper-Threading | Core i7, Ryzen |

Modern chips combine both (e.g. 8 cores × 2 threads).

### Q7 (A). Explain cache performance and the techniques for reducing cache miss penalty and miss rate. <span class="m">6 Marks</span>

**AMAT = hit time + miss rate × miss penalty.** E.g. 1 + 0.05 × 100 = **6 cycles**.
Miss types: compulsory, capacity, conflict (+ coherence).

**Reducing miss penalty:**

1. Multilevel caches: AMAT = Hit<sub>L1</sub> + MR<sub>L1</sub>(Hit<sub>L2</sub> + MR<sub>L2</sub> × Penalty<sub>L2</sub>).
2. Critical word first, early restart.
3. Read misses before buffered writes.
4. Merging write buffer.
5. Victim cache.

**Reducing miss rate:**

1. Larger blocks.
2. Larger cache.
3. Higher associativity.
4. Way prediction.
5. Compiler optimisations: loop interchange, fusion, blocking.
6. Hardware and software prefetching.

### Q7 (B). Explain the techniques for reducing hit time. Add a note on main memory performance and memory technology. <span class="m">6 Marks</span>

**Reducing hit time:**

1. Small, simple L1 caches.
2. **Virtually indexed, physically tagged** caches (index while the TLB translates).
3. Way prediction.
4. Pipelined cache access.
5. Trace / micro-op caches.

**Main memory performance**: latency and bandwidth; improved by wider memory, **interleaved banks**, independent banks and channels.
*Example:* 4-word block, 4 cycles address, 56 access, 4 per word: simple = 4 × 64 = 256 cycles; 4-way interleaved = 4 + 56 + 16 = **76 cycles**.

**Memory technology:**

- **SRAM:** 6 transistors per bit, no refresh, fast - caches.
- **DRAM:** 1 transistor + capacitor, needs refresh, row/column addressing - main memory; SDRAM, **DDR**1–5, GDDR, HBM.
- **Flash:** non-volatile, block erase, limited writes - SSDs.
- **ECC** and Chipkill correct memory errors.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain symmetric and distributed shared memory architectures. Discuss the design issues of multithreaded and multicore processors with case studies. <span class="m">12 Marks</span>

**1. SMP:**

```dot
rankdir=TB; node[shape=box];
p0[label="P0"];p1[label="P1"];p2[label="P2"];p3[label="P3"];
c0[label="L1 / L2",fillcolor="#fefcbf",color="#b7791f"];c1[label="L1 / L2",fillcolor="#fefcbf",color="#b7791f"];c2[label="L1 / L2",fillcolor="#fefcbf",color="#b7791f"];c3[label="L1 / L2",fillcolor="#fefcbf",color="#b7791f"];
bus[label="Shared bus",style=filled,fillcolor="#2b6cb0",fontcolor=white,width=5];m[label="Main memory",shape=cylinder];io[label="I/O"];
p0->c0;p1->c1;p2->c2;p3->c3; {c0;c1;c2;c3}->bus[dir=both]; bus->{m;io}[dir=both];
```

Up to about 32 cores share one memory with uniform access. Coherence by **snooping**: write-invalidate (MSI/MESI states) or write-update.

**2. DSM (NUMA):** each node has processor, cache, local memory and a **directory** (block state + sharer bit vector); messages: read miss, write miss, invalidate, fetch, data reply. Scales to hundreds of processors.

| | SMP | DSM |
|---|---|---|
| Memory | central, UMA | distributed, NUMA |
| Coherence | snooping | directory |
| Scale | low | high |

**3. Design issues:**

1. Kind of multithreading (fine, coarse, SMT).
2. Sharing vs partitioning resources between threads.
3. Fetch policy (e.g. ICOUNT).
4. Register file size.
5. Private or shared caches, contention, coherence.
6. On-chip interconnect (bus, ring, mesh).
7. Memory bandwidth.
8. Power and heat (DVFS, power gating).
9. Mixed big and little cores.
10. Parallel software and OS scheduling.

**4. Case studies:**

| Processor | Design |
|---|---|
| Sun Niagara (T1) | 8 in-order cores × 4 threads, fine-grained, shared L2; throughput and low power |
| Intel Core i7 | out-of-order cores with 2-way SMT, private L1/L2, shared L3; SMT adds 20–30% throughput |
| IBM POWER7/8 | 8–12 cores, 4–8-way SMT, large L3 |
| ARM big.LITTLE | fast and efficient core clusters; tasks move to save energy |

### Q8 (B). Explain synchronisation issues in multiprocessors: hardware primitives, spin locks and barriers. <span class="m">12 Marks</span>

**1. Hardware primitives** (atomic read-modify-write):

- **Atomic exchange**, **test-and-set**, **fetch-and-increment**, **compare-and-swap**.
- **LL/SC:** load-linked reads; store-conditional writes only if the location is unchanged.

```
try:  MOV  R3, R4
      LL   R2, 0(R1)
      SC   R3, 0(R1)
      BEQZ R3, try      ; retry if SC failed
      MOV  R4, R2       ; atomic exchange done
```

**2. Spin locks:**

```
      DADDUI R2, R0, #1
lock: EXCH   R2, 0(R1)
      BNEZ   R2, lock
```

Every EXCH is a write, causing bus traffic while waiting. **Test-and-test-and-set** spins on the cached copy:

```
lockit: LD    R2, 0(R1)
        BNEZ  R2, lockit
        DADDUI R2, R0, #1
        EXCH  R2, 0(R1)
        BNEZ  R2, lockit
```

Release still causes a burst of traffic; better: exponential back-off, ticket locks, queuing (MCS) locks.

**3. Barriers** - all wait until everyone arrives. Sense-reversing barrier:

```
local_sense = !local_sense;
lock(L); count++;
if (count == total) { count = 0; release = local_sense; }
unlock(L);
spin (release == local_sense);
```

Sense reversal stops a fast process from passing the next barrier early. A central counter causes O(n²) traffic; **tree barriers** need O(log n) steps.

**4. Performance issues:** lock contention, serialisation, remote misses in DSM, fairness. Help: hardware queuing locks, transactional memory, atomics at the memory controller.

### Q9 (A). Explain the types of storage devices and RAID levels. Discuss reliability, availability and dependability. <span class="m">12 Marks</span>

**1. Storage devices:**

| Device | Features | Use |
|---|---|---|
| Magnetic disk | platters, tracks, sectors; time = seek + rotation + transfer + controller | bulk storage |
| Flash / SSD | no moving parts, µs access, limited writes | fast tier, mobile |
| Optical | CD, DVD, Blu-ray | distribution, archive |
| Tape | sequential, cheapest per GB | backup |

*Disk example:* seek 5 ms + rotation 3 ms (10 000 rpm) + transfer 0.005 ms + controller 0.2 ms ≈ **8.2 ms**.

**2. RAID:**

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="0" cellspacing="14"><tr>
<td><table border="0" cellborder="1" cellspacing="0" cellpadding="6"><tr><td colspan="3" bgcolor="#2b6cb0"><font color="white">RAID 0 (striping)</font></td></tr><tr><td bgcolor="#e8f4fd">D0</td><td bgcolor="#e8f4fd">D1</td><td bgcolor="#e8f4fd">D2</td></tr><tr><td bgcolor="#e8f4fd">D3</td><td bgcolor="#e8f4fd">D4</td><td bgcolor="#e8f4fd">D5</td></tr><tr><td>Disk 1</td><td>Disk 2</td><td>Disk 3</td></tr></table></td>
<td><table border="0" cellborder="1" cellspacing="0" cellpadding="6"><tr><td colspan="2" bgcolor="#2b6cb0"><font color="white">RAID 1 (mirroring)</font></td></tr><tr><td bgcolor="#e8f4fd">D0</td><td bgcolor="#e6fffa">D0 copy</td></tr><tr><td bgcolor="#e8f4fd">D1</td><td bgcolor="#e6fffa">D1 copy</td></tr><tr><td>Disk 1</td><td>Disk 2</td></tr></table></td>
<td><table border="0" cellborder="1" cellspacing="0" cellpadding="6"><tr><td colspan="4" bgcolor="#2b6cb0"><font color="white">RAID 5 (distributed parity)</font></td></tr><tr><td bgcolor="#e8f4fd">D0</td><td bgcolor="#e8f4fd">D1</td><td bgcolor="#e8f4fd">D2</td><td bgcolor="#fefcbf">P0</td></tr><tr><td bgcolor="#e8f4fd">D3</td><td bgcolor="#e8f4fd">D4</td><td bgcolor="#fefcbf">P1</td><td bgcolor="#e8f4fd">D5</td></tr><tr><td>Disk 1</td><td>Disk 2</td><td>Disk 3</td><td>Disk 4</td></tr></table></td>
</tr></table>>];
```

| Level | Method | Disks | Survives |
|---|---|---|---|
| 0 | striping | N | 0 |
| 1 | mirroring | 2N | 1 per pair |
| 3 | byte interleave, parity disk | N + 1 | 1 |
| 4 | block interleave, parity disk | N + 1 | 1 |
| 5 | block interleave, distributed parity | N + 1 | 1 |
| 6 | dual parity | N + 2 | 2 |
| 10 | mirror + stripe | 2N | 1 per pair |

P = D0 ⊕ D1 ⊕ D2; small write: P<sub>new</sub> = P<sub>old</sub> ⊕ D<sub>old</sub> ⊕ D<sub>new</sub>.

**3. Dependability terms:**

- **Dependability:** service that can be trusted; includes reliability, availability, safety, maintainability.
- **Fault → error → failure.**
- **Reliability:** measured by MTTF; failure rate = 1/MTTF.
- **Availability = MTTF / (MTTF + MTTR).**
- Improve by fault avoidance, fault tolerance (RAID, ECC, spares), error removal, forecasting.

*Example:* 10 disks (MTTF 10⁶ h), controller (5 × 10⁵ h), power supply (2 × 10⁵ h) → rate = 17/10⁶ per hour → **MTTF ≈ 58 824 h**. MTTF 10 000 h, MTTR 10 h → availability **99.9%**.

### Q9 (B). Discuss I/O performance measures and buses. Explain the steps in designing an I/O system. <span class="m">12 Marks</span>

**1. I/O performance measures:**

- **Throughput:** MB/s or IOPS. **Response time:** request to completion.
- As utilisation rises, response time grows sharply: T<sub>system</sub> = T<sub>server</sub>/(1 − U).
- Benchmarks: TPC-C, SPECsfs, SPECWeb, IOmeter.
- *Example:* disk 20 ms service, 40 IOPS → U = 0.8, queue 80 ms, response **100 ms**.

**2. Buses:**

```dot
rankdir=TB; cpu[label="CPU"];mem[label="Memory",shape=cylinder];pm[label="Processor–memory bus",style=filled,fillcolor="#2b6cb0",fontcolor=white];br[label="Bridge",fillcolor="#fefcbf",color="#b7791f"];io[label="I/O bus (PCIe, USB, SATA)",style=filled,fillcolor="#2c7a7b",fontcolor=white];
cpu->pm[dir=both]; mem->pm[dir=both]; pm->br->io[dir=both]; io->{d[label="Disks"];n[label="Network"];g[label="Graphics"]}[dir=both];
{rank=same;cpu;pm;mem}
```

- Types: processor-memory (short, fast), I/O (long, standard), backplane.
- **Synchronous** (clocked, fast, short) vs **asynchronous** (handshake, any length).
- Options: width, burst transfers, **split transactions**, arbitration (daisy chain, centralised, distributed).
- Trend: point-to-point serial links and switches (PCIe).
- Device interfacing: polling, interrupts, **DMA**.

**3. Steps in designing an I/O system:**

1. List the I/O devices and buses.
2. List physical needs (size, power, slots).
3. List costs, including controllers.
4. List device reliability.
5. Record CPU demands per I/O.
6. Record memory and bus demands.
7. Compare organisations, find the **bottleneck** and check availability.

*Example:* CPU 3 × 10⁹ instr/s ÷ 100 000 per I/O = 30 000 IOPS; bus 1000 MB/s ÷ 16 KB = 62 500 IOPS; disks 100 IOPS each → 300 disks, 20 controllers. **Bottleneck: CPU at 30 000 IOPS.**
