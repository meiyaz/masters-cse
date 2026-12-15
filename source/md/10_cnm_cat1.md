
<div class="pb"></div>

# 1. Computer Networks and Management (45125C02)

## CAT-I Question Paper — Max. Marks 50

<div class="paper">Date: 06-10-2026 · Duration 1.30 hrs · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: CO1 (Frame Relay/ATM/LANs), CO2 (Queuing & Congestion)</div>

<div class="part">PART A — Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define ATM. List its service categories. <span class="m">2 Marks</span>

**ATM (Asynchronous Transfer Mode)** is a connection-oriented, cell-switched technology that carries all traffic in fixed-size **53-byte cells** (5-byte header + 48-byte payload) over virtual circuits.

**Service categories:** (1) Real-time: **CBR** (Constant Bit Rate), **rt-VBR** (real-time Variable Bit Rate). (2) Non-real-time: **nrt-VBR**, **ABR** (Available Bit Rate), **UBR** (Unspecified Bit Rate), **GFR** (Guaranteed Frame Rate).

### Q2. What is Frame Relay? Give one advantage over X.25. <span class="m">2 Marks</span>

**Frame Relay** is a packet-switched WAN protocol that sends variable-length frames over permanent/switched virtual circuits identified by a 10-bit **DLCI**, working only at the physical and data-link layers.

**Advantage over X.25:** Intermediate switches do no hop-by-hop error control or flow control (bad frames are just discarded), so processing overhead and delay are much lower and throughput is higher.

### Q3. Define congestion. List two effects of congestion. <span class="m">2 Marks</span>

**Congestion** is the state in which the load offered to a network (packets arriving) is greater than what its links and router buffers can handle, so queues keep growing.

**Effects:** (1) Delay rises sharply and packets are lost when buffers overflow. (2) Throughput falls — retransmissions of dropped packets add even more load, leading to **congestion collapse**.

### Q4. Define a single-server queue. Write Little's formula. <span class="m">2 Marks</span>

A **single-server queue** has one stream of arriving items, one waiting line (buffer) and **one server** that serves items one at a time (e.g., one output link of a router).

**Little's formula:** **L = λW** (items in system = arrival rate × time in system); similarly **L<sub>q</sub> = λW<sub>q</sub>** for the waiting line.

<div class="part">PART B — Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the ATM protocol architecture with a neat diagram. <span class="m">6 Marks</span>

The ATM (B-ISDN) protocol reference model is a three-dimensional model: **three planes** stacked over **three layers**.

<pre>
 +-------------------------------------------------------------+
 |                    MANAGEMENT PLANE                         |
 |        Plane management   |   Layer management              |
 +-----------------------------+-------------------------------+
 |      CONTROL PLANE          |         USER PLANE            |
 |  (signalling: Q.2931)       |  (user data, flow/error ctrl) |
 +-----------------------------+-------------------------------+
 |  Higher layers              |  Higher layers (IP, voice..)  |
 +-------------------------------------------------------------+
 |  ATM ADAPTATION LAYER (AAL):  CS  +  SAR sublayers          |
 +-------------------------------------------------------------+
 |  ATM LAYER: cell header, VPI/VCI switching, multiplexing    |
 +-------------------------------------------------------------+
 |  PHYSICAL LAYER:  TC sublayer  +  PMD sublayer              |
 +-------------------------------------------------------------+
</pre>

**Planes**

- **User plane** — transfers user information along with flow control and error control.
- **Control plane** — call/connection control: setting up, keeping and releasing connections (signalling).
- **Management plane** — *plane management* coordinates the whole system; *layer management* handles resources and OAM flows of each layer.

**Layers**

- **Physical layer** — *PMD* (Physical Medium Dependent: bit timing, line coding, fibre/copper) and *TC* (Transmission Convergence: cell delineation, HEC generation/check, rate decoupling with idle cells, framing into SONET/SDH).
- **ATM layer** — common to all services: builds/strips the 5-byte header, switches cells using VPI/VCI, multiplexes cells of many connections, handles flow control (GFC) and cell loss priority (CLP).
- **AAL** — maps higher-layer data into 48-byte payloads. *CS* (Convergence Sublayer) gives service-specific functions; *SAR* (Segmentation and Reassembly) cuts frames into cells and rebuilds them. Types: AAL1, AAL2, AAL3/4, AAL5.

