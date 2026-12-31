@unit HIGH SPEED NETWORKS
@topic Network hardware and network software | e:Q1
**Network hardware** is classified two ways.

*By transmission technology:*

- **Broadcast links**: one shared channel; every machine receives every packet and checks the address field (Ethernet hub, Wi-Fi, satellite). Supports broadcasting and multicasting.
- **Point-to-point links**: connect individual pairs of machines; a packet may pass through intermediate routers (WAN links, fibre). Finding a good route matters.

*By scale:*

| Type | Range | Examples |
|---|---|---|
| PAN | about 1 m | Bluetooth headset, smartwatch |
| LAN | room to campus | Ethernet, Wi-Fi |
| MAN | city | cable TV networks, WiMAX, metro Ethernet |
| WAN | country/continent | ISP backbones, leased lines, MPLS networks |
| Internetwork | global | the Internet (networks joined by routers) |

**Network software** is organised as a **stack of layers (protocol hierarchy)** to reduce design complexity.

- Each layer offers **services** to the layer above and hides how they are implemented.
- Layer n on one machine talks to layer n on another using a **protocol** (rules for format and meaning of messages); the two are **peers**.
- Between adjacent layers there is an **interface** defining which primitives (operations) are available.
- A set of layers and protocols is a **network architecture**; the list of protocols in use is the **protocol stack**.

**Design issues for the layers.** Addressing, error control, flow control, multiplexing (sharing a connection), routing, security, scalability, and quality of service.

**Connection-oriented versus connectionless service.**

| Connection-oriented | Connectionless |
|---|---|
| set up, use, release (like a phone call) | each message routed independently (like post) |
| order preserved | order may change |
| examples: TCP, ATM virtual circuits | examples: IP, UDP, Ethernet |

**Service primitives** for a connection-oriented service: LISTEN, CONNECT, ACCEPT, RECEIVE, SEND, DISCONNECT.

**Exam tip.** Draw the layered model with peer protocols and interfaces, and give the classification table.

@topic OSI and TCP/IP reference models | c1:Q8 (A); a1:A-I Q1; e:Q11 (A); e2:Q1; e2:Q11 (A)
**OSI reference model** (ISO, 7 layers), from bottom to top:

| Layer | Job | Data unit / examples |
|---|---|---|
| 1 Physical | send raw bits over the medium: voltages, timing, connectors | bits; RS-232, fibre, cables |
| 2 Data link | framing, error detection, flow control, medium access | frames; HDLC, Ethernet MAC, PPP |
| 3 Network | routing packets between networks, logical addressing, congestion control | packets; IP, X.25 |
| 4 Transport | end-to-end delivery, segmentation, reliability, flow control | segments; TCP, UDP |
| 5 Session | dialogue control, synchronisation, checkpoints | RPC sessions |
| 6 Presentation | syntax and semantics: encoding, compression, encryption | ASN.1, TLS formats |
| 7 Application | services to users | HTTP, FTP, SMTP |

Mnemonic (top down): "All People Seem To Need Data Processing."

**TCP/IP reference model** (4 layers, built from working protocols):

| TCP/IP layer | Corresponds to OSI | Protocols |
|---|---|---|
| Application | 5, 6, 7 | HTTP, DNS, SMTP, FTP, SSH |
| Transport | 4 | TCP (reliable, connection-oriented), UDP (unreliable, connectionless) |
| Internet | 3 | IP, ICMP, routing protocols |
| Link (host-to-network) | 1, 2 | Ethernet, Wi-Fi, PPP |

**Encapsulation.** Each layer adds its header (and the link layer a trailer) as data goes down; the receiver removes them going up.

**Comparison.**

| OSI | TCP/IP |
|---|---|
| model first, protocols later | protocols first, model described afterwards |
| 7 layers | 4 layers |
| clear distinction of service, interface and protocol | distinction blurred |
| network layer supports both connection-oriented and connectionless | internet layer connectionless only; transport offers both |
| widely used for teaching | used by the real Internet |

**Critique.** OSI: bad timing, too complex, some layers nearly empty (session, presentation) while data link and network are overloaded. TCP/IP: the link layer is not really a layer; the model cannot describe other stacks.

**Diagram.**

