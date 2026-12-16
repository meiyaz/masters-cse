
<div class="pb"></div>

## PCA - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 21-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: multiprocessors & multithreading · CO4: memory hierarchy & storage</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Distinguish between symmetric and distributed shared memory architectures. <span class="m">2 Marks</span>

| Symmetric shared memory (SMP / UMA) | Distributed shared memory (DSM / NUMA) |
|---|---|
| Few processors share **one centralised memory** over a bus/switch | Memory is **physically distributed** among nodes, but forms one logical address space |
| **Uniform** memory access time for all processors | **Non-uniform**: local memory faster than remote |
| Coherence by **snooping** | Coherence by **directory** |
| Scales to tens of cores | Scales to hundreds/thousands of cores |

### Q2. What is memory consistency? Name two memory consistency models. <span class="m">2 Marks</span>

A **memory consistency model** defines **the order in which memory operations (reads and writes to different locations) by one processor appear to other processors** - i.e., when a written value must become visible. (Coherence deals with one location; consistency with order across locations.)

**Models:** (1) **Sequential consistency** (Lamport); (2) **Relaxed models** - Total Store Order (TSO, x86), Processor consistency, **Weak ordering**, **Release consistency** (ARM, RISC-V RVWMO).

### Q3. List any two techniques to reduce the cache miss rate. <span class="m">2 Marks</span>

1. **Larger block size** - exploits spatial locality, reduces compulsory misses.
2. **Higher associativity** - reduces conflict misses (2:1 rule: a direct-mapped cache of size N ≈ 2-way cache of size N/2).
(Others: larger cache - fewer capacity misses; way prediction / pseudo-associativity; **compiler optimisations** - loop interchange, blocking; hardware and software prefetching.)

### Q4. What is RAID? List any two RAID levels. <span class="m">2 Marks</span>

**RAID (Redundant Array of Inexpensive/Independent Disks)** - many small disks organised as one logical disk, using **striping** for high throughput and **redundancy (mirroring or parity)** so that data survive a disk failure.

**Levels:** **RAID 1** - mirroring; **RAID 5** - block-interleaved distributed parity. (Also RAID 0 striping, RAID 3 bit-interleaved parity, RAID 4 block parity, RAID 6 dual parity, RAID 10.)

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the performance issues in symmetric and distributed shared memory architectures. <span class="m">6 Marks</span>

**A. Symmetric shared memory (SMP)**

<pre>
  P0      P1      P2      P3
 [L1/L2] [L1/L2] [L1/L2] [L1/L2]     snooping caches
   |       |       |       |
 ==+=======+=======+=======+===== shared bus / switch
             |           |
         Main memory    I/O
</pre>

1. **Coherence misses** - besides the 3 Cs (compulsory, capacity, conflict), a 4th C:
   - *True sharing misses* - a word written by one processor is read by another.
   - *False sharing misses* - different words in the **same block** are used by different processors; an invalidation of the whole block causes unnecessary misses. Grows with block size.
2. **Bus bandwidth and contention** - every miss and invalidation uses the shared bus; traffic grows with processor count → limits SMP to tens of processors.
3. **Snooping overhead** - every cache must check every bus transaction (duplicate tags or inclusive L2 help).
4. **Workload effects** - commercial workloads (OLTP) show high coherence miss rates; increasing cache size reduces capacity misses but not true-sharing misses.

**B. Distributed shared memory (DSM)**

<pre>
  [P+$]--[Mem]--[Dir]    [P+$]--[Mem]--[Dir]    ...
        \                      /
         +==== interconnection network ====+
</pre>

1. **Non-uniform latency** - remote misses cost 100s of cycles vs. local; performance depends on **data placement** (first-touch, page migration).
2. **Directory overhead** - memory for presence bits grows with nodes × memory blocks; extra messages (request → home → owner → requester: 3-hop misses).
3. **Network contention and latency** - coherence messages travel through the network.
4. **Synchronisation cost** - locks and barriers generate heavy remote traffic.
5. **False sharing and communication-to-computation ratio** - decreases scalability as processors are added.

