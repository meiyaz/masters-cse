@unit LIST OF EXPERIMENTS
@topic 1a. TCP sockets
- Server: socket → bind → listen → accept → read/write → close. Client: socket → connect → write/read → close. Example: echo or date-time server (Java ServerSocket/Socket or C BSD sockets).

@topic 1b. UDP sockets
- DatagramSocket/DatagramPacket (Java) or sendto/recvfrom (C); no connection; example: UDP echo or time server.

@topic 1c. Applications using sockets
- File transfer, simple chat, remote command execution over TCP; handle multiple clients with threads.

@topic 2. Simulation of sliding window protocol
- Go-Back-N or Selective Repeat: window size N, sequence numbers, timers; simulate lost frames/ACKs and show retransmissions.

@topic 4. Simulation of routing protocols
- Distance vector (Bellman–Ford, exchange tables with neighbours) and link state (Dijkstra over full topology); print routing tables.

@topic 5. Applications: DNS / HTTP / e-mail / multi-user chat
- DNS: map names to IPs (InetAddress or a lookup table server); HTTP: simple GET client or server; SMTP client; multi-user chat with a thread per client and broadcast.

@topic 6. Simulation of network management protocols
- SNMP concepts: manager, agent, MIB, GET/SET/TRAP; simulate an agent answering GET requests for interface counters.

@topic 7. Study of network simulator packages (OPNET, NS-2, etc.)
- NS-2: OTcl scripts define nodes, links (bandwidth, delay, queue), agents (TCP/UDP) and applications (FTP/CBR); output trace file and NAM animation; analyse throughput, delay and drops with awk.
