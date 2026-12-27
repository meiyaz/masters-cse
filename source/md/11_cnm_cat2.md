<div class="pb"></div>

## CNM - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 17-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: CO3 (TCP & ATM traffic management), CO4 (IntServ, DiffServ, queuing)</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. State Karn's algorithm. Why is it needed in TCP retransmission? <span class="m">2 Marks</span>

**Karn's algorithm:** do not use the RTT of a retransmitted segment to update SRTT, and keep the backed-off RTO until a segment is acknowledged without retransmission.
**Need:** an ACK for a resent segment may belong to either copy (retransmission ambiguity), so its RTT sample is unreliable.

### Q2. What are RM cells? State their role in ABR traffic management. <span class="m">2 Marks</span>

**RM (resource management) cells** are control cells an ABR source sends after every 32 data cells; the destination returns them.
**Role:** switches set **CI, NI and ER** in them so the source raises or lowers its allowed cell rate between MCR and PCR.

### Q3. List the main components of the Integrated Services Architecture. <span class="m">2 Marks</span>

- Background: **RSVP**, **admission control**, **management agent**, **routing protocol**.
- Forwarding: **classifier and route selection**, **packet scheduler**.

### Q4. Define Random Early Detection (RED). State its purpose. <span class="m">2 Marks</span>

**RED:** a router drops or marks arriving packets with a probability that rises as the **average queue length** goes from a minimum to a maximum threshold.
**Purpose:** warn TCP sources early, keep queues short and avoid global synchronisation.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain TCP flow control and window management using the sliding window (credit) mechanism. <span class="m">6 Marks</span>

