<div class="pb"></div>

## CNM - Semester Exam Question Paper - Max. Marks 100

<div class="paper">M.E. Degree Examinations, Jan 2026 · 45125C02 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. Define network software and mention its role in high-speed networks. <span class="m">2 Marks</span>

**Network software** is the layered set of protocols (protocol hierarchy) that runs on hosts and switches to control communication.
**Role in high-speed networks:** handles framing, addressing, routing, flow and congestion control and QoS with very little processing delay so that the link speed is actually used.

### Q2. Define arrival rate and service rate. <span class="m">2 Marks</span>

- **Arrival rate (λ):** average number of items (packets, customers) arriving per unit time.
- **Service rate (μ):** average number of items a server can finish per unit time; μ = 1/T<sub>s</sub>.

### Q3. Define peak cell rate. <span class="m">2 Marks</span>

**Peak cell rate (PCR)** is the maximum rate (cells per second) at which an ATM source may send cells on a connection; PCR = 1/T, where T is the minimum gap between two cells.

### Q4. State the characteristics of elastic traffic. <span class="m">2 Marks</span>

1. Can adjust to changes in delay and throughput (e-mail, FTP, web).
2. Usually carried by TCP, which slows down under congestion.
3. Needs reliable delivery, but not a fixed delay.

### Q5. What is meant by a flow descriptor? <span class="m">2 Marks</span>

In RSVP, a **flow descriptor** = **flowspec + filter spec**. The flowspec gives the QoS wanted (service class, Rspec, Tspec); the filter spec says which packets of the session get that reservation.

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Describe how call control is performed in frame relay networks. <span class="m">6 Marks</span>

- Frame Relay sends **call-control signalling on a separate logical connection**, **DLCI 0** (out-of-band, Q.933), keeping user data connections simple.
- **Connections:** PVCs set up by the provider; SVCs set up on demand by signalling.

**SVC message exchange:**

```mermaid
sequenceDiagram
  participant A as User A
  participant N as Network
  participant B as User B
  A->>N: SETUP
  N-->>A: CALL PROCEEDING
  N->>B: SETUP
  B->>N: CONNECT
  N->>A: CONNECT
  A->>N: CONNECT ACK
  N->>B: CONNECT ACK
  Note over A,B: Data transfer on the assigned DLCI
  A->>N: DISCONNECT
  N->>B: DISCONNECT
  N-->>A: RELEASE
  A->>N: RELEASE COMPLETE
```

- SETUP carries the called address, requested DLCI, CIR and Bc/Be.
- Also: **STATUS ENQUIRY / STATUS** messages (link integrity), and the Local Management Interface reports PVC status.

### Q6 (B). Discuss the different categories of ATM services with detailed explanation. <span class="m">6 Marks</span>

**Real-time services:**

- **CBR:** fixed rate (PCR) for the whole connection, tight delay and jitter; voice, uncompressed video, circuit emulation.
- **rt-VBR:** bursty but delay-sensitive (PCR, SCR, MBS); compressed video, interactive audio.

**Non-real-time services:**

- **nrt-VBR:** bursty, low loss, no delay bound; banking transactions, airline reservations.
- **UBR:** best effort, uses spare capacity, no guarantees; FTP, e-mail.
- **ABR:** guaranteed **MCR** plus a fair share of spare capacity; source follows RM-cell feedback; LAN interconnection.
- **GFR:** minimum rate for **whole frames**, frame-level discard; IP over ATM.

| Category | Rate guarantee | Delay guarantee | Feedback |
|---|---|---|---|
| CBR | PCR | yes | no |
| rt-VBR | SCR | yes | no |
| nrt-VBR | SCR | no | no |
| UBR | none | no | no |
| ABR | MCR | no | yes |
| GFR | MCR (frames) | no | no |

### Q7 (A). Explain the Back-Pressure congestion control mechanism with suitable timing diagrams. <span class="m">6 Marks</span>

**Back-pressure:** a congested node stops accepting packets from its upstream neighbours; their buffers fill, so they stop their neighbours, and the restriction travels **back to the source**, like water backing up in a pipe.

```dot
rankdir=LR; s[label="Source"];a[label="Node A"];b[label="Node B"];c[label="Node C\n(congested)",fillcolor="#fff5f5",color="#c53030"];d[label="Destination"];
s->a->b->c->d; c->b[label="stop (t1)",color="#c53030",fontcolor="#c53030"]; b->a[label="stop (t2)",color="#c53030",fontcolor="#c53030"]; a->s[label="stop (t3)",color="#c53030",fontcolor="#c53030"];
```