**Remedies:** smaller sharing granularity, padding data to avoid false sharing, locality-aware scheduling and allocation, hierarchical/limited directories, prefetching, relaxed consistency.

### Q5 (B). Explain the models of memory consistency with suitable examples. <span class="m">6 Marks</span>

**Example (Dekker-like):** A = B = 0 initially.

```
P1:  A = 1;              P2:  B = 1;
L1:  if (B == 0) ...     L2:  if (A == 0) ...
```

Can both if-conditions be true (both processes enter)?

**1. Sequential Consistency (SC)** - the result of any execution is the same as if all operations of all processors were executed in **some sequential order**, and each processor's operations appear in **program order**. Under SC, both cannot be true (one write must be first). Implementation: a processor delays every memory access until the previous one is complete (invalidations acknowledged). Simple to reason about, but **slow** (no write buffers, no reordering).

**2. Relaxed consistency models** - relax some of the four orderings (R→R, R→W, W→R, W→W) and rely on explicit **synchronisation/fence** instructions:

| Model | Relaxed ordering | Example |
|---|---|---|
| **Total Store Order (TSO) / processor consistency** | **W → R** (a read may pass an earlier write to a different address - store buffer) | x86, SPARC TSO; above example *can* give both true unless a fence (MFENCE) is used |
| **Partial Store Order (PSO)** | W → R and **W → W** | SPARC PSO |
| **Weak ordering** | All orderings between ordinary accesses; full order only at synchronisation operations | PowerPC (older) |
| **Release consistency (RC)** | Like weak ordering, but distinguishes **acquire** (lock) and **release** (unlock): later accesses wait for acquire; release waits for earlier accesses | ARM, RISC-V, C++11 acquire/release |

**Example with release consistency:**

```
P1: data = 42;  release(flag = 1);
P2: acquire(while flag == 0);  print(data);   // guaranteed 42
```

**Programmer's view:** for **data-race-free (synchronised) programs**, relaxed models give the same results as SC (SC for DRF); performance benefit - write buffers, out-of-order and speculative loads.

### Q6 (A). Explain software and hardware multithreading. <span class="m">6 Marks</span>

**Thread** - an independent instruction stream with its own PC, registers and stack, sharing the address space of its process.

**Software multithreading** - the **OS or runtime** creates and schedules threads (POSIX threads, Java threads, OpenMP). On a single core, threads are **time-sliced** by context switches (save/restore registers - thousands of cycles). Gives concurrency, better responsiveness, overlapping I/O with computation, and parallel speedup on multicore machines.

**Hardware multithreading** - the **processor** keeps several thread contexts (multiple PCs and register files) and switches between them very quickly (0–few cycles), to **hide latency and fill idle issue slots**.

<pre>
 Issue slots (columns) over cycles (rows); letters = threads, . = idle
   Superscalar     Coarse MT        Fine MT          SMT
   A A . .         A A . .          A A . .          A A B C
   A . . .         A . . .          B B . .          A B B D
   . . . .  (miss) B B B .          C . . .          C C A D
   A A A .         B . . .          D D D .          A B C D
</pre>

1. **Fine-grained multithreading** - switch threads **every cycle** (round robin), skipping stalled threads. Hides short and long stalls; slows individual threads. Example: Sun Niagara (UltraSPARC T1), GPUs.
2. **Coarse-grained multithreading** - switch only on **costly stalls** (L2/L3 miss). Little single-thread slowdown, but pipeline refill cost; cannot hide short stalls. Example: IBM Northstar.
3. **Simultaneous multithreading (SMT)** - on a multiple-issue, dynamically scheduled processor, instructions from **several threads issue in the same cycle**, filling horizontal and vertical waste. Example: Intel **Hyper-Threading**, IBM POWER8 (8 threads/core).

**Hardware cost:** replicated PC and architectural registers, larger rename register file, thread IDs in ROB/BTB; shared caches and functional units.