*OSI layers mapped to TCP/IP layers*

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="0" cellpadding="7">
<tr><td bgcolor="#2b6cb0"><font color="white"><b>OSI model</b></font></td><td bgcolor="#2c7a7b"><font color="white"><b>TCP/IP model</b></font></td></tr>
<tr><td bgcolor="#e8f4fd">7 Application</td><td rowspan="3" bgcolor="#e6fffa">Application<br/>(HTTP, FTP, SMTP, DNS)</td></tr>
<tr><td bgcolor="#e8f4fd">6 Presentation</td></tr>
<tr><td bgcolor="#e8f4fd">5 Session</td></tr>
<tr><td bgcolor="#e8f4fd">4 Transport</td><td bgcolor="#e6fffa">Transport (TCP, UDP)</td></tr>
<tr><td bgcolor="#e8f4fd">3 Network</td><td bgcolor="#e6fffa">Internet (IP, ICMP)</td></tr>
<tr><td bgcolor="#e8f4fd">2 Data link</td><td rowspan="2" bgcolor="#e6fffa">Network access<br/>(Ethernet, Wi-Fi)</td></tr>
<tr><td bgcolor="#e8f4fd">1 Physical</td></tr></table>>];
```

**Exam tip.** Draw both stacks side by side with layer correspondences, give each OSI layer's function in one line, and add the comparison table.

@topic Frame Relay networks | c1:Q2; a1:A-I Q2; e:Q6 (A); e2:Q6 (B)
**What it is.** A WAN packet-switching technology designed for reliable digital links (fibre), replacing X.25. Because modern links rarely corrupt data, Frame Relay **removes hop-by-hop error and flow control**, leaving them to the end systems. This makes switching much faster (originally up to 2 Mbps, later 45 Mbps).

**X.25 versus Frame Relay.**

| X.25 | Frame Relay |
|---|---|
| error control and flow control at every hop | only error detection; bad frames are discarded |
| three layers (physical, link, packet) | two layers; multiplexing at layer 2 |
| in-band call control | call control on a separate logical connection (DLCI 0) |
| suited to noisy analogue links | suited to clean digital links |

**Protocol architecture.**

- **Control plane**: sets up and releases logical connections (Q.933 signalling on DLCI 0).
- **User plane**: LAPF core functions: frame delimiting with flags, transparency (bit stuffing), multiplexing by DLCI, error detection (CRC; corrupted frames discarded), congestion signalling.

**Frame format (LAPF core).** Flag | Address (2–4 octets) | Information | FCS | Flag.
The address field contains:

- **DLCI** (data link connection identifier, 10 bits in the default format): identifies the virtual circuit; has only local meaning on each link.
- **C/R**: command/response.
- **FECN / BECN**: forward and backward explicit congestion notification bits.
- **DE**: discard eligibility; frames with DE = 1 are dropped first under congestion.
- **EA**: address extension bits.

**Logical connections.** Permanent virtual circuits (PVCs) set up by the provider, and switched virtual circuits (SVCs) set up on demand. Many virtual circuits share one physical access line.

**Committed information rate (CIR).** The rate the network agrees to carry. Traffic above CIR (up to the access rate) is marked DE = 1 and may be discarded if the network is congested.

**Diagram.**

*Frame relay call control*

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

**Exam tip.** Give the motivation (remove X.25 overhead), the comparison table, the frame format with each address bit's role, and the DLCI/CIR concepts.

@topic ATM: protocol architecture, logical connections, cell | c1:Q1; c1:Q5 (A); c1:Q5 (B); c1:Q6 (A); e2:Q11 (B)
**Asynchronous Transfer Mode (ATM)** is a connection-oriented, cell-switching technology designed for B-ISDN to carry voice, video and data together with guaranteed quality of service. All data is sent in small **fixed-size cells of 53 bytes** (5-byte header + 48-byte payload). Fixed small cells allow fast hardware switching and low, predictable delay (good for voice).

**Protocol architecture** (three planes and three main layers):

- **Physical layer**: transmission medium and encoding (SONET/SDH at 155.52 Mbps and 622.08 Mbps).
- **ATM layer**: cell transmission, multiplexing and switching using VPI/VCI; common to all services.
- **ATM adaptation layer (AAL)**: maps higher-layer data into 48-byte payloads and back (segmentation and reassembly).
- **Planes**: **user plane** (user data transfer, flow and error control), **control plane** (call and connection control), **management plane** (plane management for the whole system and layer management for resources and parameters).

**Logical connections.**

- **Virtual channel connection (VCC)**: the basic end-to-end connection, identified by a VCI on each link. Used user-to-user, user-to-network or network-to-network.
- **Virtual path connection (VPC)**: a bundle of VCCs with the same end points, identified by a VPI. Switches can route a whole path on the VPI alone.
- Benefits of paths: simpler network architecture, better performance and reliability (fewer, aggregated entities), less processing and short connection set-up time (adding a channel to an existing path needs little work), and enhanced network services.
- VCC characteristics: quality of service, switched and semi-permanent connections, cell sequence integrity, traffic parameter negotiation and usage monitoring.

**ATM cell format.**

| Field | Bits (UNI) | Bits (NNI) | Purpose |
|---|---|---|---|
| GFC (generic flow control) | 4 | – | local flow control at the user–network interface |
| VPI | 8 | 12 | virtual path identifier |
| VCI | 16 | 16 | virtual channel identifier |
| PT (payload type) | 3 | 3 | user data or management/OAM; carries the congestion indication (EFCI) bit and the AAL5 end-of-message bit |
| CLP (cell loss priority) | 1 | 1 | 1 = may be discarded first under congestion |
| HEC (header error control) | 8 | 8 | CRC over the header; corrects single-bit errors, detects multi-bit errors |

The NNI header has no GFC field, so its VPI is 12 bits.

**HEC operation.** The receiver works in *correction mode*: a single-bit error is corrected and it moves to *detection mode*; in detection mode any errored cell is discarded until a good cell returns it to correction mode. This handles both random and burst errors.

**Diagrams.**

```stack
# ATM protocol architecture (B-ISDN reference model)
Management plane (plane management + layer management)
Control plane: higher layers (signalling) | User plane: higher layers (user data)
ATM Adaptation Layer (AAL): CS + SAR
ATM layer: cell header, VPI/VCI switching
Physical layer: TC + PMD
```

```stack
# ATM cell header (5 bytes) - UNI
GFC (4) | VPI (4)
VPI (4) | VCI (4)
VCI (8)
VCI (4) | PT (3) | CLP (1)
HEC (8)
```

```stack
# ATM cell header (5 bytes) - NNI
VPI (8)
VPI (4) | VCI (4)
VCI (8)
VCI (4) | PT (3) | CLP (1)
HEC (8)
```

*Virtual channels grouped in virtual paths*

```dot
rankdir=LR; node[fillcolor="#ffffff"];
subgraph cluster_link{label="Physical transmission path";style="rounded";color="#2b6cb0";
 subgraph cluster_v1{label="VPC 1";style="rounded,filled";fillcolor="#e8f4fd"; a[label="VCC a"];b[label="VCC b"];c[label="VCC c"]}
 subgraph cluster_v2{label="VPC 2";style="rounded,filled";fillcolor="#e6fffa"; d[label="VCC d"];e[label="VCC e"]}
}
```

**Exam tip.** Draw the 3-plane architecture, define VCC and VPC with their advantages, and draw the cell header for UNI and NNI with each field's role.

@topic ATM service categories and AAL | c1:Q8 (B); e:Q6 (B)
**ATM service categories** (ATM Forum), each with traffic and QoS parameters:

| Category | Traffic | Typical use | Guarantees |
|---|---|---|---|
| **CBR** (constant bit rate) | fixed rate, Peak Cell Rate (PCR) | uncompressed voice and video, circuit emulation | low delay, low jitter, low loss |
| **rt-VBR** (real-time variable bit rate) | bursty; PCR, Sustainable Cell Rate (SCR), Maximum Burst Size (MBS) | compressed interactive video, voice with silence suppression | tight delay and jitter |
| **nrt-VBR** (non-real-time VBR) | bursty | airline reservations, banking transactions, multimedia e-mail | low loss, no delay bound |
| **UBR** (unspecified bit rate) | uses leftover capacity | file transfer, e-mail, web (best effort) | none |
| **ABR** (available bit rate) | minimum cell rate (MCR) guaranteed, more when available; rate controlled by feedback | LAN interconnection, critical data | low loss if the source follows feedback |
| **GFR** (guaranteed frame rate) | minimum rate at the frame level | IP traffic over ATM | minimum throughput for whole frames |

**ATM adaptation layer (AAL).** Converts higher-layer data to and from 48-byte cell payloads. Two sublayers:

- **CS (convergence sublayer)**: service-specific functions, such as timing recovery and handling lost cells.
- **SAR (segmentation and reassembly)**: splits data into 48-byte pieces and rebuilds it.

AAL types:

| AAL | Service class | Features |
|---|---|---|
| AAL1 | class A: CBR, connection-oriented, timing needed (voice) | sequence numbers, timing recovery; 47-byte payload per cell |
| AAL2 | class B: VBR with timing (compressed audio/video) | multiplexes short packets from several low-rate sources into cells |
| AAL3/4 | classes C and D: data, connection-oriented or connectionless | multiplexing ID, length checks; 44-byte payload per cell, heavy overhead |
| AAL5 | data (IP over ATM, signalling) | simple and efficient: full 48 bytes per cell, CRC-32 and length in the trailer, end-of-message marked by the PT bit |

**Diagram.**

```stack
# AAL5 CPCS-PDU (split into 48-byte cell payloads)
User data (0–65535 bytes){4} | PAD (0–47) | UU (1) | CPI (1) | Length (2) | CRC-32 (4)
```

**Exam tip.** Give the category table with parameters (PCR, SCR, MBS, MCR), explain CS and SAR, and compare the AAL types, noting why AAL5 is most widely used.

@topic High-speed LANs: Fast Ethernet, Gigabit Ethernet, Fibre Channel | c1:Q6 (B); c1:Q9 (A); a1:A-I Q3; e2:Q6 (A)
**Classic Ethernet (IEEE 802.3).** 10 Mbps, bus or star with hubs, **CSMA/CD** medium access: listen before sending; if the medium is idle, transmit; if a collision is detected, stop, send a jam signal, and retry after a random **binary exponential backoff**. Minimum frame 64 bytes so a collision is detected before transmission ends.

**Fast Ethernet (100BASE-T, IEEE 802.3u, 100 Mbps).**

- Same frame format and MAC (CSMA/CD) as classic Ethernet, so it is easy to upgrade; the bit time is 10 times shorter, so the maximum collision-domain span shrinks (about 200 m with hubs).
- Physical options: **100BASE-TX** (two pairs of Cat 5 UTP, 4B/5B encoding with MLT-3), **100BASE-FX** (two optical fibres), **100BASE-T4** (four pairs of Cat 3 UTP).
- Supports **full-duplex** operation with switches (no collisions, so CSMA/CD is not used) and **auto-negotiation** of speed and duplex.

**Gigabit Ethernet (IEEE 802.3z/ab, 1 Gbps).**

- Keeps the Ethernet frame format; in half-duplex it needs **carrier extension** (slot time extended to 512 bytes) and **frame bursting** (send several short frames in one burst) to keep collision detection workable. In practice it is almost always full-duplex on switches.
- Physical options: **1000BASE-SX** (short-wavelength laser, multimode fibre, up to about 550 m), **1000BASE-LX** (long-wavelength, single-mode fibre, up to about 5 km), **1000BASE-CX** (shielded copper, 25 m), **1000BASE-T** (four pairs of Cat 5 UTP, 100 m). 8B/10B encoding for the fibre versions.
- Later: 10 Gigabit Ethernet (802.3ae, full-duplex only, no CSMA/CD), then 40/100 GbE.

**Fibre Channel.** A high-speed interface designed for both I/O channels (like SCSI) and networking, used mainly in **storage area networks (SANs)**.

- Speeds from 100 MBps (1 Gbps) up to 128 Gbps and beyond.
- **Five layers**: FC-0 physical media; FC-1 transmission protocol (8B/10B coding); FC-2 framing protocol (frames, flow control, classes of service); FC-3 common services (striping, multicast); FC-4 mapping of upper protocols (SCSI, IP).
- **Topologies**: point-to-point, **arbitrated loop** (up to 126 devices share a loop), and **switched fabric** (a network of switches, scalable).
- **Classes of service**: class 1 dedicated connection; class 2 acknowledged connectionless; class 3 unacknowledged connectionless (most common in SANs).

**Diagram.**

```stack
# Fibre Channel layers
FC-4: Upper-protocol mapping (SCSI, IP)
FC-3: Common services (striping, multicast, hunt groups)
FC-2: Framing, flow control, classes of service
FC-1: Encoding / decoding (8B/10B)
FC-0: Physical media and interfaces
```

**Exam tip.** Compare 10, 100 and 1000 Mbps Ethernet in a table (media, distances, encoding, MAC changes), and describe Fibre Channel's layers and topologies.

@topic Wireless LANs | c1:Q9 (A); e:Q11 (B); e2:Q2
**IEEE 802.11 (Wi-Fi)** standards:

| Standard | Band | Maximum rate |
|---|---|---|
| 802.11b | 2.4 GHz | 11 Mbps |
| 802.11a | 5 GHz | 54 Mbps (OFDM) |
| 802.11g | 2.4 GHz | 54 Mbps |
| 802.11n (Wi-Fi 4) | 2.4 / 5 GHz | 600 Mbps (MIMO) |
| 802.11ac (Wi-Fi 5) | 5 GHz | several Gbps |
| 802.11ax (Wi-Fi 6/6E) | 2.4 / 5 / 6 GHz | about 9.6 Gbps, OFDMA |

**Architecture.**

- **Station (STA)**: a wireless device.
- **Access point (AP)**: connects stations to the wired network.
- **BSS (basic service set)**: an AP and its stations; an **IBSS** (ad hoc network) has no AP.
- **ESS (extended service set)**: several BSSs joined by a distribution system, so a station can roam between APs.

**MAC: CSMA/CA (collision avoidance).** Collisions cannot be detected reliably by a radio that is transmitting, and of the **hidden terminal problem** (A and C both reach B but not each other), so 802.11 avoids collisions instead:

1. Sense the medium; if it is idle for a **DIFS** interval, transmit; otherwise wait a random **backoff** (counted down only while the medium is idle).
2. The receiver replies with an **ACK** after a short **SIFS** interval; no ACK means retransmit with a larger backoff window.
3. Optional **RTS/CTS** handshake: the sender sends Request To Send; the receiver replies Clear To Send; every station that hears either sets its **NAV** (network allocation vector) and stays quiet. This solves the hidden terminal problem.

**Interframe spaces** give priorities: SIFS (ACK, CTS) < PIFS (point coordination) < DIFS (ordinary data).

**Coordination functions.** **DCF** (distributed, CSMA/CA, used everywhere) and **PCF** (optional polling by the AP for time-bounded traffic).

**Security.** WEP (broken) → WPA → **WPA2** (AES-CCMP) → **WPA3** (SAE handshake).

**Diagram.**

*IEEE 802.11 architecture*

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

**Exam tip.** Draw BSS/ESS, explain why CSMA/CD cannot be used, then CSMA/CA with RTS/CTS and the hidden terminal problem, and give a short standards table.

@unit CONGESTION AND TRAFFIC MANAGEMENT
@topic Queuing analysis and queuing models | c1:Q4; c1:Q7 (B); a1:A-I Q4; e:Q7 (B); e2:Q7 (A); e2:Q12 (B)
**Why queuing analysis.** Routers, switches and servers hold arriving packets in buffers while they wait to be sent. Queuing theory predicts delay, buffer occupancy and loss from the arrival and service patterns, so networks can be designed without building them first.

**Elements of a queuing system.**

- Arrival process: average rate λ (items per second), often **Poisson** (independent, random arrivals).
- Service time: average Tₛ = 1/μ; often **exponential**.
- Number of servers N; queue capacity (infinite or finite); population (infinite or finite); discipline (FIFO, priority, round robin).

**Kendall notation A/B/C/K/N/D**, usually shortened to A/B/C:

- A = arrival distribution, B = service distribution: **M** (Markovian/exponential), **D** (deterministic), **G** (general).
- C = number of servers. Examples: **M/M/1**, M/D/1, M/G/1, M/M/N.

**Key parameters.**

| Symbol | Meaning |
|---|---|
| λ | arrival rate |
| Tₛ | mean service time |
| ρ = λTₛ | utilisation (fraction of time the server is busy); must be < 1 for a stable queue |
| w, T_w | mean number waiting, mean waiting time |
| r, T_r | mean number in system, mean residence time (waiting + service) |

**Little's law** (holds for any stable system): **r = λT_r** and **w = λT_w**. Example: if 100 packets/s arrive and each spends 20 ms in a router, the router holds on average 100 × 0.02 = 2 packets.

**Assumptions for the basic models.** Steady state, infinite population, infinite queue, FIFO, and independent arrival and service times.

**Networks of queues.** A packet passes through several queues (routers). Jackson's theorem: if arrivals are Poisson and service exponential, each queue behaves independently like M/M/1 with its own total arrival rate, so delays can simply be added along the path.

**Diagram.**

*Queuing system*

```dot
rankdir=LR; a[label="Arrivals (λ)",shape=plaintext,style=""]; q[label="Queue\n(waiting time Tw)",shape=box3d,fillcolor="#fffbea",color="#b7791f"]; s[label="Server\n(service time Ts)",shape=circle]; o[label="Departures",shape=plaintext,style=""];
a->q->s->o; note[label="Residence time Tr = Tw + Ts",shape=note,fillcolor="#ffffff",color="#718096"];
```

**Exam tip.** Define the elements, Kendall notation, ρ and Little's law with a numeric example.

@topic Single-server queues | c1:Q7 (B); e:Q2; e:Q12 (A)
**M/M/1 queue** (Poisson arrivals, exponential service, one server, infinite buffer, FIFO). With ρ = λTₛ < 1:

| Quantity | Formula |
|---|---|
| Probability the system is empty | P₀ = 1 − ρ |
| Probability of n items in the system | Pₙ = (1 − ρ)ρⁿ |
| Mean number in system | r = ρ / (1 − ρ) |
| Mean number waiting | w = ρ² / (1 − ρ) |
| Mean residence time | T_r = Tₛ / (1 − ρ) |
| Mean waiting time | T_w = ρTₛ / (1 − ρ) |
| P(more than N items) | ρ^(N+1) |

**Worked example.** Packets arrive at 400 per second; the link sends a packet in 2 ms (Tₛ = 0.002 s).

- ρ = 400 × 0.002 = **0.8**.
- r = 0.8/0.2 = **4 packets** in the system on average.
- T_r = 0.002/0.2 = **10 ms**, of which waiting T_w = 8 ms.
- Buffer size so that overflow probability is below 0.1%: ρ^(N+1) < 0.001 → N + 1 > log 0.001 / log 0.8 ≈ 31, so about **31 buffers**.

**Effect of load.** Delay grows as 1/(1 − ρ): at ρ = 0.5 delay is 2Tₛ, at 0.8 it is 5Tₛ, at 0.9 it is 10Tₛ, at 0.95 it is 20Tₛ. This sharp rise near full load is why networks are kept below about 70–80% utilisation.

**M/D/1** (constant service time, typical for fixed-size ATM cells): waiting time is **half** that of M/M/1 at the same load: T_w = ρTₛ / (2(1 − ρ)).

**M/G/1** (general service): the Pollaczek–Khinchine formula gives T_w = λE[S²] / (2(1 − ρ)); more variable service times give longer queues.

**Diagram.**

*M/M/1 single-server queue*

```dot
rankdir=LR; a[label="Poisson arrivals (λ)",shape=plaintext,style=""]; q[label="Waiting line (FIFO)\nwaiting time Tw",shape=box3d,fillcolor="#fffbea",color="#b7791f"]; s[label="Single server\nrate μ, time Ts",shape=circle]; d[label="Departures",shape=plaintext,style=""];
a->q->s->d; n[label="Tr = Tw + Ts,  ρ = λ / μ",shape=note,fillcolor="#ffffff",color="#718096"];
```

**Exam tip.** Write the M/M/1 formulas, work a numeric example including a buffer-size calculation, and sketch delay against ρ.

@topic Effects of congestion | c1:Q3; c1:Q7 (A); a1:A-I Q5
**Congestion** occurs when the number of packets being sent into a network (or part of it) approaches or exceeds what it can handle. Queues at routers grow, delays rise, and buffers overflow so packets are dropped.

**What happens inside a node.** Each output link has a queue. If packets arrive faster than the link can send them, the queue grows. When buffers fill, the node must discard arriving packets, or refuse to accept more from upstream nodes (back-pressure), which spreads congestion backwards.

**Ideal versus real performance** (Stallings' curves of throughput and delay against offered load):

- **Ideal**: throughput rises linearly with load until it reaches the network capacity, then stays flat; delay stays low until capacity, then becomes very large.
- **Real (no control)**: as load increases, throughput first rises; beyond a point, packets are dropped and **retransmitted**, so capacity is wasted on duplicates. Throughput then *falls* while load still rises. In the worst case throughput collapses towards zero: **congestion collapse**.
- **With control**: throughput stays close to the ideal curve, though slightly below it because of control overhead; delay grows more gently.

**Specific harms.**

- Long queuing delays (bad for real-time traffic) and high jitter.
- Packet loss and retransmissions, which add more load (a positive feedback loop).
- Wasted upstream work: a packet that travels several hops and is dropped near its destination used capacity on every earlier hop.
- Timeouts at sources, duplicate packets, unfairness among flows.
- Deadlock in the worst case, when buffers in neighbouring nodes fill each other.

**Diagram.**

*Effect of load on throughput and delay*

```plot
x=np.linspace(0,10,200)
ax.plot(x,np.minimum(x,6),'--',label='Ideal')
ax.plot(x,6*(1-np.exp(-x/2.2))*np.where(x<6,1,1-0.02*(x-6)),label='Controlled')
ax.plot(x,np.where(x<5,x*0.95,4.75*np.exp(-(x-5)/2)),label='Uncontrolled')
ax.set_xlabel('Offered load');ax.set_ylabel('Throughput');ax.set_xticks([]);ax.set_yticks([]);ax.legend(frameon=False)
```

```plot
x=np.linspace(0,9.5,200)
ax.plot(x,1+0.2*x+0.5/(10-x),label='Controlled')
ax.plot(x[x<6.5],1+1/(6.6-x[x<6.5]),label='Uncontrolled')
ax.set_xlabel('Offered load');ax.set_ylabel('Delay');ax.set_xticks([]);ax.set_yticks([]);ax.set_ylim(0,8);ax.legend(frameon=False)
```

**Exam tip.** Draw the three throughput-versus-load curves (ideal, controlled, uncontrolled) and the matching delay curves, and explain why throughput falls under heavy load.

@topic Congestion control and traffic management | c1:Q9 (B); e:Q7 (A); e:Q8 (B); e2:Q3; e2:Q7 (B)
**Congestion control** keeps the load below the level where performance falls sharply. **Traffic management** is the broader set of policies that decide how network resources are shared (fairness, quality of service, reservations).

**Congestion control mechanisms** (Stallings):

1. **Back-pressure**: a congested node stops accepting packets from its neighbours (hop-by-hop flow control), which slow down in turn, pushing the restriction back to the sources. Works on connection-oriented networks (X.25); less useful with IP.
2. **Choke packet**: a congested node sends a control packet directly to the source telling it to reduce its rate. Example: ICMP Source Quench (now obsolete).
3. **Implicit congestion signalling**: the source infers congestion from rising delay or lost packets and slows down itself. **TCP uses this.**
4. **Explicit congestion signalling**: the network marks packets to tell end systems about congestion.
   - **Backward** (toward the source, e.g. Frame Relay BECN) or **forward** (toward the destination, which tells the source, e.g. FECN, ATM EFCI, IP/TCP ECN).
   - **Binary** (a single bit), **credit-based** (the source may send a given amount), or **rate-based** (an explicit rate, e.g. ATM ABR).

**Traffic management concerns.**

- **Fairness**: flows with similar demands should get similar service; avoid "last in, first discarded" punishing particular flows.
- **Quality of service**: treat traffic types differently (voice needs low delay, file transfer needs throughput).
- **Reservations**: admission control, where a flow states its traffic (e.g. by a token bucket) and the network accepts it only if it can meet the request; then **policing** checks that the flow stays within its contract.

**Open-loop versus closed-loop.** Open loop prevents congestion by good design (admission control, traffic shaping, scheduling); closed loop detects congestion and reacts (feedback, choke packets).

**Diagrams.**

*Back-pressure: the stop signal travels hop by hop to the source*

```dot
rankdir=LR; s[label="Source"];a[label="Node A"];b[label="Node B"];c[label="Node C\n(congested)",fillcolor="#fff5f5",color="#c53030"];d[label="Destination"];
s->a->b->c->d; c->b[label="stop (t1)",color="#c53030",fontcolor="#c53030"]; b->a[label="stop (t2)",color="#c53030",fontcolor="#c53030"]; a->s[label="stop (t3)",color="#c53030",fontcolor="#c53030"];
```

*Leaky bucket*

```dot
rankdir=TB; in[label="Bursty input",shape=plaintext,style=""]; b[label="Bucket\n(size b)",shape=invtrapezium,fillcolor="#e8f4fd",height=1]; out[label="Smooth output at constant rate r",shape=plaintext,style=""]; of[label="Overflow:\ndiscard",shape=plaintext,style="",fontcolor="#c53030"];
in->b; b->out[label=" leak rate r"]; b->of[style=dashed,color="#c53030"];
```

**Exam tip.** List the four mechanisms with an example of each, then the three traffic management concerns.

@topic Congestion control in packet-switching networks and Frame Relay | c1:Q9 (B); e:Q12 (B); e2:Q12 (A)
**Packet-switching networks.** Techniques include:

- Sending a control (choke) packet from a congested node to some or all sources.
- Using routing information: route updates can include delay so traffic avoids congested nodes (though this can make routes oscillate).
- Using an end-to-end probe packet to measure delay.
- Adding congestion information to packets passing through (forward or backward explicit signalling).

**Frame Relay congestion control.** Because Frame Relay switches do no flow control, congestion is managed jointly by the network and the end users.

*Network responsibility:*

- **Discard strategy**: when congested, discard frames with **DE = 1** first. Frames above the **committed information rate (CIR)** are marked DE = 1 at the network entrance.
- Rate measurement over an interval T: committed burst size **Bc** (bits allowed at CIR in T, with Bc = CIR × T) and excess burst **Be**. Frames within Bc are sent normally; within Bc + Be they are sent marked DE = 1; beyond that they are discarded at once.

*Explicit congestion notification:*

- **BECN** (backward): set in frames travelling back toward the source, telling it to reduce its rate.
- **FECN** (forward): set in frames travelling to the destination, which can ask the source (through a higher-layer protocol) to slow down.

*Implicit:* end systems detect lost frames (through higher-layer sequence numbers) and reduce their window, as TCP does.

**User response.** On BECN the user should reduce its rate toward CIR; on FECN, the receiving end tells the sender to shrink its window. ANSI T1.618 suggests step-wise rate reductions (for example, to 0.675, 0.5 and 0.25 of the rate) on repeated notifications.

**Diagrams.**

*FECN and BECN in frame relay*

```dot
rankdir=LR; a[label="User A"];s1[label="Switch 1"];s2[label="Switch 2\n(congested)",fillcolor="#fff5f5",color="#c53030"];s3[label="Switch 3"];b[label="User B"];
a->s1->s2; s2->s3[label="FECN = 1"]; s3->b[label="FECN = 1"];
b->s3[label="B → A frames",color="#c05621",fontcolor="#c05621"]; s3->s2[color="#c05621"]; s2->s1[label="BECN = 1",color="#c05621",fontcolor="#c05621"]; s1->a[label="BECN = 1",color="#c05621",fontcolor="#c05621"];
```

*CIR, Bc and Be*

```plot
t=np.linspace(0,1,50);ax.plot(t,2.6*t,label='Bits sent')
ax.axhline(1.6,ls='--',color='green');ax.axhline(2.2,ls='--',color='red')
ax.text(0.02,1.65,'Bc (committed): sent normally',fontsize=9);ax.text(0.02,2.25,'Bc + Be: discard above',fontsize=9);ax.text(0.65,1.85,'DE = 1',fontsize=9)
ax.set_xlabel('Time interval T');ax.set_ylabel('Bits');ax.set_xticks([]);ax.set_yticks([]);ax.set_ylim(0,2.8)
```

**Exam tip.** Explain CIR, Bc, Be and DE with the three regions (normal, DE marked, discarded) on a diagram, then FECN and BECN.

@unit TCP AND ATM CONGESTION CONTROL
@topic TCP flow control and window management | c2:Q5 (A); a2:A-II Q1; e2:Q8 (A)
**Flow control** stops a fast sender from overwhelming a slow receiver.

**TCP's credit (sliding window) scheme.**

- TCP numbers **bytes**, not segments. Each segment carries a sequence number (first byte) and, on the return path, an **acknowledgement number** (the next byte expected) and a **window** (receive window, rwnd).
- An ACK with number A and window W grants the sender permission to send bytes A through A + W − 1. This is a **credit**: acknowledgement and permission to send are separate, so a receiver can acknowledge data without granting more credit.
- The receiver advertises how much free buffer space it has; the sender keeps unacknowledged data ≤ rwnd.

**Effect on throughput.** Maximum throughput is about **window / round-trip time**. With a 64 KB window and a 100 ms RTT, throughput ≤ 655 360 bits / 0.1 s ≈ 5.2 Mbps, regardless of link speed. The **window scale option** allows windows up to 1 GB for high bandwidth-delay paths.

**Bandwidth-delay product.** To keep a pipe full, the window must be at least capacity × RTT. A 1 Gbps link with 50 ms RTT needs a window of 50 Mb ≈ 6.25 MB.

**Window management issues.**

- **Zero window**: the receiver advertises 0; the sender stops and periodically sends a **window probe** (persist timer) so the update is not lost.
- **Silly window syndrome**: very small windows lead to tiny segments with huge header overhead. Fixes: the receiver does not advertise small increases (Clark's solution: wait until it can offer a full segment or half its buffer), and the sender uses **Nagle's algorithm** (hold small data until previous data is acknowledged or a full segment can be sent).
- **Delayed ACKs**: acknowledge every second segment or after a short delay (up to 500 ms, typically 200 ms) to reduce ACK traffic.

**Diagram.**

*TCP sliding window*

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="0" cellpadding="8">
<tr><td bgcolor="#c6f6d5">Sent and ACKed</td><td bgcolor="#fefcbf">Sent, not yet ACKed</td><td bgcolor="#bee3f8">Can send now</td><td bgcolor="#edf2f7">Cannot send yet</td></tr>
<tr><td border="0"></td><td colspan="2" border="0">← window W = rwnd (from LastByteAcked) →</td><td border="0"></td></tr></table>>];
```

