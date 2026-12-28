@unit INTRODUCTION
@topic Overview, functions and design approaches of an operating system
An **operating system (OS)** is the layer of software between the hardware and the programs. It makes the machine easy to use (**extended machine**) and shares the hardware fairly (**resource manager**).

**Functions.**

| Function | What it does |
|---|---|
| Process management | create, schedule, stop processes |
| Memory management | give and take back memory, virtual memory |
| File management | files, folders, permissions |
| Device management | drivers, buffering, spooling |
| Protection and security | keep users and programs apart |
| Communication | messages between processes |
| Accounting and errors | record use, handle faults |

**Design approaches.** The aim is to separate **policy** (what to do) from **mechanism** (how to do it), so a policy can change without rewriting the mechanism.

1. **Layered approach.** The OS is a stack of levels. Each level uses only the level below. *Example*: the THE system by Dijkstra. Easy to test level by level, but each call passes through many layers.
2. **Kernel-based approach.** A small **kernel** holds only the basic mechanisms: process switching, communication, interrupts. Everything else runs outside. *Example*: Hydra; modern microkernels such as Mach.
3. **Virtual machine approach.** A **virtual machine monitor (hypervisor)** gives each user a full copy of the hardware, and each copy can run its own OS. *Example*: IBM VM/370, and today VMware and KVM.

```dot
rankdir=LR; subgraph cluster_a{label="Layered";color="#9bb8d3";a1[label="Users"];a2[label="I/O, files"];a3[label="Memory"];a4[label="CPU scheduling"];a5[label="Hardware"];a1->a2->a3->a4->a5} subgraph cluster_b{label="Kernel based";color="#9bb8d3";b1[label="File server"];b2[label="Shell, editors"];b3[label="Small kernel",fillcolor="#fff3cd"];b4[label="Hardware "];b1->b3;b2->b3;b3->b4} subgraph cluster_c{label="Virtual machine";color="#9bb8d3";c1[label="Linux"];c2[label="Windows"];c3[label="Hypervisor",fillcolor="#fff3cd"];c4[label="Hardware  "];c1->c3;c2->c3;c3->c4}
```

**Exam tip.** Give the functions in a table and compare the three approaches with a diagram and one example each.

@topic Types of advanced operating systems
A traditional OS serves one processor. **Advanced operating systems** were created for new architectures and for special applications.

```dot
rankdir=TB; a[label="Advanced operating systems",fillcolor="#fff3cd"];b[label="Driven by architecture"];c[label="Driven by application"];d[label="Distributed OS"];e[label="Multiprocessor OS"];f[label="Database OS"];g[label="Real-time OS"]; a->b;a->c;b->d;b->e;c->f;c->g;
```

**1. Distributed OS.** Many independent computers on a network appear to the user as **one computer**. No shared memory, no common clock. Problems: ordering of events, mutual exclusion without shared memory, partial failure.

**2. Multiprocessor OS.** Many processors share **one memory** and run one OS. The user sees one fast computer. Problems: synchronising processors, scheduling threads, cache effects.

**3. Database OS.** Supports transactions, concurrency control, buffer management and recovery in the OS itself.

**4. Real-time OS.** Every job has a **deadline**.

- *Hard real-time*: missing a deadline is a failure (air bag, pacemaker).
- *Soft real-time*: lateness only lowers quality (video).

**5. Network OS.** Each machine keeps its own OS, and the user knows which machine he is using (remote login, file copy). It is a step before a distributed OS.

| Point | Network OS | Distributed OS | Multiprocessor OS |
|---|---|---|---|
| Looks like one computer | no | yes | yes |
| Copies of the OS | one per machine, may differ | one per machine, same | one |
| Communication | shared files | messages | shared memory |
| Memory | separate | separate | shared |
| Fault tolerance | high | high | low |

**Exam tip.** Draw the classification, write three lines on each type, and add the comparison table.

@topic Process and concurrent processes
A **process** is a program in execution. It has code, data, a stack, registers and a **process control block (PCB)**. A program is a recipe; a process is the cooking.

**States.**

```dot
rankdir=LR; n[label="New"];r[label="Ready"];u[label="Running",fillcolor="#d4edda"];b[label="Blocked",fillcolor="#f8d7da"];t[label="Terminated"]; n->r[label="admit"];r->u[label="dispatch"];u->r[label="time over"];u->b[label="wait for I/O"];b->r[label="I/O done"];u->t[label="exit"];
```

**Concurrent processes** are processes whose execution overlaps in time.

- *Real overlap* on several processors.
- *Interleaving* on one processor that switches between them.

They are **independent** if neither can affect the other, and **interacting (cooperating)** if they share data or send messages.

**Why run things concurrently.** Faster results, better use of CPU and devices, sharing, and simpler program structure.

**Threads.** A thread is a line of execution inside a process. Threads of one process share code, data and files, but each has its own stack and registers. Creating and switching threads is much cheaper than for processes.

**Writing concurrency.**

- **fork and join**: fork starts a new process; join waits for it.
- **cobegin S1; S2; coend** (parbegin/parend): all statements inside may run together, and the next statement waits for all.

```text
x = 10
cobegin
   y = x + 5
   z = x * 2
coend
w = y + z        -- 15 + 20 = 35
```

**Precedence graph.** Nodes are statements, and an arrow means "must finish before".

```dot
rankdir=LR; a[label="x = 10"];b[label="y = x + 5"];c[label="z = x * 2"];d[label="w = y + z"]; a->b->d;a->c->d;
```

**Bernstein's conditions.** Two statements can run together if neither writes what the other reads or writes: W1 ∩ R2 = ∅, R1 ∩ W2 = ∅, W1 ∩ W2 = ∅. Above, y and z satisfy them because both only read x.

**Exam tip.** Define process and thread, draw the state diagram, and show cobegin with its precedence graph and Bernstein's conditions.

@topic The critical section problem
When several processes update shared data, the result can depend on who runs first. This is a **race condition**.

**Example.** Balance = 1000. P1 adds 500, P2 subtracts 200. Correct answer: 1300. Bad order: P1 reads 1000, P2 reads 1000, P1 writes 1500, P2 writes 800. The deposit is lost.

The part of code that touches shared data is the **critical section (CS)**.

```text
repeat
   entry section
      critical section
   exit section
      remainder section
until false
```

**Three requirements of a solution.**

1. **Mutual exclusion**: at most one process is in its CS.
2. **Progress**: if nobody is in the CS, one of those who want it must be chosen without endless delay.
3. **Bounded waiting**: there is a limit to how many times others go ahead of a waiting process. No starvation.

**Early solutions.**

- *Busy waiting (spinning)*: test a variable again and again. Wastes CPU.
- *Disabling interrupts*: works on one processor only, and is dangerous for user programs.
- *Test-and-set instruction*: read and set a lock in one indivisible step.

**Peterson's solution for two processes i and j.**

```text
flag[i] = true
turn = j
while (flag[j] and turn == j) do nothing
   critical section
flag[i] = false
```

*Why it works.* If both want to enter, turn has only one value, so one waits. If j does not want it, flag[j] is false and i enters. After j leaves and asks again, it sets turn = i, so i goes next.

**Semaphore (Dijkstra).** An integer S with two indivisible operations:

```text
P(S):  S = S - 1;  if S < 0 then block this process in S's queue
V(S):  S = S + 1;  if S <= 0 then wake one process from the queue
```

With S = 1: P(S); critical section; V(S). A negative S tells how many are waiting. A **binary semaphore** guards one resource, a **counting semaphore** guards n equal units.

**Exam tip.** Show the lost deposit, state the three requirements, then give Peterson's algorithm and the semaphore solution.

@topic Other synchronization problems
**1. Producer and consumer (bounded buffer).** Producers put items in a buffer of n slots and consumers remove them. *empty* = n, *full* = 0, *mutex* = 1.

```text
Producer:                     Consumer:
  make item                     P(full)
  P(empty)                      P(mutex)
  P(mutex)                        take item
    put item                    V(mutex)
  V(mutex)                      V(empty)
  V(full)                       use item
```

If a producer does P(mutex) before P(empty), and the buffer is full, it sleeps while holding mutex, and the consumer can never enter: **deadlock**.

**2. Readers and writers.** Many may read together, but a writer needs the file alone.

```text
Reader:                               Writer:
  P(mutex); rc = rc + 1                 P(wrt)
  if rc == 1 then P(wrt)                  write
  V(mutex)                              V(wrt)
    read
  P(mutex); rc = rc - 1
  if rc == 0 then V(wrt)
  V(mutex)
```

The first reader locks out writers and the last one lets them in. This is *readers' priority*, so a writer may starve. *Writers' priority* stops new readers when a writer waits.

**3. Dining philosophers.** Five philosophers, five forks; each needs both neighbours' forks to eat.

```dot
graph G{layout=circo; p1[label="P1"];f1[label="fork 1",shape=ellipse,fillcolor="#fff3cd"];p2[label="P2"];f2[label="fork 2",shape=ellipse,fillcolor="#fff3cd"];p3[label="P3"];f3[label="fork 3",shape=ellipse,fillcolor="#fff3cd"];p4[label="P4"];f4[label="fork 4",shape=ellipse,fillcolor="#fff3cd"];p5[label="P5"];f5[label="fork 5",shape=ellipse,fillcolor="#fff3cd"]; p1--f1--p2--f2--p3--f3--p4--f4--p5--f5--p1}
```

If all pick the left fork together, everyone waits for the right one: deadlock. *Fixes*: allow only four at the table; pick up both forks or none; one philosopher picks the right fork first.

**4. Cigarette smokers.** An agent puts two of three ingredients on the table, and only the smoker who holds the third may go. It shows that plain semaphores without conditions can be awkward.

**5. Sleeping barber.** A barber sleeps when there is no customer; customers leave when the waiting chairs are full.

**6. Serialisation and ordering.** Statement B must run after A: semaphore s = 0, do V(s) after A and P(s) before B.

**Exam tip.** Write producer-consumer with three semaphores and explain why the order of P operations matters, then readers-writers.

@topic Language mechanisms for synchronization
Semaphores are low level: one P in the wrong place and the program hangs. So languages offer safer constructs.

**1. Monitor (Hoare, Brinch Hansen).** A module with private shared data, procedures and an initial part. **Only one process can be active inside at a time**, and the compiler takes care of it.