### Q6 (B). Compare SMT and CMP architectures. <span class="m">6 Marks</span>

**SMT (Simultaneous Multithreading)** - one wide out-of-order core runs several threads at once. **CMP (Chip Multiprocessor / multicore)** - several simpler independent cores on one chip, each running its own thread(s).

<pre>
   SMT core                          CMP (4 cores)
 +---------------------------+     +--------+ +--------+ +--------+ +--------+
 | Thread contexts T0 T1 T2  |     | Core 0 | | Core 1 | | Core 2 | | Core 3 |
 | shared: fetch, ROB, FUs,  |     |  L1    | |  L1    | |  L1    | |  L1    |
 | rename regs, L1, L2       |     +---+----+ +---+----+ +---+----+ +---+----+
 +---------------------------+         +----------shared L2/L3---------+
</pre>

| Basis | SMT | CMP (multicore) |
|---|---|---|
| Resources | All threads share one core's pipeline, issue slots, caches | Each core has private pipeline and L1; share L2/L3 |
| Parallelism exploited | TLP converted to ILP - fills empty issue slots | Explicit TLP - one thread per core |
| Hardware cost | Small (~5–10% area for extra contexts) | Large (duplicate cores) |
| Single-thread performance | Can drop because of sharing | Unaffected by others (except shared cache/memory) |
| Throughput | Good when threads have low ILP; limited by one core's width | Scales with number of cores |
| Interference | High - competition for ROB, registers, caches, FUs | Low - only at shared cache and memory bus |
| Design complexity | Complex wide core | Simpler, replicated design; easier to verify |
| Power | Efficient use of existing hardware | Better performance per watt with simpler cores |
| Examples | Intel Hyper-Threading, IBM POWER | Intel Core i7, AMD Ryzen, ARM big.LITTLE |

**In practice both are combined:** multicore chips where each core is SMT (e.g., 8 cores × 2 threads = 16 hardware threads).

### Q7 (A). Explain cache performance and the techniques for reducing cache miss penalty and miss rate. <span class="m">6 Marks</span>

**Cache performance**

**Average memory access time (AMAT) = Hit time + Miss rate × Miss penalty**

CPU time = IC × (CPI<sub>exec</sub> + memory stall cycles per instruction) × cycle time; memory stalls/instr = (memory accesses/instr) × miss rate × miss penalty.

*Example:* hit time 1 cycle, miss rate 5%, miss penalty 100 cycles → AMAT = 1 + 0.05 × 100 = **6 cycles**.

**Three Cs:** compulsory (first access), capacity (cache too small), conflict (too many blocks map to a set); plus coherence in multiprocessors.

**Reducing miss penalty**

1. **Multilevel caches** - L2/L3: AMAT = Hit<sub>L1</sub> + MR<sub>L1</sub> × (Hit<sub>L2</sub> + MR<sub>L2</sub> × Penalty<sub>L2</sub>).
2. **Critical word first and early restart** - send the requested word first; CPU continues before the whole block arrives.
3. **Giving priority to read misses over writes** - reads bypass a write buffer (check buffer for conflicts).
4. **Merging write buffer** - combine writes to the same block.
5. **Victim cache** - small fully associative cache holding recently evicted blocks.

**Reducing miss rate**

1. **Larger block size** - fewer compulsory misses (too large → more conflict misses and penalty).
2. **Larger cache** - fewer capacity misses (longer hit time, cost).
3. **Higher associativity** - fewer conflict misses (8-way ≈ fully associative).
4. **Way prediction and pseudo-associative caches.**
5. **Compiler optimisations** - loop interchange, loop fusion, blocking (tiling), merging arrays.
6. **Hardware prefetching and compiler-controlled prefetching** (also reduces penalty by overlap).

### Q7 (B). Explain the techniques for reducing hit time. Add a note on main memory performance and memory technology. <span class="m">6 Marks</span>

**Reducing hit time** (hit time affects clock rate)