### Q5 (B). Describe the ATM cell format. Differentiate the header fields of UNI and NNI cells. <span class="m">6 Marks</span>

Every ATM cell = **53 bytes = 5-byte header + 48-byte payload**. Fixed small cells give low, predictable switching delay — good for voice and video.

<pre>
   UNI header (bits)                 NNI header (bits)
 8        5 4        1             8                    1
 +---------+---------+             +--------------------+
 |  GFC(4) | VPI(4)  |  byte 1     |      VPI (8)       |
 | VPI(4)  | VCI(4)  |  byte 2     | VPI(4)  |  VCI(4)  |
 |      VCI (8)      |  byte 3     |      VCI (8)       |
 | VCI(4)|PT(3)|CLP  |  byte 4     | VCI(4)|PT(3)|CLP   |
 |      HEC (8)      |  byte 5     |      HEC (8)       |
 +-------------------+             +--------------------+
</pre>

| Field | Meaning |
|---|---|
| GFC (4 bits, UNI only) | Generic Flow Control — controls traffic from the user terminal onto the local link |
| VPI | Virtual Path Identifier — 8 bits at UNI, **12 bits at NNI** |
| VCI (16 bits) | Virtual Channel Identifier inside the path |
| PT (3 bits) | Payload Type — user data vs. management (OAM/RM) cell; congestion-experienced bit; last-cell-of-frame bit for AAL5 |
| CLP (1 bit) | Cell Loss Priority — CLP = 1 cells are dropped first during congestion |
| HEC (8 bits) | Header Error Control — CRC over the header; corrects 1-bit errors, detects multi-bit errors, also used for cell delineation |

**UNI vs NNI:** UNI (User–Network Interface, between user and switch) carries the **GFC** field. NNI (Network–Node Interface, switch to switch) has no GFC; those 4 bits are added to the VPI, giving a **12-bit VPI** (4096 paths), because trunks between switches carry many more virtual paths. All other fields are the same.

### Q6 (A). Explain ATM logical connections (VCC and VPC) and the advantages of virtual paths. <span class="m">6 Marks</span>

**Virtual Channel Connection (VCC):** the basic end-to-end logical connection in ATM, set up between two end users. Cells of one VCC follow the same route and arrive in order. VCCs are used user-to-user, user-to-network (signalling) and network-to-network (management). Each VCC is identified on each link by a **VCI**.

**Virtual Path Connection (VPC):** a bundle of VCCs that have the same end points. All cells in a VPC have the same **VPI** and are switched together.

<pre>
  Physical transmission path
  +--------------------------------------------------+
  |  VPC 1  ==[ VCC a ]==[ VCC b ]==[ VCC c ]==      |
  |  VPC 2  ==[ VCC d ]==[ VCC e ]==                 |
  +--------------------------------------------------+
  A VP switch looks only at VPI; a VC switch looks at VPI + VCI.
</pre>

**Advantages of virtual paths**

1. **Simpler network architecture** — transport functions are split into those for individual logical connections (VC) and those for groups (VP).
2. **Higher performance and reliability** — switches handle fewer, aggregated entities; routing tables are smaller.
3. **Less processing and short connection-setup time** — most work is done once when the VPC is set up; adding a new VCC to an existing VPC needs very little processing.
4. **Enhanced network services** — VPs can be used inside the network and are also visible to users, e.g., to build closed user groups or private networks.
5. **Easier fault recovery** — rerouting one VPC moves all its VCCs together.

**Call setup with VPs:** when a VCC is requested, the network checks if a VPC to the destination exists with enough capacity; if yes, the VCC is added inside it (fast); otherwise a new VPC is set up.

### Q6 (B). Compare Fast Ethernet and Gigabit Ethernet. <span class="m">6 Marks</span>