**Exam tip.** Explain the credit mechanism with a sequence diagram showing sequence numbers, ACK and window values, and state the window/RTT throughput limit with a numeric example.

@topic TCP congestion control | a2:A-II Q1
**Problem.** Flow control protects the receiver, not the network. TCP must also avoid overloading routers, but IP gives no explicit feedback, so TCP infers congestion from **lost segments** (timeouts or duplicate ACKs) and delay.

**Congestion window (cwnd).** The sender may have at most **min(cwnd, rwnd)** bytes outstanding. cwnd is the sender's estimate of what the network can take.

**Slow start (Jacobson).** Start with cwnd = 1 segment (now up to 10). Increase cwnd by one segment for every ACK received, which **doubles** cwnd every RTT: exponential growth (1, 2, 4, 8 …) until cwnd reaches the **slow-start threshold (ssthresh)** or a loss occurs.

**Congestion avoidance.** Above ssthresh, increase cwnd by about one segment per RTT (cwnd += 1/cwnd per ACK): **linear growth** (additive increase).

**On a timeout.** Set ssthresh = max(cwnd/2, 2 segments), set cwnd = 1, and slow-start again (multiplicative decrease). Combined with the RTO back-off, this quickly removes load from a congested network.

**Fast retransmit and fast recovery (TCP Reno).**

