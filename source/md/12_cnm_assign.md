
<div class="pb"></div>

## CNM - Assignment I (Long Answers)

<div class="paper">Assignment questions carry no printed marks; treat each as a long answer (12–16 marks). Where a question repeats a CAT question, write that CAT answer and add the extra points given here.</div>

### A-I Q1. Explain the OSI and TCP/IP reference models and compare their layers and functions. <span class="m a">Assignment</span>

<div class="ref">Write the full answer of <b>CAT-I Q8 (A)</b>. Add the layer-wise PDU names below.</div>

| Layer | PDU name | Address used | Example device |
|---|---|---|---|
| Application/Transport | Message / Segment (TCP), Datagram (UDP) | Port number | Host |
| Network / Internet | Packet (datagram) | IP address | Router |
| Data link | Frame | MAC address | Switch, bridge |
| Physical | Bits | - | Hub, repeater |

**Encapsulation:** data passes down the stack; each layer adds its header (data link also a trailer) - at the receiver headers are removed layer by layer (decapsulation).

### A-I Q2. Explain Frame Relay and ATM networks. Discuss ATM protocol architecture, logical connections, ATM cells, service categories and AAL. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (A)</b> (architecture), <b>Q5 (B)</b> (cells), <b>Q6 (A)</b> (VCC/VPC) and <b>Q8 (B)</b> (service categories & AAL). Begin with the Frame Relay section below.</div>

**Frame Relay**

- **Background:** X.25 did error control and flow control at every hop with in-band call control - heavy overhead. Modern digital lines are very reliable, so Frame Relay removes this work from the network.
- **Features:** call control signalling on a separate logical connection (DLCI 0); multiplexing and switching at layer 2; no hop-by-hop flow or error control - end systems handle them.
- **Protocol architecture:** *Control plane* - Q.931/Q.933 signalling over LAPD; *User plane* - **LAPF core** (Q.922): frame delimiting (flags), bit stuffing, multiplexing by DLCI, FCS check (bad frames discarded), congestion bits.
- **Frame format:** Flag (1) | Address (2–4 bytes: DLCI, C/R, EA, **FECN, BECN, DE**) | Information (variable) | FCS (2) | Flag (1).
- **Advantages:** lower delay, higher throughput, cheaper switches, supports bursty data and PVCs between LANs.

| Feature | Frame Relay | ATM |
|---|---|---|
| Data unit | Variable-length frame | Fixed 53-byte cell |
| Identifier | DLCI | VPI/VCI |
| QoS | CIR, DE | Service categories (CBR…GFR) |
| Speed | Up to ~45 Mbps | 155 Mbps – 2.5 Gbps and more |
| Traffic | Data | Voice, video and data |

### A-I Q3. Discuss High-Speed LAN technologies with reference to Fast Ethernet, Gigabit Ethernet, Fibre Channel and Wireless LANs. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (B)</b> (Fast vs Gigabit Ethernet) and <b>CAT-I Q9 (A)</b> (Fibre Channel + Wireless LANs). Add the introduction and 10-Gbps note below.</div>

**Emergence of high-speed LANs:** centralised server farms, power workgroups (CAD, multimedia), and high-speed backbones needed more than 10 Mbps. Classical Ethernet (CSMA/CD, 10 Mbps, bus) was extended to 100 Mbps, 1 Gbps, 10/40/100 Gbps.

**CSMA/CD recap:** listen before sending; if busy, wait (1-persistent); if a collision is detected, send a jam signal and back off using **binary exponential backoff** (wait random 0 … 2<sup>k</sup> − 1 slot times, k ≤ 10, give up after 16 attempts).

**10-Gigabit Ethernet:** full-duplex only (no CSMA/CD), fibre (10GBASE-SR/LR/ER) and copper (10GBASE-T), 64B/66B coding; used in data-centre backbones and MAN/WAN links.

### A-I Q4. Explain queuing analysis and different queuing models. Discuss the characteristics and operation of single-server queues. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q7 (B)</b> (M/M/1). Add the following.</div>

**Why queuing analysis:** to predict delay, buffer size and throughput of a router, server or link before building it - cheaper than simulation and more accurate than rules of thumb.