Waiting is done with **condition variables**: x.wait blocks the caller and frees the monitor; x.signal wakes one waiter. If nobody waits, signal does nothing (a semaphore's V is remembered).

```text
monitor buffer
   item slot[N];  int count = 0;  condition notfull, notempty;
   procedure put(x):  if count == N then notfull.wait
                      add x;  count = count + 1;  notempty.signal
   procedure get(x):  if count == 0 then notempty.wait
                      take x; count = count - 1;  notfull.signal
end monitor
```

*Who runs after a signal?* Hoare: the woken process runs at once. Mesa and Java: the signaller continues, so the woken one must test again with *while* instead of *if*.

**2. Serializer.** Like a monitor, but the resource itself is used outside the guarded part inside a **crowd**, so several readers can work together. Queues are automatic: *enqueue(queue) until (condition)*. More concurrency than a monitor, less efficient.

**3. Path expressions.** The allowed order of operations is written once, like a regular expression.

| Expression | Meaning |
|---|---|
| path open ; read ; close end | in this order |
| path read + write end | one or the other |
| path {read} end | several reads together |
| path {read} + write end | many readers or one writer |

**4. Communicating sequential processes (CSP).** No shared variables. Processes meet at an input and output: *P!x* sends, *Q?y* receives, and both wait for each other (**rendezvous**). *Guarded commands* choose among several ready partners.

**5. Ada rendezvous.** A server task has *accept* statements; *select* chooses whichever caller is ready.

| Mechanism | Shared data | Mutual exclusion | Concurrency inside |
|---|---|---|---|
| Semaphore | yes | by the programmer | by the programmer |
| Monitor | yes | automatic | one at a time |
| Serializer | yes | automatic | allowed in a crowd |
| Path expression | yes | from the expression | allowed with { } |
| CSP, Ada | no, messages | not needed | yes |

**Exam tip.** Write the bounded buffer monitor, explain wait and signal, and compare monitor, serializer and path expression.

@topic Axiomatic verification of parallel programs
Testing cannot cover every interleaving of a parallel program. **Axiomatic verification** proves by logic that all of them are correct. The method is by Owicki and Gries, built on Hoare's logic.

**Notation {P} S {Q}.** If P (precondition) is true before S, and S ends, then Q (postcondition) is true after it. Example: {x = 5} x = x + 1 {x = 6}.

**Rules for sequential programs.**

| Rule | Statement |
|---|---|
| Assignment | {Q with x replaced by E} x = E {Q} |
| Sequence | {P} S1 {R} and {R} S2 {Q} give {P} S1; S2 {Q} |
| If | {P and B} S1 {Q} and {P and not B} S2 {Q} |
| While | {I and B} S {I} gives {I} while B do S {I and not B}; I is the invariant |

**Parallel program language.** *resource r (x): cobegin S1 // S2 coend*, and *with r when B do S*: enter only when r is free and B is true, then run S alone.

**Invariant of a resource, I(r).** Something about the shared data that is true whenever nobody is inside the critical section.

- **Critical section axiom**: if {I(r) and P and B} S {I(r) and Q}, then {P} with r when B do S {Q}.
- **Cobegin axiom**: if each {Pi} Si {Qi} is proved, and they do not interfere, then {P1 and ... and Pn and I(r)} cobegin S1 // ... // Sn coend {Q1 and ... and Qn and I(r)}.
- **Non-interference**: no statement of one process may make an assertion used in another's proof false.

**Worked example.** Prove that x = 2 after two processes each add 1.

```text
{x = 0}
resource r(x, a, b), a = 0, b = 0
cobegin
   with r do begin x = x + 1; a = 1 end
//
   with r do begin x = x + 1; b = 1 end
coend
{x = 2}
```

1. a and b are **auxiliary variables**: they are added only for the proof and do not change the program.
2. Invariant I(r): **x = a + b**.
3. Start: 0 = 0 + 0, true.
4. Process 1: before {a = 0 and x = a + b}, so x = b. After: x = b + 1 and a = 1, so x = a + b again. Post: a = 1. Process 2 is the same with b.
5. At the end: a = 1 and b = 1 and x = a + b, so **x = 2**. Proved.

Without the *with r* protection the invariant could be broken in the middle, and x could be 1.

**What can be proved.** Partial correctness, mutual exclusion, and freedom from deadlock (show that the condition "all blocked" contradicts the invariant).

**Exam tip.** State the Hoare notation and the invariant idea, then prove the x = 2 example with auxiliary variables.

@topic Process deadlocks: preliminaries, models, resources, system state
A **deadlock** is a state where each process in a set waits for something that only another process in the same set can give. No one can move, ever.

**Example.** P1 holds the printer and wants the scanner. P2 holds the scanner and wants the printer.

**Deadlock and starvation.** In a deadlock nobody in the set can go on. In starvation the others go on, and one process is always passed over.

**Resources.**

| Type | Meaning | Examples |
|---|---|---|
| Reusable | fixed number, returned after use | CPU, memory, printer, file |
| Consumable | created and used up | messages, signals, interrupts |
| Preemptible | can be taken away safely | CPU, memory |
| Non-preemptible | taking it spoils the work | printer in the middle of a page |

**Models of requests**, from simple to general.

| Model | The process waits for | Deadlock sign |
|---|---|---|
| Single-unit | one unit of one resource | cycle |
| AND | all the requested resources | cycle (one unit each) |
| OR | any one of the requested | knot |
| AND-OR | a mix | no simple structure |
| P out of Q | any P of Q resources | general |

**System state as a graph: general resource graph.** Circles are processes, boxes are resources, dots inside are units.

- **Request edge**: process to resource.
- **Assignment edge**: unit to process (reusable).
- **Producer edge**: resource to the process that makes it (consumable).

```dot
rankdir=LR; p1[label="P1",shape=circle];p2[label="P2",shape=circle];r1[label="R1\n●",fillcolor="#fff3cd"];r2[label="R2\n●",fillcolor="#fff3cd"]; r1->p1[label="held"];p1->r2[label="wants"];r2->p2[label="held"];p2->r1[label="wants"];
```

**Wait-for graph (WFG).** Leave out the resources: P1 → P2 means P1 waits for P2.

**Ways to deal with deadlock.**

- **Prevention**: make one of the four necessary conditions impossible.
- **Avoidance**: grant only if the state stays safe (Banker's algorithm).
- **Detection and recovery**: let it happen, find it, abort or preempt.
- **Ignore**: the ostrich method, when it is very rare.

**Exam tip.** Define deadlock with a graph, describe reusable and consumable resources, and list the request models with their deadlock sign.

@topic Necessary and sufficient conditions for deadlock
**Four necessary conditions (Coffman).** All must hold at the same time for a deadlock.

1. **Mutual exclusion**: a resource is used by one process at a time.
2. **Hold and wait**: a process keeps what it has while waiting for more.
3. **No preemption**: a resource is freed only by its holder.
4. **Circular wait**: P1 waits for P2, P2 for P3, ..., Pn for P1.

Break any one and deadlock cannot happen.

| Condition | How to break it | Cost |
|---|---|---|
| Mutual exclusion | share, or spool the printer | not possible for all |
| Hold and wait | ask for everything at the start | poor use of resources |
| No preemption | take back when a new request fails | work may be lost |
| Circular wait | number the resources, ask in rising order | order may be unnatural |

They are **necessary**, not always sufficient: with several units of a resource there can be a circular wait and still no deadlock.

**Cycle but no deadlock.** R1 has two units, held by P1 and P3. P1 wants R2, P2 holds R2 and wants R1. There is a cycle P1, R2, P2, R1, P1. But P3 can finish and free its unit of R1, then P2 goes on.

```dot
rankdir=LR; p1[label="P1",shape=circle];p2[label="P2",shape=circle];p3[label="P3",shape=circle,fillcolor="#d4edda"];r1[label="R1\n● ●",fillcolor="#fff3cd"];r2[label="R2\n●",fillcolor="#fff3cd"]; r1->p1;p1->r2;r2->p2;p2->r1;r1->p3;
```

**Conditions using the graph.**

| Case | Cycle | Knot |
|---|---|---|
| General | necessary | sufficient, when all grantable requests have been granted (expedient state) |
| One unit of every resource | necessary and sufficient | |
| Single-unit requests | necessary | necessary and sufficient |

A **knot** is a set of nodes where, from every node, you can reach all the others and nothing outside. In simple words: once you enter, there is no way out.

**Graph reduction.** Remove a process that can get everything it asks for, return its resources, and repeat. If all processes can be removed, there is **no deadlock**. If some remain, those are deadlocked.

*On the graph above*: P3 asks for nothing, remove it, R1 has a free unit. P2 gets it, finishes, R2 is free. P1 gets R2 and finishes. Fully reduced, so no deadlock.

**Exam tip.** List the four conditions with how to break each, then show a cycle without deadlock and reduce the graph.

@topic Single-unit requests, consumable and reusable resources
**1. Systems with single-unit requests.** Each process asks for one unit at a time and then waits, so it has only **one** outgoing request edge.

- Theorem: with all grantable requests granted, a **knot is necessary and sufficient** for a deadlock.
- If there is one unit of each resource, the test becomes: a **cycle**.
- The check is quick, since from each blocked process you follow a single edge.

**2. Systems with only reusable resources.** The number of units is fixed, and every holder will return them.

*Rules of the reusable resource graph*: units assigned are never more than the total, and requests plus allocation of one process are never more than the total.

**Test for deadlock**: try to reduce the graph completely. The order of reduction does not matter, so one attempt is enough.

**Worked example.** R1 has 3 units, R2 has 2.

| Process | Holds R1 | Holds R2 | Wants R1 | Wants R2 |
|---|---|---|---|---|
| P1 | 1 | 1 | 0 | 1 |
| P2 | 1 | 0 | 1 | 0 |
| P3 | 0 | 1 | 1 | 0 |

Free now: R1 = 3 - 2 = 1, R2 = 2 - 2 = 0.

1. P2 wants one R1: granted. It finishes and returns 2. Free R1 = 2.
2. P3 wants one R1: granted. It finishes and returns R1 and R2. Free R1 = 2, R2 = 1.
3. P1 wants one R2: granted, finishes.

All reduced, so there is **no deadlock**. If P2 also held the third unit of R1 (free R1 = 0), nobody could be satisfied, and all three would be deadlocked.

**3. Systems with only consumable resources.** A unit disappears when used, and new units come from **producers**. There is no fixed total.

- A process that is a producer of a resource can, when it runs freely, make as many units as needed.
- Here the **order of reduction matters**, so different orders must be tried. A state is safe from deadlock if at least one order reduces the graph.
- **Claim-limited graph**: draw every consumer with its largest possible request and let no units exist. If this worst case can be reduced, the system never deadlocks.

*Example.* P1 waits for a message from P2, and P2 waits for a message from P1. Neither can produce, so no reduction is possible: deadlock.

| Point | Reusable | Consumable |
|---|---|---|
| Number of units | fixed | changes |
| After use | returned | gone |
| Reduction order | does not matter | matters |
| Example | printer | message |

**Exam tip.** Work the reduction table step by step and contrast the two kinds of resource.
@unit DISTRIBUTED OPERATING SYSTEMS
@topic Introduction and issues in distributed operating systems
A **distributed system** is a group of independent computers, joined by a network, that share neither memory nor a clock and talk only by messages. A **distributed operating system** makes them look like a single computer.

**Why.** Sharing of resources, better speed, higher reliability (one machine can fail), and easy growth.

**System architectures.**

| Type | Idea |
|---|---|
| Minicomputer model | a few multi-user machines, network joined |
| Workstation model | each user has a workstation, files are shared |
| Processor pool model | many processors kept in a pool, given out when needed |

**Issues in the design.**

1. **Global knowledge.** No site knows the exact present state of all others, because messages take time.
2. **Naming.** Every object needs a name that is found anywhere. The name should not reveal the place (*location transparency*) or change when the object moves (*location independence*).
3. **Scalability.** Avoid central servers, central tables and broadcast, which choke when the system grows.
4. **Compatibility.** Binary level (same code), execution level (same source), or protocol level (only common protocols).
5. **Process synchronization.** Mutual exclusion and deadlock without shared memory.
6. **Resource management.** *Data migration*: bring the file. *Computation migration*: send the request, as in RPC. *Distributed scheduling*: move the process to an idle machine.
7. **Security.** Authentication (who are you) and authorisation (what may you do).
8. **Structuring.** Monolithic kernel, collective (micro) kernel, or object-oriented.
9. **Client-server computing.** Services run as servers, and any machine can ask.

```dot
rankdir=TB; n[label="Network",shape=ellipse,fillcolor="#fff3cd"];a[label="Computer 1\nCPU + memory\nDOS part"];b[label="Computer 2\nCPU + memory\nDOS part"];c[label="Computer 3\nCPU + memory\nDOS part"]; n->a[dir=both];n->b[dir=both];n->c[dir=both];
```

**Exam tip.** Define distributed OS, then explain at least six issues in two lines each.

@topic Communication primitives: message passing and RPC
**1. Message passing.** Two operations: *send(message, destination)* and *receive(message, source)*.

| Choice | Options |
|---|---|
| Blocking | the sender waits until the message is sent, or received |
| Non-blocking | the sender goes on at once |
| Buffered | the kernel keeps a copy, so user memory can be reused |
| Unbuffered | direct copy from user to user, faster |
| Synchronous | send and receive meet (rendezvous) |
| Asynchronous | the sender does not wait for the receiver |

*Drawbacks*: the programmer must pair requests with replies, convert data formats, find addresses and handle lost messages.

**2. Remote procedure call (RPC).** Calling a procedure on another machine looks like a local call.

```mermaid
sequenceDiagram
  participant C as Client program
  participant CS as Client stub
  participant SS as Server stub
  participant S as Server procedure
  C->>CS: add(2, 3)
  CS->>SS: message: add, 2, 3 (packed)
  SS->>S: unpack and call add(2, 3)
  S-->>SS: 5
  SS-->>CS: message: 5 (packed)
  CS-->>C: returns 5
```

**Design issues of RPC.**

- **Structure**: stubs are made automatically from the interface description.
- **Binding**: find the server through a *binding server* where each server registers its name and address.
- **Parameters**: values are packed (**marshalling**) into a common format. Pointers are a problem, since addresses mean nothing on another machine.
- **Errors**: the message, the reply or the server may be lost.

**Call semantics when something fails.**

| Semantics | Meaning | How |
|---|---|---|
| At least once | done one or more times | resend until a reply; safe only if repeating does no harm |
| At most once | never done twice | server remembers request numbers |
| Exactly once | done once | ideal, needs logging and recovery |

"Read balance" can be repeated safely (**idempotent**). "Withdraw 500" cannot.

**Exam tip.** Draw the RPC flow with stubs, explain binding and marshalling, and compare the call semantics.

@topic Inherent limitations and Lamport's logical clocks
**Two inherent limitations of a distributed system.**

1. **No global clock.** Clocks at different sites drift, so real times cannot be trusted to say which event came first.
2. **No shared memory.** No site can see the complete state at one instant. What it knows is always a little old.

*Example.* Rs. 500 is being moved from site A to site B. If A is read after sending and B before receiving, the money is missing from both. If read in the other order it is counted twice.

**Happened-before relation (→).**

- If a and b are in the same process and a comes first, then a → b.
- If a is the sending of a message and b is its receipt, then a → b.
- If a → b and b → c, then a → c.
- If neither a → b nor b → a, the events are **concurrent** (a ∥ b).

**Lamport's logical clock.** Each process Pi keeps a counter Ci.

- **IR1**: before each event, Ci = Ci + d (d = 1).
- **IR2**: a message carries the time tm of its sending. On receipt, Cj = max(Cj + d, tm + d).

**Worked example.** Two processes, all clocks 0.

```mermaid
sequenceDiagram
  participant P1
  participant P2
  Note over P1: a (1)
  Note over P2: e (1)
  P1->>P2: b sends m1 with time 2
  Note over P2: f receives: max(1+1, 2+1) = 3
  Note over P2: g (4)
  P2->>P1: h sends m2 with time 5
  Note over P1: c receives: max(2+1, 5+1) = 6
```

P1 events a, b, c have times 1, 2, 6. P2 events e, f, g, h have 1, 3, 4, 5.

**Clock condition**: if a → b then C(a) < C(b).

**Limitation**: the opposite is not true. C(e) = 1 < C(b) = 2, but e and b are concurrent. So from the numbers alone you cannot tell whether one event caused the other. Vector clocks solve this.

**Total order.** To give all events one fixed order, break ties by process number: (time, process id). Used in Lamport's mutual exclusion.

**Exam tip.** State the two limitations, write IR1 and IR2, work a two-process diagram, and give the limitation with a pair of concurrent events.

@topic Vector clocks and causal ordering of messages
**Vector clock (Fidge, Mattern).** With n processes, each Pi keeps a vector Ci of n numbers. Ci[i] counts its own events. Ci[j] is what Pi knows of Pj.

- **IR1**: before each event, Ci[i] = Ci[i] + 1.
- **IR2**: a message carries the sender's vector tm. The receiver first adds 1 to its own entry, then for every k takes Cj[k] = max(Cj[k], tm[k]).

**Comparing.** ta ≤ tb if every entry of ta is ≤ the same entry of tb. ta < tb if also some entry is smaller. Then:

- **a → b if and only if ta < tb.**
- a ∥ b if neither is smaller.

**Worked example (3 processes).**

| Event | Vector |
|---|---|
| P1: a (local) | (1,0,0) |
| P1: b sends m1 to P2 | (2,0,0) |
| P2: c receives m1 | (2,1,0) |
| P2: d sends m2 to P3 | (2,2,0) |
| P3: e (local) | (0,0,1) |
| P3: f receives m2 | (2,2,2) |

(1,0,0) < (2,2,2), so a → f. Compare e (0,0,1) with d (2,2,0): 0 < 2 but 1 > 0, so e ∥ d.

**Causal ordering of messages.** If send(m1) → send(m2), then every process that receives both must receive m1 first.

*Why.* On a group chat, the reply must not appear before the question.

```mermaid
sequenceDiagram
  participant P1
  participant P2
  participant P3
  P1->>P2: m1 "Exam on Monday?"
  P2->>P3: m2 "Yes, Monday"
  P1-->>P3: m1 arrives late
  Note over P3: hold m2 until m1 is delivered
```

**Birman-Schiper-Stephenson protocol (broadcast).** Only sends are counted.

1. Before broadcasting m, Pi does Ci[i] = Ci[i] + 1 and sends the vector VTm.
2. Pj holds the message from Pi until both are true: Cj[i] = VTm[i] - 1 (all earlier messages of Pi have come) and Cj[k] ≥ VTm[k] for all other k (Pj has seen all that Pi had seen).
3. On delivery, Cj is updated to the maximum.

*In the picture*: m1 has (1,0,0), m2 has (1,1,0). P3 has (0,0,0). For m2: entry of P2 is 1 - 1 = 0, fine, but C3[1] = 0 is less than 1, so m2 waits. After m1 arrives C3 = (1,0,0), and m2 is delivered.

**Schiper-Eggli-Sandoz protocol** does the same for messages to one receiver: each message carries a list of (destination, vector) pairs instead of needing broadcast.

**Exam tip.** Give the vector rules, fill a small table, decide one causal and one concurrent pair, then explain BSS with a delayed message.

@topic Global state, consistent cuts and Chandy-Lamport algorithm
The **global state** is the local state of every process plus the messages still travelling in every channel. It is needed to detect deadlock and termination and to make checkpoints. The trouble is that no one can freeze the whole system at one instant.

**Consistent global state.** For every message recorded as *received*, it must also be recorded as *sent*. An effect without its cause is not allowed.

- **Inconsistent**: received but not sent.
- **Consistent**: every receive has its send. Messages sent but not yet received are *in transit*.
- **Strongly consistent**: consistent and all channels are empty.

**Cut.** A line that cuts each process's time line once. Events on the left are the past. A cut is **consistent** if no message goes from the right side (future) to the left side (past).

```plot
for y,n in ((2,'P1'),(1,'P2'),(0,'P3')):
    ax.plot([0,10],[y,y],color='#24415f',lw=1.5);ax.text(-.3,y,n,ha='right',va='center',fontsize=11)
def m(a,b,c,d,col='#2b6cb0'): ax.annotate('',xy=(c,d),xytext=(a,b),arrowprops=dict(arrowstyle='->',color=col,lw=1.6))
m(1.5,2,2.8,1);m(4.2,1,5.4,0);m(6.2,0,7.2,1)
ax.plot([3.4,3.8,3.4],[2.3,1,-.3],'--',color='#0a7a4b',lw=2);ax.text(3.1,2.4,'C1: consistent',color='#0a7a4b',ha='center',fontsize=10)
ax.plot([6.5,3.7,6.7],[2.3,1,-.3],'--',color='#c0392b',lw=2);ax.text(7.2,2.4,'C2: inconsistent',color='#c0392b',ha='center',fontsize=10)
ax.set_xlim(-1,10.2);ax.set_ylim(-.5,2.7);ax.set_yticks([]);ax.set_xticks([]);ax.set_xlabel('time');ax.spines['left'].set_visible(False)
```

C2 is inconsistent because the message from P2 to P3 is received on the left of the line but sent on the right.

**Chandy-Lamport algorithm (snapshot).** Channels must be FIFO. It uses a special message called a **marker**.

1. *Sending rule*: Pi records its own state, and before sending anything else, sends a marker on each outgoing channel.
2. *Receiving rule*: when Pj gets a marker on channel c:
   - if it has **not** recorded its state: record it, write channel c as **empty**, and follow the sending rule;
   - if it **has** recorded: the state of c is all the messages that came on c after it recorded its state and before this marker.

It ends when every process has received a marker on every incoming channel.

**Worked example.** A has Rs. 500, B has Rs. 200. A records 500 and sends the marker to B. Before the marker arrives, B sends Rs. 50 to A. Then the marker comes: B records 150, channel A to B is empty, and B sends its marker. The Rs. 50 reaches A after A's recording and before B's marker, so it belongs to channel B to A. Total = 500 + 150 + 50 = **700**, correct.

The recorded state may never have existed at one instant, but it is a state the system could have passed through. That is enough for **stable properties** such as deadlock.

**Exam tip.** Define consistent state and cut with a sketch, write the two marker rules, and show the money example.

@topic Termination detection
A distributed job is **finished** when every process is idle **and** no message is on the way. Seeing that all are idle is not enough: a message in transit can wake one up.

**Model.**

- A process is *active* or *idle*.
- Only an active process can send computation messages.
- An idle process becomes active only when it receives a message.

**Huang's algorithm (weight throwing).** One process is the **controlling agent** with weight 1. All others have weight 0. Total weight in processes and messages always stays 1.

1. The agent starts by sending a message B(DW) with a part DW of its weight.
2. An active process with weight W that sends a message splits it: W = W1 + W2, keeps W1 and sends W2 with the message.
3. A process that receives B(DW) adds DW to its weight and becomes active.
4. When it becomes idle, it sends its whole weight back in a control message C(DW) to the agent.
5. The agent adds it. When its weight is **1 again**, the job has terminated.

**Worked example.**

| Step | Agent | P1 | P2 | On the way |
|---|---|---|---|---|
| Start: agent sends 0.5 to P1 | 0.5 | 0 | 0 | 0.5 |
| P1 receives it | 0.5 | 0.5 | 0 | 0 |
| P1 sends 0.25 to P2 | 0.5 | 0.25 | 0 | 0.25 |
| P1 is idle, returns 0.25 | 0.75 | 0 | 0 | 0.25 |
| P2 receives, works, returns 0.25 | 1 | 0 | 0 | 0 |

In row 4 all processes are idle but the weight is 0.75, so the agent correctly does **not** announce the end.

**Why it is right.** Total weight is always 1. If the agent has all of it, no process is active and no message is travelling.

**Practical point.** Halving again and again makes very small fractions, so weights are kept as whole numbers, for example starting from a large power of 2.

**Other method: token ring (Dijkstra).** A white token goes round the ring of idle processes. A process that sent work backwards turns black and blackens the token. If the token returns white, the job is finished.

**Exam tip.** Say why "all idle" is not enough, write the four rules of Huang's algorithm and fill a weight table.

@topic Distributed mutual exclusion: non-token algorithms (Lamport, Ricart-Agrawala)
With no shared memory, sites must agree by messages on who enters the critical section (CS).

**Two classes.**

- **Non-token (assertion) based**: ask others and wait for permission. Lamport, Ricart-Agrawala, Maekawa.
- **Token based**: only the holder of the one token may enter. Suzuki-Kasami, Singhal, Raymond.

**Measures.** Number of messages per CS, **synchronization delay** (time between one leaving and the next entering), response time, and throughput.

**Lamport's algorithm.** Channels are FIFO. Each site keeps a queue of requests ordered by (timestamp, site).

1. *Request*: Si sends REQUEST(ts, i) to all and puts it in its own queue.
2. *Reply*: Sj returns a time-stamped REPLY and puts the request in its queue.
3. *Enter* when both hold: Si has got a message with a later timestamp from every other site, and its request is at the head of its queue.
4. *Release*: Si removes its request and sends RELEASE to all. They remove it too.

**Messages: 3(N - 1)** per CS: N - 1 requests, N - 1 replies, N - 1 releases. Synchronization delay: T, one message time.

**Example (3 sites).** S1 asks with (2, 1), S2 asks with (1, 2). Queue everywhere: (1,2), (2,1). S2 is at the head and has replies from S1 and S3, so it enters. After S2's RELEASE, S1 is at the head and enters. Messages for each: 3 × 2 = 6.

**Ricart-Agrawala algorithm** merges reply and release.

1. Si sends REQUEST(ts, i) to all.
2. Sj replies at once if it is neither in the CS nor asking, or if its own request is later. Otherwise it **defers** the reply.
3. Si enters after receiving **all N - 1 replies**.
4. On leaving, Si sends the deferred replies.

**Messages: 2(N - 1)**. For N = 3: 4.

```mermaid
sequenceDiagram
  participant S1
  participant S2
  participant S3
  Note over S1: asks with time 2
  Note over S2: asks with time 1
  S2->>S1: REQUEST (1,2)
  S1->>S2: REQUEST (2,1)
  S1-->>S2: REPLY (S2 is earlier)
  S3-->>S2: REPLY
  Note over S2: in the CS, S1's reply is deferred
  S3-->>S1: REPLY
  S2-->>S1: REPLY after leaving
  Note over S1: enters the CS
```

**Maekawa's algorithm.** Ask only a set of about √N sites. Any two sets share at least one site, which gives permission to one at a time. Messages between 3√N and 5√N, but it can deadlock and needs extra messages to solve it.

| Algorithm | Messages per CS | Delay |
|---|---|---|
| Lamport | 3(N-1) | T |
| Ricart-Agrawala | 2(N-1) | T |
| Maekawa | 3√N to 5√N | 2T |
| Suzuki-Kasami | 0 or N | T |

**Exam tip.** Write Lamport's steps with a two-request example, count the messages, then show how Ricart-Agrawala saves N - 1.

@topic Token-based mutual exclusion: Suzuki-Kasami's broadcast algorithm
There is exactly **one token** in the system. A site may enter the critical section (CS) only while it holds the token, so mutual exclusion is automatic. The problem is only how to find the token and pass it fairly.

**Data.**

- Each site Si has **RNi[1..N]**: the largest request number seen from each site.
- The token carries **LN[1..N]**: the request number last served for each site, and **Q**: a queue of waiting sites.

Site j has an unserved request when **RN[j] = LN[j] + 1**. Older numbers are outdated and ignored.

**Algorithm.**

1. *Request.* If Si does not have the token: RNi[i] = RNi[i] + 1, and send REQUEST(i, RNi[i]) to all.
2. *On receiving REQUEST(i, n)*, Sj sets RNj[i] = max(RNj[i], n). If Sj has the token, is not in the CS, and RNj[i] = LN[i] + 1, it sends the token to Si.
3. *Enter* the CS when the token arrives.
4. *Leaving*: set LN[i] = RNi[i]. For every site j not in Q with RNi[j] = LN[j] + 1, add j to Q. If Q is not empty, remove the first and send the token to it.

**Worked example (3 sites).** S1 has the token and is in the CS. LN = (0,0,0), RN1 = (1,0,0).

1. S2 asks: RN[2] = 1. S3 asks: RN[3] = 1. All sites note RN = (1,1,1).
2. S1 leaves: LN[1] = 1. S2: RN 1 = LN 0 + 1, yes. S3: yes. Q = (2, 3).
3. S1 sends the token to S2 with Q = (3).
4. S2 leaves: LN[2] = 1. S1: RN 1 = LN 1 + 1? No. Q stays (3). The token goes to S3.

```dot
rankdir=LR; a[label="S1 leaves CS\nLN = (1,0,0)\nQ = 2, 3"];b[label="S2 in CS\nQ = 3"];c[label="S2 leaves\nLN = (1,1,0)"];d[label="S3 in CS\nQ empty"]; a->b[label="token"];b->c;c->d[label="token"];
```

**Performance.** 0 messages if the site already has the token, otherwise **N** (N - 1 requests + 1 token). Delay 0 or T.

**No starvation**, because every waiting site is put in Q and served in order.

**Weak points.** Requests are broadcast to all. A lost token must be found or made again, taking care that there are never two.

| Point | Non-token | Token |
|---|---|---|
| Permission from | other sites | having the token |
| Danger | deadlock | token loss |
| Messages (N = 10) | Lamport 27, R-A 18 | 0 or 10 |

**Raymond's tree algorithm.** Sites form a tree and each points towards the token. Requests travel along the tree, so only about log N messages are needed.

**Exam tip.** Explain RN, LN and Q, write the four steps, and trace three sites with numbers.

@topic Distributed deadlock detection: issues and centralized algorithms
In a distributed system each site knows only its own waits. A deadlock may pass through several sites with no single site seeing it.

```dot
rankdir=LR; subgraph cluster_1{label="Site 1";color="#9bb8d3";p1[label="P1",shape=circle];p2[label="P2",shape=circle];p1->p2} subgraph cluster_2{label="Site 2";color="#9bb8d3";p3[label="P3",shape=circle];p4[label="P4",shape=circle];p3->p4} p2->p3[color="#c0392b"];p4->p1[color="#c0392b"];
```

Neither site has a cycle alone. Together there is P1, P2, P3, P4, P1.

**Why prevention and avoidance are rarely used here.** Asking for everything early wastes resources, and avoidance needs the global state for each request. So **detection** is preferred.

**Issues.**

1. **Detection**: keep the wait-for graph (WFG) and search it for cycles.
2. **Correctness**: *progress* (every deadlock is found in finite time) and *safety* (no **phantom** or false deadlock).
3. **Resolution**: choose a victim, roll it back, free its resources and clean the graph.

**Organisation of control.** *Centralized*: one control site has the whole WFG. *Distributed*: all share the work. *Hierarchical*: sites in a tree, each finds deadlocks among its children.

**Centralized algorithms.**

**(a) Completely centralized.** Every request and release goes to the control site. Simple, but it is slow, a single point of failure, and each request pays a round trip.

*Improved way*: each site keeps its local WFG and sends it on every change, or from time to time, or when asked.

**Phantom deadlock.** P1 releases R at site 1 (message m1), then asks for S at site 2 (message m2). If the control site gets m2 before m1, it sees both the old wait and the new one and reports a cycle that does not exist.

**(b) Ho-Ramamoorthy two-phase.** Each site keeps a **status table** of its processes: resources held and waited for. The control site collects the tables and builds the WFG. If there is a cycle, it collects again and uses only the waits present in **both** reports. (It was later shown that it can still report false deadlocks.)

**(c) Ho-Ramamoorthy one-phase.** Each site keeps two tables: a *resource status table* and a *process status table*. The control site uses an edge only if both tables agree on it. No phantom deadlocks and one round is enough, but more storage and longer messages.

| Point | Two-phase | One-phase |
|---|---|---|
| Collections | two | one |
| Tables per site | one | two |
| False deadlock | possible | no |
| Message size | smaller | larger |

**Exam tip.** Draw a deadlock across two sites, explain phantom deadlock with two messages, then the one-phase and two-phase algorithms.

@topic Distributed deadlock detection algorithms
Here no single site has the whole graph. The four families are:

| Family | Idea | Example |
|---|---|---|
| Path pushing | send parts of the wait-for graph to neighbours | Obermarck |
| Edge chasing | send a small probe along the edges | Chandy-Misra-Haas |
| Diffusing computation | send queries and count the replies | Chandy-Misra-Haas for OR |
| Global state detection | take a snapshot and search it | Bracha-Toueg |

**1. Obermarck's path pushing.** External waits are shown by a node **Ex**. If a local cycle does not include Ex, there is a deadlock. If a cycle passes through Ex (Ex, P1, P2, Ex), the site sends this path to the next site, only when the first process number is higher than the last, which halves the messages. Messages: n(n-1)/2.

**2. Chandy-Misra-Haas edge chasing (AND model).** A **probe (i, j, k)** means: started for Pi, sent by the site of Pj to the site of Pk.

1. Pi is blocked. If Pi depends on itself locally, it is deadlocked. Otherwise, for each Pj that Pi depends on and which waits for Pk at another site, send probe (i, j, k).
2. On receiving (i, j, k): act only if Pk is blocked, this is the first such probe for i, and Pk really has not replied to Pj. Mark dependent_k(i) = true.
3. If **k = i**, then Pi is **deadlocked**. Otherwise send the probe on along Pk's waits to other sites.

```dot
rankdir=LR; p1[label="P1",shape=circle,fillcolor="#fff3cd"];p2[label="P2",shape=circle];p3[label="P3",shape=circle];p4[label="P4",shape=circle]; p1->p2[label="(1,1,2)"];p2->p3[label="(1,2,3)"];p3->p4[label="(1,3,4)"];p4->p1[label="(1,4,1)",color="#c0392b"];
```

With each process at a different site, the probe (1,4,1) comes back to P1: k = i, so there is a deadlock. Messages: at most m(n-1)/2 for m processes over n sites; each message is only three integers.

**3. Diffusing computation (OR model).** A blocked process sends **query** messages to all it waits for. A blocked process passes them on, and replies only after all of its own queries are answered. An active process stays silent. If the starter gets a reply to **every** query, it is deadlocked, because nobody in its reach is active.

**4. Hierarchical: Menasce-Muntz.** Controllers form a tree. Leaf controllers manage resources, and each parent finds deadlocks that cross its children. **Ho-Ramamoorthy hierarchical**: sites in clusters, with a control site per cluster and one central site.

**Resolution.** Usually the process that found the deadlock, or the youngest, is aborted. Care is needed that two sites do not each kill a different victim for the same cycle.

**Exam tip.** Name the four families, trace probes round a four-process cycle, and say how OR differs from AND.

@topic Agreement protocols: classification, solutions, applications
Sites must often agree on a value although some of them are faulty. Example: should all sites commit?

**Faults.** *Crash*: stops. *Omission*: misses messages. *Malicious (Byzantine)*: sends different values to different sites.

**Assumptions.** n processors, at most m faulty; every pair can talk directly; the receiver knows the sender; messages are not changed on the way; the system is **synchronous** (known time limits). In an asynchronous system, no protocol can guarantee agreement even with one crash (Fischer, Lynch and Paterson).

**Oral message**: a faulty processor can lie about what it received. **Signed message**: it cannot change another's signed message, so agreement is easier.

**Three problems.**

| Problem | Who starts | Agreement on |
|---|---|---|
| Byzantine agreement | one source | one value |
| Consensus | every processor has a value | one value |
| Interactive consistency | every processor has a value | a vector of all values |

For Byzantine agreement: (1) all non-faulty processors agree on the same value, and (2) if the source is not faulty, that value is the source's.

**Upper bound**: with oral messages it is possible only if **n ≥ 3m + 1**. So 1 traitor needs at least 4 processors. With 3 it is impossible.

**Why 3 are not enough.** P2 hears "1" from the source and "0" from P3. It cannot tell whether the source or P3 is lying.

**Lamport-Shostak-Pease algorithm OM(m).**

- **OM(0)**: the source sends its value; each uses what it got, or 0 if nothing.
- **OM(m)**: the source sends its value to all. Each receiver acts as the source of OM(m-1) and sends the value to the remaining n - 2. Each then takes the **majority** of the values.

**Worked example (n = 4, m = 1).** Source S sends 1 to P1, P2, P3. P3 is faulty and tells P1 "0" and P2 "0".

| | From S | From P1 | From P2 | From P3 | Majority |
|---|---|---|---|---|---|
| P1 | 1 | - | 1 | 0 | **1** |
| P2 | 1 | 1 | - | 0 | **1** |

Both good processors agree on 1. If instead S is faulty and sends 1, 0, 1, every receiver exchanges and gets {1, 0, 1}, so all choose 1. They still agree.

Cost: m + 1 rounds and O(nᵐ) messages. Dolev and others gave algorithms with polynomial messages.

**Applications.**

1. **Fault-tolerant clock synchronization**: *interactive convergence* takes the average, ignoring clocks too far away; *interactive consistency* takes the median of agreed values.
2. **Atomic commit** in distributed databases: all sites commit or all abort.
3. Leader election, replicated state machines and blockchains (Paxos, Raft, PBFT).

**Exam tip.** State the three problems in a table, the 3m + 1 bound, then work OM(1) with four processors.
@unit DISTRIBUTED RESOURCE MANAGEMENT
@topic Distributed file systems: architecture
A **distributed file system (DFS)** lets users on many machines share files as if all were on the local disk. The files sit on **file servers**, and users work on **clients**.

**Goals.**

- **Network transparency**: a remote file is opened with the same commands as a local one.
- **High availability**: files can be used even if some machines fail.

**Architecture.** Two services do the main work:

- **Name server**: turns a file name into its place (server and file id).
- **Cache manager**: keeps copies of remote data. On the client it saves network traffic, and on the server it saves disk reads.

```dot
rankdir=TB; q[label="Program asks for data"];a[label="In client cache?",shape=diamond];b[label="On local disk?",shape=diamond];s[label="Send request to file server",fillcolor="#fff3cd"];c[label="In server cache?",shape=diamond];d[label="Server reads its disk,\nkeeps it in server cache"];r[label="Return data,\nkeep it in client cache",fillcolor="#d4edda"]; q->a;a->r[label="yes"];a->b[label="no"];b->r[label="yes"];b->s[label="no"];s->c;c->r[label="yes"];c->d[label="no"];d->r;
```

**Examples.**

| System | Main idea |
|---|---|
| Sun NFS | any machine can be server and client; server is stateless; RPC |
| Andrew (AFS), Coda | whole files cached on the client's disk; Coda also works disconnected |
| Sprite | big memory caches, server watches for sharing |
| HDFS, GFS | huge files, blocks replicated on many servers |

**NFS structure.** Programs call the **virtual file system (VFS)** layer, which decides whether the file is local or remote. Remote calls go by RPC to the server.

**Exam tip.** State the two goals, draw the data access flow from cache to server disk, and name the services.

@topic Mechanisms for building distributed file systems
**1. Mounting.** Joins a remote directory tree to a point in the local tree. After mounting, a user moves into it like any folder. The kernel keeps a **mount table**. The mount information can be kept at each client (NFS, so different clients may see different trees) or at the servers (all see the same tree).

```dot
rankdir=TB; r[label="/ (client)"];h[label="home"];p[label="project\n(mount point)",fillcolor="#fff3cd"];x[label="docs"];y[label="code"]; r->h;r->p;p->x[style=dashed,label="server X"];p->y[style=dashed];
```

**2. Caching.** Keep copies of recently used data in client memory or on the client's disk. Works because of **locality**: the same data tends to be used again.

**3. Hints.** Making caches always exact is costly. A **hint** is cached data that may be wrong. If it is right, time is saved. If it is wrong, the error is noticed and corrected. Example: the remembered address of a file's server.

**4. Bulk data transfer.** The cost of a message is mostly fixed work (headers, context switches, protocol). So send many blocks together. *Example*: if each message costs 4 ms fixed and 1 ms per block, 8 blocks one by one take 8 × 5 = 40 ms, but in one message 4 + 8 = 12 ms.

**5. Encryption.** Stops others from reading or changing data on the network. Two sides that want to talk first get a **session key** from an authentication server, as in Kerberos.

| Mechanism | Problem it solves |
|---|---|
| Mounting | one name space |
| Caching | network delay |
| Hints | cost of keeping caches exact |
| Bulk transfer | cost per message |
| Encryption | security |

**Exam tip.** Explain the five mechanisms in this order, with the mount picture and the bulk transfer calculation.

@topic Design issues in distributed file systems
**1. Naming and name resolution.** Three ways:

- *Host:path* (server1:/a/b). Simple, but not transparent.
- *Mounting* remote directories into the local tree.
- *One global directory*: the same name everywhere. Best, but hard with different systems.

A name server that is central is a bottleneck, so parts of the name space are given to different servers.

**2. Caches on disk or in main memory.** Memory: faster, works on diskless machines, but small. Disk: large, survives a crash, but slower.

**3. Writing policy.** When does a changed block go to the server?

| Policy | How | Reliability | Speed |
|---|---|---|---|
| Write-through | at every write | best | slowest |
| Delayed write | after some seconds | may lose recent changes | fast, short-lived files never travel |
| Write on close | when the file is closed | may lose more | good for files open for a short time |

**4. Cache consistency.**

- *Server-initiated*: the server tells clients that their copy is old. The server must remember who has what (stateful).
- *Client-initiated*: the client checks with the server before using its copy. Safe, but costs a message each time.
- *No caching* for a file while it is open for writing by several clients.

**5. Availability.** Keep **replicas** on several servers. *Unit of replication*: a file, or a group of files (volume). Copies must be kept the same, for example with voting.

**6. Scalability.** Avoid central points. Use client caches, server-initiated invalidation, and many threads in the server. Read-only files (programs) can be copied freely.

**7. Semantics of sharing.**

| Semantics | When others see a write |
|---|---|
| Unix | at once |
| Session (AFS) | after the file is closed, for those who open it later |
| Immutable files | never changed, only new versions |
| Transactions | after commit, all or nothing |

**Stateless and stateful servers.** Stateless (NFS version 3): every request carries everything needed, so a crash is easy to recover from. Stateful: the server remembers open files. Faster and can lock, but state must be rebuilt after a crash.

**Exam tip.** List seven issues; give tables for writing policy and semantics; compare stateless with stateful.

@topic Distributed shared memory: architecture and motivation
**Distributed shared memory (DSM)** gives programs on different computers one common address space, although the memories are physically separate. The programmer writes *x = x + 1*. The DSM software finds where x is and moves data by messages.

```dot
rankdir=TB; s[label="One shared virtual address space",fillcolor="#fff3cd"];m1[label="Mapping manager 1"];m2[label="Mapping manager 2"];m3[label="Mapping manager 3"];a[label="Memory 1\nCPU 1"];b[label="Memory 2\nCPU 2"];c[label="Memory 3\nCPU 3"];n[label="Network",shape=ellipse]; s->m1->a;s->m2->b;s->m3->c;a->n[dir=both];b->n[dir=both];c->n[dir=both];
```

**How a reference works.** The **mapping manager** (in the OS or the run-time library) checks whether the page is in local memory. If not, a page fault happens and the page is brought from the machine that has it.

**Advantages.**

1. Easier to program than send and receive.
2. Complex structures with pointers can be shared directly.
3. A whole page moves at once, so nearby data comes free (locality).
4. Cheaper than a real multiprocessor, and no common bus to choke.
5. Large total memory.
6. Programs written for shared-memory machines can be moved easily.

**Drawbacks.** Slower than real shared memory; heavy sharing makes pages travel back and forth; keeping copies equal costs messages.

| Point | Message passing | DSM |
|---|---|---|
| Programmer sees | send, receive | variables |
| Data moved | exactly what is asked | whole page or object |
| Copies kept equal by | program | system |
| Control of cost | full | hidden |

**Exam tip.** Draw the single address space over separate memories, explain the mapping manager and give five advantages.

@topic Algorithms for implementing DSM
Two questions: does the data **move** to the user, and may there be **many copies**?

| Algorithm | Data moves | Copies | In one line |
|---|---|---|---|
| Central server | no | one | every access is a message to the server |
| Migration | yes | one | the page goes to whoever needs it |
| Read replication | yes | many for reading | one writer or many readers |
| Full replication | yes | many for reading and writing | many readers and many writers |

**1. Central server.** One server keeps all shared data and answers reads and writes. Simple, one copy, no consistency trouble. The server is a bottleneck. It can be divided: each server holds part of the data.

**2. Migration.** The page moves to the site that touches it, and all accesses are then local. Good with locality. Bad when two sites use it in turn: the page keeps travelling, which is called **thrashing**. Search for the page is by a home server or by hints.

**3. Read replication.** On a read, a copy is made. On a write, all other copies are **invalidated** first (write-invalidate). Good when reads are many.

*Example of the write*: page x is copied at A, B, C. B wants to write: invalidate A and C, wait for their acknowledgements, then write. Later A reads x, faults, and gets the new copy.

**4. Full replication.** Many can write at the same time. The writes must be put in one order: a **sequencer** gives each write the next number and broadcasts it. Each site applies writes in number order, and asks again if a number is missing.

```dot
rankdir=LR; a[label="Site A\nwrites x = 5"];s[label="Sequencer",fillcolor="#fff3cd"];b[label="Site A copy"];c[label="Site B copy"];d[label="Site C copy"]; a->s[label="write"];s->b[label="no. 7"];s->c[label="no. 7"];s->d[label="no. 7"];
```

**Which is best?** Many reads, few writes: read replication. Mostly one user at a time: migration. Rare, scattered access: central server.

**Exam tip.** Give the 2 × 2 idea (move or not, one copy or many), then each algorithm in three lines with thrashing and the sequencer.

@topic Memory coherence, coherence protocols and design issues of DSM
**Memory coherence.** A read should return the value the programmer expects. How strict this is, is the **consistency model**.

| Model | Promise |
|---|---|
| Strict | a read returns the latest write in real time; impossible in practice |
| Sequential | all sites see all operations in one same order |
| General | all copies become equal after all writes finish |
| Processor | writes of one processor are seen in order; writes of different processors may be seen in different orders |
| Weak | shared data is made consistent only at synchronization points |
| Release | at **acquire** you get the changes, at **release** you publish yours |

The weaker the model, the fewer the messages and the more care the programmer needs.

**Two ways to keep copies equal.**

- **Write-invalidate**: before writing, cancel the other copies. Good for several writes in a row by one site.
- **Write-update**: send the new value to all copies. Good when others read soon after each write, but uses many messages.

**Coherence protocols in real systems.**

- **IVY**: write-invalidate, page level. Each page has an **owner**. A manager finds it. *Centralized manager*: one site knows every owner. *Fixed distributed*: page p is looked after by site p mod N. *Dynamic distributed*: each site keeps a **probable owner** and requests are forwarded along these guesses.
- **PLUS**: write-update, with one **master copy** per page. A write goes first to the master and then down the list of copies.
- **Unify**, **type-specific memory** (Munin): different protocol for each type of data, such as read-only, migratory, write-many.
- **Clouds**: object level, data moves with the lock.

**Design issues.**

1. **Granularity**: size of the shared unit. Large: fewer faults, but more **false sharing**, where two sites use different variables that happen to be on the same page and the page keeps moving.
2. **Page replacement**: when memory is full, which page goes? Read-only copies can be dropped. Owned pages must be sent to another site. Normal least recently used must be changed to look at the page type.
3. **Locating data**: owner or manager, as above.
4. **Thrashing**: keep a page at a site for a minimum time before it may leave.

```dot
rankdir=LR; p[label="Page 12:  x  |  y",fillcolor="#fff3cd"];a[label="Site A\nuses only x"];b[label="Site B\nuses only y"]; a->p[dir=both,label="page moves"];b->p[dir=both,label="page moves"];
```

**Exam tip.** Give the consistency models in a table, compare invalidate with update, explain IVY's three managers, and define false sharing.

@topic Distributed scheduling: issues and components
**Distributed scheduling (load distributing)** spreads the work of the system over its computers, so that some do not sit idle while jobs wait at others.

**Motivation.** With N = 10 computers, each busy 70% of the time, the chance that one is idle is 0.3. The chance that at least one is idle is 1 - 0.7¹⁰ = 0.97. So there is nearly always an idle machine somewhere while jobs may be waiting elsewhere.

**Issues.**

1. **Load.** How to measure it? CPU queue length is simple and works well. CPU utilisation is an alternative.
2. **Classification.** *Static*: fixed rule, does not look at the present state. *Dynamic*: uses the present load. *Adaptive*: also changes its own behaviour, such as stopping its search when the whole system is busy.
3. **Load balancing or load sharing.** *Balancing* tries to make all loads equal and needs more transfers. *Sharing* only makes sure that no machine is idle while jobs wait elsewhere.
4. **Preemptive or non-preemptive transfer.** *Preemptive*: move a job that has started, with memory, registers and open files. Costly. *Non-preemptive* (**task placement**): move only jobs that have not started. Cheap.

**Four components of a load distributing algorithm.**

| Component | Question | Usual answer |
|---|---|---|
| Transfer policy | is this node a sender or a receiver? | threshold T on queue length: above T sender, below T receiver |
| Selection policy | which job to move? | a newly arrived job; long enough to repay the cost |
| Location policy | which partner? | polling nodes at random or in turn |
| Information policy | when to collect load data? | on demand, from time to time, or when the state changes |

```dot
rankdir=LR; n[label="New job\narrives"];t[label="Queue > T?",shape=diamond];r[label="Run here",fillcolor="#d4edda"];p[label="Poll a node"];q[label="Its queue < T?",shape=diamond];s[label="Send the job",fillcolor="#fff3cd"]; n->t;t->r[label="no"];t->p[label="yes"];p->q;q->s[label="yes"];q->p[label="no, try next\n(up to a limit)"];
```

**Stability.** *Queueing view*: work plus overhead must not be more than the capacity, or queues grow for ever. *Algorithmic view*: a job must not be passed around for ever (**processor thrashing**).

**Exam tip.** Show the idle-machine probability, then the issues, and the four policies in a table with the flow for a new job.

@topic Load distributing algorithms
**1. Sender-initiated.** The busy node looks for a free one.

- Transfer: threshold on queue length, new jobs only.
- Location: *random* (send to any node, no poll), *threshold* (poll up to a limit, send to the first node below T), or *shortest* (poll several, choose the shortest queue).
- Works well at **low and medium load**. At high load nobody is free, and polling adds more load, so it becomes **unstable**.

**2. Receiver-initiated.** The free node looks for a busy one.

- When a job finishes and the queue is below T, poll nodes until one with extra jobs is found.
- Works well at **high load**, since busy nodes are easy to find, and it is **stable**. At low load the polls do little harm.
- Problem: jobs at the busy node have usually started, so a **preemptive** (costly) transfer is needed.

**3. Symmetrically initiated.** Both look. Good at all loads, but it has the instability of the sender part at high load. *Above-average algorithm* (Krueger and Finkel): each node tries to stay within a band around the estimated average load.

**4. Adaptive.**

*Stable symmetrically initiated*: each node keeps three lists of the others: **senders, receivers, OK**. At first all are thought to be receivers. Every poll updates the lists.

- A sender polls the head of its receiver list. When that list becomes empty, it stops polling. So at high load the sender part switches itself off: stable.
- A receiver polls the senders list first, then OK, then receivers.

*Stable sender-initiated*: uses the same lists, and in addition tells others when it becomes free, so only new jobs are ever moved.

| Algorithm | Low load | High load | Stable | Transfer |
|---|---|---|---|---|
| Sender-initiated | good | poor | no | non-preemptive |
| Receiver-initiated | fair | good | yes | mostly preemptive |
| Symmetric | good | poor | no | both |
| Stable symmetric | good | good | yes | both |

**Which to choose?** If the system never gets very busy: sender-initiated. If it can reach high load: a stable algorithm. If the load changes a lot between nodes: a stable symmetric algorithm.

**Requirements of a good method.** Scalable, location transparent, correct (same result as local), and able to preempt when the owner of a workstation returns.

**Task migration.** Freeze the process, move its state (registers, memory, open files, messages), and start it there. *Pre-copying* sends memory while it still runs, so the frozen time is short. *Copy on reference* sends pages only when needed.

**Exam tip.** Compare the algorithms in a table by load level and stability, and explain why sender-initiated fails at high load.
@unit FAILURE RECOVERY AND FAULT TOLERANCE
@topic Basic concepts and classification of failures
**Fault, error, failure.**

```dot
rankdir=LR; f[label="Fault\nbad memory chip,\nwrong code"];e[label="Error\nwrong value in\nthe system state"];x[label="Failure\nsystem does not do\nwhat it should",fillcolor="#f8d7da"]; f->e->x;
```

- **Fault**: the cause.
- **Error**: the part of the state that is wrong.
- **Failure**: the user sees wrong service.
- **Erroneous state**: a state that can lead to failure if nothing is done. **Recovery** brings it back to an error-free state.

**Kinds of fault.** *Transient* (comes once), *intermittent* (comes and goes), *permanent*.

**Classification of failures.**

| Failure | What happens | Examples | Recovery |
|---|---|---|---|
| Process | wrong result or process stops | deadlock, time-out, bad input, protection violation | abort or restart the process |
| System | processor stops, main memory is lost, disk is safe | power cut, software bug | reboot and restore state |
| Secondary storage | data on disk is lost | head crash, bad sector | backup copy and log, or RAID |
| Communication | messages lost, late or changed, links cut | broken cable, full buffers | resend, another route |

**System failure in detail.**

- *Amnesia*: restarts in a fixed starting state, remembers nothing.
- *Partial amnesia*: some part is remembered.
- *Pause*: restarts in the same state as before.
- *Halting*: never restarts.

**Network partition**: a communication failure divides the sites into groups that cannot talk to each other.

**Exam tip.** Draw fault, error, failure, then the four classes with cause and recovery in a table.

@topic Backward and forward error recovery
**Forward error recovery.** If the damage is known exactly, repair the state and **go on**. *Example*: an error-correcting code fixes one wrong bit. Little lost time, but it works only for expected errors.

**Backward error recovery.** Go **back** to an earlier good state (**recovery point**) and start from there. Works for any error, and it is independent of the program. Costs time to save and restore, and the same error may come again.

| Point | Forward | Backward |
|---|---|---|
| Needs to know the error | yes | no |
| Work lost | little | since the last recovery point |
| General | no | yes |
| Can undo printing, cash given | not needed | no |

**System model.** Data lives on disk and is brought to memory to change. **Stable storage** never loses data (kept as two copies written one after the other). It holds the logs and recovery points.

**Two ways of backward recovery.**

**1. Operation-based.** Record every change, so it can be undone or redone.

- *Update in place*: each update writes a **log** record: name, old value, new value. **Undo** puts back old values, **redo** puts new values.
- *Write-ahead log (WAL)*: write the undo log **before** updating the object, and write both undo and redo logs before commit. Otherwise a crash between the update and the log would leave a change that cannot be undone.

*Example.*

| Log | Meaning |
|---|---|
| T1 start | |
| T1, A, 1000, 500 | A changed from 1000 to 500 |
| T1, B, 200, 700 | B changed from 200 to 700 |
| T1 commit | |

Crash **before** commit is written: undo, A = 1000, B = 200. Crash **after** commit: redo, A = 500, B = 700.

**2. State-based.** Save the whole state from time to time: a **checkpoint**. After an error, **roll back** to it.

- *Shadow pages*: only changed pages are copied. The old page stays as the shadow. Commit: the page table points to the new page. Abort: throw the new page away.

```dot
rankdir=LR; t[label="Page table"];o[label="Old page (shadow)"];n[label="New page (changed)",fillcolor="#fff3cd"]; t->o[style=dashed,label="on abort"];t->n[label="on commit"];
```

**Exam tip.** Compare forward and backward in a table, explain WAL with undo and redo on a small log, then checkpoints and shadow pages.

@topic Recovery in concurrent systems
When processes work together by messages, one process going back can force others to go back as well.

**1. Orphan messages and the domino effect.** Y sends m to X. X receives it. Now Y fails and goes back to a point **before** it sent m. X remembers a message that was never sent: m is an **orphan**. So X must also go back. This may make another message an orphan, and so on. Processes fall back one after another, like dominoes, perhaps to the very start.

```plot
for y,n in ((2,'X'),(1,'Y'),(0,'Z')):
    ax.plot([0,10],[y,y],color='#24415f',lw=1.5);ax.text(-.3,y,n,ha='right',va='center',fontsize=12)
for x,y,t in ((1,2,'x1'),(4.2,2,'x2'),(7.4,2,'x3'),(1.2,1,'y1'),(5.4,1,'y2'),(1.4,0,'z1'),(4.6,0,'z2')):
    ax.plot([x,x],[y-.12,y+.12],color='#0a7a4b',lw=4);ax.text(x,y+.2,t,ha='center',fontsize=9.5,color='#0a7a4b')
def m(a,b,c,d,s): ax.annotate('',xy=(c,d),xytext=(a,b),arrowprops=dict(arrowstyle='->',color='#2b6cb0',lw=1.5));ax.text((a+c)/2+.15,(b+d)/2,s,fontsize=9.5,color='#2b6cb0')
m(6.4,1,7.0,2,'m');m(5.0,0,5.0,1,'n');m(3.0,1,3.6,2,'p')
ax.text(8.9,1.12,'Y fails',color='#c0392b',ha='center',fontsize=10);ax.plot(8.9,1,'x',color='#c0392b',ms=11,mew=3)
ax.set_xlim(-.9,10.2);ax.set_ylim(-.35,2.6);ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel('time');ax.spines['left'].set_visible(False)
```

In the picture Y goes back to y2. Message m was sent after y2 but X received it before x3, so x3 is useless and X must go back to x2.

**2. Lost messages.** X sends m and saves a checkpoint after it. Y receives m, fails, and goes back to a point **before** receiving it. X thinks m was sent, Y does not have it. m is lost, just as if the network had lost it.

**3. Livelock.** After a rollback, old messages still travelling arrive and force another rollback, again and again. The system is busy but makes no progress.

**Consistent set of checkpoints.** To avoid all this, the checkpoints used for recovery must fit together.

- **Local checkpoint**: saved by one process.
- **Global checkpoint**: one local checkpoint from each process.
- **Consistent set**: no message is recorded as received but not sent (no orphans).
- **Strongly consistent set**: also no message is in transit between them (no orphans and no lost messages).

A consistent set is enough if lost messages can be sent again by a normal reliable protocol.

**Simple method.** Each process saves a checkpoint after every message it sends. The latest set is then always consistent, but this is costly.

**Exam tip.** Explain orphan, lost message, domino effect and livelock with one figure, then define consistent and strongly consistent sets.

@topic Synchronous checkpointing and recovery
**Synchronous (coordinated) checkpointing.** Processes agree with each other when they save, so the saved set is always consistent and there is no domino effect. The method here is by **Koo and Toueg**.

**Assumptions.** Messages only, channels are FIFO, no process fails during the algorithm, lost messages are handled by the lower layers.

**Two kinds of checkpoint.** *Permanent*: part of a consistent global set, never undone. *Tentative*: may become permanent or be thrown away.

**Checkpoint algorithm (two phases).**

1. *First phase.* The starter Pi saves a tentative checkpoint and asks the others to do the same. Each answers yes or no.
2. *Second phase.* If **all** said yes, Pi decides to make them permanent, otherwise to throw them away. It tells everyone, and all obey.
3. Between saving the tentative checkpoint and hearing the decision, a process sends **no** application messages. This is what keeps the set consistent.

```mermaid
sequenceDiagram
  participant P1
  participant P2
  participant P3
  Note over P1: tentative checkpoint
  P1->>P2: take a tentative checkpoint
  P1->>P3: take a tentative checkpoint
  P2-->>P1: yes, done
  P3-->>P1: yes, done
  P1->>P2: make it permanent
  P1->>P3: make it permanent
```

**Saving work.** Not all processes need a new checkpoint. Messages carry numbers. *last_recd(X, Y)*: the last message X got from Y after X's previous checkpoint. *first_sent(X, Y)*: the first message X sent to Y after its previous checkpoint. X asks Y only if X has received something from Y since the last checkpoint, and Y needs a new one only if last_recd(X, Y) ≥ first_sent(Y, X) > nothing.

**Rollback recovery algorithm (also two phases).**

1. The starter asks everyone whether they are willing to restart from their last checkpoints.
2. If all agree, it says restart. Otherwise it says go on, and tries again later. Meanwhile no one sends messages.

Again, a process Y restarts only if X's rollback undoes the sending of a message that Y has already received.

| Advantages | Disadvantages |
|---|---|
| no domino effect | extra messages for each checkpoint |
| at most two checkpoints are stored | processes wait during the algorithm |
| simple recovery | cost is paid even if nothing ever fails |

**Exam tip.** Write both phases, stress "no application messages in between", and explain how message numbers avoid needless checkpoints.

@topic Asynchronous checkpointing and recovery
**Asynchronous (uncoordinated) checkpointing.** Each process saves whenever it likes, with no messages for agreement. It is cheap in normal running, but after a failure the processes must **search** for a consistent set, and the domino effect is possible. To reduce loss, received messages are **logged**.

**Logging.**

- *Pessimistic*: write each message to stable storage before using it. Nothing is lost, but it is slow.
- *Optimistic*: keep messages in memory and write them out later in groups. Fast, but some may be lost in a crash.

**Juang and Venkatesan's algorithm.**

*Assumptions*: reliable FIFO channels, and the work is event driven: receive a message, change state, send zero or more messages.

*Data*: for each event, log (state, message received, messages sent) in **volatile** memory, copied to **stable** storage from time to time.

- RCVD(i ← j): number of messages Pi has received from Pj up to its checkpoint.
- SENT(i → j): number of messages Pi has sent to Pj up to its checkpoint.

**Idea.** If Pj has received **more** messages from Pi than Pi has sent, then some of them are orphans, and Pj must go back.

**Steps.**

1. The process that restarts goes back to its last event in stable storage. All others start from their latest event in memory. A failure message is broadcast.
2. Repeat N times (N = number of processes): each Pi sends ROLLBACK(i, SENT(i → j)) to each neighbour Pj.
3. On receiving ROLLBACK(j, c), Pi checks: if RCVD(i ← j) > c, go back to the latest event where RCVD(i ← j) = c.
4. After N rounds all are consistent. Lost messages are sent again.

**Worked example.** Y crashes and comes back to a state with SENT(Y → X) = 2. X has RCVD(X ← Y) = 3. Since 3 > 2, X goes back to the event where it had received 2 messages from Y. At that event X had sent only 1 message to Z, but Z has received 2 from X. In the next round Z sees 2 > 1 and goes back as well. In the round after, nobody changes.

| Point | Synchronous | Asynchronous |
|---|---|---|
| Extra messages in normal work | yes | none |
| Waiting | yes | no |
| Recovery | simple, quick | search in N rounds |
| Domino effect | no | possible, reduced by logs |
| Checkpoints stored | one or two | many |

**Exam tip.** Give the RCVD > SENT rule, trace one rollback that spreads to a second process, then compare with synchronous.

@topic Checkpointing in distributed database systems
In a **distributed database**, checkpointing saves a consistent state of the whole database so that after a crash only a short part of the log must be processed.

**What is needed.**

- The set of local checkpoints must be **transaction consistent**: for every transaction, either all of its changes (at all sites) are in, or none.
- Normal transactions should be disturbed as little as possible.

**Two simple ways that are not good.** Stop all transactions while saving: consistent but the system stands still. Let each site save alone: no waiting, but a transfer may be recorded as taken at one site and not given at the other.

**Son and Agrawala's algorithm.** It uses Lamport timestamps to decide which transactions belong **before** the checkpoint.

- **Checkpoint coordinator (CC)** starts it, **checkpoint subordinates (CS)** work at each site.
- Each site has a **local checkpoint number (LCPN)**. The agreed number is the **global checkpoint number (GCPN)**.
- Transactions with timestamp ≤ GCPN are **BCPT** (before-checkpoint). Those with a larger timestamp are **ACPT** (after-checkpoint).

**Phase 1.**

1. CC sends a checkpoint request with its clock time.
2. Each CS sets its LCPN from its clock, tells CC, and stops starting transactions for the moment.
3. CC takes GCPN = the **maximum** of all LCPNs and sends it to all.

**Phase 2.**

1. Each CS sorts its transactions into BCPT and ACPT.
2. Changes of ACPT are kept as separate **committed temporary versions**, so they do not touch the state being saved.
3. When all BCPT transactions have finished, the site saves its state as a local checkpoint.
4. Then the temporary versions are written into the database, and normal work goes on.

```dot
rankdir=LR; a[label="CC asks"];b[label="Sites reply\nLCPN 12, 15, 11"];c[label="GCPN = 15",fillcolor="#fff3cd"];d[label="Time up to 15:\nin the checkpoint"];e[label="Time after 15:\ntemporary versions"];f[label="Save, then add\ntemporary versions",fillcolor="#d4edda"]; a->b->c;c->d->f;c->e->f;
```

**Good point.** Transactions keep running while the checkpoint is taken. **Cost.** Extra space for temporary versions, and if a site fails during the process, the checkpoint is given up.

**Recovery.** After a crash: load the last global checkpoint, then redo from the log the transactions that committed later.

**Exam tip.** Say why both simple ways fail, then the two phases with LCPN, GCPN, BCPT and ACPT and a small number example.

@topic Fault tolerance: issues and two-phase commit protocol
**Fault tolerance** means the system goes on working correctly, perhaps more slowly, when some part fails.

**Issues.**

1. **Process deaths.** If a process dies, its resources must be taken back and its partners must be told, otherwise they wait for ever.
2. **Machine failure.** All its processes die. In a client-server system, others can detect it only by silence (time-out).
3. **Network failure.** Messages are lost or the network is partitioned. A site cannot tell whether the other is dead or only cut off.

**Atomic action.** A group of steps that is done completely or not at all, and nobody sees it half done. **Commit** makes it permanent. Its tools are the log, stable storage and commit protocols.

**Why agreement is hard: the generals' problem.** Two generals must attack together, and messengers may be caught. After any number of confirmations, the last sender is still not sure that his message arrived. So no fixed number of messages gives certainty when messages can be lost.

**Two-phase commit (2PC, Gray).** One **coordinator**, the others are **cohorts**.

*Phase 1.*

1. Coordinator: sends COMMIT-REQUEST to all cohorts and waits.
2. Cohort: if it can do its part, it writes UNDO and REDO logs to stable storage and sends AGREED. Otherwise it sends ABORT.

*Phase 2.*

1. Coordinator: if all said AGREED, it writes a COMMIT record in its log and sends COMMIT. Otherwise it sends ABORT.
2. Cohort: on COMMIT, release locks and send ACK. On ABORT, undo using the log, release locks and send ACK.
3. Coordinator: when all ACKs have come, write COMPLETE. It repeats COMMIT to those who did not answer.

**Site failures.**

| Fails | What happens |
|---|---|
| Coordinator before writing COMMIT | on recovery it sends ABORT |
| Coordinator after COMMIT, before COMPLETE | on recovery it sends COMMIT again |
| Coordinator after COMPLETE | nothing to do |
| Cohort in phase 1 | coordinator aborts the transaction |
| Cohort in phase 2 | on recovery it asks the coordinator |

**Drawback: blocking.** Cohorts that have said AGREED must keep their locks until the coordinator comes back.

**Cost** for n cohorts: 4n messages (request, agreed, commit, ack).

**Exam tip.** Write the two phases exactly, add the failure table, and end with the blocking problem.

@topic Non-blocking commit protocol (three-phase commit)
A commit protocol is **non-blocking** if the working sites can decide without waiting for the failed one. **Skeen's three-phase commit (3PC)** does this for **site failures**, assuming the network itself does not fail.

**Why 2PC blocks.** A cohort in the *wait* state (it said AGREED) cannot know the decision: another site may have committed or aborted.

**Rule for non-blocking.** No site may commit while some working site is still in a state from which abort is possible. So a new state is put between wait and commit: **prepared (pre-commit)**. It means "everyone has agreed, we are about to commit".

**States.**

```dot
rankdir=TB; q[label="q: start"];w[label="w: wait\n(said AGREED)"];p[label="p: prepared",fillcolor="#fff3cd"];a[label="a: abort",fillcolor="#f8d7da"];c[label="c: commit",fillcolor="#d4edda"]; q->w[label="commit request / agreed"];q->a[label="cannot do it"];w->p[label="prepare / ack"];w->a[label="abort"];p->c[label="commit"];
```

**Three phases.**

1. **Vote**: the coordinator sends COMMIT-REQUEST, cohorts answer AGREED or ABORT.
2. **Prepare**: if all agreed, the coordinator sends PREPARE. Cohorts go to state p and send ACK.
3. **Commit**: after all ACKs, the coordinator sends COMMIT.

**When the coordinator fails.** The cohorts elect a **new coordinator**, which looks at its own state:

| Its state | Decision | Why it is safe |
|---|---|---|
| q or w | abort | nobody can have committed, since not all were prepared |
| p | bring all to p, then commit | everybody had agreed |
| a | abort | already decided |
| c | commit | already decided |

**Time-outs.** Cohort in w: start the election. Coordinator in w with no answer: abort. Coordinator in p with a missing ACK: the cohort is dead, so commit with the rest. A cohort that comes back asks the others what was decided.

| Point | 2PC | 3PC |
|---|---|---|
| Phases | 2 | 3 |
| Messages (n cohorts) | 4n | 6n |
| Blocking on coordinator failure | yes | no |
| Network partition | blocks | may decide wrongly |

In practice 2PC is used more, with a backup coordinator, because partitions do happen.

**Exam tip.** Draw the state diagram with the prepared state, write the three phases, and give the new coordinator's decision table.

@topic Voting protocols
Data is **replicated** so that it stays available when a site fails. Then we must keep the copies the same. In a **voting protocol**, a site must collect enough votes from the sites holding copies before it may read or write. It works for both site failures and network partitions.

**Static voting (Gifford).**

- Each copy has a **version number** and a number of **votes**. Total votes = V.
- A read needs **r** votes (read quorum), a write needs **w** votes (write quorum).
- Two conditions:
  1. **r + w > V**: every read set and write set share at least one copy, so a read always finds the latest version.
  2. **w > V/2**: two writes cannot go on at the same time in two partitions.

**Steps for reading or writing at site i.**

1. Lock the local copy and send VOTE-REQUEST to all sites.
2. Each site that can lock its copy replies with its version number and votes.
3. If the votes received ≥ r (or w), go on. Otherwise release the locks and give up.
4. If the local copy is old, fetch the latest one.
5. *Read*: use it. *Write*: update, add 1 to the version, and send the new value to all sites in the quorum.
6. Release all locks.

**Worked example.** Four copies with votes A = 2, B = 1, C = 1, D = 1, so V = 5. Choose r = 3, w = 3. Check: 3 + 3 = 6 > 5 and 3 > 2.5.

- Network splits into {A, B} and {C, D}. First group has 3 votes: can read and write. Second group has 2 votes: can do neither. So the copies never differ.
- Site A fails: B + C + D = 3 votes, the system still works.

**Choosing r and w (V = 5, one vote each).**

| r | w | Good for |
|---|---|---|
| 1 | 5 | very fast reads, but one dead site stops all writes |
| 2 | 4 | many reads |
| 3 | 3 | balanced (majority) |

**Giving more votes** to reliable, fast sites raises availability.

**Limitation.** If failures come one after another, soon no group has a quorum, although some sites are still alive. Dynamic voting answers this.

**Exam tip.** State both conditions with the reason for each, then work a partition example with numbers.

@topic Dynamic voting protocols
In **static** voting the votes and quorum never change. In **dynamic voting** the system adapts them as sites fail and return, so it stays available longer.

**Two approaches.**

1. **Majority-based**: the set of sites whose majority is needed changes with time.
2. **Dynamic vote reassignment**: the number of votes of the sites changes.

**1. Majority-based dynamic voting (Jajodia and Mutchler).** Each copy keeps:

- **VN**: version number, how many times it was updated.
- **SC**: update sites cardinality, how many sites took part in the last update.
- **DS**: distinguished sites, used to break ties when SC is even. When SC = 3 it lists the three sites.

*Rule*: a partition may update if it holds **more than half of the SC sites** that have the latest version. If it holds exactly half, it may go on only if it has the distinguished site. After the update: VN + 1, SC = number of sites in this partition.

**Worked example.** Five copies A, B, C, D, E.

| Event | Working group | Latest VN, SC | Check | Result |
|---|---|---|---|---|
| Start | ABCDE | VN 9, SC 5 | | |
| Split ABC and DE, update at ABC | ABC | 9, 5 | 3 of 5, more than half | VN 10, SC 3 |
| DE wants to update | DE | 9, 5 | 2 of 5 | refused |
| C is cut off, update at AB | AB | 10, 3 | 2 of 3, more than half | VN 11, SC 2 |

With static majority voting, AB (2 of 5) would have been refused. Dynamic voting kept the system working.

**2. Dynamic vote reassignment (Barbara, Garcia-Molina and Spauster).** When a site fails, the working majority takes over its votes.

- *Group consensus*: the majority group elects a coordinator that fixes new votes for all.
- *Autonomous*: each site decides to raise its own votes, and needs approval of a majority.

**How many votes to add.** *Overthrow technique*: to replace a failed site that had v votes, one working site adds **2v** votes to its own. *Alliance technique*: the working sites share the extra votes among themselves.

*Example (overthrow).* Five sites with one vote each, V = 5. E fails, v = 1. Site A adds 2 votes and has 3. Now the total is 3 + 1 + 1 + 1 + 1 = 7, so a majority is 4. Later B and C also fail. The rest, A and D, have 3 + 1 = 4 votes, so the system **still works**. Without the change, A and D would have 2 of 5 votes, and the system would stop.

| Point | Static | Dynamic |
|---|---|---|
| Quorum | fixed | changes with the state |
| Availability after several failures | poor | better |
| Complexity | simple | higher |

**Exam tip.** Define VN, SC, DS, run the five-site example through two splits, and explain vote reassignment.
@unit MULTIPROCESSOR AND DATABASE OPERATING SYSTEMS
@topic Multiprocessor systems, structures and design issues
A **multiprocessor** has several processors that share one memory and one operating system.

**By closeness.** *Tightly coupled*: shared memory. *Loosely coupled*: separate memories and messages.

**By memory access.** **UMA**: same time to every memory. **NUMA**: own memory is faster than another's. **NORMA**: no direct access to another's memory.

**How processors are connected.** *Bus*: cheap, but it fills up. *Crossbar*: many transfers at a time, costly (n² switches). *Multistage network*: between the two.

**Three structures of a multiprocessor OS.**

| Structure | How | Good | Bad |
|---|---|---|---|
| Separate supervisor | each processor has its own copy of the OS | no sharing trouble, one failure is not fatal | hard to share work, tables are repeated |
| Master-slave | only the master runs the OS | simple | master is a bottleneck and single point of failure |
| Symmetric | one OS, any processor may run it, even several at once | best use, flexible, tolerant | needs careful locking |

```dot
rankdir=LR; subgraph cluster_a{label="Master-slave";color="#9bb8d3";m[label="Master\nruns the OS",fillcolor="#fff3cd"];s1[label="Slave 1\nuser work"];s2[label="Slave 2\nuser work"];s1->m;s2->m} subgraph cluster_b{label="Symmetric";color="#9bb8d3";o[label="One OS\nin shared memory",fillcolor="#fff3cd"];p1[label="P1"];p2[label="P2"];p3[label="P3"];p1->o;p2->o;p3->o}
```

**Locking in the symmetric type.** *Floating master*: one lock for the whole OS; safe but only one processor can be inside. *Fine-grained*: a lock for each table; much faster but needs care against deadlock.

**Design issues.**

1. **Threads**: programs must be split into cheap parallel parts.
2. **Process synchronization**: disabling interrupts is not enough, so hardware instructions are needed.
3. **Processor scheduling**: which processor runs what, taking care of caches and locks.
4. **Memory management**: shared pages and keeping the TLBs equal.
5. **Reliability and fault tolerance**: go on when a processor fails.

**Exam tip.** Compare the three structures in a table with a diagram, then list the five design issues.

@topic Threads
A **thread** is a separate line of execution inside a process. It has its own program counter, registers and stack, and shares the code, data and files.

**Why threads in a multiprocessor.** Creating a process takes many steps (new memory map, tables). A thread needs only a stack and registers. So a program can be cut into small parallel parts at low cost.

**1. User-level threads.** A run-time library in the program manages them. The kernel sees only one process.

- *Good*: switching is as quick as a procedure call; the program can choose its own scheduling; no kernel change.
- *Bad*: if one thread makes a blocking system call or has a page fault, **all** stop; the kernel gives the process only one processor.

**2. Kernel-level threads.** The kernel creates and schedules each thread.

- *Good*: one blocked thread does not stop the others; threads run on several processors.
- *Bad*: each operation is a kernel call, about ten times slower than user-level.

**3. First-class threads.** User threads that the kernel knows about. The kernel and the library share information through memory, and the kernel tells the library when a thread blocks.

**4. Scheduler activations.** The kernel gives a program a number of **virtual processors**, called activations. When a thread blocks, the kernel makes an **upcall** to the library, which puts another thread on it. Speed of user threads, with the ability of kernel threads.

```dot
rankdir=TB; subgraph cluster_a{label="User-level (N : 1)";color="#9bb8d3";a1[label="t1"];a2[label="t2"];a3[label="t3"];ak[label="1 kernel process",fillcolor="#fff3cd"];a1->ak;a2->ak;a3->ak} subgraph cluster_b{label="Kernel-level (1 : 1)";color="#9bb8d3";b1[label="t1 "];b2[label="t2 "];k1[label="k1",fillcolor="#fff3cd"];k2[label="k2",fillcolor="#fff3cd"];b1->k1;b2->k2} subgraph cluster_c{label="Mixed (M : N)";color="#9bb8d3";c1[label="t1  "];c2[label="t2  "];c3[label="t3  "];j1[label="k1 ",fillcolor="#fff3cd"];j2[label="k2 ",fillcolor="#fff3cd"];c1->j1;c2->j1;c2->j2;c3->j2}
```

| Point | User-level | Kernel-level |
|---|---|---|
| Managed by | library | kernel |
| Switching | very fast | slower |
| Blocking call | stops all | stops one |
| Many processors | no | yes |

**Exam tip.** Compare user and kernel threads in a table, then explain scheduler activations in three lines.

@topic Process synchronization in multiprocessors
On one processor, turning off interrupts protects a critical section. On a multiprocessor the other processors still run, so we need an **indivisible hardware instruction** on shared memory.

**1. Test-and-set.** Reads a location and sets it to 1 in one step.

```text
lock:   while (test_and_set(L) == 1) do nothing
unlock: L = 0
```

**2. Swap.** Exchanges a register and a memory word in one step.

**3. Fetch-and-add.** fetch_and_add(X, v) returns the old value of X and adds v. If several processors do it together, the network can **combine** them, so there is no queue. *Example*: X = 10 and three processors add 1. They get 10, 11, 12 in some order, and X = 13. Useful for giving each one a different loop index.

**Busy waiting is costly** on a bus, because each test_and_set writes and fills the bus.

**Better spinning.**

| Method | Idea | Bus traffic |
|---|---|---|
| Plain test-and-set | write again and again | very high |
| Test and test-and-set | spin on the cached copy, try only when it looks free | low while waiting, burst on release |
| Backoff | wait a little longer after each failure | lower |
| Queue lock (MCS) | each waits on its own variable and the holder wakes the next | constant, fair |

**4. SLIC chip (Sequent).** Separate hardware for locks with its own small bus. Each processor has a SLIC with 64 one-bit gates. A failed try waits in the chip and does not disturb the memory bus.

**5. Process alternation.** Instead of spinning, the processor switches to another process. Good when the wait is longer than two context switches.

*Rule of thumb*: context switch = 5 µs. If the lock is held for 2 µs, spin. If for 500 µs, block.

**6. Compare-and-swap (CAS).** CAS(X, old, new) writes *new* only if X still equals *old*. Used for lock-free updates:

```text
do  old = X
while not CAS(X, old, old + 1)
```

**Exam tip.** Say why disabling interrupts fails, write the test-and-set lock, and compare the spinning methods by bus traffic.

@topic Processor scheduling in multiprocessors
The scheduler must decide **which** task runs and **on which processor**.

**Issues.**

- **Preemption inside a critical section.** A task holding a spin lock is taken off the processor. Others spin for nothing.
- **Cache corruption.** After a switch, the new task finds the cache full of another's data and starts slowly.
- **Context switching overhead.** Each switch costs registers, page tables and cache.

**Strategies.**

| Strategy | Idea | Solves |
|---|---|---|
| Coscheduling (gang) | run all tasks of a program at the same time | waiting for a partner that is not running |
| Smart scheduling | do not preempt a task that is in a critical section, using a flag | wasted spinning |
| NYU Ultracomputer | groups of tasks: preemptible, group or non-preemptible | both of the above |
| Affinity scheduling | return a task to the processor it used last | cold cache |
| Handoff scheduling (Mach) | the running thread names the thread to run next | search in the ready queue |

**Gang scheduling example.** Program A has tasks A1 to A4, program B has B1 to B4, and there are 4 processors.

| Time slice | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| 1 | A1 | A2 | A3 | A4 |
| 2 | B1 | B2 | B3 | B4 |
| 3 | A1 | A2 | A3 | A4 |

If A1 sends a message to A3, the answer comes in the same slice. Without gangs A3 might run one slice later, and each exchange would cost a whole slice.

**Mach scheduler.** Threads have priorities 0 to 31. Each processor has a **local run queue** for threads tied to it, and each processor set has a **global run queue**. A free processor looks at the local queue first and then at the global one. If few threads are waiting, the time slice is made longer.

**Ready queue: one or many?** *One global queue*: balanced by itself, but the queue lock is a bottleneck. *One per processor*: no lock trouble and good for caches, but needs load balancing.

**Exam tip.** List three issues, match each with a strategy, and draw the gang scheduling table.

@topic Memory management and reliability in multiprocessors
**Issues in memory management.**

1. **Portability**: the OS should run on machines with different memory hardware.
2. **Data sharing**: tasks must be able to share memory with protection.
3. **Protection**: one task must not spoil another's memory.
4. **Efficiency**: work in parallel and avoid copying.

**The Mach virtual memory system.**

- **Task**: an address space with resources. **Thread**: the unit that runs. **Memory object**: something that can be mapped, such as a file or a pipe.
- *Machine independent part*: address maps, objects, pages. *Machine dependent part*: a small module called **pmap** that handles the hardware page tables. Only pmap is rewritten for a new machine.
- **Sharing by inheritance**: a child task gets each region as *shared*, *copy* or *none*.
- **Copy-on-write**: when a region is copied, both tasks share the same pages marked read-only. Only when one writes is that page really copied. Copying 100 pages and changing 3 costs 3 copies.

```dot
rankdir=LR; t1[label="Task 1"];t2[label="Task 2"];p[label="Page 5\n(read only, shared)",fillcolor="#fff3cd"];q[label="Page 5 copy",fillcolor="#d4edda"]; t1->p;t2->p[style=dashed,label="before write"];t2->q[label="after write"];
```

**TLB consistency.** Each processor has a **translation lookaside buffer (TLB)** with recent page addresses. When one processor changes a page table, others may still use the old entry. **TLB shootdown**: the changer interrupts the others, they wait, the table is changed, and all throw away the old entries.

**Reliability and fault tolerance.** With many processors some part will fail sooner, but there are also spare parts.

*Steps*: detect the fault, find out where, keep it from spreading, recover, and set the system up again without the bad part.

| System | Method |
|---|---|
| Tandem | **process pairs**: a primary and a backup on another processor; the primary sends checkpoints; mirrored disks, two of each path |
| Sequoia | shared memory system; each processor's work is checked, dirty cache is written back to two memory copies |
| Triple modular redundancy | three units do the same work and a voter takes the majority |
| Watchdog, "I am alive" messages | silence means failure |

**Exam tip.** Explain Mach's design with copy-on-write and TLB shootdown, then process pairs in Tandem.

@topic Database operating systems: introduction and requirements
A **database operating system** is an OS, or a layer on it, built to support database systems.

**Why a normal OS is not enough.**

| Database needs | Normal OS gives | Trouble |
|---|---|---|
| transactions (all or nothing) | processes | no commit or undo |
| concurrency control on records | locks on whole files | too coarse |
| choose which pages stay in memory | least recently used | wrong for scans: the page just used will not be needed again |
| force the log to disk at commit | delayed write | log may be lost in a crash |
| very large files with fast keyed access | byte streams | extra index on top |
| many users, cheap switching | heavy processes | slow |

**Two ways to build it.** *On top of a general OS*: easy, but functions are done twice and it is slow. *A new OS for databases*: fast, but the machine is less useful for other work. Today most database systems run on a general OS and do their own buffering, using direct I/O.

**Basic parts of a transaction system.**

```dot
rankdir=LR; u[label="Users"];t[label="Transaction\nmanager (TM)"];s[label="Scheduler\nconcurrency control",fillcolor="#fff3cd"];d[label="Data manager (DM)\nbuffer + recovery"];db[label="Database",shape=cylinder];l[label="Log",shape=cylinder]; u->t->s->d->db;d->l;
```

- **Transaction**: a set of reads and writes that is one unit. Properties **ACID**: atomicity, consistency, isolation, durability.
- **TM** watches each transaction from start to commit or abort.
- **Scheduler** decides the order of reads and writes.
- **DM** does the disk work and keeps the log.

**Concurrency control model.** A database is a set of data objects. A transaction Ti has a **read set** RS(Ti) and a **write set** WS(Ti). Two actions **conflict** if they are from different transactions, on the same object, and at least one is a write: r-w, w-r, w-w.

**Exam tip.** Give the needs-versus-OS table, the two ways to build, and the TM, scheduler, DM diagram.

@topic Concurrency control: serializability theory
**Why it is needed.** Many transactions run together for speed. Without control:

- **Inconsistent retrieval**: T1 moves Rs. 50 from A to B. T2 adds A + B after the taking and before the giving, so 50 is missing from the total.
- **Inconsistent update**: two transactions change the same objects in different orders and the result fits neither order. *Lost update* is one case.

**Log (schedule, history).** The order in which the operations were done.

- **Serial log**: one transaction after another. Always correct.
- **Serializable log**: mixed, but with the same effect as some serial log. This is the test of correctness.

**Conflict equivalence.** Two logs are equivalent if every pair of conflicting operations is in the same order in both.

**Serialization graph.** A node for each transaction. Edge Ti → Tj if an operation of Ti comes before a conflicting operation of Tj. **The log is serializable if and only if the graph has no cycle.**

**Worked example 1.** L1 = r1[x] r2[y] w1[x] r3[x] w2[y] r3[y]

- On x: w1[x] before r3[x], so T1 → T3.
- On y: w2[y] before r3[y], so T2 → T3.
- No cycle. Serial orders: T1 T2 T3 or T2 T1 T3. **Serializable.**

**Worked example 2.** L2 = r1[x] r2[x] w1[x] w2[x]

- r1[x] before w2[x]: T1 → T2.
- r2[x] before w1[x]: T2 → T1.
- Cycle. **Not serializable** (this is a lost update).

```dot
rankdir=LR; subgraph cluster_a{label="L1: no cycle";color="#8fbf9f";a[label="T1",shape=circle];b[label="T2",shape=circle];c[label="T3",shape=circle];a->c;b->c} subgraph cluster_b{label="L2: cycle";color="#e0a0a0";d[label="T1 ",shape=circle];e[label="T2 ",shape=circle];d->e;e->d}
```

**In a distributed database** each site has its own log. The whole is serializable if one single order of transactions fits **all** local logs. *Example*: at site 1 T1 is before T2, and at site 2 T2 is before T1. Each log alone is fine, but together they are not serializable.

**Exam tip.** Define serial and serializable, draw the graph for one good and one bad log, and add the two-site case.

@topic Concurrency control algorithms: locking
**Idea.** Before using an object, take a **lock**. *Shared (S)* for reading, *exclusive (X)* for writing. Only S with S is allowed together.

**Static locking.** Take all locks before starting. No deadlock, but low concurrency, and you must know the objects beforehand.

**Two-phase locking (2PL).** *Growing phase*: take locks, release none. *Shrinking phase*: release locks, take none. The point where it has all locks is the **lock point**.

```plot
ax.plot([0,1,1,2,2,3.4,3.4,5,5,6,6,7],[0,0,1,1,2,2,3,3,1,1,0,0],color='#2b6cb0',lw=2.2)
ax.axvline(3.4,color='#0a7a4b',ls='--');ax.text(3.5,3.15,'lock point',color='#0a7a4b',fontsize=10);ax.text(1.0,3.15,'growing',fontsize=10);ax.text(5.4,2.3,'shrinking',fontsize=10)
ax.set_ylim(0,3.6);ax.set_xlabel('Time');ax.set_ylabel('Locks held');ax.set_xticks([]);ax.set_yticks([0,1,2,3])
```

**2PL guarantees serializability**: the order of the lock points is a correct serial order.

**Two troubles of 2PL.**

1. **Deadlock**: T1 locks A and wants B, T2 locks B and wants A.
2. **Cascaded rollback**: T1 releases X early, T2 reads it, then T1 aborts, so T2 must also abort.

**Strict 2PL**: keep all exclusive locks until commit. No cascading, and it is the usual choice.

**Locking in distributed databases.**

- **Timestamp-based locking** avoids deadlock. When Ti wants an object locked by Tj:

| Scheme | Ti older | Ti younger |
|---|---|---|
| **Wait-die** (non-preemptive) | Ti waits | Ti dies (restarts with the same timestamp) |
| **Wound-wait** (preemptive) | Tj is wounded (aborted) | Ti waits |

*Example*: T5 is older than T9. T9 holds the lock and T5 asks: wait-die says T5 waits, wound-wait says T9 is aborted. T5 holds it and T9 asks: wait-die says T9 dies, wound-wait says T9 waits. In both, waiting goes in one direction only, so there is no cycle.

- **Primary site locking**: one site gives all locks.
- **Primary copy**: each object has one chosen copy whose site gives the locks.
- **Majority or quorum locking**: lock more than half of the copies.
- **Non-two-phase locking (tree protocol)**: objects form a tree. After the first lock, lock a node only while holding its parent; release at any time; never lock again. Serializable and free of deadlock.

**Exam tip.** Draw the 2PL graph with the lock point, explain strict 2PL, and work wait-die and wound-wait with two transactions.

@topic Timestamp-based and optimistic concurrency control
**1. Basic timestamp ordering (TO).** Each transaction gets a unique timestamp when it starts. Conflicting operations must happen in timestamp order. For each object keep R-ts (largest reader) and W-ts (largest writer).

- **Read(x) by T**: if TS(T) < W-ts(x), it is too late: **reject** and restart T. Otherwise read, and R-ts(x) = max(R-ts(x), TS(T)).
- **Write(x) by T**: if TS(T) < R-ts(x) or TS(T) < W-ts(x): **reject**. Otherwise write, and W-ts(x) = TS(T).

**Worked example.** x has R-ts = 5, W-ts = 3.

| Request | Check | Result |
|---|---|---|
| T4 reads x | 4 < 3? no | allowed, R-ts stays 5 |
| T4 writes x | 4 < 5? yes | rejected |
| T7 writes x | 7 < 5? no, 7 < 3? no | allowed, W-ts = 7 |
| T6 reads x | 6 < 7? yes | rejected |

No waiting and **no deadlock**, but many restarts.

**Thomas write rule.** If TS(T) ≥ R-ts(x) but TS(T) < W-ts(x), the write is simply old, so **ignore** it instead of restarting.

**Multiversion TO.** Keep old versions, so a read is never rejected: it gets the version with the largest W-ts not above its own. A write is rejected only if a younger transaction has already read the version before it.

**Conservative TO.** Wait until an operation with a smaller timestamp can no longer come from any site. No restarts, but almost serial.

**2. Optimistic control (Kung and Robinson).** Believe that conflicts are rare. No locks while working.

```dot
rankdir=LR; r[label="Read phase\nwork on private copies"];v[label="Validation\nany conflict?",shape=diamond,fillcolor="#fff3cd"];w[label="Write phase\nmake changes public",fillcolor="#d4edda"];x[label="Restart",fillcolor="#f8d7da"]; r->v;v->w[label="no"];v->x[label="yes"];x->r;
```

**Validation of Tj against each earlier Ti.** One of these must be true:

1. Ti finished before Tj started.
2. Ti finished its write phase before Tj started its write phase, and **WS(Ti) ∩ RS(Tj) = ∅**.
3. Ti finished its read phase before Tj finished its read phase, and WS(Ti) meets neither RS(Tj) nor WS(Tj).

*Example*: RS(T1) = {a, b}, WS(T1) = {b}. RS(T2) = {b, c}, WS(T2) = {c}. They overlap in time. WS(T1) ∩ RS(T2) = {b}, not empty, so T2 is restarted.

**In a distributed database** every site validates its part, and the transaction commits only if all agree.

| Point | Locking | Timestamp | Optimistic |
|---|---|---|---|
| On conflict | wait | restart | restart at the end |
| Deadlock | possible | no | no |
| Best when | conflicts are common | conflicts are few | conflicts are rare, mostly reads |

**Exam tip.** Write the read and write rules, work the four-row table, then the three phases of optimistic control.

@topic Distributed database systems: transaction processing and concurrency problems
A **distributed database system (DDBS)** keeps data at several sites joined by a network, and each site can process transactions.

**Why.** Sharing between branches, higher availability, faster answers from nearby data, and growth in small steps. **Cost**: more complex software, messages, and harder security.

**Models of data placement.**

| Model | Data | Remark |
|---|---|---|
| Fully replicated | every site has everything | reads fast, updates costly |
| Partially replicated | some objects have several copies | common |
| Partitioned | one copy of each object | no copy trouble, low availability |

**Transaction processing model.** Each site has a transaction manager (TM) and a data manager (DM).

```dot
rankdir=TB; t1[label="Transaction T"];tm[label="TM at site 1\n(coordinates T)",fillcolor="#fff3cd"];d1[label="DM 1"];d2[label="DM 2"];d3[label="DM 3"]; t1->tm;tm->d1[label="read x"];tm->d2[label="write y"];tm->d3[label="write y copy"];
```

1. The TM where T starts splits T into **cohorts** (subtransactions), one for each site needed.
2. *Read(x)*: the TM picks the best copy.
3. *Write(y)*: the TM sends it to all copies.
4. *End*: two-phase commit.

*Requester controlled*: the whole transaction is run by one TM and only data travels. *Server controlled*: parts run at the sites where the data is.

**Extra problems of concurrency control in a DDBS.**

- **No site sees all conflicts.** Each local log may be serializable, but the global order may be wrong.
- **Many copies** must change as if there were one: **one-copy serializability**.
- **Global deadlock** through several sites.
- **Unique timestamps** without a common clock: use (local clock, site number) and push the clock forward when a later stamp is seen.
- **Partial failure**: a site or link can die in the middle.

**Example of a wrong global order.** Accounts A at site 1 and B at site 2, each 100. T1 moves 50 from A to B. T2 adds 10% to both. Site 1 runs T1 then T2: A = 50, then 55. Site 2 runs T2 then T1: B = 110, then 160. Total = 215. A serial order gives 220 in either case: T1 first gives 55 + 165, T2 first gives 60 + 160. So the result is wrong although each site was correct.

**Exam tip.** Give the placement models, the TM and DM diagram, then the two-site example that shows why global control is needed.