- Three duplicate ACKs indicate one lost segment while later ones arrived, so the network is still delivering. Retransmit the missing segment at once without waiting for the timeout (**fast retransmit**).
- Set ssthresh = cwnd/2 and cwnd = ssthresh + 3, inflate cwnd for each further duplicate ACK, and when new data is acknowledged set cwnd = ssthresh and continue in congestion avoidance (**fast recovery**), skipping slow start.

**AIMD** (additive increase, multiplicative decrease) gives the familiar saw-tooth pattern of cwnd over time and converges toward a fair share between competing flows.

**Example trace** (segments): cwnd 1 → 2 → 4 → 8 → 16 (ssthresh 16) → 17 → 18 → 19 → 20 → timeout: ssthresh = 10, cwnd = 1 → 2 → 4 → 8 → 10 → 11 …

**Newer variants.** NewReno (better with several losses in a window), SACK (selective acknowledgements), CUBIC (Linux default, cubic growth for fast long links), BBR (Google, models bottleneck bandwidth and RTT instead of reacting to loss).

**Diagram.**

*Slow start and congestion avoidance*

```plot
t=np.arange(0,22);c=[1,2,4,8,16,17,18,19,20,1,2,4,8,9,10,11,12,6,7,8,9,10]
ax.step(t,c,where='post',lw=2);ax.axhline(16,ls='--',color='gray');ax.text(0.2,16.5,'ssthresh = 16',fontsize=9)
ax.annotate('timeout',xy=(9,1),xytext=(9.5,14),arrowprops=dict(arrowstyle='->'),fontsize=9)
ax.annotate('3 dup ACKs\n(fast recovery)',xy=(17,6),xytext=(14.5,17),arrowprops=dict(arrowstyle='->'),fontsize=9)
ax.text(1,6,'slow start',fontsize=9);ax.text(4.5,20.5,'congestion\navoidance',fontsize=9)
ax.set_xlabel('Transmission round (RTT)');ax.set_ylabel('cwnd (segments)')
```