- Works **hop by hop** on a link or per logical connection (X.25 flow control, or per-VC in ATM).
- Needs connection-oriented networks; not suited to IP datagrams (old ICMP Source Quench was a weak version).
- **Pros:** no packet loss inside the network. **Cons:** slow (one hop at a time), may block unrelated flows sharing the nodes.

### Q7 (B). Demonstrate how the arrival rate, service rate, queue discipline, and waiting time are determined in your example. <span class="m">6 Marks</span>

**Example:** a router output link of 10 Mbps; packets average 1250 bytes.

- **Arrival rate:** measured as packets per second, e.g. 6000 packets observed in 10 s → **λ = 600 packets/s**.
- **Service rate:** time to send a packet T<sub>s</sub> = 1250 × 8 / 10⁷ = 1 ms → **μ = 1000 packets/s**.
- **Queue discipline:** first-in first-out (FIFO), one server, infinite buffer → **M/M/1** (assume Poisson arrivals, exponential sizes).
- **Utilisation:** ρ = λ/μ = 0.6.

**Waiting time:**

| Measure | Formula | Value |
|---|---|---|
| Mean number in system | ρ/(1 − ρ) | 1.5 packets |
| Mean waiting in queue | ρ²/(1 − ρ) | 0.9 packets |
| Time in system | 1/(μ − λ) | 2.5 ms |
| Waiting time in queue | ρ/(μ − λ) | 1.5 ms |

Check by Little's law: L = λW = 600 × 0.0025 = 1.5 ✔.

### Q8 (A). Demonstrate the working of ABR traffic control with the help of RM cells (FRM, BRM). <span class="m">6 Marks</span>

- The source sends a **forward RM (FRM)** cell after every 32 data cells with its current rate (CCR), the desired explicit rate (ER = PCR) and CI = NI = 0.
- Switches may lower **ER** or set **CI** (congestion) / **NI** (no increase).
- The destination turns it round as a **backward RM (BRM)** cell; switches may mark it again on the way back.

```dot
rankdir=LR; s[label="Source"];w1[label="Switch 1"];w2[label="Switch 2"];d[label="Destination"];
s->w1[label="data + FRM (ER = PCR, CI = 0)"]; w1->w2[label="FRM"]; w2->d[label="FRM"];
d->w2[label="BRM",color="#c05621",fontcolor="#c05621"]; w2->w1[label="BRM: lowers ER, sets CI",color="#c05621",fontcolor="#c05621"]; w1->s[label="BRM (ER, CI, NI)",color="#c05621",fontcolor="#c05621"];
```

**Source on receiving a BRM:**

- CI = 1 → **ACR = ACR − ACR × RDF** (decrease).
- CI = 0, NI = 0 → **ACR = ACR + RIF × PCR** (increase).
- Then ACR = min(ACR, ER), and MCR ≤ ACR ≤ PCR.

**Example:** ACR 40 Mbps, BRM returns ER = 25 Mbps → source drops to 25 Mbps.

### Q8 (B). Explain the Leaky Bucket Algorithm. <span class="m">6 Marks</span>

**Leaky bucket:** a traffic-shaping algorithm. Packets enter a bucket (queue) of size b; they **leak out at a constant rate r**, whatever the input burst; if the bucket is full, new packets are discarded (or marked).

```dot
rankdir=TB; in[label="Bursty input",shape=plaintext,style=""]; b[label="Bucket\n(size b)",shape=invtrapezium,fillcolor="#e8f4fd",height=1]; out[label="Smooth output at constant rate r",shape=plaintext,style=""]; of[label="Overflow:\ndiscard",shape=plaintext,style="",fontcolor="#c53030"];
in->b; b->out[label=" leak rate r"]; b->of[style=dashed,color="#c53030"];
```

**Algorithm (counter form, per packet of size n at time t):**

1. X = X − r(t − t<sub>last</sub>), not below 0 (amount leaked since last packet).
2. If X + n ≤ b: accept, X = X + n; else drop / mark non-conforming.

