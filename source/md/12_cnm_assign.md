<div class="pb"></div>

## CNM - Assignment I (Long Answers)

<div class="paper">Assignment questions carry no printed marks. Where a question repeats a CAT question, write that CAT answer and add the extra points given here.</div>

### A-I Q1. Explain the OSI and TCP/IP reference models and compare their layers and functions. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q8 (A)</b>. Add the table below.</div>

| Layer | PDU | Address | Device |
|---|---|---|---|
| Transport | segment / datagram | port | host |
| Network | packet | IP address | router |
| Data link | frame | MAC address | switch |
| Physical | bits | - | hub |

**Encapsulation:** each layer adds its header going down; the receiver removes them going up.

### A-I Q2. Explain Frame Relay and ATM networks. Discuss ATM protocol architecture, logical connections, ATM cells, service categories and AAL. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (A)</b>, <b>Q5 (B)</b>, <b>Q6 (A)</b> and <b>Q8 (B)</b>. Start with the Frame Relay part below.</div>

**Frame Relay:**

- Removes X.25's hop-by-hop error and flow control because digital links are reliable.
- Call control on a separate connection (DLCI 0); switching at layer 2.
- **Frame:** Flag | Address (DLCI, C/R, EA, **FECN, BECN, DE**) | Information | FCS | Flag.
- Advantages: lower delay, higher throughput, cheaper switches.

| | Frame Relay | ATM |
|---|---|---|
| Unit | variable frame | 53-byte cell |
| Identifier | DLCI | VPI/VCI |
| QoS | CIR, DE | service categories |
| Traffic | data | voice, video, data |

### A-I Q3. Discuss High-Speed LAN technologies with reference to Fast Ethernet, Gigabit Ethernet, Fibre Channel and Wireless LANs. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (B)</b> and <b>CAT-I Q9 (A)</b>. Add the points below.</div>

- **Need:** server farms, multimedia workgroups and backbones needed more than 10 Mbps.
- **CSMA/CD:** listen before sending; on collision send jam and use **binary exponential backoff** (0 … 2<sup>k</sup> − 1 slots, give up after 16 tries).
- **10 Gigabit Ethernet:** full-duplex only, fibre and copper, 64B/66B coding; used in data-centre backbones.

### A-I Q4. Explain queuing analysis and different queuing models. Discuss the characteristics and operation of single-server queues. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q7 (B)</b>. Add the points below.</div>

**Why:** predicts delay, buffer size and throughput before building a system.

```dot
rankdir=LR; a[label="Arrivals (λ)",shape=plaintext,style=""]; q[label="Queue\n(waiting time Tw)",shape=box3d,fillcolor="#fffbea",color="#b7791f"]; s[label="Server\n(service time Ts)",shape=circle]; o[label="Departures",shape=plaintext,style=""];
a->q->s->o; note[label="Residence time Tr = Tw + Ts",shape=note,fillcolor="#ffffff",color="#718096"];
```

**Models:** M/M/1, **M/D/1** (constant service - half the waiting of M/M/1), M/G/1, **M/M/N** (N servers, ρ = λT<sub>s</sub>/N), M/M/1/K (finite buffer).

**Little's law:** r = λT<sub>r</sub>, w = λT<sub>w</sub>.

### A-I Q5. Explain congestion in computer networks. Discuss the effects of congestion and various congestion-control techniques used for traffic management. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q7 (A)</b> and <b>CAT-I Q9 (B)</b>. Add the points below.</div>

**Traffic management:** fairness among flows; QoS for different traffic types; reservations with admission control; shaping by **leaky bucket** (constant rate) or **token bucket** (rate R, bursts up to B).

<div class="pb"></div>

## CNM - Assignment II (Long Answers)

### A-II Q1. Explain TCP flow control and TCP congestion control in detail. Discuss the different techniques used in TCP congestion control. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (A)</b> for flow control, then add the section below.</div>

**Congestion control:** sender keeps **cwnd** and **ssthresh**; may send min(cwnd, rwnd).