| Feature | Fast Ethernet (IEEE 802.3u) | Gigabit Ethernet (IEEE 802.3z / 802.3ab) |
|---|---|---|
| Data rate | 100 Mbps | 1000 Mbps (1 Gbps) |
| Media options | 100BASE-TX (2 pairs Cat-5 UTP/STP), 100BASE-FX (2 optical fibres), 100BASE-T4 (4 pairs Cat-3) | 1000BASE-SX (short-wave fibre), 1000BASE-LX (long-wave fibre), 1000BASE-CX (short shielded copper), 1000BASE-T (4 pairs Cat-5e) |
| Encoding | 4B/5B + MLT-3 (TX), 4B/5B + NRZI (FX), 8B6T (T4) | 8B/10B (SX, LX, CX); 4D-PAM5 (1000BASE-T) |
| MAC | Same CSMA/CD and frame format as 10 Mbps Ethernet | Same frame format; mostly full-duplex switched |
| Half-duplex trick | Slot time 512 bits → network diameter about 205 m | **Carrier extension** (min. 4096-bit slot) and **frame bursting** keep collision domain usable |
| Max distance (UTP) | 100 m per segment | 100 m (1000BASE-T); fibre up to 550 m (SX) / 5 km (LX) |
| Typical use | Desktop / workgroup LANs | Backbone, server links, switch uplinks |
| Hub/switch | Shared hubs or switches | Mainly switches; buffered distributors |

**Common points:** both keep the 802.3 frame format and MAC so they are backward compatible, both support auto-negotiation and full-duplex operation, and both use a star topology with hubs/switches.

### Q7 (A). Explain the effects of congestion on network performance with suitable graphs. <span class="m">6 Marks</span>

When packets arrive at a node faster than they can be sent out, the output queues grow. Queuing theory shows that delay rises without limit as utilisation approaches 1. Once buffers fill, packets are discarded, and sources retransmit them, adding more load.

<pre>
 Throughput                          Delay
   ^         ideal                    ^              |
   |       ______________             |   uncontrolled|
   |      /    controlled ____        |              /
   |     /  _____________/    \       |            /
   |    / /                    \      |         _/  controlled
   |   //                       \     |     __--
   |  //       uncontrolled      \    |___--
   +------------------------------>   +----------------------->
          Offered load                       Offered load
   (A) knee     (B) cliff
</pre>

1. **Ideal performance:** throughput rises linearly with load up to link capacity and then stays flat; delay grows smoothly.
2. **Practical (uncontrolled) behaviour:**
   - *Light load* — throughput = offered load, delay small.
   - *Moderate load (beyond knee A)* — queues build up; throughput grows more slowly and delay rises quickly.
   - *Heavy load (beyond cliff B)* — buffers overflow, packets are dropped, sources time out and retransmit; network carries many duplicate or useless packets, **throughput falls toward zero** — *congestion collapse*. Delay becomes very large.
3. **Other effects:** unfair sharing (aggressive flows win), wasted bandwidth on packets that are later dropped downstream, deadlock in extreme cases, and poor QoS for real-time traffic.
4. **With congestion control** the curve stays close to ideal: throughput saturates instead of collapsing and delay stays bounded.

### Q7 (B). Explain the M/M/1 queuing model and its assumptions. List the key performance measures. <span class="m">6 Marks</span>

**Kendall notation A/B/c:** M/M/1 = **M**arkovian (Poisson) arrivals / **M**arkovian (exponential) service times / **1** server.

**Assumptions**

1. Arrivals follow a Poisson process with mean rate **λ** (inter-arrival times exponential).
2. Service times are exponential with mean 1/μ (service rate **μ**).
3. One server; FIFO (FCFS) discipline.
4. Infinite buffer and infinite population; no items leave without service.
5. Steady state: **ρ = λ/μ < 1**.

**Key performance measures**

| Measure | Formula |
|---|---|
| Utilisation (server busy fraction) | ρ = λ / μ |
| Probability system empty | P<sub>0</sub> = 1 − ρ |
| Probability of n items | P<sub>n</sub> = (1 − ρ) ρ<sup>n</sup> |
| Mean number in system | L = ρ / (1 − ρ) = λ / (μ − λ) |
| Mean number waiting | L<sub>q</sub> = ρ² / (1 − ρ) |
| Mean time in system | W = 1 / (μ − λ) = L / λ |
| Mean waiting time | W<sub>q</sub> = ρ / (μ − λ) |

**Example:** packets arrive at λ = 800/s at a link that serves μ = 1000/s. ρ = 0.8, L = 0.8/0.2 = 4 packets, W = 1/(1000 − 800) = 5 ms, W<sub>q</sub> = 0.8/200 = 4 ms. If λ rises to 950/s, W = 20 ms — this shows how delay explodes as ρ → 1.

<div class="part">PART C — Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the OSI and TCP/IP reference models and compare them. <span class="m">12 Marks</span>