- In ATM it becomes the **GCRA** (policing cells against PCR/SCR).
- **Example:** b = 10 cells, r = 1 cell/ms: a burst of 15 cells → 10 queued and sent at 1 per ms, 5 dropped.
- **Leaky vs token bucket:** leaky bucket gives a strictly constant output; token bucket allows bursts up to the bucket size.

### Q9 (A). Briefly discuss the Fair Queuing and Processor Sharing. <span class="m">6 Marks</span>

**Fair queuing (Nagle):**

- A separate queue for each flow (source); the router serves the queues **round robin**, one packet each turn.
- A greedy flow only lengthens its own queue, so others are protected.
- **Drawback:** flows with long packets get more bandwidth (1500-byte vs 64-byte packets).

**Processor sharing (PS):**

- Ideal fluid model: with N active flows, each gets **exactly 1/N of the link at every instant**, as if one bit is sent from each queue per round.
- Perfectly fair regardless of packet size, but cannot be built because packets cannot be split into bits.
- **BRFQ** approximates PS: each packet gets a finish number F = max(F<sub>prev</sub>, R(t)) + P, and the smallest F is sent first; WFQ adds weights.

```dot
rankdir=LR; f1[label="Flow 1 queue"];f2[label="Flow 2 queue"];f3[label="Flow 3 queue"];s[label="Round robin /\nprocessor sharing",shape=circle];l[label="Output link",shape=plaintext,style=""];
{f1,f2,f3}->s->l;
```

### Q9 (B). Briefly explain the expected forward PHB. <span class="m">6 Marks</span>

(The **Expedited Forwarding (EF) PHB**, RFC 3246.)

- A DiffServ per-hop behaviour giving **low loss, low delay, low jitter and assured bandwidth** - like a **virtual leased line**. DSCP = **101110** (46).
- **Idea:** EF packets should find (almost) empty queues, so at every router the EF departure rate must be ≥ the configured EF arrival rate.

**Implementation:**

1. **Edge routers police/shape** EF traffic to the agreed rate (token bucket); excess is dropped.
2. **Core routers** give EF a **strict-priority queue** (or a WFQ class with a large weight) with small buffers.
3. EF load is kept to a small share of the link so it cannot starve other classes.

```dot
rankdir=LR; ef[label="EF packets"];af[label="AF packets"];be[label="BE packets"];
q1[label="Priority queue",fillcolor="#fff5f5",color="#c53030"];q2[label="WFQ / RED queues"];q3[label="Best-effort queue"];s[label="Scheduler\n(EF served first)",shape=circle];l[label="Link",shape=plaintext,style=""];
ef->q1->s; af->q2->s; be->q3->s; s->l;
```

**Uses:** VoIP, video conferencing, critical control traffic.

### Q10 (A). Briefly describe the RSVP. <span class="m">6 Marks</span>

**RSVP (Resource ReSerVation Protocol)** is the IntServ signalling protocol that reserves bandwidth and buffers along a data path for unicast or multicast flows.

**Characteristics:** receiver-initiated; simplex; **soft state** (refreshed every 30 s, else expires); supports multicast and merging of reservations; reservation styles (WF, FF, SE); runs over IP; works through non-RSVP routers.

**Operation:**

```mermaid
sequenceDiagram
  participant S as Sender
  participant R1
  participant R2
  participant R3
  participant R as Receiver
  S->>R1: PATH
  R1->>R2: PATH
  R2->>R3: PATH
  R3->>R: PATH
  R->>R3: RESV (flowspec + filter)
  R3->>R2: RESV
  R2->>R1: RESV
  R1->>S: RESV
```

1. Sender sends **Path** messages (Tspec, previous hop) downstream.
2. Receiver sends **Resv** messages (flow descriptor) back along the reverse path.
3. Each router performs admission and policy control, then sets up its classifier and scheduler.
4. PathTear / ResvTear remove state; errors via PathErr / ResvErr.

### Q10 (B). Briefly describe the RTP. <span class="m">6 Marks</span>

**RTP (Real-time Transport Protocol)** carries real-time audio and video over **UDP**, adding the information applications need: sequence numbers, timestamps and source identifiers. It gives no delivery guarantee.

**Header (12 bytes):** V, P, X, CC, M (marker), payload type (encoding), **sequence number** (loss, reordering), **timestamp** (playout, jitter), **SSRC** (source), CSRC list (sources combined by a mixer).