1. **Slow start:** cwnd = 1 MSS, +1 MSS per ACK → doubles each RTT until ssthresh.
2. **Congestion avoidance:** about +1 MSS per RTT.
3. **Timeout:** ssthresh = cwnd/2, cwnd = 1, slow start again.
4. **Fast retransmit:** resend after 3 duplicate ACKs.
5. **Fast recovery:** ssthresh = cwnd/2, cwnd = ssthresh (+3); continue in avoidance.

```plot
t=np.arange(0,22);c=[1,2,4,8,16,17,18,19,20,1,2,4,8,9,10,11,12,6,7,8,9,10]
ax.step(t,c,where='post',lw=2);ax.axhline(16,ls='--',color='gray');ax.text(0.2,16.5,'ssthresh = 16',fontsize=9)
ax.annotate('timeout',xy=(9,1),xytext=(9.5,14),arrowprops=dict(arrowstyle='->'),fontsize=9)
ax.annotate('3 dup ACKs\n(fast recovery)',xy=(17,6),xytext=(14.5,17),arrowprops=dict(arrowstyle='->'),fontsize=9)
ax.text(1,6,'slow start',fontsize=9);ax.text(4.5,20.5,'congestion\navoidance',fontsize=9)
ax.set_xlabel('Transmission round (RTT)');ax.set_ylabel('cwnd (segments)')
```

**Other techniques:** Jacobson RTT estimate, RTO back-off, Karn's algorithm, SACK, ECN, CUBIC, BBR.

### A-II Q2. Explain TCP retransmission and timer management. Describe exponential RTO backoff and Karn's algorithm with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b>. Add the example below.</div>

**Example:** SRTT = 100, DEV = 10, new RTT = 140 ms. Err = 40; SRTT = 105; DEV = 10 + 30/4 = 17.5; **RTO = 105 + 70 = 175 ms**. On timeout: 350 ms, then 700 ms.

**Policies:** retransmit first-only, batch or individual; accept in-order or in-window; ACK immediately or delayed.

### A-II Q3. Discuss traffic and congestion control in ATM networks. Explain the requirements, attributes, Traffic Management Framework and traffic control mechanisms. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (A)</b> followed by <b>CAT-II Q8 (A)</b>.</div>

### A-II Q4. Explain ABR traffic management in ATM. Discuss ABR rate control, RM cell formats and ABR capacity allocation. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (B)</b>.</div>

### A-II Q5. Explain Integrated Services Architecture, its approach and components. Compare Integrated Services and Differentiated Services. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b>, <b>Q7 (B)</b> and the DiffServ part of <b>CAT-II Q9 (B)</b>, then this table.</div>

| | IntServ | DiffServ |
|---|---|---|
| Granularity | per flow | per class |
| Signalling | RSVP | none (SLA) |
| Router state | every router | edge only |
| Scalability | poor | very good |
| QoS | hard guarantees | relative (EF, AF) |
| Use | small networks | ISP backbones |

<div class="pb"></div>

## CNM - Assignment III (Long Answers)

### A-III Q1. Explain Random Early Detection (RED) and Differentiated Services in QoS. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (B)</b>.</div>

### A-III Q2. What is RSVP? Explain its goals, characteristics and data flow with a neat diagram. <span class="m a">Assignment</span>

**RSVP** is IntServ's signalling protocol: receivers reserve bandwidth and buffers along the path of a unicast or multicast flow. It uses routes chosen by routing protocols.

**Goals:** let different receivers reserve what they need; handle group membership and route changes; let receivers pick sources; keep overhead low; be independent of routing.

**Characteristics:** unicast and multicast; **simplex**; **receiver-initiated**; **soft state** (refreshed periodically); reservation styles; works through non-RSVP routers; IPv4 and IPv6.

**Data flow:** a **session** is identified by destination address, protocol and port. **Flow descriptor = flowspec** (service class, Rspec, Tspec) **+ filter spec** (which packets get the reservation).

```mermaid
sequenceDiagram
  participant S as Sender
  participant R1
  participant R2
  participant R as Receiver
  S->>R1: PATH
  R1->>R2: PATH
  R2->>R: PATH
  R->>R2: RESV (flowspec + filter)
  R2->>R1: RESV
  R1->>S: RESV
```

In each router the classifier sends matching packets to the reserved queue and the scheduler gives them the reserved rate.

