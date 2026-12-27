<div class="pb"></div>

# 1. Computer Networks and Management (45125C02)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 06-10-2026 · Duration 1.30 hrs · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · Units: CO1 (Frame Relay/ATM/LANs), CO2 (Queuing & Congestion)</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define ATM. List its service categories. <span class="m">2 Marks</span>

**ATM** is a connection-oriented, cell-switched technology that sends all traffic in fixed **53-byte cells** (5-byte header + 48-byte payload).
**Service categories:** CBR, rt-VBR, nrt-VBR, ABR, UBR, GFR.

### Q2. What is Frame Relay? Give one advantage over X.25. <span class="m">2 Marks</span>

**Frame Relay** is a packet-switched WAN protocol that sends variable-length frames over virtual circuits identified by a **DLCI**, using only layers 1 and 2.
**Advantage:** no hop-by-hop error or flow control, so delay is lower and throughput higher than X.25.

### Q3. Define congestion. List two effects of congestion. <span class="m">2 Marks</span>

**Congestion:** the load offered to a network exceeds what its links and buffers can carry, so queues keep growing.
**Effects:** (1) delay rises and packets are lost; (2) retransmissions cut throughput, possibly to **congestion collapse**.

### Q4. Define a single-server queue. Write Little's formula. <span class="m">2 Marks</span>

A **single-server queue** has one arrival stream, one waiting line and one server (e.g. one router output link).
**Little's formula:** **L = λW** (and L<sub>q</sub> = λW<sub>q</sub>).

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the ATM protocol architecture with a neat diagram. <span class="m">6 Marks</span>

```stack
# ATM protocol architecture (B-ISDN reference model)
Management plane (plane management + layer management)
Control plane: higher layers (signalling) | User plane: higher layers (user data)
ATM Adaptation Layer (AAL): CS + SAR
ATM layer: cell header, VPI/VCI switching
Physical layer: TC + PMD
```

**Planes:**

- **User plane** - user data with flow and error control.
- **Control plane** - setting up and releasing connections (signalling).
- **Management plane** - plane management (whole system) and layer management (resources of each layer).

**Layers:**

- **Physical** - PMD (bit timing, line coding) and TC (cell delineation, HEC, framing).
- **ATM layer** - adds the 5-byte header, switches cells by VPI/VCI, multiplexes connections.
- **AAL** - fits higher-layer data into 48-byte payloads: CS (service functions) and SAR (segmentation and reassembly).

### Q5 (B). Describe the ATM cell format. Differentiate the header fields of UNI and NNI cells. <span class="m">6 Marks</span>

Cell = **53 bytes = 5-byte header + 48-byte payload**.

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

| Field | Meaning |
|---|---|
| GFC | generic flow control (UNI only) |
| VPI | virtual path id: 8 bits UNI, 12 bits NNI |
| VCI | virtual channel id (16 bits) |
| PT | payload type: data or management, congestion bit |
| CLP | cell loss priority: CLP = 1 dropped first |
| HEC | CRC on header: corrects 1-bit errors |

**UNI vs NNI:** UNI (user to switch) has GFC; NNI (switch to switch) uses those 4 bits for a **12-bit VPI** to carry more paths.

### Q6 (A). Explain ATM logical connections (VCC and VPC) and the advantages of virtual paths. <span class="m">6 Marks</span>

- **VCC (virtual channel connection):** the basic end-to-end logical connection; cells follow one route in order; identified by a **VCI**.
- **VPC (virtual path connection):** a bundle of VCCs with the same end points, switched together by its **VPI**.

```dot
rankdir=LR; node[fillcolor="#ffffff"];
subgraph cluster_link{label="Physical transmission path";style="rounded";color="#2b6cb0";
 subgraph cluster_v1{label="VPC 1";style="rounded,filled";fillcolor="#e8f4fd"; a[label="VCC a"];b[label="VCC b"];c[label="VCC c"]}
 subgraph cluster_v2{label="VPC 2";style="rounded,filled";fillcolor="#e6fffa"; d[label="VCC d"];e[label="VCC e"]}
}
```

**Advantages of virtual paths:**

