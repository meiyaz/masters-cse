<div class="pb"></div>

## CNM - Semester Exam Dec 2026 Question Paper - Max. Marks 100

<div class="paper">M.E./M.Tech Degree Examinations, Dec 2026 · 45125C02 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. List out the advantages of TCP/IP. <span class="m">2 Marks</span>

1. **Open standard:** not owned by any vendor; works on all hardware and operating systems.
2. **Internetworking:** joins different networks (Ethernet, Wi-Fi, ATM) into one.
3. **Scalable and routable:** IP addressing lets the network grow; traffic can take another path if a link fails.
4. **Reliable delivery** through TCP, or fast delivery through UDP.

### Q2. Mention the use of Wireless LANs. <span class="m">2 Marks</span>

1. **LAN extension:** covers places that are hard to wire (old buildings, factories, warehouses).
2. **Cross-building link** between two LANs.
3. **Nomadic access:** laptops and phones connect from anywhere on a campus.
4. **Ad hoc network:** a quick temporary network, e.g. for a meeting.

### Q3. State the properties of Congestion Control in computer Networks. <span class="m">2 Marks</span>

- **Efficient:** keeps throughput high and delay and loss low.
- **Fair:** each flow gets a fair share of the capacity.
- **Stable and quick:** settles fast without swinging up and down.
- **Low overhead and scalable:** adds little extra traffic and works for many flows.

### Q4. Define ABR. <span class="m">2 Marks</span>

**ABR (available bit rate)** is an ATM service category that guarantees a **minimum cell rate (MCR)** and shares the **unused capacity** fairly.
The source changes its rate between MCR and PCR using the feedback in **RM cells**. *Use:* LAN interconnection, file transfer.

### Q5. Why we need Data transfer protocol? <span class="m">2 Marks</span>

It gives the rules for sending data so that the receiver gets it **in order, on time and in a known format**.
In Unit 5 this is the **RTP data transfer protocol**: UDP alone has no order or timing, so RTP adds a **sequence number** (loss, order), **timestamp** (playback time), **payload type** (encoding) and **SSRC** (source).

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Discuss the different topologies used in Fibre Channel networks. <span class="m">6 Marks</span>

**Fibre Channel** connects servers and storage at 1 to 128 Gbps. Each device has a port (**N_Port**). There are three topologies:

```dot
graph{ nodesep=0.3; node[shape=box];
subgraph cluster_a{label="1. Point-to-point";style=rounded; a1[label="Server"];a2[label="Disk"]; a1--a2}
subgraph cluster_b{label="2. Arbitrated loop";style=rounded; b1[label="Server"];b2[label="Disk 1"];b3[label="Disk 2"];b4[label="Tape"]; b1--b2; b1--b3; b2--b4; b3--b4}
subgraph cluster_c{label="3. Switched fabric";style=rounded; c1[label="Server 1"];c2[label="Server 2"];cs[label="FC switches\n(fabric)",fillcolor="#fefcbf"];c3[label="Disk array"];c4[label="Tape"]; c1--cs; c2--cs; cs--c3; cs--c4}
}
```

1. **Point-to-point:** two devices joined directly. Full speed, simplest, but only two devices.
2. **Arbitrated loop (FC-AL):** up to **126 devices** in a ring. A device must win **arbitration** before it sends, so all share one bandwidth. Low cost; one break can stop the loop unless a hub is used.
3. **Switched fabric (FC-SW):** devices connect to **switches**. Many pairs talk at the same time at full speed; 24-bit addresses allow millions of ports.

| Feature | Point-to-point | Arbitrated loop | Switched fabric |
|---|---|---|---|
| Devices | 2 | up to 126 | up to 2²⁴ addresses |
| Bandwidth | full | shared | full for each pair |
| Cost | lowest | low | high |
| Use | one server, one disk | small storage | large SAN |

### Q6 (B). Explain advantages of Frame Relay over traditional packet-switching networks. <span class="m">6 Marks</span>

**Traditional packet switching (X.25)** was made for noisy links, so every node checks errors, sends ACKs and controls flow. **Frame Relay** uses clean fibre links, so it leaves this work to the end systems.

```dot
rankdir=LR; nodesep=0.25;
a1[label="Source"];x1[label="Node 1"];x2[label="Node 2"];b1[label="Destination"];t1[label="X.25",shape=plaintext,style=""];
t1->a1[style=invis]; a1->x1[label="data / ACK",dir=both]; x1->x2[label="data / ACK",dir=both]; x2->b1[label="data / ACK",dir=both];
a2[label="Source"];y1[label="Node 1"];y2[label="Node 2"];b2[label="Destination"];t2[label="Frame Relay",shape=plaintext,style=""];
t2->a2[style=invis]; a2->y1[label="data"]; y1->y2[label="data"]; y2->b2[label="data"]; b2->a2[label="one ACK, end to end",color="#c05621",fontcolor="#c05621",constraint=false];
```

**Advantages:**

1. **Lower delay:** no error correction or ACK at each hop.
2. **Higher throughput:** 2 Mbps up to 45 Mbps, against about 64 kbps in X.25.
3. **One layer less:** multiplexing and switching are done at layer 2.
4. **Separate call control** (DLCI 0), so nodes keep no state for each data call.
5. **Bandwidth on demand:** CIR is assured and bursts above CIR are allowed.
6. **Lower cost:** one access line carries many virtual circuits.

| Point | X.25 | Frame Relay |
|---|---|---|
| Error and flow control | every hop | end systems only |
| Layers used | 3 | 2 |
| Bad frame | sent again by the node | dropped |

**Limit:** it needs reliable links, as the network does not recover lost frames.

### Q7 (A). Illustrate the need of Queuing models. <span class="m">6 Marks</span>

A **queuing model** is a mathematical model of a waiting line. It gives delay and queue length from the arrival rate λ and the service rate μ.