**Queue parameters:** λ (arrival rate), T<sub>s</sub> (mean service time), ρ = λT<sub>s</sub> (utilisation), w (mean items waiting), T<sub>w</sub> (mean waiting time), r (mean items in system), T<sub>r</sub> (mean residence time).

<pre>
  arrivals (λ) --> [ waiting line ||||| ] --> ( server ) --> departures
                   |<------ Tw ------->|<-Ts->|
                   |<--------------- Tr -------------->|
</pre>

**Queuing models (Kendall X/Y/N):** M/M/1 (Poisson/exponential), **M/D/1** (constant service - e.g., fixed-size ATM cells), **M/G/1** (general service), **M/M/N** (multi-server - e.g., several output links or CPUs), M/M/1/K (finite buffer).

**M/G/1 results (Pollaczek–Khinchine):** r = ρ + ρ²(1 + A²)/(2(1 − ρ)), where A = σ<sub>Ts</sub>/T<sub>s</sub>. For M/D/1 (A = 0) waiting is half of M/M/1 (A = 1).

**Single-server characteristics:** item arrives → served at once if server free, else joins queue (FIFO); infinite population; server never idle while items wait. **Multiserver:** N servers share one queue; utilisation ρ = λT<sub>s</sub>/N; Erlang-C formula gives probability of waiting.

**Little's law:** r = λT<sub>r</sub>, w = λT<sub>w</sub> - true for any queue in steady state.

### A-I Q5. Explain congestion in computer networks. Discuss the effects of congestion and various congestion-control techniques used for traffic management. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q7 (A)</b> (effects with graphs) and <b>CAT-I Q9 (B)</b> (control techniques + Frame Relay). Add the traffic-management points below.</div>

**Traffic management** (beyond simple congestion control):

- **Fairness** - sharing capacity equally among flows of the same class.
- **Quality of service** - different treatment for voice, video, data (priorities, reserved bandwidth).
- **Reservations** - admission control and policing of the reserved rate (as in ATM, IntServ).
- **Traffic shaping** - *leaky bucket* gives a constant output rate; *token bucket* allows bursts up to bucket size B while keeping average rate R.

<div class="pb"></div>

## CNM - Assignment II (Long Answers)

### A-II Q1. Explain TCP flow control and TCP congestion control in detail. Discuss the different techniques used in TCP congestion control. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (A)</b> for flow control, then add the congestion-control section below.</div>

**TCP congestion control** - the sender keeps a **congestion window (cwnd)** and a **slow-start threshold (ssthresh)**; it may have at most **min(cwnd, rwnd)** unacknowledged bytes. Congestion is detected *implicitly* by timeouts and duplicate ACKs.

1. **Slow start:** start with cwnd = 1 MSS (initial window may be up to ~10 MSS today); for every ACK, cwnd += 1 MSS → cwnd **doubles every RTT** (exponential growth) until cwnd ≥ ssthresh.
2. **Congestion avoidance:** cwnd += MSS × MSS / cwnd per ACK → about **+1 MSS per RTT** (linear, additive increase).
3. **Timeout (severe congestion):** ssthresh = max(FlightSize/2, 2 MSS); cwnd = 1 MSS; slow start again; RTO backed off.
4. **Fast retransmit:** on **3 duplicate ACKs**, resend the missing segment at once without waiting for RTO.
5. **Fast recovery (TCP Reno):** ssthresh = FlightSize/2; cwnd = ssthresh + 3 MSS; each further dup ACK adds 1 MSS; when new data is ACKed, cwnd = ssthresh and continue in congestion avoidance (no slow start) - **multiplicative decrease**.

<pre>
 cwnd ^          timeout                3 dup ACKs
      |            x                       x
   16 |          /|                    _/|
      |         / |                  _/  |  _/
    8 |  ------/--|--- ssthresh ---_/----|_/      <- linear (AIMD)
      |       /   |  /           /
      |  ___ /    | /  slow start
    1 |_/         |/
      +---------------------------------------> RTT rounds
</pre>

