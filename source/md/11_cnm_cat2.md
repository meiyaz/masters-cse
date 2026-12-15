
<div class="pb"></div>

## CNM — CAT-II Question Paper — Max. Marks 50

<div class="paper">Date: 17-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: CO3 (TCP & ATM traffic management), CO4 (IntServ, DiffServ, queuing)</div>

<div class="part">PART A — Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. State Karn's algorithm. Why is it needed in TCP retransmission? <span class="m">2 Marks</span>

**Karn's algorithm:** (1) Do **not** use the RTT sample of a segment that was retransmitted when updating SRTT. (2) After a timeout, keep the **backed-off RTO** for the next segment until an ACK arrives for a segment that was *not* retransmitted.

**Need:** when an ACK arrives for a retransmitted segment, the sender cannot tell whether it acknowledges the first or the second transmission (**retransmission ambiguity**), so the RTT sample may be wrong and RTO would be miscalculated.

### Q2. What are RM cells? State their role in ABR traffic management. <span class="m">2 Marks</span>

**Resource Management (RM) cells** are special ATM control cells (PT = 110) that an ABR source inserts in its cell stream (one every N<sub>rm</sub> = 32 cells); the destination turns them back to the source.

**Role:** switches write congestion information into them — **CI** (congestion indication), **NI** (no increase) and **ER** (explicit rate) — so the source raises or lowers its Allowed Cell Rate (ACR) between MCR and PCR. They form the closed feedback loop of ABR.

### Q3. List the main components of the Integrated Services Architecture. <span class="m">2 Marks</span>

<div class="fix">Correction: the original answer listed "policy control" as a core component. Use Stallings' list below.</div>

**Background functions:** (1) Reservation protocol (**RSVP**), (2) **Admission control**, (3) **Management agent**, (4) **Routing protocol** (with routing database and traffic-control database).
**Forwarding functions:** (5) **Classifier and route selection**, (6) **Packet scheduler** (queuing discipline + discard policy).

### Q4. Define Random Early Detection (RED). State its purpose. <span class="m">2 Marks</span>

**RED** is an active queue management scheme in which a router computes the **average queue length** and, when it lies between a minimum and maximum threshold, **drops or marks arriving packets with a probability** that grows with the average; above the maximum threshold all packets are dropped.

**Purpose:** give TCP sources an early congestion warning, keep average queue (delay) low while absorbing bursts, avoid **global synchronisation** of TCP flows and avoid bias against bursty traffic.

<div class="part">PART B — Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain TCP flow control and window management using the sliding window (credit) mechanism. <span class="m">6 Marks</span>

TCP uses a **credit allocation** scheme: each ACK carries (AN = i, W = j) meaning "all bytes up to i − 1 are received; you may send j more bytes, i.e., bytes i to i + j − 1". Acknowledgement and permission to send are **decoupled**, so the receiver can acknowledge data without granting new credit.

<pre>
 Sender's view of the byte stream
 |<-- sent & ACKed -->|<-- sent, not ACKed -->|<-- may send -->|<- cannot send ->
 ---------------------+-----------------------+----------------+----------------
                LastByteAcked            LastByteSent      LastByteAcked + rwnd
                      |<------------ window (credit W) ------------>|
</pre>

**Rules**

- Sender keeps **LastByteSent − LastByteAcked ≤ rwnd** (advertised window).
- When an ACK arrives, the left edge moves right; a new W in the ACK moves the right edge — the window "slides".
- Receiver sets rwnd = free buffer space = RcvBuffer − (LastByteRcvd − LastByteRead).

**Zero window:** if the receiving application is slow, rwnd becomes 0 and the sender stops. It starts a **persist timer** and sends 1-byte **window probes** so that a lost window-update ACK cannot cause deadlock.

**Example:** receiver buffer 4000 bytes. ACK (AN = 1001, W = 1400) → sender may send bytes 1001–2400. After sending 1001–2000 it receives (AN = 2001, W = 1400) → may now send up to 3400.

**Window-management policies:** *silly window syndrome* is avoided by Nagle's algorithm (sender waits to fill segments) and Clark's solution (receiver advertises only when a reasonable amount of space is free). Delayed ACKs reduce ACK traffic. Flow control protects the **receiver**; congestion control (cwnd) protects the **network**; the sender uses **min(cwnd, rwnd)**.