**RTCP** (companion protocol on the next port) sends sender and receiver reports (loss, jitter, delay), source descriptions (CNAME) and BYE; limited to 5% of session bandwidth.

```stack
# RTP in the protocol stack
Audio / video application
RTP | RTCP
UDP (ports)
IP
```

**Relays:** mixers combine streams (audio conference); translators change encoding or pass firewalls.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). Draw the OSI network architecture and briefly explain the functionalities of every layer in detail. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b> (the OSI half is enough here). Add the table below.</div>

| Layer | Functions | Unit / examples |
|---|---|---|
| 7 Application | user services: file transfer, mail, web | HTTP, FTP, SMTP |
| 6 Presentation | syntax, encoding, compression, encryption | JPEG, TLS formats |
| 5 Session | dialogue control, synchronisation points | RPC |
| 4 Transport | end-to-end delivery, segmentation, flow and error control | segment; TCP, UDP |
| 3 Network | logical addressing, routing, congestion control | packet; IP |
| 2 Data link | framing, MAC addressing, error detection, medium access | frame; Ethernet, HDLC |
| 1 Physical | bits on the medium: signals, timing, connectors | bits; cables, fibre |

Data is **encapsulated** going down (each layer adds a header) and de-encapsulated going up; each layer talks to its **peer** using a protocol and to the layer above through an **interface**.

### Q11 (B). Explain the basic requirements needed for setting up a WLAN. Draw the IEEE 802.11 architecture and describe the functions of its main components such as STA, AP, BSS, ESS, and DS. <span class="m">12 Marks</span>

**Requirements for a WLAN:**

1. **Throughput** - efficient MAC to use the radio capacity.
2. **Number of nodes** - hundreds across several cells.
3. **Connection to the wired backbone.**
4. **Service area** - 100–300 m per cell.
5. **Battery power** - sleep modes for mobile stations.
6. **Transmission robustness and security** - interference, encryption (WPA2/WPA3).
7. **Collocated network operation** - several WLANs nearby.
8. **Licence-free operation** (2.4 / 5 / 6 GHz ISM bands).
9. **Handoff / roaming** between cells.
10. **Dynamic configuration** - add, move and remove stations easily.

**IEEE 802.11 architecture:**

```dot
rankdir=TB; ds[label="Distribution system (wired LAN / backbone)",width=5,fillcolor="#edf2f7",color="#4a5568"]; p[label="Portal",shape=box]; o[label="Other LANs",shape=plaintext,style=""];
subgraph cluster_b1{label="BSS 1";style=rounded; ap1[label="AP1",shape=box,fillcolor="#e6fffa"]; s1[label="STA",shape=circle];s2[label="STA",shape=circle];s3[label="STA",shape=circle]}
subgraph cluster_b2{label="BSS 2";style=rounded; ap2[label="AP2",shape=box,fillcolor="#e6fffa"]; s4[label="STA",shape=circle];s5[label="STA",shape=circle]}
ds->ap1[dir=none]; ds->ap2[dir=none]; ds->p->o; ap1->{s1,s2,s3}[dir=none,style=dashed]; ap2->{s4,s5}[dir=none,style=dashed];
lbl[label="ESS = BSS 1 + BSS 2 joined by the DS",shape=plaintext,style=""];
```

```dot
rankdir=LR; label="IBSS (ad hoc): no access point";labelloc=b; node[shape=circle]; a[label="STA"];b[label="STA"];c[label="STA"]; a->b->c[dir=both,style=dashed]; a->c[dir=both,style=dashed];
```

| Component | Function |
|---|---|
| **STA (station)** | any device with an 802.11 MAC and PHY (laptop, phone) |
| **AP (access point)** | a station that bridges its BSS to the DS; handles association, buffering for sleeping stations, beacons |
| **BSS (basic service set)** | an AP and the stations it serves (one cell), identified by the BSSID |
| **IBSS** | an ad hoc BSS without an AP |
| **ESS (extended service set)** | two or more BSSs joined by a DS, seen as one LAN by upper layers; one SSID |
| **DS (distribution system)** | connects APs (usually wired Ethernet); delivers frames between BSSs |
| **Portal** | connects the WLAN to other (non-802.11) LANs |

**Services:** association, re-association (roaming), disassociation, authentication, privacy, distribution, integration, MSDU delivery.