**Other techniques:** *window management* - dynamic window sizing on congestion; *RTT variance estimation* (Jacobson) and *exponential RTO backoff*, *Karn's algorithm* (CAT-II Q5 B); **Selective ACK (SACK)** to resend only lost blocks; **ECN** - routers mark packets instead of dropping; newer variants **NewReno, CUBIC** (window grows as a cubic function of time since last loss) and **BBR** (model-based: bottleneck bandwidth and RTT).

### A-II Q2. Explain TCP retransmission and timer management. Describe exponential RTO backoff and Karn's algorithm with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (B)</b>. Add this worked RTO calculation.</div>

**Worked example (Jacobson, g = 1/8, h = 1/4):** SRTT = 100 ms, DEV = 10 ms. New sample RTT = 140 ms.
Err = 140 − 100 = 40; SRTT = 100 + 40/8 = **105 ms**; DEV = 10 + (40 − 10)/4 = **17.5 ms**; RTO = 105 + 4 × 17.5 = **175 ms**.
If this segment times out: RTO = 350 ms; again → 700 ms (exponential backoff); retransmission samples are ignored (Karn).

**Retransmission policies:** *first-only* (one timer for the front of the queue), *batch* (resend all outstanding data on timeout), *individual* (one timer per segment). **Accept policies:** in-order only or in-window. **Acknowledge policies:** immediate or cumulative/delayed ACK.

### A-II Q3. Discuss traffic and congestion control in ATM networks. Explain the requirements, attributes, Traffic Management Framework and traffic control mechanisms. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (A)</b> (requirements and attributes) followed by <b>CAT-II Q8 (A)</b> (framework, traffic control functions, GFR).</div>

### A-II Q4. Explain ABR traffic management in ATM. Discuss ABR rate control, RM cell formats and ABR capacity allocation. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (B)</b> in full.</div>

### A-II Q5. Explain Integrated Services Architecture, its approach and components. Compare Integrated Services and Differentiated Services. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> and <b>Q7 (B)</b>, then the DiffServ part of <b>CAT-II Q9 (B)</b>, and finish with this comparison.</div>

| Basis | Integrated Services (IntServ) | Differentiated Services (DiffServ) |
|---|---|---|
| Granularity | Per individual flow | Per class (aggregate) |
| Signalling | RSVP, end to end | None; SLA set up in advance |
| State in routers | Per-flow state in every router | Only at edge; core stateless |
| Scalability | Poor for the Internet core | Very good |
| QoS | Hard (guaranteed) or controlled-load | Relative/statistical (EF, AF classes) |
| Header field | Flow identified by 5-tuple | 6-bit DSCP |
| Admission control | Per flow | At domain boundary via profiles |
| Typical use | Small/enterprise networks | ISP backbones |

<div class="pb"></div>

## CNM - Assignment III (Long Answers)

### A-III Q1. Explain Random Early Detection (RED) and Differentiated Services in QoS. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (B)</b> in full.</div>

### A-III Q2. What is RSVP? Explain its goals, characteristics and data flow with a neat diagram. <span class="m a">Assignment</span>

**RSVP (Resource ReSerVation Protocol, RFC 2205)** is the signalling protocol of IntServ. It lets receivers reserve resources (bandwidth, buffers) along the path of a unicast or multicast data flow. RSVP is not a routing protocol; it uses the paths chosen by routing.

**Goals**

1. Let heterogeneous receivers make reservations suited to their own needs.
2. Deal gracefully with changes in multicast group membership.
3. Specify resource needs so that aggregate reservations for a group reflect what is actually needed.
4. Let receivers select one source among several.
5. Deal gracefully with route changes (re-establish reservations automatically).
6. Control protocol overhead.
7. Be independent of the routing protocol.

**Characteristics**

- **Unicast and multicast** support.
- **Simplex** - reservations are for one direction; two-way needs two reservations.
- **Receiver-initiated** - the receiver knows what it needs and asks for it.
- **Soft state** - reservation state at routers expires unless refreshed periodically, so failures and route changes are handled automatically.
- **Different reservation styles** - Wildcard-Filter (WF), Fixed-Filter (FF), Shared-Explicit (SE).
- **Transparent operation through non-RSVP routers.**
- **Supports IPv4 and IPv6.**

