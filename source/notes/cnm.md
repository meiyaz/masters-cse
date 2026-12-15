@unit HIGH SPEED NETWORKS
@topic Network hardware and network software
- **Hardware view:** by transmission — broadcast links vs point-to-point links; by scale — PAN, LAN, MAN, WAN, internetwork. Devices: NIC, hub/repeater (layer 1), switch/bridge (layer 2), router (layer 3), gateway.
- **Software view:** protocols organised as **layers**; each layer offers **services** to the layer above through an **interface**; peers talk using a **protocol**; data passes down with headers added (encapsulation).
- Service types: **connection-oriented** (setup, transfer, release — like a phone call) vs **connectionless** (each packet independent — like post); reliable vs unreliable.

@topic OSI and TCP/IP reference models | c1:Q8 (A); a1:A-I Q1
- OSI 7 layers: physical, data link, network, transport, session, presentation, application. TCP/IP 4 layers: link, internet (IP), transport (TCP/UDP), application.
- OSI = model first; TCP/IP = protocols first, the Internet's basis.

@topic Frame Relay networks | c1:Q2; a1:A-I Q2
- Layer-2 virtual-circuit WAN; variable frames; 10-bit **DLCI**; no hop-by-hop error/flow control (bad frames dropped); congestion bits FECN, BECN, DE; CIR for rate guarantees.

@topic ATM: protocol architecture, logical connections, cell | c1:Q1; c1:Q5 (A); c1:Q5 (B); c1:Q6 (A)
- 53-byte cells (5 header + 48 payload). Planes: user, control, management. Layers: physical, ATM, AAL.
- **VCC** inside **VPC**; switching on VPI/VCI. Header: GFC (UNI only), VPI (8/12 bits), VCI 16, PT 3, CLP 1, HEC 8.

@topic ATM service categories and AAL | c1:Q8 (B)
- CBR, rt-VBR, nrt-VBR, ABR, UBR, GFR. AAL1 (CBR, circuit emulation), AAL2 (low-rate voice), AAL3/4 (data with per-cell overhead), **AAL5** (IP data, 8-byte trailer with CRC-32).

@topic High-speed LANs: Fast Ethernet, Gigabit Ethernet, Fibre Channel | c1:Q6 (B); c1:Q9 (A); a1:A-I Q3
- Fast Ethernet 100 Mbps (100BASE-TX/FX/T4); Gigabit 1 Gbps (SX/LX/CX/T, carrier extension, frame bursting).
- Fibre Channel: FC-0 to FC-4 layers, point-to-point, arbitrated loop, switched fabric; used in SANs.

@topic Wireless LANs | c1:Q9 (A)
- IEEE 802.11: BSS, ESS, access points; CSMA/CA with ACKs; RTS/CTS for hidden terminals; DCF and PCF.

@unit CONGESTION AND TRAFFIC MANAGEMENT
@topic Queuing analysis and queuing models | c1:Q4; c1:Q7 (B); a1:A-I Q4
- Parameters λ, Tₛ, ρ = λTₛ; Kendall notation; M/M/1, M/D/1, M/G/1, M/M/N.
- **Little's law** r = λTᵣ. M/M/1: Tᵣ = Tₛ/(1 − ρ) — delay explodes as ρ → 1.

@topic Single-server queues | c1:Q7 (B)
- One server, FIFO, infinite buffer; ρ < 1 for stability; L = ρ/(1 − ρ), W = 1/(μ − λ).

@topic Effects of congestion | c1:Q3; c1:Q7 (A); a1:A-I Q5
- Throughput rises linearly, levels off, then **collapses**; delay rises without bound; retransmissions waste capacity.

@topic Congestion control and traffic management | c1:Q9 (B)
- Backpressure, choke packets, implicit and explicit (backward/forward, binary, credit, rate) signalling.
- Traffic management: fairness, QoS, reservations, traffic shaping (leaky bucket, token bucket).

@topic Congestion control in packet-switching networks and Frame Relay | c1:Q9 (B)
- Frame Relay: discard strategy (DE first), FECN/BECN, CIR, committed burst Bc, excess burst Be.