**Need for layered models:** dividing communication into layers lets each layer offer services to the layer above using services of the layer below; layers can be changed independently and standards can be written per layer.

<pre>
        OSI MODEL                       TCP/IP MODEL
 +---------------------+         +-----------------------+
 | 7 Application       |  \      |                       |
 | 6 Presentation      |   >---> | Application           |
 | 5 Session           |  /      | (HTTP, FTP, SMTP, DNS)|
 +---------------------+         +-----------------------+
 | 4 Transport         |  ---->  | Transport (TCP, UDP)  |
 +---------------------+         +-----------------------+
 | 3 Network           |  ---->  | Internet (IP, ICMP)   |
 +---------------------+         +-----------------------+
 | 2 Data Link         |  \      | Network Access /      |
 | 1 Physical          |   >---> | Link + Physical       |
 +---------------------+         +-----------------------+
</pre>

**OSI layers (ISO 7498)**

1. **Physical** — sends raw bits over the medium; defines voltages, connectors, data rate, bit synchronisation.
2. **Data link** — frames, physical (MAC) addressing, error detection (CRC), flow control, medium access (Ethernet, HDLC, Frame Relay).
3. **Network** — logical addressing, routing and forwarding of packets across networks, congestion control.
4. **Transport** — end-to-end (process-to-process) delivery, segmentation/reassembly, reliability, flow control.
5. **Session** — sets up, manages and ends sessions; dialogue control; checkpoints for recovery.
6. **Presentation** — data representation: encoding, compression, encryption.
7. **Application** — services to users: file transfer, e-mail, directory, remote login.

**TCP/IP layers**

1. **Physical / Network access** — interface to the physical network; framing and access to the LAN/WAN.
2. **Internet (IP)** — connectionless, best-effort routing of datagrams across interconnected networks; ICMP for errors.
3. **Transport** — **TCP** (connection-oriented, reliable byte stream, flow and congestion control) and **UDP** (connectionless, low-overhead datagrams).
4. **Application** — HTTP, SMTP, FTP, DNS, SNMP, Telnet; also handles what OSI calls session and presentation.

**Comparison**

| Basis | OSI | TCP/IP |
|---|---|---|
| Layers | 7 | 4 (or 5 if physical and data link are separated) |
| Development | Model first, protocols later — theoretical | Protocols first, model describes them — practical |
| Session & presentation | Separate layers | Merged into application |
| Network layer | Connection-oriented and connectionless | Connectionless (IP) only |
| Transport layer | Mainly connection-oriented | Both TCP (connection-oriented) and UDP (connectionless) |
| Service/interface/protocol | Clearly distinguished | Not clearly distinguished |
| Usage | Reference / teaching model | Basis of the Internet |
| Protocol replacement | Easy, layers well hidden | Harder |

**Conclusion:** OSI gives clear concepts and vocabulary; TCP/IP is the protocol suite actually deployed. Modern networks are usually described with a hybrid 5-layer model (physical, data link, network, transport, application).

### Q8 (B). Explain the ATM service categories and the ATM Adaptation Layer (AAL) types in detail. <span class="m">12 Marks</span>

**ATM service categories** (ATM Forum) let the network treat each connection according to its traffic and QoS needs.

*Real-time services* (strict delay and delay-variation limits):

1. **CBR (Constant Bit Rate)** — fixed rate available for the whole connection, defined by Peak Cell Rate (PCR). Used for uncompressed voice, video conferencing, circuit emulation (T1/E1).
2. **rt-VBR (real-time Variable Bit Rate)** — bursty but time-sensitive sources; defined by PCR, Sustainable Cell Rate (SCR) and Maximum Burst Size (MBS). Example: compressed (MPEG) video.

*Non-real-time services:*

3. **nrt-VBR** — bursty traffic with known characteristics, needs low loss but no strict delay bound; e.g., airline reservation, banking transactions.
4. **UBR (Unspecified Bit Rate)** — best effort; uses whatever capacity is left; no guarantees on loss or delay; e.g., file transfer, e-mail, TCP/IP traffic.
5. **ABR (Available Bit Rate)** — source specifies PCR and a **Minimum Cell Rate (MCR)**; the network guarantees MCR and gives a fair share of leftover capacity, using feedback through **RM cells** to adjust the source rate. Used for LAN interconnection.
6. **GFR (Guaranteed Frame Rate)** — for IP/Ethernet frames over ATM; guarantees a minimum *frame* rate and discards whole frames rather than single cells.