**Data flow concepts:** **Session** - a data flow identified by destination IP address, protocol and destination port. **Flow descriptor** = **flowspec** (desired QoS: *service class*, *Rspec* - requested QoS, *Tspec* - traffic description) + **filter spec** (which packets of the session get the reservation, e.g., by source address/port).

<pre>
          PATH (sender Tspec, previous hop)  ---->
   Sender S ------ R1 ------ R2 ------ R3 ------ Receiver
            <---- RESV (flowspec + filter spec) --------
   Each router: classifier puts packets of the flow into
   the reserved queue; packet scheduler gives it the QoS.
</pre>

**Treatment of packets in a router:** the *classifier* checks each packet against the filter specs; packets of a reserved flow go to the queue given by the flowspec; the *packet scheduler* sends them with the reserved rate; other packets get best effort.

### A-III Q3. Explain the operations of RSVP and its protocol mechanisms. <span class="m a">Assignment</span>

**RSVP operation (multicast example):** several senders send to a multicast group; receivers join the group (IGMP). Senders send **Path** messages along the multicast tree; each router stores the **previous hop** so that the reverse path is known. Receivers send **Resv** messages upstream hop by hop along the reverse path; at merge points reservations are **merged** (the larger request is kept), so a link carries one reservation for downstream receivers.

**Reservation styles**

| Style | Sender selection | Reservation | Use |
|---|---|---|---|
| **Wildcard-Filter (WF)** | All senders | One shared reservation | Audio conference - few speak at once |
| **Fixed-Filter (FF)** | Explicit list | Distinct reservation per sender | Video from each source |
| **Shared-Explicit (SE)** | Explicit list | One shared reservation | Selected speakers share bandwidth |

**Protocol mechanisms - message types**

- **Path** - sent by sender downstream; carries sender Tspec, sender template, previous-hop address; installs path state.
- **Resv** - sent by receiver upstream; carries flowspec + filter spec and reservation style; installs reservation state.
- **PathTear / ResvTear** - remove path or reservation state immediately (instead of waiting for time-out).
- **PathErr / ResvErr** - report errors (e.g., admission control failure) to the sender or receiver.
- **ResvConf** - optional confirmation of a reservation to the receiver.

**Soft state & refresh:** routers delete state if no refresh is received within a cleanup timeout (a few refresh periods); periodic Path and Resv messages keep it alive and follow route changes automatically.

**Admission and policy control:** at every hop, admission control checks resources; policy control checks the user's permission. If either fails, ResvErr is returned.

<pre>
  S1 --Path-->  R1 --Path-->  R2 --Path--> Rcv1
                  \                <--Resv--
                   \--Path--> R3 --Path--> Rcv2
     <--Resv(merged)--         <--Resv--
</pre>

### A-III Q4. Explain Multiprotocol Label Switching (MPLS), its operations, label stacking and protocol details. <span class="m a">Assignment</span>

**MPLS** forwards packets using short fixed-length **labels** instead of longest-prefix IP lookup at every hop. It is "multiprotocol" because it can carry IP, Ethernet, ATM, Frame Relay and others.

**Benefits:** fast forwarding, **traffic engineering** (explicit paths), **QoS** support, **VPNs** (layer-2 and layer-3), and connection-oriented control over an IP network.

**Elements**

- **LSR** (Label Switching Router) - core router that switches on labels.
- **LER** (Label Edge Router) - ingress/egress router at the domain edge.
- **FEC** (Forwarding Equivalence Class) - set of packets forwarded the same way (e.g., same destination prefix + QoS class).
- **LSP** (Label Switched Path) - path through the MPLS domain for an FEC.
- **LIB/LFIB** - table: incoming label → outgoing label, next hop.

**Operation**

1. **Label distribution:** routing protocol (OSPF/IS-IS) builds routes; **LDP** (Label Distribution Protocol) or **RSVP-TE** assigns labels hop by hop, establishing LSPs.
2. **Ingress LER:** classifies the packet into an FEC, **pushes** a label and forwards.
3. **Core LSRs:** look up the incoming label, **swap** it for the outgoing label, decrement TTL, forward - no IP lookup.
4. **Egress LER** (or the penultimate router with *penultimate hop popping*): **pops** the label and forwards the packet normally.