1. **Small and simple first-level caches** - direct-mapped/low associativity caches are faster (tag check overlaps data transfer); small size fits on chip near the core.
2. **Avoiding address translation during indexing** - **virtually indexed, physically tagged (VIPT)** caches: index with page-offset bits while the TLB translates in parallel.
3. **Way prediction** - predict which way of a set will hit; only that way is read (fast like direct-mapped).
4. **Pipelined cache access** - spread the access over several stages for higher clock rate.
5. **Trace cache / micro-op cache** - store decoded instruction traces.

**Main memory performance**

- **Latency** - access time (request to data) and cycle time (between requests). **Bandwidth** - bytes per second.
- Techniques: **wider memory** (wider bus), **interleaved memory** (several banks accessed in parallel - e.g., 4 banks deliver 4 words in one access time + 4 transfers), **independent banks**, multiple memory channels.
- *Example:* 4 cycles to send address, 56 cycles access, 4 cycles per word transfer, 4-word block: simple = 4 × (4 + 56 + 4) = 256 cycles; 4-way interleaved = 4 + 56 + 4 × 4 = 76 cycles.

**Memory technology**

- **SRAM** - 6 transistors/bit, no refresh, fast; used for caches.
- **DRAM** - 1 transistor + capacitor per bit, needs **refresh**, multiplexed row (RAS) / column (CAS) addresses; dense and cheap; main memory.
- **Improvements:** fast page mode, **SDRAM** (clocked), **DDR SDRAM** (transfer on both clock edges: DDR2/3/4/5), **GDDR** for graphics, **HBM** (stacked DRAM), multiple banks per chip.
- **Flash memory** (EEPROM) - non-volatile, block erase, limited write cycles; used in SSDs and embedded systems.
- **Dependability:** ECC (SECDED) and Chipkill to correct memory errors.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain symmetric and distributed shared memory architectures. Discuss the design issues of multithreaded and multicore processors with case studies. <span class="m">12 Marks</span>

**1. Symmetric shared-memory multiprocessor (SMP)** - a shared bus connects processors (each with private L1/L2 caches) to one main memory and I/O:

<pre>
  P0      P1      P2      P3
 [L1/L2] [L1/L2] [L1/L2] [L1/L2]   (snooping caches)
 ==+=======+=======+=======+=== shared bus
             |            |
        Main memory      I/O
</pre>

Small number of cores (≤ 32) share a centralised memory with uniform access time over a bus/crossbar. Each processor has private caches; **coherence** maintained by **snooping** protocols:

- **Write invalidate (MSI/MESI)** - a writer obtains exclusive access by invalidating other copies. States: Modified, Exclusive, Shared, Invalid.
- **Write update (broadcast)** - writer updates all copies (more bandwidth).

**2. Distributed shared memory (DSM / NUMA)** - each node has processor(s), caches, local memory and a **directory**; nodes connected by a scalable network. Directory entry per memory block: state (uncached, shared, exclusive) + **sharers bit vector**. Messages: read miss, write miss, invalidate, fetch, data reply. Scales to hundreds of processors.

| | SMP | DSM |
|---|---|---|
| Memory | Centralised, UMA | Distributed, NUMA |
| Coherence | Snooping (broadcast) | Directory (point-to-point) |
| Scalability | Low | High |

**3. Design issues of multithreaded and multicore processors**

1. **Choice of threading:** fine, coarse or SMT - trade-off between throughput and single-thread performance.
2. **Resource sharing vs. partitioning** (SMT): which structures are shared (caches, FUs), which partitioned (ROB, queues) - fairness and starvation.
3. **Fetch and issue policy:** which thread to fetch each cycle (e.g., ICOUNT - favour the thread with fewest instructions in the pipeline).
4. **Register file size** - architectural registers × threads + rename registers; access time.
5. **Cache hierarchy** - private vs. shared L2/L3, inclusion, cache contention and pollution between threads; coherence among cores.
6. **On-chip interconnect** - bus, ring, crossbar, mesh (NoC).
7. **Memory bandwidth** - more cores need more DRAM channels (memory wall).
8. **Power and thermal limits** - dynamic voltage/frequency scaling, power gating, dark silicon.
9. **Heterogeneity** - big and little cores (ARM big.LITTLE, Intel P/E cores) for energy efficiency.
10. **Software** - need for parallel programs, OS scheduling of threads to cores.