<pre>
 Capacity ^
   100%   |....ABR + UBR (use what is left)......
          |~~~~~~~~ VBR (variable) ~~~~~~~~~~~~~
          |=========== CBR (fixed) =============
          +------------------------------------> time
</pre>

**ATM Adaptation Layer (AAL)** — sits above the ATM layer; adapts higher-layer traffic into 48-byte cell payloads. Two sublayers: **CS** (Convergence Sublayer — service-dependent: clock recovery, sequence handling, message framing) and **SAR** (Segmentation and Reassembly).

| AAL | Service class | Features |
|---|---|---|
| **AAL1** | Class A — CBR, connection-oriented, timing needed | SAR header 1 byte: 4-bit sequence number (SN) + 4-bit SN protection; 47-byte data; supports clock recovery (SRTS), circuit emulation, voice |
| **AAL2** | Class B — VBR real-time, connection-oriented | Carries several short, variable-length packets (e.g., compressed voice) from different users in one cell; low delay |
| **AAL3/4** | Class C/D — connection-oriented or connectionless data | Each cell has 2-byte header (segment type, sequence no., multiplexing ID) + 2-byte trailer (length, 10-bit CRC) → 44-byte data; multiplexing of many messages on one VCC |
| **AAL5** | Class C — data (IP, LAN emulation) | "Simple and Efficient AAL": no per-cell overhead, 48 bytes data per cell; CPCS-PDU trailer of 8 bytes (UU, CPI, length, **32-bit CRC**); end of frame shown by PT bit in cell header. Most widely used |

<pre>
 AAL5 CPCS-PDU
 +-------------------------+-------+----+----+--------+--------+
 |   User data (0-65535)   |  PAD  | UU |CPI | Length | CRC-32 |
 +-------------------------+-------+----+----+--------+--------+
                              0-47    1    1     2        4  bytes
 -> cut into 48-byte pieces -> 53-byte cells (last cell: PT bit = 1)
</pre>

**Conclusion:** service categories decide *how the network treats* a connection; AAL types decide *how user data is packed* into cells. CBR is usually carried with AAL1, rt-VBR voice with AAL2, and ABR/UBR data with AAL5.

### Q9 (A). Explain Fibre Channel architecture and layers. Add a note on Wireless LANs. <span class="m">12 Marks</span>

**Fibre Channel (FC)** is a high-speed serial interface (1, 2, 4, 8 … 128 Gbps) that combines the best of a *channel* (simple, hardware-based, very fast, like SCSI) and a *network* (flexible, many devices, long distance). It is mainly used in **Storage Area Networks (SANs)**.

**Requirements met:** full-duplex links, distances up to 10 km, small connectors, high utilisation independent of distance, support for many topologies, support for existing channel and network protocols (SCSI, IP, HIPPI).

**Elements:** *Nodes* (end systems) with one or more **N_Ports**; the **fabric** — switches with **F_Ports** — interconnects them.

<pre>
  FC-4  Upper-layer protocol mapping (SCSI-FCP, IP, HIPPI, ATM)
  FC-3  Common services (striping, hunt groups, multicast)
  FC-2  Framing protocol & flow control (frames, sequences, exchanges, classes)
  FC-1  Transmission protocol (8B/10B or 64B/66B encoding, link control)
  FC-0  Physical interface & media (fibre, copper, transceivers)
</pre>

**Layers**

- **FC-0 Physical media:** optical fibre (single-mode/multi-mode) for long distance, coaxial or twisted pair for short; specifies data rates and transmitters/receivers.
- **FC-1 Transmission protocol:** 8B/10B encoding (64B/66B at higher speeds) for DC balance and clock recovery; special characters for link control.
- **FC-2 Framing protocol:** frames up to 2148 bytes; *sequences* (set of frames) and *exchanges* (set of sequences); **buffer-to-buffer credit** flow control; **classes of service** — Class 1 (dedicated connection), Class 2 (frame switching with acknowledgement), Class 3 (datagram, no ack — most used for SAN), Class 4 (fractional bandwidth), Class 6 (multicast).
- **FC-3 Common services:** functions across several ports — striping (use several ports in parallel), hunt groups, multicast.
- **FC-4 Mapping:** maps upper-layer protocols onto FC — SCSI (FCP), IP, IEEE 802, ATM.