**MAC:** DCF with **CSMA/CA** (DIFS, random backoff, ACK after SIFS, optional RTS/CTS for hidden terminals); optional PCF polling by the AP.

### Q12 (A). Explain the structure, assumptions, and applications of the Single-Server Queueing Model (M/M/1). <span class="m">12 Marks</span>

**Structure:**

```dot
rankdir=LR; a[label="Poisson arrivals (λ)",shape=plaintext,style=""]; q[label="Waiting line (FIFO)\nwaiting time Tw",shape=box3d,fillcolor="#fffbea",color="#b7791f"]; s[label="Single server\nrate μ, time Ts",shape=circle]; d[label="Departures",shape=plaintext,style=""];
a->q->s->d; n[label="Tr = Tw + Ts,  ρ = λ / μ",shape=note,fillcolor="#ffffff",color="#718096"];
```

- **M/M/1** (Kendall): Markovian (Poisson) arrivals / Markovian (exponential) service / 1 server.
- Parts: arrival process, queue, one server, departure process.

**Assumptions:**

1. Arrivals are Poisson with mean rate λ (independent).
2. Service times are exponential with mean T<sub>s</sub> = 1/μ.
3. One server, FIFO discipline.
4. Infinite queue capacity and infinite population.
5. Steady state: **ρ = λ/μ < 1**.

**Formulas:**

| Measure | Formula |
|---|---|
| Utilisation | ρ = λ/μ |
| P(system empty) | P₀ = 1 − ρ |
| P(n in system) | Pₙ = (1 − ρ)ρⁿ |
| Mean number in system | L = ρ/(1 − ρ) |
| Mean number waiting | L<sub>q</sub> = ρ²/(1 − ρ) |
| Mean time in system | W = 1/(μ − λ) |
| Mean waiting time | W<sub>q</sub> = ρ/(μ − λ) |
| P(more than N in system) | ρ<sup>N+1</sup> |

**Example:** λ = 400 packets/s, T<sub>s</sub> = 2 ms (μ = 500/s): ρ = 0.8, L = 4, W = 10 ms, W<sub>q</sub> = 8 ms; buffer for < 0.1% overflow: 0.8<sup>N+1</sup> < 0.001 → N ≈ 31.

**Delay grows as 1/(1 − ρ):** ρ = 0.5 → 2T<sub>s</sub>; 0.9 → 10T<sub>s</sub>, so links are kept below about 70–80% load.

**Applications:** router and switch output buffers, link dimensioning, web and database servers, call centres, bank counters, CPU scheduling, and building blocks for networks of queues (Jackson networks).

### Q12 (B). Demonstrate how congestion avoidance is implemented in Frame Relay networks using mechanisms such as FECN, BECN, and DE bits. <span class="m">12 Marks</span>

**Address field bits:** DLCI | C/R | EA | **FECN** | **BECN** | **DE** | EA.

**1. Explicit congestion notification (congestion avoidance):**

```dot
rankdir=LR; a[label="User A"];s1[label="Switch 1"];s2[label="Switch 2\n(congested)",fillcolor="#fff5f5",color="#c53030"];s3[label="Switch 3"];b[label="User B"];
a->s1->s2; s2->s3[label="FECN = 1"]; s3->b[label="FECN = 1"];
b->s3[label="B → A frames",color="#c05621",fontcolor="#c05621"]; s3->s2[color="#c05621"]; s2->s1[label="BECN = 1",color="#c05621",fontcolor="#c05621"]; s1->a[label="BECN = 1",color="#c05621",fontcolor="#c05621"];
```

- **FECN (forward):** the congested switch sets FECN in frames going **toward the destination**; the destination's higher layer asks the sender to slow down (e.g. reduces its window).
- **BECN (backward):** set in frames going **back toward the source**; the source reduces its rate directly.
- **User response (ANSI T1.618):** on BECN, reduce the rate step by step (e.g. to CIR, then 0.675, 0.5, 0.25 of it) on repeated notices; on FECN, the receiver tells the sender to shrink its window.

**2. Discard eligibility (DE) and rate enforcement:**

- **CIR** = committed information rate; **Bc** = committed burst in interval T (CIR = Bc/T); **Be** = excess burst.
- At the network entry, frames are measured per interval T:

| Data in interval T | Action |
|---|---|
| ≤ Bc | forwarded normally (DE = 0) |
| between Bc and Bc + Be | forwarded with **DE = 1** |
| > Bc + Be | discarded at once |