**4. Case studies**

| Processor | Design | Key points |
|---|---|---|
| **Sun UltraSPARC T1 (Niagara)** | 8 simple in-order cores × 4 threads = 32 threads; **fine-grained** MT; one shared FPU; shared L2 via crossbar | Designed for throughput (web servers); hides memory latency by thread switching; low power |
| **Intel Core i7 (Nehalem and later)** | 4+ OoO cores, 2-way **SMT (Hyper-Threading)**, private L1/L2, shared inclusive L3, integrated memory controller, QPI | High single-thread speed plus SMT gives ~20–30% throughput gain |
| **IBM POWER7/8** | 8–12 cores, 4–8-way SMT per core, large eDRAM L3 | Dynamic SMT modes (1, 2, 4, 8 threads) chosen per workload |
| **ARM big.LITTLE** | Cluster of high-performance cores + cluster of efficient cores | Tasks migrate according to load to save energy |

**Conclusion:** modern chips combine CMP and SMT, use snooping inside a chip and directories across sockets, and are limited by memory bandwidth and power.

### Q8 (B). Explain synchronisation issues in multiprocessors: hardware primitives, spin locks and barriers. <span class="m">12 Marks</span>

**Need:** processes sharing data must coordinate (mutual exclusion, ordering). Synchronisation is built in software on top of **hardware atomic primitives**.

**1. Basic hardware primitives** - atomically read and modify a memory location.

- **Atomic exchange (swap):** swap a register and memory value. Lock: 0 = free, 1 = locked; exchange 1 with the lock; if old value 0 → acquired.
- **Test-and-set:** test a value and set it if the test passes.
- **Fetch-and-increment:** return the old value and increment memory.
- **Compare-and-swap (CAS):** if Mem[x] == expected, write new value.
- **Load-linked / store-conditional (LL/SC):** LL reads a value; SC writes only if the location has not been changed since the LL (returns 1 on success, 0 on failure). Easier to pipeline, no lock on the bus.

```
try:  MOV   R3, R4        ; value to exchange
      LL    R2, 0(R1)     ; load linked
      SC    R3, 0(R1)     ; store conditional
      BEQZ  R3, try       ; branch if SC failed
      MOV   R4, R2        ; old value -> R4  (atomic exchange built from LL/SC)
```

**2. Spin locks** - the processor continuously tries to acquire the lock in a loop. Good when locks are held briefly.

*Simple spin lock (no cache coherence):*

```
      DADDUI R2, R0, #1
lock: EXCH   R2, 0(R1)     ; atomic exchange
      BNEZ   R2, lock      ; spin if lock was 1
```

Problem: every EXCH is a **write** → invalidations and bus traffic even while waiting.

*Test-and-test-and-set (spin on cached copy):*

```
lockit: LD    R2, 0(R1)    ; read lock (hits in local cache)
        BNEZ  R2, lockit   ; not free -> spin locally
        DADDUI R2, R0, #1
        EXCH  R2, 0(R1)    ; try to acquire
        BNEZ  R2, lockit
```

Processors spin on their **cached copy** without bus traffic; when the owner releases (writes 0), copies are invalidated, all reread and one wins the exchange. Still causes a burst of traffic on release with many waiters → improvements: **exponential back-off**, **ticket locks**, **queuing locks (MCS)** where each waiter spins on its own flag.

**3. Barriers** - all processes must reach the barrier before any proceeds (e.g., end of a parallel loop phase).

*Centralised barrier (with sense reversal):*

```
local_sense = !local_sense;              // toggle private sense
lock(counterlock);
count = count + 1;
if (count == total) {                    // last to arrive
     count = 0;
     release = local_sense;              // release all
}
unlock(counterlock);
spin (release == local_sense);           // wait
```