### Q5 (B). Explain TCP retransmission timer management with exponential RTO back-off and Karn's algorithm. <span class="m">6 Marks</span>

TCP sets a retransmission timer (RTO) for each segment; if no ACK arrives before it expires, the segment is resent. RTO must follow the changing round-trip time.

**1. Simple average:** ARTT(K+1) = (1/(K+1)) Σ RTT(i).

**2. Exponential average (RFC 793):** SRTT(K+1) = α·SRTT(K) + (1 − α)·RTT(K+1), α ≈ 0.8–0.9; RTO = min(UBOUND, max(LBOUND, β·SRTT)), β ≈ 1.3–2.0.

**3. Jacobson's algorithm (RTT variance):**

- Err = RTT − SRTT
- SRTT ← SRTT + g·Err (g = 1/8)
- DEV (RTTVAR) ← DEV + h·(|Err| − DEV) (h = 1/4)
- **RTO = SRTT + 4·DEV**

**4. Exponential RTO back-off:** each time the timer expires for the same segment, RTO is doubled (RTO = q·RTO, q = 2), up to a maximum. This makes all sources back off quickly when the network is congested, so retransmissions do not make congestion worse.

**5. Karn's algorithm:** ignore RTT samples of retransmitted segments; keep the backed-off RTO until a segment is acknowledged without retransmission, then recompute RTO normally.

**Example:** RTO = 300 ms. Segment sent at 0, timeout at 300 ms, resent with RTO = 600 ms. ACK arrives at 380 ms — RTT could be 380 ms (first copy) or 80 ms (second copy). Karn: discard this sample, use RTO = 600 ms for the next segment; only a clean sample updates SRTT.

### Q6 (A). Explain the requirements and attributes of traffic and congestion control in ATM networks. <span class="m">6 Marks</span>

**Why ATM needs new methods:** most traffic is not flow-controllable (voice/video), feedback is slow compared with cell times on high-speed links (large bandwidth-delay product), many applications with very different needs, and fast switching leaves little time for processing.

**Requirements**

1. Support a set of QoS classes for all services.
2. Not depend on AAL or higher-layer protocols.
3. Minimise network and end-system complexity while using the network efficiently.
4. Work with both CBR and bursty VBR sources.

**Traffic attributes (traffic descriptor)**

| Parameter | Meaning |
|---|---|
| PCR | Peak Cell Rate — maximum rate |
| CDVT | Cell Delay Variation Tolerance at the UNI |
| SCR | Sustainable Cell Rate — upper bound on average rate |
| MBS | Maximum Burst Size at PCR |
| MCR | Minimum Cell Rate (ABR, GFR) |

**QoS parameters (network commitments):** Peak-to-peak Cell Delay Variation (CDV), maximum Cell Transfer Delay (maxCTD), Cell Loss Ratio (CLR).

**Latency/speed effects:** at 150 Mbps a 53-byte cell takes 2.8 µs, but a feedback message across a WAN takes milliseconds — thousands of cells are already in flight, so reactive control alone is too slow; ATM therefore relies mainly on **preventive** controls (admission control, policing, shaping) plus feedback (ABR) for elastic traffic.

### Q6 (B). Analyse the performance of TCP over ATM. <span class="m">6 Marks</span>

**Problem — fragmentation of packets into cells:** a TCP/IP packet of 1500 bytes plus AAL5 trailer is carried in ⌈1508/48⌉ = **32 cells**. If **one** cell is dropped at a switch, the whole AAL5 frame fails its CRC, and TCP must resend all 32 cells. During congestion a switch drops cells from *many* packets, so the **effective throughput (goodput) collapses** even though the link is busy carrying useless cells.

**TCP over UBR**

- *Plain UBR with tail drop:* poor goodput (can be below 50%) and unfair sharing.
- **Partial Packet Discard (PPD):** once one cell of a packet is dropped, drop all remaining cells of that packet (except the last, which marks the frame end).
- **Early Packet Discard (EPD):** when buffer occupancy crosses a threshold, drop *entire new packets* at their first cell. Goodput rises close to 100%.
- **Selective drop / fair buffer allocation:** drop from VCs using more than their fair share of the buffer — improves fairness.