```plot
t=np.linspace(0,1,50);ax.plot(t,2.6*t,label='Bits sent')
ax.axhline(1.6,ls='--',color='green');ax.axhline(2.2,ls='--',color='red')
ax.text(0.02,1.65,'Bc: CIR line, sent normally',fontsize=9);ax.text(0.02,2.25,'Bc + Be: discard above',fontsize=9);ax.text(0.65,1.85,'DE = 1 region',fontsize=9)
ax.set_xlabel('Time interval T');ax.set_ylabel('Bits');ax.set_xticks([]);ax.set_yticks([]);ax.set_ylim(0,2.8)
```

- When congested, switches **drop DE = 1 frames first**, protecting committed traffic.

**3. Implicit congestion control:** end systems detect lost frames (higher-layer sequence numbers, e.g. TCP) and reduce their windows.

**Summary:** FECN/BECN warn early (avoidance), DE decides what to drop (recovery), CIR/Bc/Be control what enters the network.

### Q13 (A). Explain the various TCP timer management techniques (Retransmission Timer, Persistence Timer, Keep-alive Timer, TIME-WAIT Timer) with suitable examples. <span class="m">12 Marks</span>

**1. Retransmission timer** - resend a segment if no ACK arrives within **RTO**.

- Jacobson: SRTT = SRTT + (RTT − SRTT)/8; DEV = DEV + (|RTT − SRTT| − DEV)/4; **RTO = SRTT + 4·DEV**.
- **Exponential back-off:** each timeout doubles RTO. **Karn's algorithm:** ignore RTT samples of retransmitted segments.
- *Example:* SRTT 100 ms, DEV 10, new RTT 140 → SRTT 105, DEV 17.5, RTO 175 ms; timeout → 350 ms.

**2. Persistence timer** - prevents deadlock when the receiver advertises a **zero window** and its later window update is lost.

- The sender starts the persist timer; on expiry it sends a 1-byte **window probe**; the reply carries the current window. The interval backs off (up to 60 s).
- *Example:* receiver buffer full → window 0; after 5 s the sender probes; window now 4096 → transfer resumes.

**3. Keep-alive timer** - detects a dead idle connection (e.g. client crashed).

- After **2 hours** of silence the server sends a probe; if no reply, it sends up to **10 probes 75 s apart**, then closes the connection.
- *Example:* a Telnet client's PC is switched off → the server frees the connection after about 2 h 12 min.

**4. TIME-WAIT timer (2MSL)** - after the active closer sends the last ACK it waits **2 × MSL** (MSL = 30 s – 2 min).

- Reasons: resend the final ACK if it was lost; let old duplicate segments die so they do not enter a new connection with the same ports.

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: FIN
  S->>C: ACK
  S->>C: FIN
  C->>S: ACK
  Note over C: TIME-WAIT (2 × MSL), then CLOSED