### A-III Q3. Explain the operations of RSVP and its protocol mechanisms. <span class="m a">Assignment</span>

**Operation:** senders send **Path** messages down the multicast tree; routers record the previous hop. Receivers send **Resv** messages back upstream; reservations are **merged** where branches join.

| Style | Senders | Reservation | Use |
|---|---|---|---|
| Wildcard filter | all | one shared | audio conference |
| Fixed filter | listed | one per sender | video |
| Shared explicit | listed | one shared | selected speakers |

**Messages:** Path, Resv, PathTear, ResvTear, PathErr, ResvErr, ResvConf.

**Soft state:** state expires unless refreshed by periodic Path/Resv messages, so route changes are followed automatically. At each hop, **admission control** and **policy control** must pass, or ResvErr is returned.

```dot
rankdir=LR; s1[label="S1 (sender)"];r1[label="R1"];r2[label="R2"];r3[label="R3"];c1[label="Receiver 1"];c2[label="Receiver 2"];
s1->r1[label="Path"]; r1->r2[label="Path"]; r1->r3[label="Path"]; r2->c1; r3->c2;
c1->r2[label="Resv",color="#c05621",fontcolor="#c05621",constraint=false]; c2->r3[label="Resv",color="#c05621",fontcolor="#c05621",constraint=false]; r1->s1[label="Resv (merged)",color="#c05621",fontcolor="#c05621",constraint=false];
```

### A-III Q4. Explain Multiprotocol Label Switching (MPLS), its operations, label stacking and protocol details. <span class="m a">Assignment</span>

**MPLS** forwards packets by short **labels** instead of IP lookups; it carries IP, Ethernet, ATM and more. Benefits: fast forwarding, **traffic engineering**, QoS, VPNs.

**Terms:** LSR (core router), LER (edge router), **FEC** (packets forwarded alike), **LSP** (label switched path).

**Operation:**

1. Routing builds routes; **LDP** or **RSVP-TE** assigns labels and sets up LSPs.
2. **Ingress LER** classifies the packet into an FEC and **pushes** a label.
3. **LSRs swap** labels and forward without IP lookup.
4. **Egress LER pops** the label.

```dot
rankdir=LR; h1[label="IP packet",shape=plaintext,style=""];i[label="Ingress LER\npush 17"];l1[label="LSR\n17 → 42"];l2[label="LSR\n42 → 9"];e[label="Egress LER\npop"];h2[label="IP packet",shape=plaintext,style=""];
h1->i; i->l1[label="17"]; l1->l2[label="42"]; l2->e[label="9"]; e->h2;
```

**Label (32 bits):** Label (20) | TC (3) | S bottom of stack (1) | TTL (8).

**Label stacking:** several labels on one packet; only the top is used. Used for tunnels and VPNs (outer label to the PE router, inner label for the customer).

**Protocol details:** labels are local to a link; downstream assignment; LDP messages - discovery, session, label mapping/request/withdraw, notification; TTL copied from IP at ingress and back at egress.

### A-III Q5. Explain the RTP protocol architecture, data transfer protocol and RTCP with a neat diagram. <span class="m a">Assignment</span>

**RTP** carries real-time audio and video over **UDP**, adding sequence numbers and timing; TCP is too slow for this.

**Concepts:** application-level framing; sessions using a port pair (RTP even, RTCP odd); **mixers** combine streams, **translators** change encoding.

```stack
# RTP protocol architecture
Real-time application (audio / video)
RTP: data transfer{1} | RTCP: control and QoS reports{1}
UDP (even port){1} | UDP (odd port){1}
IP
```

**RTP header (12 bytes):**

| Field | Use |
|---|---|
| V, P, X, CC | version, padding, extension, CSRC count |
| M | marker (e.g. end of frame) |
| Payload type | encoding |
| Sequence number | detect loss and reorder |
| Timestamp | playout timing, jitter |
| SSRC | source id |
| CSRC list | sources combined by a mixer |

**RTCP functions:** QoS feedback (loss, jitter), source identification (CNAME), limiting control traffic to 5% of bandwidth, session control.

**RTCP packets:** SR (sender report, timestamps for lip-sync), RR (loss, jitter, delay), SDES (source description), BYE, APP.