**Exam tip.** Define cwnd and ssthresh, explain slow start and congestion avoidance with a graph of cwnd against RTT, and add fast retransmit and recovery.

@topic Retransmission timer, exponential RTO back-off, Karn's algorithm | c2:Q1; c2:Q5 (B); a2:A-II Q2; e:Q13 (A); e2:Q13 (A)
**The problem.** TCP retransmits a segment if it is not acknowledged within the **retransmission timeout (RTO)**. Too short an RTO causes needless retransmissions that add to congestion; too long slows recovery. RTT varies widely and changes over time, so RTO must adapt.

**Simple average.** ARTT(K + 1) = (1/(K + 1)) Σ RTT(i): all samples weigh equally, which reacts slowly to changes.

**Exponential average (RFC 793).** SRTT(K + 1) = α·SRTT(K) + (1 − α)·RTT(K + 1), with α about 0.8–0.9; then RTO = min(UBOUND, max(LBOUND, β·SRTT)) with β about 1.3–2. This ignores the *variability* of RTT.

**Jacobson's algorithm** (used today, RFC 6298). Track both the smoothed RTT and its deviation:

- SRTT = (1 − g)·SRTT + g·RTT, with g = 1/8.
- SERR = RTT − SRTT (before the update); SDEV = (1 − h)·SDEV + h·|SERR|, with h = 1/4.
- **RTO = SRTT + 4·SDEV**.

When RTT varies a lot, RTO grows to avoid false timeouts; when it is steady, RTO stays close to SRTT.

**Exponential RTO back-off.** When a timeout occurs and a segment is retransmitted, **double the RTO** (RTO = 2 × RTO, up to a maximum such as 60 s). A timeout is likely due to congestion, so all senders backing off rapidly lets the network recover, much like Ethernet's exponential backoff.

**Karn's algorithm (the retransmission ambiguity).** When an ACK arrives for a retransmitted segment, the sender cannot tell whether it acknowledges the first or the second transmission, so the RTT sample may be wrong (too large or too small). Karn's rules:

1. **Do not use** the RTT of a retransmitted segment to update SRTT or SDEV.
2. Keep the **backed-off RTO** after a retransmission, and use it for following segments.
3. Only when an ACK arrives for a segment that was **not** retransmitted, take its RTT sample and recompute RTO normally.

(The TCP timestamp option also removes the ambiguity by echoing the send time.)

**Diagram.**

*TCP connection close and the TIME-WAIT timer*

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

**Exam tip.** Give the formulas for SRTT, SDEV and RTO with g and h, explain doubling on timeout, and state Karn's problem and three rules.

@topic Performance of TCP over ATM | c2:Q6 (B); e2:Q8 (B)
**Context.** Much traffic carried by ATM networks is IP/TCP. TCP segments are carried in AAL5 frames, each split into many 48-byte cells. How the ATM network drops cells has a large effect on TCP throughput.

**TCP over UBR (no ATM congestion control).**