Sense reversal prevents a fast process from re-entering the next barrier before slow ones have left the previous one.

*Problem:* with n processors, contention on the counter and the release flag → O(n²) bus transactions. **Tree (combining) barriers** reduce contention: processors combine arrivals in a tree, O(log n) steps; **butterfly/dissemination barriers** for large systems.

**4. Synchronisation performance issues:** contention on hot locks, serialisation, latency of remote coherence misses in DSM, lock fairness. Hardware support such as **queuing locks in hardware**, **transactional memory** (Intel TSX) and **atomic operations at the memory controller** help.

### Q9 (A). Explain the types of storage devices and RAID levels. Discuss reliability, availability and dependability. <span class="m">12 Marks</span>

**1. Types of storage devices**

| Device | Characteristics | Use |
|---|---|---|
| **Magnetic disk (HDD)** | Platters, tracks, sectors, cylinders; access time = seek + rotational latency + transfer + controller; e.g., 4 ms seek, 7200 rpm → 4.17 ms average rotation | Bulk storage, cheap per GB |
| **Flash / SSD** | Non-volatile semiconductor; no moving parts; µs access; limited write/erase cycles (wear levelling); erase in blocks | Laptops, servers (fast tier), mobile |
| **Optical disks** | CD, DVD, Blu-ray; laser read; removable | Distribution, archive |
| **Magnetic tape** | Sequential access, very cheap per GB, long life | Backup and archival |
| **Automated tape libraries / cloud storage** | Huge capacity | Archival, disaster recovery |

*Disk access example:* average seek 5 ms, 10 000 rpm (avg rotation = 0.5/(10000/60) = 3 ms), transfer 0.5 KB at 100 MB/s = 0.005 ms, controller 0.2 ms → **≈ 8.2 ms**.

**2. RAID levels**

<pre>
 RAID 0 (striping)     RAID 1 (mirroring)     RAID 5 (distributed parity)
 D0 | D1 | D2 | D3     D0 | D0'               D0 | D1 | D2 | P0
 D4 | D5 | D6 | D7     D1 | D1'               D3 | D4 | P1 | D5
                                              D6 | P2 | D7 | D8
</pre>

| Level | Method | Disks for N data | Failures tolerated | Notes |
|---|---|---|---|---|
| RAID 0 | Block striping, no redundancy | N | 0 | Fast, not really "redundant" |
| RAID 1 | Mirroring | 2N | 1 per pair | Simple, 100% overhead, fast reads |
| RAID 2 | Bit striping + Hamming ECC | N + log N | 1 | Obsolete |
| RAID 3 | Bit/byte interleaved, one parity disk | N + 1 | 1 | Good for large sequential transfers |
| RAID 4 | Block interleaved, dedicated parity disk | N + 1 | 1 | Parity disk bottleneck on small writes |
| RAID 5 | Block interleaved, **distributed parity** | N + 1 | 1 | Removes parity bottleneck; small write = 4 I/Os (read old data & parity, write new) |
| RAID 6 | Dual parity (P + Q) | N + 2 | 2 | Protects during long rebuilds |
| RAID 10 | Mirror + stripe | 2N | 1 per mirror pair | High performance and reliability |

Parity P = D0 ⊕ D1 ⊕ D2; a lost block is rebuilt by XOR of the rest. Small-write update: P<sub>new</sub> = P<sub>old</sub> ⊕ D<sub>old</sub> ⊕ D<sub>new</sub>.

**3. Reliability, availability, dependability**

- **Dependability** - the quality of delivered service such that reliance can justifiably be placed on it. System alternates between *service accomplishment* and *service interruption*. Includes reliability, availability, safety, integrity, maintainability.
- **Fault → error → failure:** a fault (defect) may cause an error (wrong internal state), which may cause a failure (service deviates from specification).
- **Reliability** - continuous service accomplishment; measured by **MTTF** (mean time to failure); failure rate = 1/MTTF (FIT = failures per 10⁹ hours).
- **Availability** - fraction of time in service: **Availability = MTTF / (MTTF + MTTR)**; MTBF = MTTF + MTTR.
- **Improving dependability:** fault avoidance, fault tolerance (redundancy: RAID, ECC, spare components), error removal, error forecasting.