**Why it is needed:** delay does **not** grow in a straight line with load. It shoots up near full load, so guessing from past values goes wrong.

For M/M/1: **T = T<sub>s</sub> / (1 − ρ)**, where ρ = λ/μ.

```plot
r=np.linspace(0,0.95,200);ax.plot(r,1/(1-r),lw=2,label='Queuing model (real)')
ax.plot(r,1+2*r,'--',label='Straight-line guess')
for x in (0.5,0.8,0.9): ax.plot(x,1/(1-x),'o',color='#c53030');ax.annotate(f'{1/(1-x):.0f}Ts',(x,1/(1-x)),xytext=(-24,5),textcoords='offset points',fontsize=9)
ax.set_xlabel('Load ρ');ax.set_ylabel('Time in system (in Ts)');ax.set_ylim(0,20);ax.legend(frameon=False,loc='upper left')
```

**Illustration:** a link serves a packet in T<sub>s</sub> = 2 ms.

| Load ρ | Delay |
|---|---|
| 0.5 | 4 ms |
| 0.8 | 10 ms |
| 0.9 | 20 ms |

Load rises from 0.8 to 0.9 (only 12%), but the delay **doubles**.

**So queuing models are needed to:**

1. Predict delay before the network is built or changed.
2. Choose link speed and number of servers.
3. Fix the buffer size and the chance of overflow.
4. Set a safe load limit (about 70 to 80%).
5. Compare designs cheaply, without building or long simulation.

### Q7 (B). Distinguish between congestion control and traffic management. <span class="m">6 Marks</span>

- **Congestion control:** keeps the number of packets in the network below the level where performance falls.
- **Traffic management:** decides how the available capacity is shared, so that each flow gets its promised quality.

| Basis | Congestion control | Traffic management |
|--------------|----------------------------------------------|----------------------------------------------|
| Aim | avoid or clear overload | give fairness and QoS to each flow |
| Question asked | "How much can enter now?" | "Who gets what share?" |
| When it works | when load is near or above capacity | all the time, from call set-up |
| Nature | mostly reactive | mostly preventive |
| View | network as a whole | each flow or class |
| Parameters | queue length, loss, delay | PCR, SCR, MBS, CIR, priority |
| Methods | back-pressure, choke packet, FECN/BECN, TCP window, RED | admission control, shaping, policing, fair queuing, reservation |
| Example | TCP cuts its window after a loss | voice is served before file transfer |

**Link between them:** traffic management keeps the load within limits, so congestion becomes rare; congestion control acts when overload still happens.

*Everyday example:* traffic management is lanes, signals and entry permits; congestion control is the police diverting vehicles in a jam.

### Q8 (A). Summarize the different characteristics of TCP flow control. <span class="m">6 Marks</span>

**Flow control** stops a fast sender from overrunning a slow receiver. TCP uses a **credit (sliding window)** scheme.

**Characteristics:**

1. **Receiver controlled:** each ACK carries **rwnd**, the free space in the receiver's buffer.
2. **Byte oriented:** sequence numbers, ACKs and window count bytes, not segments.
3. **ACK and credit are separate:** a receiver can acknowledge data without giving more credit.
4. **Dynamic window:** it grows or shrinks as the application reads the data.
5. **Cumulative ACK:** ACK n means all bytes up to n − 1 have arrived.
6. **Full duplex:** each direction has its own window.
7. **Zero window:** the sender stops and sends small **window probes** until space is free.
8. **Avoids tiny segments** (silly window) by Nagle's and Clark's methods.
9. **End to end:** routers take no part.

```mermaid
sequenceDiagram
  participant A as Sender
  participant B as Receiver
  B->>A: ACK 1001, window 1000
  A->>B: bytes 1001 to 2000
  B->>A: ACK 2001, window 0 (buffer full)
  Note over A: stops, sends probes
  B->>A: ACK 2001, window 1000 (data read)
  A->>B: bytes 2001 to 3000
```

**Rule:** data sent but not acknowledged ≤ min(rwnd, cwnd).

### Q8 (B). Explain the performance of TCP over ATM. <span class="m">6 Marks</span>

<div class="ref">Write <b>CAT-II Q6 (B)</b>.</div>

### Q9 (A). Describe the three major segments of the GPS (Global Positioning System) system and their functions. <span class="m">6 Marks</span>

**GPS** finds position, speed and time anywhere on Earth using satellites. It has three segments:

```dot
rankdir=TB; s[label="SPACE SEGMENT\n24 or more satellites, about 20,200 km high",fillcolor="#e8f4fd"];
c[label="CONTROL SEGMENT\nmaster station, monitor stations,\nground antennas",fillcolor="#fefcbf"];u[label="USER SEGMENT\nreceivers: phone, car, ship, aircraft",fillcolor="#e6fffa"];
s->u[label=" signal: time + orbit data"]; s->c[label="tracking  "]; c->s[label=" corrections (upload)",color="#c05621",fontcolor="#c05621"];
{rank=same;c;u}
```

**1. Space segment**

- At least **24 satellites** in **6 orbital planes**; each goes round the Earth in about 12 hours.
- Each carries **atomic clocks** and sends its **time and orbit data** all the time.
- At least 4 satellites are in view from any place.

**2. Control segment**

- **Monitor stations** track the satellites; the **master control station** works out orbit and clock errors; **ground antennas** upload the corrections.
- Keeps the satellites healthy and in the right orbit.

**3. User segment**

- The **receivers**. Distance to a satellite = speed of light × travel time of the signal.
- **Four satellites** are needed: three for position (x, y, z) and one to correct the receiver's clock.

| Segment | Main job |
|---|---|
| Space | send signals |
| Control | track and correct the satellites |
| User | receive and calculate position |

*Note:* in the syllabus (Unit 4) GPS means generalised processor sharing, but "three major segments" fits only the satellite system.

