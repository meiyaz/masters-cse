@@ 1 2 | What is a Wireless LAN? Name its IEEE standard.
A **Wireless LAN (WLAN)** connects devices in a limited area using radio instead of cables. Its standard is **IEEE 802.11** (Wi-Fi: 802.11a/b/g/n/ac/ax), using CSMA/CA for medium access.

@@ 1 2 | What is Fibre Channel?
**Fibre Channel** is a high-speed (1–128 Gbps) serial technology for connecting servers and **storage area networks (SANs)**. It supports point-to-point, arbitrated loop and switched fabric topologies over fibre or copper.

@@ 2 2 | What is backpressure in congestion control?
**Backpressure** is a hop-by-hop congestion control method: a congested node stops accepting packets from its upstream neighbour, which then slows down and in turn pushes back towards the source.

@@ 2 2 | What is a choke packet?
A **choke packet** is a control packet sent by a congested router (or the destination) directly to the **source**, asking it to reduce its sending rate (e.g. ICMP Source Quench).

@@ 3 2 | What is slow start in TCP?
**Slow start** begins with a congestion window of 1 segment and **doubles cwnd every RTT** (adds one segment per ACK) until it reaches the threshold (ssthresh) or loss occurs; then congestion avoidance (linear increase) takes over.

@@ 3 2 | What is the purpose of the Generic Cell Rate Algorithm (GCRA)?
**GCRA** checks whether ATM cells **conform** to the traffic contract (PCR, CDVT, SCR, burst size). It is used for usage parameter control (policing) and traffic shaping; non-conforming cells are tagged (CLP = 1) or dropped.

@@ 4 2 | What is Differentiated Services (DiffServ)?
**DiffServ** gives QoS by marking each packet's **DS field (DSCP)** at the network edge; core routers treat packets by class using **per-hop behaviours (PHBs)** such as Expedited Forwarding and Assured Forwarding. It scales well since no per-flow state is kept.

@@ 4 2 | What is Weighted Fair Queuing (WFQ)?
**WFQ** keeps a separate queue per flow and serves them in proportion to assigned **weights**, so each flow gets a guaranteed share of bandwidth and bursty flows cannot starve others.

@@ 4 2 | Differentiate guaranteed service and controlled load service in IntServ.
- **Guaranteed service:** firm bounds on bandwidth and **maximum delay**, no queuing loss; for hard real-time traffic.
- **Controlled load:** service close to an **unloaded best-effort network**, no fixed delay bound; for adaptive real-time applications.

@@ 5 2 | What is RSVP?
**RSVP (Resource ReSerVation Protocol)** is a signalling protocol used by receivers to **reserve resources** (bandwidth, buffers) along a path for a flow. It is receiver-initiated and uses soft state (PATH and RESV messages refreshed periodically).

@@ 5 2 | What is MPLS?
**MPLS (Multiprotocol Label Switching)** forwards packets using short fixed-length **labels** instead of IP lookups. Label switching routers swap labels along a label switched path, enabling fast forwarding, traffic engineering, QoS and VPNs.

@@ 5 2 | What is RTP? Name its companion protocol.
**RTP (Real-time Transport Protocol)** carries real-time audio and video over UDP, adding **sequence numbers, timestamps and payload type** for playback. Its companion **RTCP** sends periodic quality reports (loss, jitter) and participant information.