<pre>
  IP pkt --> [Ingress LER] --L=17--> [LSR] --L=42--> [LSR] --L=9--> [Egress LER] --> IP pkt
              push 17               swap 17->42     swap 42->9        pop
</pre>

**Label format (32-bit shim header, between layer-2 and IP headers):**

| Label (20 bits) | TC / Exp (3 bits) | S (1 bit) | TTL (8 bits) |
|---|---|---|---|
| The label value | Traffic class for QoS | Bottom of stack = 1 | Time to live, copied from IP |

**Label stacking:** a packet may carry several labels (a stack); only the **top label** is used for forwarding. Uses: tunnelling one LSP inside another (traffic-engineering tunnel across the core), **VPNs** (outer label = route to the PE router, inner label = customer VPN), fast reroute. S = 1 marks the bottom label.

**Protocol details:** labels are local to a link; **downstream label assignment** (the downstream LSR chooses the label); *independent* or *ordered* LSP control; *unsolicited* or *on-demand* distribution; *liberal* or *conservative* label retention; LDP messages: Discovery (Hello), Session (Initialization, KeepAlive), Advertisement (Label Mapping, Label Request, Label Withdraw, Label Release), Notification. **TTL handling:** ingress copies IP TTL into label TTL; each LSR decrements it; egress copies it back.

### A-III Q5. Explain the RTP protocol architecture, data transfer protocol and RTCP with a neat diagram. <span class="m a">Assignment</span>

**RTP (Real-time Transport Protocol, RFC 3550)** supports real-time traffic (audio, video, conferencing). TCP is unsuitable (retransmission delay, no timing information, point-to-point only); UDP lacks timing and sequencing. RTP adds these over UDP.

**Architecture concepts**

- **Application-level framing** - the application, not the transport, decides how to recover from loss, so RTP carries just what applications need.
- **Integrated layer processing** - functions of several layers are done together for efficiency.
- **Session** - set of participants; each uses a pair of ports: RTP (even) and RTCP (odd).
- **Relays:** **mixer** (combines streams, e.g., several voices into one; lists original sources as CSRCs) and **translator** (changes encoding or passes through a firewall without mixing).

<pre>
 +---------------------------------------------------+
 |      Real-time application (audio / video)        |
 +-------------------------+-------------------------+
 |  RTP (data transfer)    |  RTCP (control, QoS     |
 |  seq no, timestamp,SSRC |  feedback, SR/RR/SDES)  |
 +-------------------------+-------------------------+
 |  UDP (even port)        |  UDP (odd port)         |
 +---------------------------------------------------+
 |                     IP                            |
 +---------------------------------------------------+
</pre>

**RTP data transfer protocol - fixed header (12 bytes):**

| Field | Bits | Use |
|---|---|---|
| Version (V) | 2 | = 2 |
| Padding (P) | 1 | Padding bytes at end |
| Extension (X) | 1 | Header extension present |
| CSRC count (CC) | 4 | Number of contributing sources |
| Marker (M) | 1 | Application-defined (e.g., start of talk-spurt, end of video frame) |
| Payload type | 7 | Encoding (e.g., PCMU, H.264) |
| Sequence number | 16 | Detect loss and reorder |
| Timestamp | 32 | Sampling instant - playout timing and jitter calculation |
| SSRC | 32 | Synchronisation source identifier (random) |
| CSRC list | 0–15 × 32 | Contributing sources (added by mixer) |

**RTCP (RTP Control Protocol) functions:** (1) **QoS and congestion feedback** - loss, jitter, delay reports; (2) **identification** - canonical name of each source; (3) **session size estimation and scaling** - RTCP traffic is limited to 5% of session bandwidth; (4) **session control** - e.g., leaving the session.

**RTCP packet types**

- **SR (Sender Report)** - NTP timestamp, RTP timestamp (for lip-sync), packets and bytes sent, plus reception reports.
- **RR (Receiver Report)** - per source: fraction lost, cumulative packets lost, highest sequence number received, **interarrival jitter**, last SR timestamp (LSR), delay since last SR (DLSR) → sender can compute RTT.
- **SDES (Source Description)** - CNAME, name, e-mail, phone, location.
- **BYE** - leaving the session.
- **APP** - application-specific functions.