### Q9 (B). Write Random Early Detection algorithm in networks. <span class="m">6 Marks</span>

**RED** drops a few packets at random **before the queue is full**, so that TCP sources slow down early.

**Algorithm (for every arriving packet):**

```
avg = (1 - w) * avg + w * q          // q = present queue length
if avg < THmin:
    put the packet in the queue;  count = 0
else if avg < THmax:
    count = count + 1
    Pb = Pmax * (avg - THmin) / (THmax - THmin)
    Pa = Pb / (1 - count * Pb)
    with probability Pa: drop the packet; count = 0
    otherwise: put it in the queue
else:                                // avg >= THmax
    drop the packet;  count = 0
```

```plot
q=np.linspace(0,10,200);p=np.where(q<3,0,np.where(q<7,0.1*(q-3)/4,1))
ax.plot(q,p,lw=2);ax.axvline(3,ls=':',color='gray');ax.axvline(7,ls=':',color='gray')
ax.set_xticks([3,7]);ax.set_xticklabels(['THmin','THmax']);ax.set_yticks([0,0.1,1]);ax.set_yticklabels(['0','Pmax','1'])
ax.set_xlabel('Average queue length');ax.set_ylabel('Drop probability')
```

- **avg** uses a small weight w (0.002), so short bursts are not punished.
- **count** = packets since the last drop; it spreads the drops evenly.

**Example:** THmin = 5, THmax = 15, Pmax = 0.1, avg = 10.
P<sub>b</sub> = 0.1 × 5/10 = **0.05**. After 10 packets without a drop, P<sub>a</sub> = 0.05/(1 − 0.5) = **0.1**.

### Q10 (A). Summarize the characteristics of RSVP. <span class="m">6 Marks</span>

**RSVP (Resource Reservation Protocol)** reserves bandwidth and buffers in the routers along the path of a flow.

**Characteristics:**

1. **Unicast and multicast:** adapts to changes in group members and routes.
2. **Simplex:** reserves for one direction only; two-way traffic needs two reservations.
3. **Receiver initiated:** the receiver asks for the quality it needs.
4. **Soft state:** the reservation ends by itself unless it is refreshed (about every 30 s).
5. **Reservation styles:** wildcard filter, fixed filter, shared explicit.
6. **Merging:** requests from many receivers are joined at branch points, so no capacity is wasted.
7. **Not a routing protocol:** it uses the path chosen by normal routing.
8. **Transparent:** passes through routers that do not know RSVP.
9. **Works with IPv4 and IPv6.**

```mermaid
sequenceDiagram
  participant S as Sender
  participant R1 as Router 1
  participant R2 as Router 2
  participant R as Receiver
  S->>R1: PATH
  R1->>R2: PATH
  R2->>R: PATH
  R->>R2: RESV
  R2->>R1: RESV
  R1->>S: RESV
```

**PATH** (downstream) marks the route; **RESV** (upstream) makes the reservation.

### Q10 (B). Illustrate the concept of RTCP. <span class="m">6 Marks</span>

**RTCP (RTP Control Protocol)** works beside RTP. **RTP carries the media; RTCP carries reports about how well it is arriving.** RTP uses an even UDP port and RTCP the next odd port.

```dot
rankdir=LR; s[label="Sender\n(teacher's video)"];r[label="Receiver\n(student)"];
s->r[label="RTP: audio, video (port 5004)",penwidth=2]; s->r[label="RTCP SR: time, packets sent (port 5005)",color="#2f855a",fontcolor="#2f855a"]; r->s[label="RTCP RR: loss, jitter",color="#c05621",fontcolor="#c05621"];
```

**Functions:**

1. **Quality feedback:** loss, jitter and delay of each receiver.
2. **Identification:** a fixed name (**CNAME**) for each member.
3. **Rate control:** RTCP takes at most **5%** of the session bandwidth, however many members join.
4. **Session information:** names of members, and who has left.

**Packets:** SR (sender report), RR (receiver report), SDES (source description), BYE, APP.

**Illustration:** in an online class the student's RR says "8% lost, jitter 40 ms". The sender lowers the video from 720p to 480p. The next RR says "1% lost", so the quality is kept. The time in SR also keeps **audio and video in step (lip-sync)**.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). With a neat sketch, explain the architecture of OSI model. <span class="m">12 Marks</span>