**TCP over ABR:** ABR feedback controls cell rate in the network, so switches need smaller buffers and losses move to the edge; but two control loops (TCP's window and ABR's rate) interact — good performance needs enough buffer at the edge and well-tuned ABR parameters.

**Other observations:** larger switch buffers improve throughput; TCP's coarse timers (e.g., 500 ms) cause idle periods after loss; SACK and fast retransmit help; GFR is designed specially to give frame-level guarantees for TCP.

**Conclusion:** frame-aware discard (EPD/PPD) and frame-based services (GFR) are essential; otherwise cell loss wastes bandwidth and TCP throughput falls sharply.

### Q7 (A). Describe the Integrated Services Architecture: its approach and components, with a neat diagram. <span class="m">6 Marks</span>

**Approach:** IP was designed for best-effort service. ISA (IntServ, RFC 1633) adds QoS to IP for real-time traffic by managing **flows** (a stream of packets from one source with the same QoS needs). Each router uses **admission control**, **routing**, **queuing discipline** and **discard policy**, with resources reserved through **RSVP**, keeping per-flow state.

<pre>
                +---------------------------------------------+
  Background    | Routing     Reservation    Admission  Mgmt. |
  functions     | protocol    protocol(RSVP) control    agent |
                +----|-------------|--------------|----------+
                     v             v              v
               Routing DB     Traffic-control DB
                     |             |
  Forwarding   +-----v-----+   +---v------------+
  functions    | Classifier|-->| Packet         |---> output
  (per packet) | & route   |   | scheduler      |     link
   input ----> | selection |   | (queues, WFQ)  |
               +-----------+   +----------------+
</pre>

**Components**

1. **Reservation protocol (RSVP)** — reserves resources for a flow along the path and keeps soft state at routers.
2. **Admission control** — decides whether a new flow can be given the requested QoS without harming existing flows.
3. **Management agent** — lets network management change the traffic-control database and set admission policies.
4. **Routing protocol** — maintains the routing database (next hop for each destination and flow).
5. **Classifier and route selection** — maps each arriving packet to a class/flow (using addresses, ports, protocol) and picks the next hop.
6. **Packet scheduler** — manages the queues of each output port; decides order of transmission (e.g., WFQ) and which packets to drop.

### Q7 (B). Explain the services offered by the Integrated Services Architecture and the queuing discipline used. <span class="m">6 Marks</span>

A flow's needs are described by a **TSpec** (traffic specification — usually a **token bucket**: rate R, bucket size B) and an **RSpec** (requested service).

**1. Guaranteed service**

- Assured capacity (data rate), a **specified upper bound on queuing delay**, and **no queuing loss** for conforming packets.
- The source traffic is limited by a token bucket (R, B); if the network reserves rate ≥ R, the maximum delay can be calculated (≈ B/R plus fixed delays).
- Used by real-time applications with hard delay limits (e.g., interactive audio/video).

**2. Controlled-load service**

- The flow gets service that closely approximates **best effort under unloaded conditions**: very few losses and delay near the minimum, but **no numerical delay bound**.
- Suited to adaptive real-time applications (e.g., video that can buffer).

**3. Best-effort service** — default for traffic without reservations.

**Token bucket:** tokens arrive at rate R into a bucket of size B; a packet of size b can be sent only if b tokens are available. This limits long-term rate to R and bursts to B.

**Queuing discipline:** FIFO cannot isolate flows (a greedy flow hurts all others, no priority for real-time packets). ISA routers use **Weighted Fair Queuing (WFQ)**: separate queue per flow (or class), each given a weight; the scheduler approximates bit-by-bit round robin so each flow receives its reserved share of capacity and a bounded delay, regardless of the behaviour of other flows. Discard policy decides which packet to drop when buffers are full (e.g., RED for best-effort queues).

<div class="part">PART C — Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the ATM traffic management framework and traffic control functions. Add a note on GFR traffic management. <span class="m">12 Marks</span>

**Framework — timing levels:** ATM controls act at different time scales:

| Time scale | Response time | Functions |
|---|---|---|
| Cell insertion time | µs | Policing (UPC), priority control, shaping, cell discard |
| Round-trip propagation time | ms | Feedback controls (ABR, RM cells) |
| Connection duration | s–min | Connection admission control (CAC) |
| Long term | hours+ | Resource management, VP provisioning |

**Traffic control functions**