1. Simpler network architecture (path and channel functions separated).
2. Better performance and reliability - fewer, grouped entities to manage.
3. Less processing and faster call set-up - a new VCC joins an existing VPC.
4. Enhanced services, e.g. closed user groups.
5. Rerouting one VPC moves all its VCCs.

### Q6 (B). Compare Fast Ethernet and Gigabit Ethernet. <span class="m">6 Marks</span>

| Feature | Fast Ethernet (802.3u) | Gigabit Ethernet (802.3z/ab) |
|---|---|---|
| Rate | 100 Mbps | 1000 Mbps |
| Media | 100BASE-TX, FX, T4 | 1000BASE-SX, LX, CX, T |
| Encoding | 4B/5B (TX, FX), 8B6T (T4) | 8B/10B; PAM5 for 1000BASE-T |
| MAC | CSMA/CD, same frame | same frame; mostly full-duplex |
| Half-duplex | 512-bit slot, about 200 m span | carrier extension and frame bursting |
| Distance | 100 m UTP | 100 m UTP; fibre 550 m (SX), 5 km (LX) |
| Use | desktops | backbones, servers |

Both keep the 802.3 frame format, so they are backward compatible and support auto-negotiation.

### Q7 (A). Explain the effects of congestion on network performance with suitable graphs. <span class="m">6 Marks</span>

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

1. **Ideal:** throughput rises with load up to capacity, then stays flat.
2. **Light load:** throughput = load, little delay.
3. **Moderate load:** queues grow; delay rises fast.
4. **Heavy load:** buffers overflow, packets are dropped and retransmitted, and **throughput falls** (congestion collapse); delay becomes huge.
5. **With congestion control** throughput levels off instead of collapsing and delay stays bounded.

### Q7 (B). Explain the M/M/1 queuing model and its assumptions. List the key performance measures. <span class="m">6 Marks</span>

**M/M/1:** Poisson arrivals / exponential service / one server.

**Assumptions:** Poisson arrivals at rate λ; exponential service at rate μ; one server, FIFO; infinite buffer and population; ρ = λ/μ < 1.

| Measure | Formula |
|---|---|
| Utilisation | ρ = λ/μ |
| P(empty) | P₀ = 1 − ρ |
| Mean in system | L = ρ/(1 − ρ) |
| Mean waiting | L<sub>q</sub> = ρ²/(1 − ρ) |
| Time in system | W = 1/(μ − λ) |
| Waiting time | W<sub>q</sub> = ρ/(μ − λ) |

**Example:** λ = 800/s, μ = 1000/s → ρ = 0.8, L = 4, W = 5 ms.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the OSI and TCP/IP reference models and compare them. <span class="m">12 Marks</span>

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

**OSI layers:**

1. **Physical** - bits over the medium.
2. **Data link** - framing, MAC address, error detection.
3. **Network** - logical addressing and routing.
4. **Transport** - end-to-end delivery, reliability, flow control.
5. **Session** - start, manage and end sessions.
6. **Presentation** - encoding, compression, encryption.
7. **Application** - services to users (file transfer, e-mail).

**TCP/IP layers:**

1. **Network access** - access to the LAN/WAN.
2. **Internet** - IP routes datagrams, best effort.
3. **Transport** - TCP (reliable, connection-oriented) and UDP (connectionless).
4. **Application** - HTTP, SMTP, FTP, DNS (includes session and presentation).

| Basis | OSI | TCP/IP |
|---|---|---|
| Layers | 7 | 4 |
| Origin | model first | protocols first |
| Session, presentation | separate | inside application |
| Network layer | both connection types | connectionless only |
| Use | reference model | the Internet |

### Q8 (B). Explain the ATM service categories and the ATM Adaptation Layer (AAL) types in detail. <span class="m">12 Marks</span>

**Service categories:**

| Category | Traffic | Example |
|---|---|---|
| CBR | fixed rate (PCR) | voice, circuit emulation |
| rt-VBR | bursty, delay-sensitive (PCR, SCR, MBS) | compressed video |
| nrt-VBR | bursty, low loss, no delay bound | banking transactions |
| UBR | best effort, no guarantee | file transfer, e-mail |
| ABR | guaranteed MCR plus fair share by RM-cell feedback | LAN interconnection |
| GFR | minimum frame rate | IP over ATM |