- When a switch buffer overflows, it drops individual **cells**. Losing even one cell makes the whole AAL5 frame (and TCP segment) useless, but the switch keeps forwarding the remaining cells of that damaged frame, wasting capacity on **"dead" cells**.
- TCP sees the loss, times out, and retransmits the whole segment, adding more load.
- Result: throughput can fall to a small fraction of the link capacity (Romanow and Floyd's studies showed very low efficiency with small buffers and large segments).

**Improvements.**

- **Partial packet discard (PPD)**: once a cell of a frame is dropped, drop all later cells of that frame (except the last, which marks the frame boundary).
- **Early packet discard (EPD)**: when the buffer passes a threshold, drop **whole new frames** at their first cell, before the buffer is full, so no partial frames are sent. EPD gives much better throughput than PPD.
- **Selective drop / fair buffer allocation**: when congested, drop frames from connections that are using more than their fair share of the buffer, to improve fairness among TCP flows.
- Larger switch buffers and smaller TCP segment sizes also help.

**TCP over ABR.** ABR feedback controls the ATM source rate, pushing congestion back to the edge of the ATM network, where the buffers at the edge then interact with TCP's own congestion control. Good results need enough edge buffering and well-tuned ABR parameters.

**TCP over GFR.** GFR guarantees a minimum rate for whole frames and uses frame-level discard (tagging), which suits TCP well and is simpler than ABR.

**Exam tip.** Explain why cell loss hurts TCP (dead cells), then describe PPD, EPD and selective drop, and compare UBR, ABR and GFR for TCP.

@topic ATM traffic and congestion control: requirements, attributes, framework | c2:Q6 (A); c2:Q8 (A); a2:A-II Q3; e:Q3; e:Q13 (B)
**Why ATM needs special methods.** Most traffic is not amenable to feedback because the **propagation delay is large compared with cell transmission times** at high speed (at 150 Mbps, a 53-byte cell takes about 2.8 µs, while the delay across a WAN is milliseconds, so thousands of cells are in flight before feedback arrives). ATM must support a wide range of applications with different demands, and the cell is too small to carry much control information. So ATM relies mainly on **preventive (open-loop)** control, with feedback only for ABR.

**Requirements for ATM traffic and congestion control.**

- Support a set of QoS classes for all foreseeable services.
- Avoid propagating congestion and serve both real-time and data traffic.
- Make efficient use of network resources.
- Work at the very high speeds of ATM and be cheap enough to implement in switches.

**Traffic parameters (descriptors).**

- *Source characteristics*: Peak Cell Rate (PCR), Sustainable Cell Rate (SCR), Maximum Burst Size (MBS), Minimum Cell Rate (MCR).
- *Connection characteristics*: Cell Delay Variation Tolerance (CDVT).

**QoS parameters.** Peak-to-peak Cell Delay Variation (CDV), maximum Cell Transfer Delay (maxCTD), Cell Loss Ratio (CLR).

**Latency/speed effects and cell delay variation.** CDV arises at the source (multiplexing, AAL processing) and inside the network (queuing at switches); real-time services need it bounded and use buffering at the receiver to remove jitter.

**Traffic management framework (by time scale):**

| Time scale | Function |
|---|---|
| Cell insertion time | usage parameter control (policing), priority control (CLP), traffic shaping |
| Round-trip propagation time | fast resource management (ABR feedback) |
| Connection duration | connection admission control (CAC) |
| Long term | resource management using virtual paths |

**Traffic control functions.**

- **Resource management using virtual paths**: group connections with similar QoS into a VPC and reserve capacity per path.
- **Connection admission control (CAC)**: accept a new connection only if the network can meet its requested traffic contract without harming existing ones.
- **Usage parameter control (UPC)**: monitor each connection at the network entry with the **Generic Cell Rate Algorithm (GCRA)** (a leaky bucket / virtual scheduling algorithm with parameters increment T and limit τ); non-conforming cells are discarded or tagged CLP = 1.
- **Selective cell discard**: under congestion, drop CLP = 1 cells first.
- **Traffic shaping**: smooth a source's output (for example with a token bucket) so it conforms to its contract.
- **Explicit forward congestion indication (EFCI)**: a congested switch sets a bit in the cell header's PT field; used by ABR.

**Diagram.**

*ATM traffic control functions*

```dot
rankdir=LR; s[label="Source"];sh[label="Traffic\nshaper"];upc[label="UPC\n(policing)"];s1[label="Switch"];s2[label="Switch"];d[label="Destination"];
s->sh->upc[label="UNI"]; upc->s1->s2->d; cac[label="CAC at\nconnection set-up",shape=note,fillcolor="#fffbea",color="#b7791f"]; cac->s1[style=dashed];
td[label="Tag (CLP=1)\nor drop",shape=note,fillcolor="#fff5f5",color="#c53030"]; upc->td[style=dashed];
```

**Exam tip.** Explain why feedback is hard in ATM, list the requirements, give the time-scale framework table, and describe CAC, UPC with GCRA, selective discard and shaping.

@topic ABR traffic management | c2:Q2; c2:Q8 (B); a2:A-II Q4; e:Q8 (A); e2:Q4; e2:Q13 (B)
**ABR (available bit rate)** is the only ATM service with **closed-loop, rate-based feedback**. A source is guaranteed a Minimum Cell Rate (MCR) and may send up to a Peak Cell Rate (PCR), adjusting its **Allowed Cell Rate (ACR)** according to feedback from the network.

**Resource management (RM) cells.** The source inserts an RM cell after every Nrm (typically 32) data cells. RM cells travel to the destination, which turns them around back to the source; switches on both paths can modify them.

RM cell fields:

- **CI (congestion indication)**: set to 1 if congestion was seen.
- **NI (no increase)**: set to 1 to stop the source increasing its rate.
- **ER (explicit rate)**: the rate a switch can support; each switch may lower it.
- **CCR (current cell rate)**: the source's current ACR.
- **MCR** and direction (forward/backward) bits.

**Source behaviour on a returning RM cell.**

- If CI = 1: decrease ACR multiplicatively: ACR = ACR − ACR × RDF (rate decrease factor), not below MCR.
- If CI = 0 and NI = 0: increase additively: ACR = ACR + RIF × PCR (rate increase factor), not above PCR.
- In all cases: **ACR = min(ACR, ER)**.

**Switch mechanisms (increasing sophistication).**

1. **EFCI marking (binary feedback)**: a congested switch sets the EFCI bit in data cells; the destination copies it into the CI bit of backward RM cells.
2. **Relative rate marking**: the switch sets CI or NI directly in RM cells, including backward ones, for faster response.
3. **Explicit rate marking**: the switch computes a **fair share** for each connection (for example by ERICA or EPRCA algorithms, from the available capacity and the number of active connections) and lowers ER in RM cells to it. This converges fastest and is fairest.

**Cell flow and virtual source/virtual destination.** Long paths can be split into segments, each with its own control loop, to shorten feedback delay.

**Diagram.**

*RM cells in ABR*

```dot
rankdir=LR; s[label="Source"];w1[label="Switch"];w2[label="Switch"];d[label="Destination"];
s->w1[label="data + FRM"]; w1->w2[label="data + FRM"]; w2->d[label="data + FRM"];
d->w2[label="BRM",color="#c05621",fontcolor="#c05621"]; w2->w1[label="BRM (sets CI/NI/ER)",color="#c05621",fontcolor="#c05621"]; w1->s[label="BRM",color="#c05621",fontcolor="#c05621"];
```

**Exam tip.** Describe RM cells and their fields, give the source's increase/decrease rules, and compare the three switch feedback methods with a diagram of the RM cell loop.

@topic GFR traffic management | c2:Q8 (A)
**Guaranteed Frame Rate (GFR)** is an ATM service designed for frame-based traffic such as IP over AAL5. It is as simple as UBR for the end system (no rate feedback needed) but guarantees a **minimum throughput measured in whole frames**, where UBR guarantees nothing.

**Traffic contract.** PCR, **MCR** (minimum cell rate), MBS (maximum burst size) and **MFS (maximum frame size)**. Frames sent at or below MCR are guaranteed delivery; extra frames are delivered if capacity is available.

**Frame-level awareness.** GFR switches recognise AAL5 frame boundaries (using the end-of-frame bit in the PT field) and act on **whole frames**: they tag, queue and discard complete frames rather than individual cells, which avoids sending dead cells and suits TCP.

**Mechanisms.**

- **Tagging (policing)**: at the network entry, a frame-based GCRA (F-GCRA) checks each frame against MCR; frames beyond the guarantee have **all their cells marked CLP = 1** (eligible for discard).
- **Buffer management**: when the buffer passes a threshold, discard tagged frames first, and drop whole frames (EPD) from connections exceeding their fair share of the buffer.
- **Scheduling**: queues per connection or per class with weighted fair queuing, so each connection gets at least its MCR.

**Conformance definition.** A frame conforms if all its cells conform to PCR and CDVT, its length is ≤ MFS, and all its cells have the same CLP value.

**QoS eligibility test.** A conforming frame is eligible for the minimum-rate guarantee if it passes F-GCRA(T = 1/MCR, τ = burst tolerance); only eligible frames count toward the guarantee.

**GFR versus ABR versus UBR.**

| | UBR | GFR | ABR |
|---|---|---|---|
| Guarantee | none | minimum frame rate | MCR plus fair share |
| End-system complexity | none | none | must follow RM feedback |
| Switch complexity | low | moderate (frame awareness) | high (rate computation) |
| Suits TCP/IP | poorly | well | well, but complex |

**Exam tip.** Define GFR and its parameters (MCR, MFS), explain frame tagging, frame-level discard and scheduling, and give the comparison table.

@unit INTEGRATED AND DIFFERENTIATED SERVICES
@topic Integrated Services Architecture: approach, components, services | c2:Q3; c2:Q7 (A); c2:Q7 (B); a2:A-II Q5; e:Q4; e:Q14 (A)
**Why ISA.** The Internet's best-effort service cannot guarantee delay or bandwidth for real-time traffic (voice, video conferencing). The **Integrated Services Architecture (ISA, IntServ, RFC 1633)** adds **per-flow QoS guarantees** to IP routers. A **flow** is a distinguishable stream of related packets from one source to one or more destinations (identified by addresses, ports and protocol).

**Approach.** Two main tools beyond routing:

- **Admission control**: a flow must reserve resources in advance (using **RSVP**); a router accepts the reservation only if it has enough capacity.
- **Routing algorithm** choices can consider QoS.
- **Queuing discipline**: scheduling that gives each flow its reserved share (e.g. WFQ).
- **Discard policy**: which packets to drop when buffers fill.

**Components of an ISA router** (Stallings):

*Background functions (control plane):*

- **Reservation protocol (RSVP)**: sets up and maintains flow state in routers and end systems.
- **Admission control**: decides whether a new flow can be accepted.
- **Management agent**: lets network management change the traffic control database and admission policy.
- **Routing protocol**: maintains the routing database.

*Forwarding functions (data path):*

- **Classifier and route selection**: maps each incoming packet to its flow (class) and finds its next hop.
- **Packet scheduler**: manages the output queues, deciding the order of transmission and which packets to drop (per class), and polices flows against their reservation.

**ISA services.**

1. **Guaranteed service**: an assured capacity (data rate) and a firm **upper bound on queuing delay**; no queuing loss for conforming packets. For hard real-time applications (playback that cannot tolerate late packets).
2. **Controlled load**: approximates what best-effort service would give on an **unloaded** network; no specific delay bound, but very few packets lost or delayed. For adaptive real-time applications.
3. **Best effort**: the ordinary service for everything else.

**Traffic specification (TSpec).** Flows describe themselves with a **token bucket**: rate R (tokens per second) and bucket size B (burst). Over any interval T, the flow sends at most R·T + B.

**Limitations.** Each router keeps state for every flow, which does not scale to backbone routers handling millions of flows; this led to DiffServ.

**Diagram.**

*Integrated services in a router*

```dot
rankdir=LR;
subgraph cluster_b{label="Background functions";style=rounded; r[label="Routing\nprotocol"];rs[label="RSVP"];ac[label="Admission\ncontrol"];ma[label="Management\nagent"]; rdb[label="Routing DB",shape=cylinder];tdb[label="Traffic control DB",shape=cylinder]}
subgraph cluster_f{label="Forwarding functions";style=rounded; cl[label="Classifier &\nroute selection"];ps[label="Packet\nscheduler"]}
in[label="Packets in",shape=plaintext,style=""];out[label="Out",shape=plaintext,style=""];
r->rdb; rs->tdb; ac->tdb; ma->tdb; in->cl->ps->out; rdb->cl[style=dashed]; tdb->cl[style=dashed]; tdb->ps[style=dashed];
```

**Exam tip.** Draw the ISA router block diagram (background and forwarding parts), define flow, explain the three services and the token bucket.

@topic Queuing disciplines: FQ, PS, BRFQ, GPS, WFQ | c2:Q9 (A); e:Q9 (A); e:Q14 (B); e2:Q9 (A); e2:Q14 (A)
**FIFO problem.** First-in, first-out treats all packets alike: a greedy flow can take most of the buffer and bandwidth, short urgent packets wait behind long ones, and there is no protection or fairness.

**Fair queuing (FQ, Nagle).** Each flow (or source) gets its **own queue**; the router serves the queues in **round robin**, one packet from each non-empty queue per turn. A greedy flow only lengthens its own queue. Problem: flows with long packets get more bandwidth than flows with short packets.

**Processor sharing (PS).** An idealised fluid model: with N active flows, each gets exactly 1/N of the link at every instant, as if sending **one bit from each queue per round**. Perfectly fair, but impossible to implement because packets cannot be split into bits.

**Bit-round fair queuing (BRFQ).** Emulates PS at packet granularity:

- Let R(t) be the **round number** (number of bit-by-bit rounds completed by an imaginary PS server).
- For packet i of a flow, with length Pᵢ (bits) and arrival time tᵢ, compute its virtual **start** Sᵢ = max(F_{i−1}, R(tᵢ)) and **finish** Fᵢ = Sᵢ + Pᵢ.
- Always transmit the packet with the **smallest finish number** next.

This is fair for flows with different packet sizes.

**Generalised processor sharing (GPS).** PS with **weights**: flow i has weight wᵢ and receives a share wᵢ / Σwⱼ of the link (among active flows). This lets flows get different guaranteed rates (as reservations require). Still a fluid ideal.

**Weighted fair queuing (WFQ).** The packet-by-packet implementation of GPS (like BRFQ with weights): finish numbers are Fᵢ = Sᵢ + Pᵢ / wᵢ, and the packet with the smallest F is sent. WFQ gives each flow at least its weighted share of bandwidth and a **bounded delay** when the flow is token-bucket limited (Parekh–Gallager), so it is used for IntServ guaranteed service.

**Summary.**

| Discipline | Fair to packet sizes? | Weights? | Implementable? |
|---|---|---|---|
| FIFO | no | no | yes |
| FQ | no | no | yes |
| PS | yes | no | no (ideal) |
| BRFQ | yes | no | yes |
| GPS | yes | yes | no (ideal) |
| WFQ | yes | yes | yes |

**Diagram.**

*Fair queuing*

```dot
rankdir=LR; f1[label="Flow 1 queue"];f2[label="Flow 2 queue"];f3[label="Flow 3 queue"];s[label="Round robin /\nprocessor sharing",shape=circle];l[label="Output link",shape=plaintext,style=""];
{f1,f2,f3}->s->l;
```

**Exam tip.** Explain each discipline in order as a progression, give the BRFQ/WFQ finish-number formula, and finish with the summary table.

@topic Random Early Detection | c2:Q4; c2:Q9 (B); a3:A-III Q1; e2:Q9 (B); e2:Q14 (B)
**Problem with tail drop.** Routers usually drop packets only when the queue is full. With many TCP flows, a full queue drops packets from all flows at once; they all halve their windows together and then grow together (**global synchronisation**), so the link swings between congestion and under-use. Full queues also add long delays and are biased against bursty traffic.

**RED (Floyd and Jacobson, 1993)** drops packets **early and randomly** as the average queue grows, so TCP sources slow down gradually and at different times.

**Average queue size.** avg = (1 − w)·avg + w·q, where q is the current queue length and w a small weight (for example 0.002), so short bursts do not trigger drops.

**Drop rule** with thresholds THmin and THmax:

- avg < THmin: queue the packet (no drop).
- THmin ≤ avg < THmax: drop (or mark) the packet with probability pₐ:
  - pᵦ = Pmax · (avg − THmin)/(THmax − THmin) (rises linearly from 0 to Pmax),
  - pₐ = pᵦ / (1 − count·pᵦ), where count is the number of packets since the last drop, which spreads drops evenly.
- avg ≥ THmax: drop every arriving packet.

**Design goals and benefits.**

- Avoid congestion before buffers fill; keep the average queue (and delay) low.
- Avoid global synchronisation of TCP flows.
- Avoid bias against bursty traffic.
- Bound the average queue length, controlling delay.
- Flows sending more packets suffer proportionally more drops (a rough fairness).

**ECN (explicit congestion notification).** Instead of dropping, RED can **mark** the packet's ECN bits in the IP header; the receiver echoes the mark in TCP ACKs and the sender reduces cwnd as if a loss occurred, avoiding retransmission.

**Variants.** WRED (weighted RED: different thresholds per class, used with DiffServ), adaptive RED, and newer active queue management such as CoDel.

**Diagram.**

*RED drop probability*

```plot
q=np.linspace(0,10,200);p=np.where(q<3,0,np.where(q<7,0.1*(q-3)/4,1))
ax.plot(q,p,lw=2);ax.axvline(3,ls=':',color='gray');ax.axvline(7,ls=':',color='gray')
ax.set_xticks([3,7]);ax.set_xticklabels(['THmin','THmax']);ax.set_yticks([0,0.1,1]);ax.set_yticklabels(['0','Pmax','1'])
ax.set_xlabel('Average queue length');ax.set_ylabel('Drop probability')
```

**Exam tip.** Explain tail drop's problems, give the average-queue formula, draw the drop-probability graph against avg with THmin, THmax and Pmax, and list the benefits.

@topic Differentiated Services | c2:Q9 (B); a3:A-III Q1; e:Q9 (B)
**Why DiffServ (RFC 2475).** IntServ keeps per-flow state in every router, which does not scale. **Differentiated Services** gives QoS to **aggregates** of traffic (classes) with simple per-hop treatment and no per-flow state in the core.

**DS field.** The IPv4 TOS byte (IPv6 Traffic Class byte) is redefined: 6 bits form the **DSCP (DS codepoint)**, which selects the treatment; the other 2 bits are used for ECN. Packets are marked once, at the network edge.

**DS domain.** A set of contiguous routers operating under the same DS policy (typically one ISP).

- **Boundary (edge) nodes** classify and condition traffic entering the domain.
- **Interior (core) nodes** only look at the DSCP and apply the matching per-hop behaviour.

**Service level agreement (SLA) and traffic conditioning agreement (TCA).** A customer and provider agree on the service per class (throughput, drop probability, latency) and on how traffic is measured and handled.

**Traffic conditioning at the edge.**

| Function | Role |
|---|---|
| Classifier | sorts packets into classes (by DSCP, or by header fields: multi-field classifier) |
| Meter | measures each class's traffic against the profile (token bucket) |
| Marker | sets or re-marks the DSCP (e.g. out-of-profile packets to a lower class) |
| Shaper | delays packets so the stream conforms to the profile |
| Dropper | discards packets that exceed the profile |

**Per-hop behaviours (PHBs).**

- **Default (best effort)**: DSCP 000000.
- **Expedited Forwarding (EF, DSCP 101110)**: low delay, low jitter, low loss, assured bandwidth, like a virtual leased line. Implemented with strict priority queuing and limited at the edge so it cannot starve other traffic. Used for voice.
- **Assured Forwarding (AF)**: four classes (AF1–AF4), each with its own share of resources, and **three drop precedences** within each class (e.g. AF11, AF12, AF13). Under congestion, higher drop precedence packets are dropped first (often with WRED).
- **Class selector**: backward compatible with the old IP precedence bits.

**IntServ versus DiffServ.**

| IntServ | DiffServ |
|---|---|
| per-flow guarantees | per-class (aggregate) treatment |
| RSVP signalling and per-flow state in every router | no signalling in the core; marking at the edge |
| poor scalability | scales to the Internet core |
| precise end-to-end guarantees | relative or statistical assurances |

**Diagrams.**

*DiffServ domain*

```dot
rankdir=LR; in[label="Packets",shape=plaintext,style=""];
subgraph cluster_b{label="Boundary node";style=rounded; c[label="Classifier"];m[label="Meter"];k[label="Marker\n(sets DSCP)"];sd[label="Shaper /\ndropper"]}
subgraph cluster_i{label="Interior nodes";style=rounded; i1[label="Read DSCP,\napply PHB"]}
in->c->m->k->sd->i1;
```

*Per-hop behaviours at a router*

```dot
rankdir=LR; ef[label="EF packets"];af[label="AF packets"];be[label="BE packets"];
q1[label="Priority queue",fillcolor="#fff5f5",color="#c53030"];q2[label="WFQ / RED queues"];q3[label="Best-effort queue"];s[label="Scheduler\n(EF served first)",shape=circle];l[label="Link",shape=plaintext,style=""];
ef->q1->s; af->q2->s; be->q3->s; s->l;
```

**Exam tip.** Draw a DS domain with edge and core routers, explain the DS field and DSCP, list the conditioning functions, describe EF and AF, and compare with IntServ.

@unit PROTOCOLS FOR QoS SUPPORT
@topic RSVP: goals, characteristics, data flow | a3:A-III Q2; e:Q5; e:Q10 (A); e2:Q10 (A)
**RSVP (Resource ReSerVation Protocol, RFC 2205)** is the signalling protocol that IntServ uses to set up resource reservations for flows along a path, for both **unicast and multicast**. It is not a routing protocol; it uses the routes that routing protocols compute.

**Design goals.**

- Enable receivers to make reservations for **heterogeneous** receivers (each receiver may need a different quality, e.g. a different video resolution).
- Deal gracefully with changes in **multicast group membership** (receivers join and leave).
- Specify resource requirements so that aggregate resources reflect what is actually needed.
- Enable receivers to **select one source** among several in a multicast group.
- Deal gracefully with **route changes**, re-establishing reservations along new paths automatically.
- Control protocol overhead and stay independent of the routing protocol.

**Characteristics.**

- **Unicast and multicast** support.
- **Simplex**: reservations are for one direction; two-way traffic needs two reservations.
- **Receiver-initiated** reservations: the receiver knows what it can use (and pays), so it requests resources; this suits multicast, where receivers differ.
- **Soft state**: reservation state in routers expires unless refreshed periodically by the end systems (every 30 s by default). Route changes and failures are handled automatically, and no explicit teardown is required (though it is available).
- **Different reservation styles** for multicast (whether reservations are shared among sources).
- **Transparent operation through non-RSVP routers**: they simply forward RSVP messages as ordinary packets (best effort over that hop).
- Support for IPv4 and IPv6.

**Data flow concepts.**

- **Session**: a data flow identified by its destination (address, protocol, port); for multicast, the group address.
- **Flow descriptor** = **flowspec** + **filter spec**.
  - **Flowspec**: the desired QoS: a service class, **Rspec** (reservation: the requested service level, e.g. rate and slack term) and **Tspec** (traffic: the token-bucket description of the flow).
  - **Filter spec**: which packets of the session the reservation applies to (e.g. packets from particular senders, identified by source address and port).
- The router's packet classifier uses the filter spec and the scheduler uses the flowspec.

**Diagram.**

*PATH goes down, RESV comes back*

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

**Exam tip.** List the goals and characteristics (especially receiver-initiated and soft state), and explain session, flowspec (Rspec + Tspec) and filter spec.

@topic RSVP operations and protocol mechanisms | a3:A-III Q3; e:Q15 (A); e2:Q15 (A)
**Two main message types.**

1. **Path** messages travel **downstream** from each sender toward the receivers along the routes data will take. They carry the sender's Tspec and set up **path state** in each router: the previous hop address, so reservations can later be sent back along exactly the same route.
2. **Resv** (reservation) messages travel **upstream** from each receiver toward the senders, hop by hop along the reverse path recorded by Path messages. Each router performs **admission control** (enough resources?) and **policy control** (is this user allowed?); if both pass, it sets up the reservation in its classifier and scheduler and forwards the Resv upstream, **merging** it with other receivers' reservations where branches join.

Other messages: PathTear, ResvTear (explicit teardown), PathErr, ResvErr, ResvConf (confirmation).

**Operation step by step.**

1. A receiver joins a multicast group (IGMP) to start receiving.
2. Senders send Path messages to the group address.
3. Routers record the previous hop for each sender.
4. The receiver sends a Resv message with its flowspec and filter spec.
5. Each router upstream checks resources and policy, reserves, and forwards; reservations are merged at branch points so a link carries the largest needed reservation, not the sum.
6. Senders and receivers refresh Path and Resv periodically (soft state); state times out if refreshes stop.

**Reservation styles** (for multicast with several senders):

| Style | Reservation | Sender selection | Use |
|---|---|---|---|
| **Wildcard filter (WF)** | one shared reservation for all senders | all senders | audio conferencing, where only a few speak at once |
| **Fixed filter (FF)** | a distinct reservation for each listed sender | explicit | video, where each sender's stream needs its own capacity |
| **Shared explicit (SE)** | one shared reservation | for an explicit list of senders | like WF but limited to chosen senders |

**Protocol mechanisms.**

- RSVP messages are sent directly over IP (protocol number 46) or encapsulated in UDP.
- Each message has a common header (version, flags, message type, checksum, TTL, length) followed by **objects** (session, RSVP hop, time values, style, flowspec, filter spec, sender template, sender Tspec, Adspec, policy data).
- **Adspec** in Path messages collects information along the path (available bandwidth, minimum path latency, MTU) so receivers can choose sensible reservations.

**Diagrams.**

*Merging reservations*

```dot
rankdir=LR; s1[label="S1 (sender)"];r1[label="R1"];r2[label="R2"];r3[label="R3"];c1[label="Receiver 1"];c2[label="Receiver 2"];
s1->r1[label="Path"]; r1->r2[label="Path"]; r1->r3[label="Path"]; r2->c1; r3->c2;
c1->r2[label="Resv",color="#c05621",fontcolor="#c05621",constraint=false]; c2->r3[label="Resv",color="#c05621",fontcolor="#c05621",constraint=false]; r1->s1[label="Resv (merged)",color="#c05621",fontcolor="#c05621",constraint=false];
```

*Reservation styles*

```dot
rankdir=LR; s1[label="S1"];s2[label="S2"];r[label="Router",shape=box];x[label="",shape=point];r1[label="R1 (needs B)"];r2[label="R2 (needs 2B)"];
s1->r; s2->r; r->x[label="link L",dir=none,penwidth=2]; x->r1; x->r2;
```

| Style | Reservation on link L |
|---|---|
| Wildcard filter (WF) | 2B, shared by S1 and S2 |
| Fixed filter (FF) | 2B for S1 + 2B for S2 = 4B |
| Shared explicit (SE: S1, S2) | 2B, shared by S1 and S2 only |

**Exam tip.** Draw a multicast tree with Path messages flowing down and Resv messages flowing up and merging; explain soft state and the three reservation styles with a table.

@topic MPLS: operations, label stacking, protocol details | a3:A-III Q4; e:Q15 (B)
**Multiprotocol Label Switching (MPLS)** forwards packets by a short, fixed-length **label** instead of a full IP route lookup. It combines the speed and traffic control of connection-oriented switching (like ATM) with IP routing. "Multiprotocol" because it can carry any network-layer protocol over any link layer.

**Benefits.** Fast forwarding; **traffic engineering** (sending flows along chosen paths, not just the shortest, to balance load); **QoS** support; **VPNs** (layer 2 and layer 3 MPLS VPNs used by service providers); fast reroute around failures.

**Terms.**

- **LSR (label switching router)**: a router that forwards by labels.
- **LER (label edge router)**: an LSR at the edge (ingress or egress) that adds or removes labels.
- **FEC (forwarding equivalence class)**: a group of packets forwarded the same way (same path and treatment), e.g. all packets to one prefix with one QoS class.
- **LSP (label switched path)**: the path through the MPLS network for an FEC.
- **LIB/LFIB**: the label information base and forwarding table.

**Operation.**

1. Routing protocols (OSPF, IS-IS) build the topology; a label distribution protocol (**LDP**, or **RSVP-TE** for traffic engineering, or BGP) assigns labels and sets up LSPs. Labels have **local meaning** on each link.
2. The **ingress LER** classifies each packet into an FEC, pushes the corresponding label and forwards it.
3. Each **LSR** looks up the incoming label, **swaps** it for the outgoing label and sends the packet out of the right interface. No IP lookup is needed.
4. The **egress LER** pops the label and forwards by normal IP routing. With **penultimate hop popping**, the second-last router removes the label to save the egress router one lookup.

**Label stacking.** A packet can carry **several labels** in a stack (last in, first out). Only the top label is used for forwarding. This allows **hierarchy**: an outer label carries the packet through a provider's core (a tunnel), and an inner label identifies the customer VPN or service at the far edge. Many LSPs can be aggregated into one larger LSP through the core.

**Label format (shim header, 32 bits),** placed between the layer-2 header and the IP header:

| Field | Bits | Role |
|---|---|---|
| Label value | 20 | the label |
| Traffic class (formerly EXP) | 3 | QoS / DiffServ class |
| S (bottom of stack) | 1 | 1 for the last label in the stack |
| TTL | 8 | time to live, decremented at each LSR (copied from or to the IP TTL) |

Over ATM, the label can be carried in the VPI/VCI fields; over Frame Relay, in the DLCI.

**Diagram.**

*Label switching*

```dot
rankdir=LR; h1[label="IP packet",shape=plaintext,style=""];i[label="Ingress LER\npush 17"];l1[label="LSR\n17 → 42"];l2[label="LSR\n42 → 9"];e[label="Egress LER\npop"];h2[label="IP packet",shape=plaintext,style=""];
h1->i; i->l1[label="17"]; l1->l2[label="42"]; l2->e[label="9"]; e->h2;
```

**Exam tip.** Define LSR, LER, FEC and LSP, describe push, swap and pop with a diagram of an LSP, explain label stacking, and draw the 32-bit label entry.

@topic RTP: architecture, data transfer protocol, RTCP | a3:A-III Q5; e:Q10 (B); e2:Q5; e2:Q10 (B); e2:Q15 (B)
**Real-time Transport Protocol (RTP, RFC 3550)** carries real-time media (audio, video) over IP networks, usually on top of **UDP**. TCP is unsuitable because retransmissions arrive too late to be useful and its congestion control can stall the stream. RTP does not guarantee delivery or QoS; it gives applications the information they need (timing, ordering, source identity) to play media properly.

**Architecture concepts.**

- **Application-level framing**: the application decides how to split media into packets and how to handle loss.
- **RTP session**: a set of participants communicating with RTP, identified by a destination address and a pair of ports (one for RTP, one for RTCP).
- **Relays**: **mixers** combine streams from several sources into one (e.g. an audio conference bridge, possibly changing the format); **translators** forward streams after changing format or crossing a firewall, without combining them.

**RTP data transfer protocol: fixed header (12 bytes).**

| Field | Bits | Role |
|---|---|---|
| Version (V) | 2 | version 2 |
| Padding (P) | 1 | padding bytes at the end |
| Extension (X) | 1 | a header extension follows |
| CSRC count (CC) | 4 | number of contributing sources listed |
| Marker (M) | 1 | application-defined, e.g. the start of a talk spurt or end of a video frame |
| Payload type (PT) | 7 | the media format and encoding (e.g. PCMU audio, H.264 video) |
| Sequence number | 16 | increments by 1 per packet; lets the receiver detect loss and reorder |
| Timestamp | 32 | the sampling instant of the first byte; used for playout timing and jitter calculation |
| SSRC | 32 | synchronisation source: a random ID for the stream's source |
| CSRC list | 0–15 × 32 | contributing sources whose streams a mixer combined |

**RTCP (RTP Control Protocol).** Sent periodically by all participants to the session (on the next port). Functions:

1. **QoS and congestion feedback**: receivers report loss, jitter and delay so senders can adapt their encoding rate.
2. **Identification**: a persistent canonical name (CNAME) for each participant, since SSRCs can change.
3. **Session size estimation and scaling**: the RTCP sending rate is limited to about **5%** of the session bandwidth, so each participant reduces its report rate as the session grows.
4. **Session control** (optional), such as participant names.

RTCP packet types:

| Type | Purpose |
|---|---|
| SR (sender report) | from active senders: NTP and RTP timestamps (for lip-sync between audio and video), packet and byte counts, plus reception reports |
| RR (receiver report) | from receivers: fraction lost, cumulative loss, highest sequence number, interarrival jitter |
| SDES (source description) | CNAME, name, e-mail and so on |
| BYE | a participant is leaving |
| APP | application-specific functions |

**Diagram.**

```stack
# RTP protocol architecture
Real-time application (audio / video)
RTP: data transfer{1} | RTCP: control and QoS reports{1}
UDP (even port){1} | UDP (odd port){1}
IP
```

**Exam tip.** Explain why RTP runs over UDP, describe mixers and translators, draw the RTP header with field roles, and list RTCP's functions and packet types.