1. **Network resource management** — use of **virtual paths** to group connections with similar QoS; capacity is reserved on VPCs so individual VCCs can be accepted quickly.
2. **Connection Admission Control (CAC)** — first line of defence. User specifies service category, traffic descriptor (PCR, SCR, MBS, CDVT) and QoS (CLR, CTD, CDV). The network accepts only if it can meet the request without degrading existing connections. The result is a **traffic contract**.
3. **Usage Parameter Control (UPC) / policing** — monitors each connection at the UNI to check that it obeys its contract, using the **Generic Cell Rate Algorithm (GCRA)** (virtual scheduling or continuous-state leaky bucket). Non-conforming cells are discarded or tagged **CLP = 1**.
4. **Selective cell discard** — in congestion, switches drop CLP = 1 cells first.
5. **Traffic shaping** — smooths a cell stream (e.g., token bucket) to reduce cell clumping and match the contract.
6. **Explicit forward congestion indication (EFCI)** — switches set a bit in the PT field; used by ABR end systems.
7. **Frame discard (EPD/PPD)** — drop whole AAL5 frames rather than scattered cells.

<pre>
  Source --> [Shaper] --UNI--> [UPC/GCRA policer] --> Switch --> Switch --> Dest
                                   | tag CLP=1 / drop     ^ CAC at setup
                                   v                       | RM-cell feedback (ABR)
</pre>

**GCRA (I, L):** I = increment (1/rate), L = limit (tolerance). For each arriving cell at time t<sub>a</sub>, with theoretical arrival time TAT: if t<sub>a</sub> < TAT − L the cell is non-conforming; otherwise it is conforming and TAT = max(t<sub>a</sub>, TAT) + I. PCR is policed with GCRA(1/PCR, CDVT); SCR with GCRA(1/SCR, BT + CDVT).

**Note on GFR (Guaranteed Frame Rate) traffic management**

- Designed for frame-based traffic (IP, Ethernet) over ATM; simpler for the user than ABR (no RM-cell feedback needed).
- User specifies PCR, **MCR**, MBS and **Maximum Frame Size (MFS)**.
- Network guarantees that frames at or below MCR are delivered; excess frames get a fair share of spare bandwidth.
- **Mechanisms:** *tagging and policing* — frames above MCR have all cells marked CLP = 1; *buffer management* — whole frames are dropped (never partial frames), first the tagged ones, and per-VC buffer limits keep fairness; *scheduling* — per-VC queues give each connection its minimum rate.
- **Frame-based GCRA (F-GCRA):** conformance is checked for the whole frame — a frame is "eligible for guarantee" only if all its cells pass.

### Q8 (B). Explain ABR traffic management in detail: ABR rate control, RM cell format and ABR capacity allocation. <span class="m">12 Marks</span>

**ABR goal:** carry elastic data efficiently by giving each connection at least its **MCR** and a fair share of leftover capacity, while keeping cell loss low — using **closed-loop, rate-based feedback**.

**1. Rate control mechanism**

- Source keeps an **Allowed Cell Rate (ACR)** with MCR ≤ ACR ≤ PCR; starts at the **Initial Cell Rate (ICR)**.
- It sends a **forward RM cell** after every N<sub>rm</sub> − 1 data cells (N<sub>rm</sub> = 32).
- The destination returns them as **backward RM cells** (DIR = 1). Switches may set fields in either direction or create backward RM cells themselves.

<pre>
  Source ==data==data==[FRM]==data==>  Switch  ==>  Switch ==>  Destination
     ^                                   | sets CI/NI/ER          |
     +------------[BRM]<-----------------+<-----------------------+ turns RM cell around
</pre>

**Source behaviour on receiving a backward RM cell:**

| CI | NI | Action |
|---|---|---|
| 1 | x | **Decrease:** ACR ← max(MCR, ACR − ACR × RDF) |
| 0 | 1 | No change |
| 0 | 0 | **Increase:** ACR ← min(PCR, ACR + RIF × PCR) |

Then always ACR ← max(MCR, min(ACR, ER)). (RDF = Rate Decrease Factor, RIF = Rate Increase Factor.) If no backward RM cell returns for a long time the source lowers its rate.

**Switch feedback types:** (a) **EFCI marking** — set congestion bit in data cells; destination sets CI in backward RM cell. (b) **Relative rate marking** — switch sets CI or NI directly in RM cells. (c) **Explicit rate marking** — switch reduces the **ER** field to the rate it can support.