**Topologies:** (1) **Point-to-point** — two N_Ports directly. (2) **Arbitrated loop (FC-AL)** — up to 126 nodes in a ring, low cost, one pair communicates at a time. (3) **Switched fabric (FC-SW)** — any-to-any through switches, full bandwidth per connection, scales to millions of ports.

**Note on Wireless LANs (IEEE 802.11)**

- **Architecture:** stations grouped into a **Basic Service Set (BSS)**; BSSs connected by a **Distribution System** through **Access Points** form an **Extended Service Set (ESS)**. An ad hoc network is an Independent BSS.
- **Physical layers:** 802.11b (2.4 GHz, 11 Mbps, DSSS), 802.11a (5 GHz, 54 Mbps, OFDM), 802.11g (2.4 GHz, 54 Mbps), 802.11n (MIMO, up to 600 Mbps), 802.11ac/ax (Gbps rates).
- **MAC:** Distributed Coordination Function (DCF) using **CSMA/CA** — sense the medium, wait DIFS, random backoff, send; receiver returns an ACK after SIFS. Collisions cannot be detected on radio, so collision *avoidance* is used. Optional **RTS/CTS** solves the hidden-terminal problem. Point Coordination Function (PCF) gives contention-free polling for time-sensitive traffic.
- **Services:** association, re-association, disassociation, authentication, privacy (WEP → WPA2/WPA3).
- **Requirements:** throughput, number of nodes, roaming, battery power saving, security, licence-free operation.

### Q9 (B). Discuss congestion control techniques in packet switching networks and Frame Relay congestion control. <span class="m">12 Marks</span>

**Goal:** keep the offered load below the level at which throughput collapses, and share capacity fairly.

**A. Congestion control in packet-switching networks**

1. **Backpressure** — a congested node stops accepting packets from its upstream neighbours on that link/flow; the restriction spreads back hop by hop to the source (used in X.25 per virtual circuit).
2. **Choke packet** — a congested router sends a control packet back to the source asking it to reduce its rate (e.g., old ICMP Source Quench).
3. **Implicit congestion signalling** — the source detects congestion from increased delay or packet loss and slows down by itself (TCP does this).
4. **Explicit congestion signalling** — the network marks packets to warn sources:
   - *Backward* — notify the source (opposite direction of the congested traffic);
   - *Forward* — notify the destination, which tells the source;
   - Forms: binary (one bit, e.g., ECN), credit-based (source told how many packets it may send), rate-based (explicit rate, e.g., ATM ABR).
5. **Open-loop (preventive) control** — admission control, traffic shaping/policing with **leaky bucket / token bucket**, good routing, discard policies.

**B. Frame Relay congestion control**

Frame Relay switches do no flow control, so congestion handling is shared between network and end users.

| Technique | Type | Function |
|---|---|---|
| Discard strategy | Congestion avoidance/recovery | Drop frames when buffers are full, starting with DE = 1 frames |
| **BECN** | Explicit, backward | Switch sets bit in frames going **back to the source** — source should reduce rate |
| **FECN** | Explicit, forward | Switch sets bit in frames going **to the destination** — destination tells the source (e.g., by its window) |
| Implicit signalling | End-system | Higher layer (e.g., TCP / LAPF) detects loss and reduces window |

**Traffic rate management (CIR & DE):**

- **Committed Information Rate (CIR)** — rate the network agrees to carry for a connection; **committed burst Bc** in measurement time T (CIR = Bc/T).
- **Excess burst Be** — extra data the network will try to carry if capacity is free.
- Data within Bc → sent normally; between Bc and Bc + Be → sent but marked **DE = 1** (discard eligible); above Bc + Be → discarded at entry.

<pre>
 bits ^
      |                       discard all
 Bc+Be|-----------------------------------
      |        sent, DE = 1 (drop first)
   Bc |-----------------------------------
      |        sent normally (DE = 0)
      +---------------------------------> time  (interval T)
</pre>

**Summary:** packet-switching networks rely on backpressure, choke packets, implicit and explicit signalling plus traffic shaping; Frame Relay uses FECN/BECN for explicit signalling, DE with CIR for rate enforcement and frame discard for recovery, while TCP above it provides implicit control.