The **OSI (Open Systems Interconnection) model** of ISO divides network communication into **7 layers**. Each layer serves the layer above it and talks to the same layer (**peer**) in the other computer.

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="0" cellpadding="6">
<tr><td bgcolor="#2b6cb0"><font color="white"><b>Host A</b></font></td><td border="0">peer protocol</td><td bgcolor="#2c7a7b"><font color="white"><b>Router</b></font></td><td border="0"> </td><td bgcolor="#2b6cb0"><font color="white"><b>Host B</b></font></td><td border="0"><b>Data unit</b></td></tr>
<tr><td bgcolor="#e8f4fd">7 Application</td><td colspan="3" border="0">← - - - - - - - - - - - - - - - →</td><td bgcolor="#e8f4fd">7 Application</td><td border="0">data</td></tr>
<tr><td bgcolor="#e8f4fd">6 Presentation</td><td colspan="3" border="0">← - - - - - - - - - - - - - - - →</td><td bgcolor="#e8f4fd">6 Presentation</td><td border="0">data</td></tr>
<tr><td bgcolor="#e8f4fd">5 Session</td><td colspan="3" border="0">← - - - - - - - - - - - - - - - →</td><td bgcolor="#e8f4fd">5 Session</td><td border="0">data</td></tr>
<tr><td bgcolor="#e8f4fd">4 Transport</td><td colspan="3" border="0">← - - - - - - - - - - - - - - - →</td><td bgcolor="#e8f4fd">4 Transport</td><td border="0">segment</td></tr>
<tr><td bgcolor="#e6fffa">3 Network</td><td border="0">← - →</td><td bgcolor="#e6fffa">3 Network</td><td border="0">← - →</td><td bgcolor="#e6fffa">3 Network</td><td border="0">packet</td></tr>
<tr><td bgcolor="#e6fffa">2 Data link</td><td border="0">← - →</td><td bgcolor="#e6fffa">2 Data link</td><td border="0">← - →</td><td bgcolor="#e6fffa">2 Data link</td><td border="0">frame</td></tr>
<tr><td bgcolor="#e6fffa">1 Physical</td><td border="0">←──→</td><td bgcolor="#e6fffa">1 Physical</td><td border="0">←──→</td><td bgcolor="#e6fffa">1 Physical</td><td border="0">bits</td></tr>
</table>>];
```

**Layers and their functions:**

1. **Physical:** sends **bits** over the medium; voltage levels, timing, connectors, data rate. *Cables, hubs.*
2. **Data link:** makes **frames**; MAC address, error detection (CRC), flow control, access to a shared medium. *Ethernet, HDLC.*
3. **Network:** carries **packets** from source to destination network; logical (IP) address, routing, congestion control. *IP, ICMP.*
4. **Transport:** process-to-process delivery; port numbers, segmentation and reassembly, error and flow control. *TCP, UDP.*
5. **Session:** starts, manages and ends a dialogue; adds **synchronisation points** so a broken transfer can restart from there. *RPC.*
6. **Presentation:** common data format; translation, **encryption, compression**. *JPEG, ASCII.*
7. **Application:** services to the user; web, mail, file transfer. *HTTP, SMTP, FTP.*

**Data flow:** the sender's data goes down the layers. Each layer adds its header (**encapsulation**); the data link layer also adds a trailer. The receiver removes them going up.

```stack
# Encapsulation
Application data{6}
Transport header | Data{5}
Network header | Transport header | Data{4}
Frame header | Network header | Transport header | Data{2} | Trailer
```

**Merits:** layers can be changed separately; common standard for all vendors; easy to teach and to find faults.
**Demerits:** complex; session and presentation layers are little used; TCP/IP is what the Internet really uses.

*Memory aid (7 to 1):* **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.

### Q11 (B). Draw and explain the ATM protocol reference model and its layers. <span class="m">12 Marks</span>

**ATM (Asynchronous Transfer Mode)** carries voice, video and data in fixed **53-byte cells**. Its reference model (B-ISDN, by ITU-T) has **3 planes** and **3 layers**.

```stack
# ATM protocol reference model
Management plane: plane management + layer management
Control plane: higher layers (signalling) | User plane: higher layers (user data)
ATM Adaptation Layer (AAL): CS + SAR
ATM layer
Physical layer: TC + PMD
```

**Planes:**

- **User plane:** carries user data with flow and error control.
- **Control plane:** sets up, maintains and releases connections (signalling).
- **Management plane:** *plane management* looks after the whole system; *layer management* looks after each layer.

**1. Physical layer**

| Sublayer | Functions |
|-------------------------------|----------------------------------------------|
| **TC** (transmission convergence) | finds cell boundaries, makes and checks HEC, adds idle cells, fits cells into frames (SONET/SDH) |
| **PMD** (physical medium dependent) | bit timing, line coding, fibre or copper |

**2. ATM layer** (same for all services)

- Adds and removes the **5-byte header**.
- **Switches cells** using **VPI/VCI** and changes these values at each switch.
- Multiplexes many connections on one link.
- Generic flow control at the UNI; marks cell loss priority (CLP).

```stack
# ATM cell: 53 bytes (UNI header shown)
GFC (4 bits) | VPI (8) | VCI (16) | PT (3) | CLP (1) | HEC (8) | Payload: 48 bytes{2}
```

**3. ATM adaptation layer (AAL)** (only in the end systems)

- **CS (convergence sublayer):** timing, error handling, for each type of service.
- **SAR (segmentation and reassembly):** cuts data into 48-byte pieces and joins them again.

| AAL type | Bit rate | Timing | Use |
|---|---|---|---|
| AAL1 | constant | needed | voice, circuit emulation |
| AAL2 | variable | needed | compressed voice and video |
| AAL3/4 | variable | not needed | data |
| AAL5 | variable | not needed | IP and LAN data (most used) |

```dot
rankdir=LR; d[label="User data"];a[label="AAL\ncut into 48 bytes"];t[label="ATM layer\n+ 5-byte header"];p[label="Physical\nbits on fibre"];s[label="ATM switches\n(ATM + physical only)",fillcolor="#fefcbf"];r[label="Receiver\nAAL joins the data"];
d->a->t->p->s->r;
```

**Benefits:** small fixed cells give fast hardware switching and low delay; one network for all traffic; QoS for each connection.

### Q12 (A). Explain the different congestion control mechanisms used in Frame Relay networks. <span class="m">12 Marks</span>

Frame Relay has no flow control inside the network, so the network and the users must control congestion together.

| Mechanism | Type | Who acts |
|---|---|---|
| Discard strategy (DE bit, CIR) | recovery | network drops frames |
| BECN | explicit, avoidance | source slows down |
| FECN | explicit, avoidance | destination tells the source |
| Implicit | recovery | end system sees the loss |

<div class="ref">Write <b>Jan 2026 Q12 (B)</b>.</div>

### Q12 (B). Define a queuing model. Explain why queuing models are used in computer networks. <span class="m">12 Marks</span>

**Definition:** a **queuing model** is a mathematical model of a waiting line. Items (packets) arrive, wait in a queue if the server is busy, get service and leave. From the **arrival rate λ** and **service rate μ** it gives the delay, the queue length and the utilisation.

```dot
rankdir=LR; a[label="Packets arrive\nrate λ",shape=plaintext,style=""]; q[label="Queue (router buffer)\nwaiting time Tw",fillcolor="#fffbea",color="#b7791f"]; s[label="Server\n(output link)\ntime Ts",shape=circle]; d[label="Packets leave",shape=plaintext,style=""];
a->q->s->d;
```

**Parts:** arrival pattern, service time, number of servers, buffer size, queue discipline (FIFO, priority).
**Kendall's notation** A/B/N = arrivals / service / servers:

| Model | Meaning | Use in networks |
|---------|----------------------------------------------|-----------------------------------|
| M/M/1 | random arrivals, exponential service, 1 server | router output link |
| M/D/1 | fixed service time | ATM link (equal cells) |
| M/M/N | N servers | several parallel links, server farm |

**M/M/1 formulas:** ρ = λ/μ; number in system L = ρ/(1 − ρ); time in system T = T<sub>s</sub>/(1 − ρ); waiting time T<sub>w</sub> = ρT<sub>s</sub>/(1 − ρ). *Little's law:* L = λT.

**Why they are used in computer networks:**

1. **Traffic is random:** packets come in bursts, so a queue forms even when the average load is below the capacity.
2. **Delay is not linear:** it rises sharply after about 80% load; simple estimates fail.
3. **Predict performance** before building or changing a network.
4. **Link capacity planning:** how fast must the link be for a given delay?
5. **Buffer sizing:** P(more than N in system) = ρ<sup>N+1</sup> gives the chance of overflow.
6. **Congestion control and QoS:** fix safe load limits and compare FIFO, priority and fair queuing.
7. **Cheap and quick** compared with trial and error or long simulation.

**Example:** packets of 8000 bits, link 2 Mbps, so T<sub>s</sub> = 4 ms and μ = 250/s.

| Case | λ | ρ | T |
|-------------------------------------|---------|---------|---------------|
| Today | 150/s | 0.6 | 4/0.4 = **10 ms** |
| Traffic grows by 50% | 225/s | 0.9 | 4/0.1 = **40 ms** |
| Same traffic, link 4 Mbps (T<sub>s</sub> = 2 ms) | 225/s | 0.45 | 2/0.55 = **3.6 ms** |

Traffic grew by only half but the delay became **4 times**. The model shows that a 4 Mbps link solves it, before any money is spent.

```plot
r=np.linspace(0,0.95,200);ax.plot(r,4/(1-r),lw=2)
for x,s in ((0.6,'today: 10 ms'),(0.9,'after growth: 40 ms')): ax.plot(x,4/(1-x),'o',color='#c53030');ax.annotate(s,(x,4/(1-x)),xytext=(-105,4),textcoords='offset points',fontsize=9)
ax.set_xlabel('Load ρ');ax.set_ylabel('Delay T (ms)');ax.set_ylim(0,60)
```

**Limits:** real traffic is more bursty than Poisson, so the results are estimates; simulation is used for complex networks.

### Q13 (A). Explain the steps involved in KARN's Algorithm for updating the Retransmission Timeout (RTO). <span class="m">12 Marks</span>

**RTO** is the time TCP waits for an ACK before it sends a segment again. It is worked out from measured round-trip times (RTT).

**The problem (retransmission ambiguity):** after a retransmission, an ACK arrives. Is it for the **first copy** or the **second copy**? TCP cannot tell, so the RTT may be wrong.

```mermaid
sequenceDiagram
  participant S as Sender
  participant R as Receiver
  S->>R: Segment 1 (first copy)
  Note over S: RTO expires
  S->>R: Segment 1 (second copy)
  R->>S: ACK for segment 1
  Note over S: ACK of which copy? RTT is not clear