**2. RM cell format (53 bytes)**

| Field | Size | Meaning |
|---|---|---|
| ATM header | 5 bytes | PT = 110 identifies RM cell |
| Protocol ID | 1 byte | = 1 for ABR |
| Message type | 1 byte | DIR (0 forward/1 backward), BN (BECN cell generated by switch), CI, NI, RA |
| ER | 2 bytes | Explicit rate |
| CCR | 2 bytes | Current Cell Rate of the source (= ACR) |
| MCR | 2 bytes | Minimum Cell Rate |
| QL | 4 bytes | Queue length (not used in ATM Forum ABR) |
| SN | 4 bytes | Sequence number (not used) |
| Reserved | 30 bytes + 6 bits | — |
| CRC-10 | 10 bits | Error check over payload |

**3. ABR capacity allocation (switch side)** — two approaches:

- **Binary feedback (EFCI / CI-NI)** — the switch monitors its queue; above a threshold it marks congestion. Simple, but causes rate oscillations and unfairness (long-path VCs are marked more often).
- **Explicit rate feedback** — the switch computes a fair share and writes it into ER. Steps:
  1. Measure **ABR capacity** = link capacity − capacity used by CBR/VBR (target utilisation, e.g., 95%).
  2. **Fair share** = ABR capacity / number of active ABR VCs (with max-min fairness).
  3. **Load factor** z = input rate / ABR capacity; VC share = CCR / z.
  4. ER ← min(ER, max(fair share, VC share)) — e.g., the **ERICA** algorithm.
  - Gives fast convergence, max-min fairness and stable queues.

**Example:** link 150 Mbps, CBR uses 50 → ABR capacity 100 Mbps; 4 active ABR VCs → fair share 25 Mbps; a VC with CCR 40 Mbps receives ER = 25 Mbps and slows down; one with CCR 10 may increase.

### Q9 (A). Explain the queuing disciplines FQ, PS, BRFQ, GPS and WFQ with suitable examples. <span class="m">12 Marks</span>

**Problem with FIFO:** no special treatment for high-priority or delay-sensitive packets; a greedy flow can take most of the bandwidth; large packets get better service; bursts from one flow delay all others.

**1. Fair Queuing (FQ)** — Nagle: a **separate queue per flow**; the router serves the queues in **round robin**, one packet from each non-empty queue in turn. Empty queues are skipped. Greedy flows only hurt themselves.
*Drawback:* flows with large packets get more bandwidth (bits per turn differ).
*Example:* flow A sends 1000-byte packets, flow B sends 100-byte packets → A gets 10 times B's bandwidth.

**2. Processor Sharing (PS)** — ideal fluid model: with N active flows, each gets exactly **1/N of capacity** at every instant, served "one bit at a time" from every queue simultaneously. Perfectly fair but **not implementable** (packets cannot be split).

**3. Bit-Round Fair Queuing (BRFQ)** — packet-based emulation of PS. Define **round number R(t)**: number of rounds of bit-by-bit round robin completed. For packet i of a flow with length P<sub>i</sub>, arriving at time t<sub>i</sub>:

- Start: S<sub>i</sub> = max(F<sub>i−1</sub>, R(t<sub>i</sub>))
- Finish: **F<sub>i</sub> = S<sub>i</sub> + P<sub>i</sub>**
- The scheduler sends the packet with the **smallest F** next.

*Example:* R = 0, two flows: A's packet of 300 bits (F = 300), B's packets of 100 bits (F = 100, 200, 300). Order: B1, B2, A1/B3 — B is not penalised for small packets.

**4. Generalized Processor Sharing (GPS)** — PS with **weights**: flow i gets capacity C × w<sub>i</sub> / Σ w<sub>j</sub> (sum over active flows). Ideal fluid model; gives guaranteed rate and a delay bound for token-bucket traffic (Parekh–Gallager), but again not implementable directly.

**5. Weighted Fair Queuing (WFQ)** — packet-by-packet approximation of GPS (and weighted BRFQ). Finish number with weight w: **F<sub>i</sub> = S<sub>i</sub> + P<sub>i</sub> / w<sub>i</sub>**; send smallest F first. Used in IntServ routers to give each reserved flow its rate and delay bound.