@unit TCP AND ATM CONGESTION CONTROL
@topic TCP flow control and window management | c2:Q5 (A); a2:A-II Q1
- Credit (sliding window) scheme; receiver advertises rwnd; zero window + persist timer; silly window syndrome avoided by Nagle and Clark.

@topic TCP congestion control | a2:A-II Q1
- cwnd and ssthresh; slow start (exponential), congestion avoidance (linear), fast retransmit (3 dup ACKs), fast recovery (halve, not slow start). Sender limit = min(cwnd, rwnd).

@topic Retransmission timer, exponential RTO back-off, Karn's algorithm | c2:Q1; c2:Q5 (B); a2:A-II Q2
- Jacobson: SRTT, DEV, RTO = SRTT + 4·DEV. Back-off doubles RTO on each timeout. Karn: ignore samples of retransmitted segments.

@topic Performance of TCP over ATM | c2:Q6 (B)
- One lost cell kills a whole AAL5 packet → goodput collapse; fixed by PPD/EPD, per-VC fair buffering, ABR or GFR.

@topic ATM traffic and congestion control: requirements, attributes, framework | c2:Q6 (A); c2:Q8 (A); a2:A-II Q3
- Traffic descriptor PCR, SCR, MBS, CDVT, MCR; QoS: CLR, maxCTD, CDV. Controls by time scale: CAC, UPC/GCRA, selective discard, shaping, EFCI, frame discard.

@topic ABR traffic management | c2:Q2; c2:Q8 (B); a2:A-II Q4
- ACR between MCR and PCR; RM cells every 32 cells; CI/NI/ER feedback; RM cell fields; capacity allocation by binary or explicit-rate (ERICA) schemes.

@topic GFR traffic management | c2:Q8 (A)
- Frame-level guarantee of MCR; tagging, whole-frame discard, per-VC buffers and scheduling; F-GCRA.

@unit INTEGRATED AND DIFFERENTIATED SERVICES
@topic Integrated Services Architecture: approach, components, services | c2:Q3; c2:Q7 (A); c2:Q7 (B); a2:A-II Q5
- Per-flow QoS on IP; components: RSVP, admission control, management agent, routing, classifier, packet scheduler. Services: guaranteed, controlled-load, best-effort; TSpec/RSpec and token bucket.

@topic Queuing disciplines: FQ, PS, BRFQ, GPS, WFQ | c2:Q9 (A)
- FQ round robin per flow; PS ideal equal fluid share; BRFQ finish number F = S + P; GPS weighted fluid; WFQ F = S + P/w.

@topic Random Early Detection | c2:Q4; c2:Q9 (B); a3:A-III Q1
- Average queue with weight w_q; drop probability rises linearly between TH_min and TH_max; avoids global synchronisation.

@topic Differentiated Services | c2:Q9 (B); a3:A-III Q1
- 6-bit DSCP; SLA; boundary conditioning (classifier, meter, marker, shaper, dropper); PHBs: EF, AF (4 classes × 3 drop levels), default.

@unit PROTOCOLS FOR QoS SUPPORT
@topic RSVP: goals, characteristics, data flow | a3:A-III Q2
- Receiver-initiated, simplex, soft state, multicast-capable; session, flowspec (Tspec + Rspec), filter spec.

@topic RSVP operations and protocol mechanisms | a3:A-III Q3
- Path messages downstream, Resv upstream, merging; styles WF, FF, SE; PathTear, ResvTear, PathErr, ResvErr, ResvConf.

@topic MPLS: operations, label stacking, protocol details | a3:A-III Q4
- LER push, LSR swap, egress pop; FEC, LSP, LDP/RSVP-TE; 32-bit shim (label 20, TC 3, S 1, TTL 8); stacking for tunnels and VPNs.

@topic RTP: architecture, data transfer protocol, RTCP | a3:A-III Q5
- RTP over UDP; 12-byte header (seq no., timestamp, SSRC, CSRC); mixers and translators; RTCP SR, RR, SDES, BYE, APP; RTCP ≤ 5% of session bandwidth.