```

- If it is taken as the first copy: RTT comes out **too large**, RTO becomes too long.
- If it is taken as the second copy: RTT comes out **too small**, RTO becomes too short and more useless copies are sent.

**Karn's algorithm - steps:**

1. **Send** the segment, start the timer with the present RTO.
2. **ACK comes before the timeout** (no retransmission): take the RTT and update RTO by Jacobson's formulas (below).
3. **Timeout:** send the segment again and **double the RTO** (exponential back-off): RTO = 2 × RTO.
4. **ACK of a retransmitted segment:** **do not use its RTT**. SRTT and SDEV stay the same.
5. **Keep the backed-off RTO** for the next segments.
6. When an ACK arrives for a segment that was **not retransmitted**, go back to step 2: measure RTT and work out RTO normally again.

**Jacobson's formulas (step 2):**

- Err = RTT − SRTT
- SRTT = SRTT + Err/8
- SDEV = SDEV + (|Err| − SDEV)/4
- **RTO = SRTT + 4 × SDEV**

```dot
rankdir=TB; node[margin="0.1,0.05"]; a[label="Send segment, start timer (RTO)"];q[label="ACK before\ntimeout?",shape=diamond,style=filled,fillcolor="#fefcbf"];b[label="Resend segment\nRTO = 2 × RTO",fillcolor="#fed7d7"];c[label="Was it\nretransmitted?",shape=diamond,style=filled,fillcolor="#fefcbf"];d[label="Ignore this RTT\nkeep the backed-off RTO"];e[label="Update SRTT, SDEV\nRTO = SRTT + 4 SDEV",fillcolor="#c6f6d5"];
a->q; q->b[label=" no"]; b->q[constraint=false]; q->c[label=" yes"]; c->d[label=" yes"]; c->e[label=" no"];
```

**Example:** SRTT = 100 ms, SDEV = 10 ms, so RTO = 100 + 40 = **140 ms**.

| Event | RTT used? | RTO |
|----------------------------------|--------------|----------------------------------------------|
| Segment 1 sent | - | 140 ms |
| No ACK in 140 ms, sent again | - | 2 × 140 = **280 ms** |
| ACK for segment 1 comes | **no** (ambiguous) | stays 280 ms |
| Segment 2 sent once, ACK in 120 ms | **yes** | Err = 20, SRTT = 102.5, SDEV = 12.5, RTO = **152.5 ms** |

**Advantages:** no wrong RTT samples; doubling the RTO reduces the load when the network is congested; simple. It is used in all TCP versions.
**Limit:** while segments keep being retransmitted, RTO is not updated. The **TCP timestamp option** solves this, as each ACK shows which copy it answers.

### Q13 (B). Discuss the different challenges of implementing ABR traffic management in large-scale ATM networks. <span class="m">12 Marks</span>

**ABR** promises each connection its MCR and shares the spare capacity. The source changes its rate from the feedback in **RM cells**. This closed loop works well in a small network, but becomes difficult when distances, speeds and the number of connections are large.

```dot
rankdir=LR; s[label="Source"];w1[label="Switch 1"];w2[label="Switch 2\n(congested)",fillcolor="#fed7d7"];w3[label="Switch n"];d[label="Destination"];
s->w1->w2->w3->d[label="data + FRM"]; d->w3->w2->w1->s[label="BRM feedback",color="#c05621",fontcolor="#c05621"];
```

**Challenges and remedies:**

| Challenge | Why it is difficult | Remedy |
|----------------------------|----------------------------------------------|----------------------------------------------|
| **1. Feedback delay** | the news of congestion reaches the source after one round trip | shorter loops (VS/VD), larger buffers |
| **2. Fairness** | a connection crossing many switches is marked more often and gets less (**beat-down problem**) | explicit rate (ER), max-min fair share |
| **3. Changing spare capacity** | CBR and VBR traffic comes first, so the ABR share keeps changing | measure the load often, keep a small margin (target 90 to 95%) |
| **4. Switch complexity** | fair share must be worked out for thousands of VCs at very high speed | simple algorithms such as ERICA, in hardware |
| **5. Large buffers** | cells already on the way must be stored | per-VC queues, limits on ICR |
| **6. Parameter tuning** | RIF, RDF and ICR: large values cause swings, small values waste capacity | tune for distance and speed |
| **7. Different vendors** | some switches give only a congestion bit, others give ER | follow ATM Forum TM 4.0 |
| **8. RM cell overhead and loss** | 1 in 32 cells (about 3%) is control; lost RM cells delay the action | source lowers its rate if RM cells do not return |
| **9. Multicast** | many receivers send feedback to one source | join the BRM cells at branch points |
| **10. TCP over ABR** | two control loops (window and rate) disturb each other | enough edge buffer, tuned timers |

**Example of feedback delay:** 155 Mbps link, round trip 30 ms.
Data on the way = 155 × 10⁶ × 0.03 = 4.65 Mb, and 4.65 Mb / 424 bits ≈ **11,000 cells**. All these cells arrive before the source can react.

**VS/VD (virtual source / virtual destination):** a switch acts as destination for one side and source for the next. The long loop is cut into short loops, so each part reacts fast.

```dot
rankdir=LR; s[label="Source"];v[label="Switch with\nVD | VS",fillcolor="#c6f6d5"];d[label="Destination"];
s->v[label="loop 1: data"]; v->s[label="BRM",color="#c05621",fontcolor="#c05621"]; v->d[label="loop 2: data"]; d->v[label="BRM",color="#c05621",fontcolor="#c05621"];
```

**Conclusion:** ABR uses the link well and loses few cells, but it needs costly switches and careful tuning. So large networks often use **UBR with EPD** or **GFR**, which are simpler.

### Q14 (A). Illustrate the fundamental concept of Bit-Rate Fair Queuing (BRFQ) in ATM networks. How does it ensure fair bandwidth allocation among competing connections? <span class="m">12 Marks</span>

**BRFQ** (bit-round fair queuing) is a packet version of **processor sharing**. Processor sharing sends **one bit from each active queue in turn**. This is fully fair but cannot be built. BRFQ works out **when each packet would finish** in that ideal scheme and sends the packet that finishes first.

```dot
rankdir=LR; c1[label="VC 1 queue"];c2[label="VC 2 queue"];c3[label="VC 3 queue"];f[label="Find finish number F\nof each packet",fillcolor="#fefcbf"];s[label="Send the\nsmallest F",shape=circle];l[label="Output link",shape=plaintext,style=""];
{c1,c2,c3}->f->s->l;
```

**Terms:**

- **Round number R(t):** number of bit-by-bit rounds completed up to time t. With more active queues, R grows slower.
- P<sub>i</sub> = length of packet i, S<sub>i</sub> = start round, F<sub>i</sub> = finish round.

**Formulas:**

- S<sub>i</sub> = max(F<sub>i−1</sub>, R(t<sub>i</sub>))
- **F<sub>i</sub> = S<sub>i</sub> + P<sub>i</sub>**

**Steps:**

1. Put each arriving packet in the queue of its own connection.
2. Work out its F.
3. When the link is free, send the packet with the **smallest F**.
4. A packet being sent is not interrupted.

**Example:** all packets arrive at R = 0; the link sends 1 bit per unit time.

| Connection | Packet | Length | S | F | Order | Sent during |
|---|---|---|---|---|---|---|
| A | A1 | 300 | 0 | 300 | 4th | 400 - 700 |
| B | B1 | 100 | 0 | **100** | 1st | 0 - 100 |
| B | B2 | 100 | 100 | 200 | 2nd | 100 - 200 |
| C | C1 | 200 | 0 | 200 | 3rd | 200 - 400 |

FIFO could send the long packet A1 first and make all others wait 300 units. Here the short packets go first, in the same order in which the ideal bit-by-bit scheme would finish them.

**In ATM networks:** every cell has the **same size (53 bytes)**, so P is the same for all. The finish number becomes S + 1 cell, and BRFQ works like **one cell from each VC in turn**. It is simple to build in the switch.

**How it ensures fair bandwidth:**

1. **Separate queue for each connection:** a greedy VC fills only its own queue; others are not affected.
2. **Counts bits, not packets:** long packets get no extra bandwidth.
3. **Equal share:** with N active connections each gets at least **C/N**.
4. **Unused share is given to others** (max-min fairness).
5. **No saving of credit:** the max( ) in S stops an idle connection from claiming past time.
6. **Low delay for small users:** short or slow flows have a small F.

**Fair share example:** link 150 Mbps; VCs ask for 20, 60 and 100 Mbps. Equal share is 50. VC 1 needs only 20, so the remaining 130 is split: VC 2 gets **60**, VC 3 gets **70**. Total = 150.

| Scheme | Fair with different packet sizes | Can be built | Weights |
|---|---|---|---|
| FIFO | no | yes | no |
| Fair queuing (round robin) | no | yes | no |
| Processor sharing | yes | no | no |
| **BRFQ** | **yes** | **yes** | no |
| WFQ | yes | yes | yes |

**Limits:** needs a queue and a finish number for every connection; all get equal shares. **WFQ** adds weights: F = S + P/w.

### Q14 (B). Explain the basic concept of Random Early Detection. Why is it considered a proactive congestion avoidance mechanism in networks? <span class="m">12 Marks</span>

**RED (Random Early Detection)**, by Floyd and Jacobson, is a queue management method for routers. It watches the **average queue length** and **drops or marks a few packets at random before the queue becomes full**. TCP sources take the loss as a warning and slow down.

**Why it is needed - problems of tail drop** (drop only when the queue is full):

- Many TCP flows lose packets together, slow down together and speed up together (**global synchronisation**), so the link is overloaded and then idle.
- The queue stays full, so the delay is long.
- Bursty flows lose many packets at once.

**Working:**

```dot
rankdir=LR; p[label="Packet\narrives"];a[label="Find average\nqueue avg"];q[label="Compare avg\nwith THmin, THmax",fillcolor="#fefcbf"];n[label="Queue it",fillcolor="#c6f6d5"];m[label="Drop or mark with\nprobability Pa",fillcolor="#feebc8"];x[label="Drop it",fillcolor="#fed7d7"];
p->a->q; q->n[label="avg < THmin"]; q->m[label="in between"]; q->x[label="avg ≥ THmax"];
```

1. **Average queue:** avg = (1 − w)·avg + w·q, with small w (0.002), so short bursts are ignored.
2. **avg < THmin:** no congestion, queue the packet.
3. **THmin ≤ avg < THmax:** congestion is starting. Drop with probability
P<sub>b</sub> = P<sub>max</sub> × (avg − THmin)/(THmax − THmin), and P<sub>a</sub> = P<sub>b</sub>/(1 − count × P<sub>b</sub>).
4. **avg ≥ THmax:** heavy congestion, drop every packet.

```plot
q=np.linspace(0,10,200);p=np.where(q<3,0,np.where(q<7,0.1*(q-3)/4,1))
ax.plot(q,p,lw=2);ax.axvline(3,ls=':',color='gray');ax.axvline(7,ls=':',color='gray')
ax.text(1.5,0.5,'no drop',ha='center',fontsize=9);ax.text(5,0.5,'early random\ndrop',ha='center',fontsize=9);ax.text(8.5,0.5,'drop all',ha='center',fontsize=9)
ax.set_xticks([3,7]);ax.set_xticklabels(['THmin','THmax']);ax.set_yticks([0,0.1,1]);ax.set_yticklabels(['0','Pmax','1'])
ax.set_xlabel('Average queue length');ax.set_ylabel('Drop probability')
```

**Example:** THmin = 5, THmax = 15, P<sub>max</sub> = 0.1. At avg = 8, P<sub>b</sub> = 0.1 × 3/10 = 0.03, so about 3 packets in 100 are dropped, while the buffer still has room.

**Why RED is proactive (acts before congestion):**

1. **Early:** it acts when avg crosses THmin, not when the buffer overflows.
2. **Uses the trend:** the average shows congestion that is building up, not a short burst.
3. **Gives a warning:** a few drops (or **ECN marks**) make TCP sources cut their windows in time.
4. **Gradual:** the drop chance rises slowly with the queue.
5. **Random:** sources slow down at different times, so there is no global synchronisation.
6. **Keeps free buffer** for bursts, so forced drops are rare and delay is low.

| Point | Tail drop (reactive) | RED (proactive) |
|---|---|---|
| Acts when | queue is full | average passes THmin |
| Queue and delay | long | short |
| Drops | many together | few, spread out |
| Synchronisation | yes | avoided |
| Bursty traffic | punished | treated fairly |

**Benefits:** high link use with low delay, fairness (a flow sending more loses more).
**Limits:** THmin, THmax, P<sub>max</sub> and w are hard to tune; no use with UDP flows that ignore loss. **WRED** uses different thresholds for each class.

### Q15 (A). Describe the fundamental operation of RSVP with an example. <span class="m">12 Marks</span>

**RSVP (Resource Reservation Protocol)** lets a receiver reserve bandwidth and buffers in every router on the path, for a unicast or multicast flow. A flow is identified by its **session**: destination address, protocol and port.

**Two main messages:**

- **PATH** (sender → receivers): carries the traffic details (**Tspec**). Each router stores the address of the **previous hop**.
- **RESV** (receiver → sender): carries the **flow descriptor = flowspec** (how much QoS) **+ filter spec** (which packets). It goes back along the same path and makes the reservation.

**Operation:**

1. The receiver joins the multicast group (IGMP).
2. The sender sends **PATH** to the group address.
3. Each router saves the path state and forwards PATH.
4. The receiver sends **RESV** with the QoS it wants.
5. Each router does **admission control** (is there enough capacity?) and **policy control** (is this user allowed?).
6. If both pass, it sets its **classifier** and **scheduler** and sends RESV to the previous hop. If not, it returns **ResvErr**.
7. Where branches join, requests are **merged** and only the largest goes up.
8. Data flows with the reserved quality. PATH and RESV are repeated about every 30 s (**soft state**); **PathTear / ResvTear** end it at once.

**Example:** a college streams a class. Sender S needs 2 Mbps for HD video. Student A wants 2 Mbps (HD), student B wants 1 Mbps (SD). Each link can reserve 10 Mbps.

```dot
rankdir=LR; s[label="Sender S"];r1[label="Router R1"];r2[label="Router R2\n(merges)",fillcolor="#fefcbf"];a[label="Student A\nwants 2 Mbps"];b[label="Student B\nwants 1 Mbps"];
s->r1[label="PATH"]; r1->r2[label="PATH"]; r2->a[label="PATH"]; r2->b[label="PATH"];
a->r2[label="RESV 2",color="#c05621",fontcolor="#c05621"]; b->r2[label="RESV 1",color="#c05621",fontcolor="#c05621"]; r2->r1[label="RESV 2",color="#c05621",fontcolor="#c05621"]; r1->s[label="RESV 2",color="#c05621",fontcolor="#c05621"];
```

| Link | Reserved | Reason |
|---|---|---|
| R2 → A | 2 Mbps | A's request |
| R2 → B | 1 Mbps | B's request |
| R1 → R2 | **2 Mbps** | larger of 2 and 1, not the sum 3 |
| S → R1 | 2 Mbps | forwarded by R1 |

- If only 1 Mbps were free on R2 → A, admission control fails and A gets **ResvErr**.
- When B leaves, its RESV stops and R2 frees the 1 Mbps after the timeout.

**Inside each router:**

```dot
rankdir=LR; i[label="Packets in",shape=plaintext,style=""];c[label="Classifier\n(which flow?)"];q[label="Reserved queue",fillcolor="#c6f6d5"];b[label="Best-effort queue"];s[label="Scheduler\n(WFQ)",shape=circle];o[label="Out",shape=plaintext,style=""];
r[label="RSVP + admission\n+ policy control",fillcolor="#fefcbf"];
i->c; c->q->s->o; c->b->s; r->c[style=dashed]; r->s[style=dashed];
```

**Reservation styles:** wildcard filter (all senders share one), fixed filter (one for each sender), shared explicit (listed senders share one).

**Merits:** each receiver gets what it needs; follows route changes by itself; merging saves bandwidth.
**Limit:** every router keeps state for every flow, so it does not suit the core of the Internet.

### Q15 (B). Explain the concept of RTCP Packet Types. <span class="m">12 Marks</span>

**RTCP (RTP Control Protocol)** is the control partner of RTP. All members of a session send RTCP packets from time to time to report quality and identity. It runs over UDP on the port next to RTP and uses at most 5% of the bandwidth.

**There are five packet types:**

| Type | Name | Number | Sent by | Purpose |
|---------|-------------------|---------|-------------------|--------------------------------|
| **SR** | Sender report | 200 | active senders | sending and receiving statistics |
| **RR** | Receiver report | 201 | receivers only | receiving statistics |
| **SDES** | Source description | 202 | all | name and details of the source |
| **BYE** | Goodbye | 203 | a member who leaves | ends its part |
| **APP** | Application defined | 204 | applications | experiments, new features |

**Common header:**

```stack
# RTCP common header (first 8 bytes)
V (2 bits) | P (1) | RC (5) | Packet type (8){2} | Length (16){2}
SSRC of the sender (32 bits)
```

V = version 2, P = padding, RC = number of report blocks, packet type = 200 to 204.

**1. Sender report (SR)**

```stack
# Sender report
Header + SSRC of sender
Sender information: NTP time | RTP timestamp | Packets sent | Bytes sent
Report block for source 1
Report block for source 2 ...
```

- **NTP time with RTP timestamp** lets the receiver match audio and video (**lip-sync**).
- Packets and bytes sent show the sending rate.

**2. Receiver report (RR):** the same as SR but **without the sender information**. Each report block has:

| Field | Tells |
|-----------------------|---------------------------------------------|
| Fraction lost | loss since the last report |
| Total packets lost | loss since the start |
| Highest sequence number | how far the data has arrived |
| Interarrival jitter | change in delay |
| Last SR time | when the last sender report was sent |
| Delay since last SR | how long the receiver kept it before replying |

**Round-trip time** = arrival time of the report − last SR time − delay since last SR.

**3. Source description (SDES):** a list of items: **CNAME** (must, e.g. meena@college.edu), NAME, EMAIL, PHONE, LOC, TOOL, NOTE. SSRC may change after a restart, but CNAME stays the same.

**4. BYE:** says that a source has left, with an optional reason such as "class over". Others then remove it from the list.

**5. APP:** four-letter name + data, for the application's own use.

**Compound packet:** RTCP packets are sent together in one UDP packet. It starts with SR or RR and must have SDES with CNAME.

```stack
# One UDP packet
SR or RR{2} | SDES (CNAME){2} | BYE (only when leaving){1}
```

**Example (online class):**

```mermaid
sequenceDiagram
  participant T as Teacher
  participant S as Student
  T->>S: RTP audio and video
  T->>S: SR (time, 5000 packets sent) + SDES
  S->>T: RR (loss 8%, jitter 40 ms) + SDES
  Note over T: lowers the video quality
  S->>T: RR (loss 1%)
  S->>T: BYE (student leaves)
```

**Use of the reports:** the sender changes its coding rate, a manager finds which receiver has trouble, and members know who is present.
**Interval:** reports are sent about every 5 s or more; the gap grows with the number of members, so RTCP stays within 5%.