TCP uses **credit allocation**: an ACK (AN = i, W = j) means "bytes up to i − 1 received; you may send bytes i to i + j − 1". Acknowledging and granting credit are separate.

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="0" cellpadding="8">
<tr><td bgcolor="#c6f6d5">Sent and ACKed</td><td bgcolor="#fefcbf">Sent, not yet ACKed</td><td bgcolor="#bee3f8">Can send now</td><td bgcolor="#edf2f7">Cannot send yet</td></tr>
<tr><td border="0"></td><td colspan="2" border="0">← window W = rwnd (from LastByteAcked) →</td><td border="0"></td></tr></table>>];
```

- Sender keeps LastByteSent − LastByteAcked ≤ rwnd.
- Each ACK slides the window right.
- rwnd = free buffer space at the receiver.
- **Zero window:** sender stops and sends 1-byte **window probes** on a persist timer.

**Example:** ACK (1001, 1400) → may send 1001–2400; then ACK (2001, 1400) → up to 3400.

Silly window syndrome is avoided by **Nagle's algorithm** (sender) and **Clark's solution** (receiver). The sender's limit is **min(cwnd, rwnd)**.

### Q5 (B). Explain TCP retransmission timer management with exponential RTO back-off and Karn's algorithm. <span class="m">6 Marks</span>

RTO must follow the changing round-trip time.

1. **Simple average:** ARTT = mean of all RTT samples.
2. **Exponential average:** SRTT = α·SRTT + (1 − α)·RTT (α ≈ 0.875); RTO = β·SRTT (β ≈ 2).
3. **Jacobson:** Err = RTT − SRTT; SRTT += Err/8; DEV += (|Err| − DEV)/4; **RTO = SRTT + 4·DEV**.
4. **Exponential back-off:** on each timeout of the same segment, **RTO doubles**, so sources back off fast during congestion.
5. **Karn's algorithm:** ignore RTT samples of retransmitted segments; keep the backed-off RTO until a clean ACK arrives.

**Example:** RTO 300 ms → timeout → resend with RTO 600 ms; the ACK at 380 ms is ambiguous, so it is not used.

### Q6 (A). Explain the requirements and attributes of traffic and congestion control in ATM networks. <span class="m">6 Marks</span>

**Why special methods:** much traffic (voice, video) cannot be flow-controlled; feedback is slow compared with cell times; applications differ widely; switching is very fast.

**Requirements:** support many QoS classes; work independently of AAL and higher layers; keep complexity low while using capacity well; handle both CBR and bursty sources.

| Traffic parameter | Meaning |
|---|---|
| PCR | peak cell rate |
| SCR | sustainable (average) cell rate |
| MBS | maximum burst size |
| MCR | minimum cell rate |
| CDVT | cell delay variation tolerance |

**QoS parameters:** cell delay variation, maximum cell transfer delay, cell loss ratio.

At 150 Mbps a cell takes 2.8 µs but WAN feedback takes ms, so ATM relies mainly on **preventive** control (admission, policing, shaping).

### Q6 (B). Analyse the performance of TCP over ATM. <span class="m">6 Marks</span>

**Problem:** a 1500-byte packet becomes about **32 cells**. Losing one cell ruins the whole frame, so TCP resends all 32; under congestion many partly-dropped frames waste the link and **goodput collapses**.

**TCP over UBR - fixes:**

- **Partial packet discard (PPD):** after one cell of a packet is lost, drop the rest of that packet.
- **Early packet discard (EPD):** above a buffer threshold, drop whole new packets; goodput near 100%.
- **Selective drop:** drop from VCs using more than their fair share of buffer.

**TCP over ABR:** rate feedback keeps switch buffers small and moves loss to the edge, but TCP's window and ABR's rate loops interact; needs edge buffering and tuned parameters.

**Conclusion:** frame-aware discard and **GFR** are needed for good TCP throughput.

### Q7 (A). Describe the Integrated Services Architecture: its approach and components, with a neat diagram. <span class="m">6 Marks</span>

**Approach:** ISA (IntServ) adds QoS to best-effort IP by treating traffic as **flows** and reserving resources per flow with **RSVP**, plus admission control, routing, queuing and discard policies in each router.

```dot
rankdir=LR;
subgraph cluster_b{label="Background functions";style=rounded; r[label="Routing\nprotocol"];rs[label="RSVP"];ac[label="Admission\ncontrol"];ma[label="Management\nagent"]; rdb[label="Routing DB",shape=cylinder];tdb[label="Traffic control DB",shape=cylinder]}
subgraph cluster_f{label="Forwarding functions";style=rounded; cl[label="Classifier &\nroute selection"];ps[label="Packet\nscheduler"]}
in[label="Packets in",shape=plaintext,style=""];out[label="Out",shape=plaintext,style=""];
r->rdb; rs->tdb; ac->tdb; ma->tdb; in->cl->ps->out; rdb->cl[style=dashed]; tdb->cl[style=dashed]; tdb->ps[style=dashed];
```

1. **RSVP** - reserves resources along the path (soft state).
2. **Admission control** - accepts a flow only if its QoS can be met.
3. **Management agent** - changes policies and the traffic-control database.
4. **Routing protocol** - keeps the routing database.
5. **Classifier** - maps each packet to its flow and next hop.
6. **Packet scheduler** - orders transmission (e.g. WFQ) and drops packets.

### Q7 (B). Explain the services offered by the Integrated Services Architecture and the queuing discipline used. <span class="m">6 Marks</span>

Flows are described by a **TSpec** (token bucket: rate R, size B) and an **RSpec** (service asked for).

1. **Guaranteed service** - assured rate, a **fixed upper bound on delay** and no queuing loss; for hard real-time traffic.
2. **Controlled load** - service like best effort on an **unloaded network**; low loss, no numeric delay bound; for adaptive applications.
3. **Best effort** - default.

**Token bucket:** tokens arrive at rate R into a bucket of size B; a packet is sent only if enough tokens exist, limiting rate to R and bursts to B.

**Queuing discipline:** FIFO cannot isolate flows, so ISA uses **weighted fair queuing (WFQ)** - one queue per flow with a weight, giving each flow its reserved share and a bounded delay.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the ATM traffic management framework and traffic control functions. Add a note on GFR traffic management. <span class="m">12 Marks</span>

**Framework (time scales):**

| Time scale | Functions |
|---|---|
| Cell insertion time | policing, priority, shaping, cell discard |
| Round-trip time | feedback (ABR RM cells) |
| Connection duration | connection admission control |
| Long term | resource management with virtual paths |

**Traffic control functions:**

1. **Resource management** - group connections in VPs with reserved capacity.
2. **Connection admission control (CAC)** - accept a connection only if its traffic descriptor and QoS can be met; result is a **traffic contract**.
3. **Usage parameter control (UPC)** - police each connection with the **GCRA**; non-conforming cells are dropped or tagged **CLP = 1**.
4. **Selective cell discard** - drop CLP = 1 cells first.
5. **Traffic shaping** - smooth the cell stream (token bucket).
6. **EFCI** - congestion bit set by switches.
7. **Frame discard (EPD/PPD).**

```dot
rankdir=LR; s[label="Source"];sh[label="Traffic\nshaper"];upc[label="UPC\n(policing)"];s1[label="Switch"];s2[label="Switch"];d[label="Destination"];
s->sh->upc[label="UNI"]; upc->s1->s2->d; cac[label="CAC at\nconnection set-up",shape=note,fillcolor="#fffbea",color="#b7791f"]; cac->s1[style=dashed];
td[label="Tag (CLP=1)\nor drop",shape=note,fillcolor="#fff5f5",color="#c53030"]; upc->td[style=dashed];
```

**GCRA(I, L):** a cell arriving at t<sub>a</sub> is non-conforming if t<sub>a</sub> < TAT − L; otherwise TAT = max(t<sub>a</sub>, TAT) + I.

**GFR traffic management:**

- For IP/Ethernet frames over ATM; no RM feedback needed.
- User gives PCR, **MCR**, MBS and **maximum frame size**.
- Frames within MCR are guaranteed; extra frames get a fair share of spare capacity.
- Mechanisms: tag frames above MCR (all cells CLP = 1); drop **whole frames**, tagged ones first; per-VC queues and buffer limits for fairness; frame-based GCRA.

### Q8 (B). Explain ABR traffic management in detail: ABR rate control, RM cell format and ABR capacity allocation. <span class="m">12 Marks</span>

**Goal:** give each connection at least its **MCR** plus a fair share of spare capacity using closed-loop rate feedback.

**1. Rate control:**

- Source keeps **ACR** between MCR and PCR, starting at ICR.
- It sends a forward RM cell every 32 cells; the destination turns it back.

```dot
rankdir=LR; s[label="Source"];w1[label="Switch"];w2[label="Switch"];d[label="Destination"];
s->w1[label="data + FRM"]; w1->w2[label="data + FRM"]; w2->d[label="data + FRM"];
d->w2[label="BRM",color="#c05621",fontcolor="#c05621"]; w2->w1[label="BRM (sets CI/NI/ER)",color="#c05621",fontcolor="#c05621"]; w1->s[label="BRM",color="#c05621",fontcolor="#c05621"];
```

| CI | NI | Source action |
|---|---|---|
| 1 | any | decrease: ACR = max(MCR, ACR − ACR·RDF) |
| 0 | 1 | no change |
| 0 | 0 | increase: ACR = min(PCR, ACR + RIF·PCR) |

Then ACR = max(MCR, min(ACR, ER)).

**2. RM cell format:**

| Field | Meaning |
|---|---|
| Header (PT = 110) | marks an RM cell |
| Protocol ID | 1 for ABR |
| DIR, BN, CI, NI | direction, switch-made, congestion, no increase |
| ER | explicit rate |
| CCR | source's current rate |
| MCR | minimum cell rate |
| CRC-10 | error check |

**3. Capacity allocation by switches:**

- **Binary feedback:** mark CI/NI when the queue passes a threshold; simple but oscillates and is unfair.
- **Explicit rate:** ABR capacity = link − CBR/VBR use; fair share = ABR capacity / active VCs; ER = min(ER, fair share); e.g. ERICA.

**Example:** 150 Mbps link, CBR 50 → ABR 100 Mbps, 4 VCs → fair share 25 Mbps; a VC at 40 Mbps is told 25.

### Q9 (A). Explain the queuing disciplines FQ, PS, BRFQ, GPS and WFQ with suitable examples. <span class="m">12 Marks</span>

**Problem with FIFO:** no priority for urgent packets, a greedy flow takes most capacity, and large packets get more service.

1. **Fair queuing (FQ):** one queue per flow, served round robin one packet each. *Drawback:* flows with large packets get more bandwidth (1000-byte vs 100-byte packets → 10 times more).
2. **Processor sharing (PS):** ideal fluid model; N flows each get exactly 1/N of capacity, bit by bit. Fair but not implementable.
3. **Bit-round fair queuing (BRFQ):** emulates PS with packets. Round number R(t); for packet i: S<sub>i</sub> = max(F<sub>i−1</sub>, R(t<sub>i</sub>)), **F<sub>i</sub> = S<sub>i</sub> + P<sub>i</sub>**; send the smallest F first. Small packets are not penalised.
4. **Generalised processor sharing (GPS):** PS with weights; flow i gets C·w<sub>i</sub>/Σw. Ideal, not implementable.
5. **Weighted fair queuing (WFQ):** packet version of GPS: **F<sub>i</sub> = S<sub>i</sub> + P<sub>i</sub>/w<sub>i</sub>**. Used in IntServ.

**Example (WFQ):** 10 Mbps, weights 2, 1, 1 → 5, 2.5, 2.5 Mbps; if flow 3 is idle → 6.67 and 3.33 Mbps.

| Discipline | Fair to packet size | Weights | Implementable |
|---|---|---|---|
| FQ | no | no | yes |
| PS | yes | no | no |
| BRFQ | yes | no | yes |
| GPS | yes | yes | no |
| WFQ | yes | yes | yes |

### Q9 (B). Discuss Random Early Detection and the Differentiated Services architecture. <span class="m">12 Marks</span>

**A. RED**

**Why:** tail drop discards packets of many TCP flows at once, so all slow down and speed up together (**global synchronisation**); queues stay long; bursty flows suffer.

**Algorithm:**

1. avg = (1 − w)·avg + w·q.
2. avg < TH<sub>min</sub> → queue the packet.
3. TH<sub>min</sub> ≤ avg < TH<sub>max</sub> → drop with probability P<sub>b</sub> = P<sub>max</sub>(avg − TH<sub>min</sub>)/(TH<sub>max</sub> − TH<sub>min</sub>) (adjusted by count).
4. avg ≥ TH<sub>max</sub> → drop.

```plot
q=np.linspace(0,10,200);p=np.where(q<3,0,np.where(q<7,0.1*(q-3)/4,1))
ax.plot(q,p,lw=2);ax.axvline(3,ls=':',color='gray');ax.axvline(7,ls=':',color='gray')
ax.set_xticks([3,7]);ax.set_xticklabels(['THmin','THmax']);ax.set_yticks([0,0.1,1]);ax.set_yticklabels(['0','Pmax','1'])
ax.set_xlabel('Average queue length');ax.set_ylabel('Drop probability')
```

**B. Differentiated Services**

**Why:** IntServ's per-flow state does not scale; DiffServ gives QoS to **classes** using a 6-bit **DSCP** in the IP header, agreed in an **SLA**.

```dot
rankdir=LR; in[label="Packets",shape=plaintext,style=""];
subgraph cluster_b{label="Boundary node";style=rounded; c[label="Classifier"];m[label="Meter"];k[label="Marker\n(sets DSCP)"];sd[label="Shaper /\ndropper"]}
subgraph cluster_i{label="Interior nodes";style=rounded; i1[label="Read DSCP,\napply PHB"]}
in->c->m->k->sd->i1;
```

- **Boundary nodes** classify, meter, mark, shape and drop traffic.
- **Interior nodes** only apply the **per-hop behaviour (PHB)**.

**PHBs:**

- **Expedited forwarding (EF):** low loss, delay and jitter - a virtual leased line.
- **Assured forwarding (AF):** 4 classes × 3 drop precedences; higher precedence dropped first (often by RED).
- **Default:** best effort.

**IntServ vs DiffServ:** per-flow with signalling and hard guarantees vs per-class, no signalling, scalable.