```

| Timer | Starts | On expiry |
|---|---|---|
| Retransmission | segment sent | resend, double RTO |
| Persistence | zero window received | send window probe |
| Keep-alive | connection idle | send probe; close after 10 failures |
| TIME-WAIT | final ACK sent | connection closed |

### Q13 (B). Analyze the congestion control techniques followed in ATM networks and compare their roles in traffic stabilization. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-II Q8 (A)</b>. Add the comparison below.</div>

| Technique | When it acts | Role in stabilising traffic |
|---|---|---|
| Connection admission control | at set-up | prevents overload by refusing connections the network cannot carry |
| Usage parameter control (GCRA) | each cell, at entry | keeps every source within its contract; tags or drops excess |
| Traffic shaping | at the source | smooths bursts so cell flow is regular |
| Selective cell discard (CLP) | during congestion | drops low-priority cells first, protecting guaranteed traffic |
| EFCI / ABR RM-cell feedback | round-trip time scale | adjusts ABR rates to the spare capacity |
| Frame discard (EPD/PPD) | during congestion | drops whole frames, avoiding wasted partial frames |
| VP resource management | long term | reserves capacity for groups of connections |

**Analysis:** preventive controls (CAC, UPC, shaping) do most of the work because feedback is slow at ATM speeds; reactive controls (discard, ABR feedback) handle the remaining short-term congestion.

### Q14 (A). Draw the integrated service architecture and explain it in detail. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> and <b>CAT-II Q7 (B)</b>.</div>

### Q14 (B). Briefly discuss the various queuing disciplines of integrated services. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-II Q9 (A)</b>.</div>

### Q15 (A). List and explain the three RSVP reservation styles in detail. <span class="m">12 Marks</span>

A reservation style decides **whether one reservation is shared** by several senders of a session and **how senders are selected**.

| Style | Sender selection | Reservation | Notation |
|---|---|---|---|
| **Wildcard filter (WF)** | all senders | one shared | WF(\*{Q}) |
| **Fixed filter (FF)** | listed senders | one per sender | FF(S1{Q1}, S2{Q2}) |
| **Shared explicit (SE)** | listed senders | one shared | SE((S1, S2){Q}) |

**1. Wildcard filter (WF):**

- One reservation shared by all current and future senders; size = the largest request from downstream.
- Suits **audio conferences**, where only one or two people speak at a time.

**2. Fixed filter (FF):**

- A separate reservation for each listed sender; no sharing; total on a link = sum of the senders' reservations.
- Suits **video**, where each sender's stream needs its own bandwidth.

**3. Shared explicit (SE):**

- One shared reservation, but only for the **explicitly listed** senders.
- Suits a conference with a chosen set of speakers.

**Example (router with senders S1, S2 upstream; receivers R1 asks for B, R2 asks for 2B):**

```dot
rankdir=LR; s1[label="S1"];s2[label="S2"];r[label="Router",shape=box];x[label="",shape=point];r1[label="R1 (needs B)"];r2[label="R2 (needs 2B)"];
s1->r; s2->r; r->x[label="link L",dir=none,penwidth=2]; x->r1; x->r2;
```

| Style | Reservation on link L |
|---|---|
| Wildcard filter (WF) | 2B, shared by S1 and S2 |
| Fixed filter (FF) | 2B for S1 + 2B for S2 = 4B |
| Shared explicit (SE: S1, S2) | 2B, shared by S1 and S2 only |

**Merging:** at branch points, routers merge Resv messages of the same style, forwarding upstream the largest flowspec, so a link carries only what is needed. Distinct styles (FF vs WF/SE) cannot be merged.

### Q15 (B). Explain the Multiprotocol Label Switching operation in detail with a diagram. <span class="m">12 Marks</span>

**MPLS** forwards packets by a short fixed-length **label** instead of a full IP lookup; it can carry any network-layer protocol over any link. Benefits: fast forwarding, **traffic engineering**, QoS, VPNs, fast reroute.

**Terms:** LSR (label switching router), LER (edge LSR: ingress/egress), **FEC** (packets forwarded the same way), **LSP** (label switched path), LIB/LFIB (label tables).

**Operation:**

1. **Route and label distribution:** routing protocols (OSPF, IS-IS) build routes; **LDP** or **RSVP-TE** assigns labels per FEC and sets up LSPs. Labels have local meaning on each link.
2. **Ingress LER:** classifies the IP packet into an FEC, **pushes** a label, forwards it.
3. **Core LSRs:** look up the incoming label, **swap** it for the outgoing label, send it out - no IP lookup.
4. **Egress LER:** **pops** the label and routes by IP (or the penultimate router pops it - penultimate hop popping).

```dot
rankdir=LR; h1[label="Host",shape=plaintext,style=""];i[label="Ingress LER\nFEC → push 17"];l1[label="LSR\n17 → 42"];l2[label="LSR\n42 → 9"];e[label="Egress LER\npop 9"];h2[label="Host",shape=plaintext,style=""];
h1->i[label="IP"]; i->l1[label="[17 | IP]"]; l1->l2[label="[42 | IP]"]; l2->e[label="[9 | IP]"]; e->h2[label="IP"];
```

**Label stack entry (32 bits):**

| Label (20) | TC (3) | S (1) | TTL (8) |
|---|---|---|---|

- TC: traffic class (QoS); S = 1 at bottom of stack; TTL decremented per hop.
- **Label stacking:** several labels (LIFO); only the top one is used - supports tunnels and VPNs (outer label to the provider edge, inner label for the customer).
- Over ATM the label can be the VPI/VCI; over Frame Relay the DLCI.

**Traffic engineering example:** two LSPs from the same ingress take different paths to balance load, which ordinary shortest-path IP routing cannot do.