*Example:* 10 disks each MTTF 1 000 000 h, 1 controller 500 000 h, 1 power supply 200 000 h. Failure rate = 10/10⁶ + 1/500 000 + 1/200 000 = 10/10⁶ + 2/10⁶ + 5/10⁶ = 17/10⁶ per hour → **system MTTF ≈ 58 824 hours** (≈ 6.7 years).
*Availability example:* MTTF 10 000 h, MTTR 10 h → 10 000/10 010 = **99.9%**.

### Q9 (B). Discuss I/O performance measures and buses. Explain the steps in designing an I/O system. <span class="m">12 Marks</span>

**1. I/O performance measures**

- **Throughput (bandwidth):** data rate (MB/s) or **I/O operations per second (IOPS)**; important for file servers, video, transaction processing.
- **Response time (latency):** time from request to completion; important for interactive systems.
- **Throughput vs response-time trade-off:** as utilisation rises, queues grow and response time increases sharply (queuing theory, M/M/1: T<sub>system</sub> = T<sub>server</sub>/(1 − utilisation)).
- **Benchmarks:** **TPC-C/TPC-E** (transactions per minute), **SPECsfs** (NFS file server ops/s), **SPECWeb**, IOmeter; dependability benchmarks (behaviour under faults).
- **Little's law** for I/O queues: mean length = arrival rate × mean time in system.

*Example:* disk serves 50 IOPS (T<sub>server</sub> = 20 ms); arrivals 40 IOPS → utilisation 0.8 → T<sub>queue</sub> = 20 × 0.8/0.2 = 80 ms; response time = 100 ms.

**2. Buses - connecting I/O devices to CPU and memory**

<pre>
  CPU --- processor-memory bus --- Memory
               |
           bus adapter / bridge
               |
      I/O bus (PCIe, USB, SATA) --- disks, network, graphics
</pre>

- **Types:** processor-memory bus (short, fast, proprietary); I/O bus (long, many device types, standard - PCI Express, USB, SATA, SAS, Thunderbolt); backplane bus.
- **Synchronous bus** - common clock, fast, short distances; **asynchronous bus** - handshaking protocol, any length, different device speeds.
- **Design parameters:** bus width (separate vs multiplexed address/data lines), data width, transfer size (burst), number of masters, **split transactions** (release bus while waiting), clocking.
- **Arbitration:** daisy chain, centralised parallel, distributed (self-selection, collision detection).
- **Trend:** shared parallel buses replaced by **point-to-point serial links and switches** (PCIe lanes, QPI/UPI, Infinity Fabric).
- **Interfacing:** memory-mapped vs special I/O instructions; **polling**, **interrupt-driven I/O**, **DMA** (device transfers blocks to memory without CPU), I/O processors.

**3. Steps in designing an I/O system**

1. **List the types of I/O devices and buses** to be connected (disks, network, controllers).
2. **List the physical requirements** of each device - size, power, connectors, bus slots, cabinets.
3. **List the cost** of each device, including controllers.
4. **List reliability** of each device (MTTF).
5. **Record CPU resource demands** of each device - clock cycles for an I/O operation (driver, interrupts), CPU stalls due to memory contention, cache effects.
6. **List memory and bus demands** of each device.
7. **Assess performance and availability** of different organisations: find the bottleneck (weakest link) - CPU, memory, bus, controller or device - using simple calculations or queuing theory/simulation; check availability (e.g., with RAID).

*Mini example:* CPU 3 × 10⁹ instr/s, OS needs 100 000 instr per I/O → max 30 000 IOPS; memory bus 1000 MB/s with 16 KB I/Os → 62 500 IOPS; each disk 100 IOPS → 300 disks needed to match the CPU; controller handles 15 disks → 20 controllers. **Bottleneck = CPU at 30 000 IOPS**.
