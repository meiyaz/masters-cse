@@ 1 2 | Write the CPU performance equation.
**CPU time = Instruction count × CPI × Clock cycle time** = (IC × CPI) / Clock rate. Performance improves by reducing any of the three.

@@ 1 2 | What is forwarding (bypassing)?
**Forwarding** sends an ALU result **directly from the pipeline register** (EX/MEM or MEM/WB) to the input of the ALU for a following instruction, without waiting for it to be written to the register file. It removes most RAW stalls.

@@ 2 2 | What is register renaming?
**Register renaming** maps architectural registers to a larger set of physical registers (or reservation stations) so that **WAR and WAW (name) dependences are removed**, leaving only true (RAW) dependences.

@@ 2 2 | What is a reorder buffer (ROB)?
A **ROB** holds the results of instructions that have finished execution but are **not yet committed**. Instructions commit **in program order**, enabling speculation and precise exceptions; mispredicted instructions are flushed from it.

@@ 3 2 | What is loop unrolling?
**Loop unrolling** replicates the loop body several times and adjusts the loop index, so there are **fewer branches and more independent instructions** to schedule. It increases code size and needs more registers.

@@ 3 2 | What is software pipelining?
**Software pipelining** reorganises a loop so that **each iteration of the new loop contains instructions from different original iterations** (e.g. store of i, add of i+1, load of i+2), overlapping iterations like a hardware pipeline.

@@ 3 2 | What are predicated instructions?
**Predicated (conditional) instructions** execute only if a condition (predicate) is true; otherwise they act as no-ops. They convert control dependences into data dependences (**if-conversion**), removing branches. Example: CMOVZ R1, R2, R3.

@@ 3 2 | What is trace scheduling?
**Trace scheduling** picks the **most likely path (trace)** through a sequence of basic blocks, schedules it as one large block to find ILP, and adds **compensation code** on the off-trace paths to keep the program correct.

@@ 4 2 | What is false sharing?
**False sharing** happens when two processors write **different words in the same cache block**; the coherence protocol invalidates the block back and forth even though no data is actually shared, causing extra misses.

@@ 4 2 | What is a directory-based coherence protocol?
A **directory protocol** keeps, for each memory block, a **state and a list (bit vector) of caches holding it** at the block's home node. Coherence messages are sent point-to-point only to the sharers, so it scales better than snooping.

@@ 5 2 | What is AMAT?
**Average Memory Access Time = Hit time + Miss rate × Miss penalty.** Example: 1 + 0.05 × 100 = 6 cycles.

@@ 5 2 | What is a victim cache?
A **victim cache** is a small fully associative buffer that holds **blocks recently evicted** from the cache. On a miss it is checked first; a hit there avoids going to the next level, reducing conflict misses.