*Example:* link 10 Mbps; flows 1, 2, 3 with weights 2, 1, 1 → rates 5, 2.5, 2.5 Mbps. If flow 3 becomes idle, flows 1 and 2 get 6.67 and 3.33 Mbps (unused share is redistributed in proportion to weights).

| Discipline | Model | Fair to packet size? | Weights? | Implementable? |
|---|---|---|---|---|
| FQ | Packet round robin | No | No | Yes |
| PS | Fluid, equal share | Yes | No | No (ideal) |
| BRFQ | Packet emulation of PS | Yes | No | Yes |
| GPS | Fluid, weighted share | Yes | Yes | No (ideal) |
| WFQ | Packet emulation of GPS | Yes | Yes | Yes |

### Q9 (B). Discuss Random Early Detection and the Differentiated Services architecture. <span class="m">12 Marks</span>

**A. Random Early Detection (RED)** — Floyd and Jacobson, 1993.

**Motivation:** with tail drop, a full buffer drops packets from many TCP flows together; all flows halve their windows at the same time and then grow together → **global synchronisation**, poor link use, and long queuing delay. Tail drop is also biased against bursty flows.

**Design goals:** congestion avoidance, avoid global synchronisation, avoid bias against bursty traffic, keep an upper bound on average queue length.

**Algorithm (for each arriving packet):**

1. avg ← (1 − w<sub>q</sub>)·avg + w<sub>q</sub>·q (exponentially weighted average, w<sub>q</sub> ≈ 0.002)
2. If avg < TH<sub>min</sub>: queue the packet.
3. If TH<sub>min</sub> ≤ avg < TH<sub>max</sub>: P<sub>b</sub> = P<sub>max</sub>(avg − TH<sub>min</sub>)/(TH<sub>max</sub> − TH<sub>min</sub>); P<sub>a</sub> = P<sub>b</sub>/(1 − count·P<sub>b</sub>); drop (or ECN-mark) with probability P<sub>a</sub>.
4. If avg ≥ TH<sub>max</sub>: drop the packet.

<pre>
 drop prob ^
      1.0  |                    +------------
           |                    |
     Pmax  |               _.-''|
           |          _.-''     |
       0   +---------+----------+----------->  average queue
                   THmin      THmax
</pre>

Using the *average* lets short bursts pass; random drops spread over flows so only a few slow down at a time.

**B. Differentiated Services (DiffServ, RFC 2475)**

**Why:** IntServ keeps per-flow state and signalling in every router — does not scale to the core of the Internet. DiffServ gives QoS to **aggregates** of traffic using a simple label in the IP header.

**Characteristics:** uses the 6-bit **DS codepoint (DSCP)** in the IPv4 TOS / IPv6 Traffic Class byte; a **Service Level Agreement (SLA)** between customer and provider sets the service; no change needed in applications; built-in aggregation; routers treat packets by DSCP only.

<pre>
   DS domain
  +-----------------------------------------------------------+
  | Boundary (ingress) node             Interior nodes        |
  | classifier -> meter -> marker ->    look at DSCP only,    |
  |              shaper/dropper         apply PHB (queueing)  |
  +-----------------------------------------------------------+
</pre>

**Functions at boundary nodes (traffic conditioning):** *classifier* (sort packets by header fields), *meter* (measure against the traffic profile), *marker* (set/re-mark DSCP), *shaper* (delay packets to fit the profile), *dropper* (discard excess). Interior nodes just apply the **Per-Hop Behaviour (PHB)** for the DSCP.

**Standard PHBs**

- **Expedited Forwarding (EF, DSCP 101110)** — low loss, low latency, low jitter, assured bandwidth: a "virtual leased line" (served with priority, arrival rate kept below service rate).
- **Assured Forwarding (AF)** — 4 classes (AF1–AF4), each with 3 drop-precedence levels (e.g., AF11, AF12, AF13). Each class gets a share of resources; within a class, packets with higher drop precedence are dropped first (often with RED per precedence).
- **Default (best effort, DSCP 000000)**; Class Selector codepoints for compatibility with old IP precedence.

**IntServ vs DiffServ:** IntServ — per-flow, RSVP signalling, hard guarantees, poor scalability; DiffServ — per-class, no signalling, relative/statistical guarantees, highly scalable. RED is commonly used inside AF classes to manage queues.