**AAL:** converts higher-layer data into 48-byte payloads; sublayers **CS** (service functions) and **SAR** (segmentation and reassembly).

| AAL | Use | Features |
|---|---|---|
| AAL1 | CBR, timing needed | sequence number, clock recovery, 47-byte data |
| AAL2 | real-time VBR | packs short packets of several users in one cell |
| AAL3/4 | data, connection-oriented or connectionless | per-cell header and trailer, 44-byte data, multiplexing |
| AAL5 | IP and LAN data | 48 bytes data, 8-byte trailer with CRC-32, end of frame marked by PT bit; most used |

```stack
# AAL5 CPCS-PDU (split into 48-byte cell payloads)
User data (0–65535 bytes){4} | PAD (0–47) | UU (1) | CPI (1) | Length (2) | CRC-32 (4)
```

Service categories decide how the network treats a connection; AAL types decide how data is packed into cells.

### Q9 (A). Explain Fibre Channel architecture and layers. Add a note on Wireless LANs. <span class="m">12 Marks</span>

**Fibre Channel:** a high-speed serial link (1–128 Gbps) combining channel speed with network flexibility; used in **storage area networks**. Nodes have **N_Ports**; the **fabric** (switches with F_Ports) connects them.

```stack
# Fibre Channel layers
FC-4: Upper-protocol mapping (SCSI, IP)
FC-3: Common services (striping, multicast, hunt groups)
FC-2: Framing, flow control, classes of service
FC-1: Encoding / decoding (8B/10B)
FC-0: Physical media and interfaces
```

- **FC-0:** fibre or copper, data rates.
- **FC-1:** 8B/10B encoding, link control characters.
- **FC-2:** frames up to 2148 bytes, sequences and exchanges, credit flow control, classes 1 (dedicated), 2 (acknowledged), 3 (datagram).
- **FC-3:** striping, hunt groups, multicast.
- **FC-4:** maps SCSI, IP and others onto FC.

**Topologies:** point-to-point, arbitrated loop (up to 126 nodes), switched fabric.

**Wireless LANs (IEEE 802.11):**

- **Architecture:** stations form a BSS; access points join BSSs through a distribution system into an ESS; an ad hoc network is an IBSS.
- **Standards:** 802.11b (11 Mbps), a/g (54 Mbps), n (600 Mbps), ac/ax (Gbps).
- **MAC:** CSMA/CA - sense, wait DIFS, random backoff, send; ACK after SIFS; RTS/CTS solves hidden terminals.
- **Security:** WEP → WPA2/WPA3.

### Q9 (B). Discuss congestion control techniques in packet switching networks and Frame Relay congestion control. <span class="m">12 Marks</span>

**A. Packet-switching networks:**

1. **Backpressure** - a congested node refuses packets from upstream nodes, pushing the limit back to the source.
2. **Choke packet** - a router tells the source to slow down.
3. **Implicit signalling** - source sees delay or loss and slows down (TCP).
4. **Explicit signalling** - network marks packets: backward or forward; binary, credit-based or rate-based.
5. **Preventive control** - admission control, leaky/token bucket shaping.

**B. Frame Relay:**

| Technique | Function |
|---|---|
| Discard | drop frames when full, DE = 1 first |
| BECN | bit set in frames going back to the source: slow down |
| FECN | bit set in frames going to the destination, which tells the source |
| Implicit | higher layer (TCP) detects loss |

**Rate control:** CIR = Bc/T is the committed rate.

- Data up to Bc → sent normally.
- Between Bc and Bc + Be → sent with **DE = 1**.
- Above Bc + Be → discarded.

```plot
t=np.linspace(0,1,50);ax.plot(t,2.6*t,label='Bits sent')
ax.axhline(1.6,ls='--',color='green');ax.axhline(2.2,ls='--',color='red')
ax.text(0.02,1.65,'Bc (committed): sent normally',fontsize=9);ax.text(0.02,2.25,'Bc + Be: discard above',fontsize=9);ax.text(0.65,1.85,'DE = 1',fontsize=9)
ax.set_xlabel('Time interval T');ax.set_ylabel('Bits');ax.set_xticks([]);ax.set_yticks([]);ax.set_ylim(0,2.8)
```
