@unit LIST OF EXPERIMENTS
@topic 1a. TCP sockets
**Aim.** Write a TCP client and server: the client sends a message and the server echoes it with the server's date and time.

**Concept.** **TCP** is connection-oriented and reliable: a connection is set up (three-way handshake), data arrives in order without loss or duplication, and the connection is released. A **socket** is an endpoint identified by IP address and port.

**Socket calls.**

| Server | Client |
|---|---|
| socket() create | socket() create |
| bind() to a port | |
| listen() for connections | |
| accept() a client (blocks) | connect() to server IP and port |
| read()/write() | write()/read() |
| close() | close() |

In Java, `ServerSocket(port)` does socket + bind + listen, `accept()` returns a `Socket`, and `new Socket(host, port)` connects. In C, the BSD calls are `socket(AF_INET, SOCK_STREAM, 0)`, `bind`, `listen`, `accept`, `connect`, `send/recv`, `close`.

**Program: server (Java).**

```java
import java.io.*;
import java.net.*;
import java.util.Date;

public class DateServer {
    public static void main(String[] args) throws IOException {
        try (ServerSocket ss = new ServerSocket(5000)) {          // socket + bind + listen
            System.out.println("Server waiting on port 5000");
            while (true) {
                try (Socket s = ss.accept();                       // accept a client
                     BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
                     PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
                    String msg = in.readLine();
                    System.out.println("Client says: " + msg);
                    out.println("ECHO: " + msg + " | server time: " + new Date());
                }
            }
        }
    }
}
```

**Program: client (Java).**

```java
import java.io.*;
import java.net.*;

public class DateClient {
    public static void main(String[] args) throws IOException {
        try (Socket s = new Socket("localhost", 5000);               // socket + connect
             PrintWriter out = new PrintWriter(s.getOutputStream(), true);
             BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()))) {
            out.println(args.length > 0 ? args[0] : "Hello");
            System.out.println("Reply: " + in.readLine());
        }
    }
}
```

**How to run.** `javac DateServer.java DateClient.java`, then `java DateServer` in one terminal and `java DateClient "Hi server"` in another.

**Sample output.**

```text
(server)  Server waiting on port 5000
          Client says: Hi server
(client)  Reply: ECHO: Hi server | server time: Sun Dec 20 16:59:43 IST 2026
```

**Result.** A connection was set up and the message was echoed back reliably with the server time.

**Viva questions.**

- What does accept() return? (A new socket for that client; the listening socket keeps listening.)
- Why bind only on the server? (Clients get a temporary port automatically.)
- What is the three-way handshake? (SYN, SYN-ACK, ACK.)

@topic 1b. UDP sockets
**Aim.** Write a UDP client and server: the server returns the received text in upper case.

**Concept.** **UDP** is connectionless and unreliable: each **datagram** is sent independently, with no handshake, no acknowledgement, no ordering and no retransmission. It has low overhead and is used for DNS, streaming, VoIP, games and SNMP. The application handles loss (e.g. with a timeout).

**Calls.** Java: `DatagramSocket`, `DatagramPacket`, `send()`, `receive()`. C: `socket(AF_INET, SOCK_DGRAM, 0)`, `bind` (server), `sendto()`, `recvfrom()`.

**Program: server (Java).**

```java
import java.net.*;

public class UdpServer {
    public static void main(String[] args) throws Exception {
        DatagramSocket ds = new DatagramSocket(6000);
        byte[] buf = new byte[1024];
        System.out.println("UDP server on port 6000");
        while (true) {
            DatagramPacket req = new DatagramPacket(buf, buf.length);
            ds.receive(req);                                        // no connection set-up
            String msg = new String(req.getData(), 0, req.getLength());
            System.out.println("From " + req.getAddress() + ":" + req.getPort() + " -> " + msg);
            byte[] reply = msg.toUpperCase().getBytes();
            ds.send(new DatagramPacket(reply, reply.length, req.getAddress(), req.getPort()));
        }
    }
}
```

**Program: client (Java).**

```java
import java.net.*;

public class UdpClient {
    public static void main(String[] args) throws Exception {
        DatagramSocket ds = new DatagramSocket();
        ds.setSoTimeout(2000);                                       // UDP may lose packets
        byte[] data = (args.length > 0 ? args[0] : "hello udp").getBytes();
        ds.send(new DatagramPacket(data, data.length, InetAddress.getByName("localhost"), 6000));
        byte[] buf = new byte[1024];
        DatagramPacket resp = new DatagramPacket(buf, buf.length);
        ds.receive(resp);
        System.out.println("Reply: " + new String(resp.getData(), 0, resp.getLength()));
        ds.close();
    }
}
```

**Sample output.**

```text
(server)  UDP server on port 6000
          From /127.0.0.1:51259 -> hello udp
(client)  Reply: HELLO UDP
```

**TCP versus UDP.**

| TCP | UDP |
|---|---|
| connection-oriented | connectionless |
| reliable, ordered | best effort, may lose or reorder |
| flow and congestion control | none |
| byte stream | message (datagram) boundaries kept |
| 20-byte header | 8-byte header |

**Result.** Datagrams were exchanged without a connection; the client uses a timeout in case the reply is lost.

**Viva questions.**

- How does the server know where to reply? (From the address and port in the received packet.)
- Why use UDP? (Low latency, small overhead, multicast, applications that tolerate loss.)

@topic 1c. Applications using sockets
**Aim.** Build socket applications: a file transfer program and a multi-client chat using threads.

**Concept.** Real servers must serve **many clients at once**. Options: a **thread per client** (simple, used here), a thread pool (`ExecutorService`), or non-blocking I/O with a selector. For file transfer, the protocol must say how much data follows (send the length first) so the receiver knows when the file ends.

**Program 1: file transfer server.** The client sends a file name; the server replies with the size and then the bytes.

```java
import java.io.*;
import java.net.*;

public class FileServer {
    public static void main(String[] args) throws IOException {
        try (ServerSocket ss = new ServerSocket(5001); Socket s = ss.accept();
             DataInputStream in = new DataInputStream(s.getInputStream());
             DataOutputStream out = new DataOutputStream(s.getOutputStream())) {
            File f = new File(in.readUTF());                   // client sends the file name
            if (!f.isFile()) { out.writeLong(-1); return; }
            out.writeLong(f.length());                         // size first, then the bytes
            try (FileInputStream fis = new FileInputStream(f)) { fis.transferTo(out); }
            System.out.println("Sent " + f.getName() + " (" + f.length() + " bytes)");
        }
    }
}
```

**File transfer client.**

```java
import java.io.*;
import java.net.*;

public class FileClient {
    public static void main(String[] args) throws IOException {
        try (Socket s = new Socket("localhost", 5001);
             DataOutputStream out = new DataOutputStream(s.getOutputStream());
             DataInputStream in = new DataInputStream(s.getInputStream())) {
            out.writeUTF(args[0]);
            long size = in.readLong();
            if (size < 0) { System.out.println("File not found on server"); return; }
            try (FileOutputStream fos = new FileOutputStream("received_" + args[0])) {
                byte[] buf = new byte[4096]; long left = size; int r;
                while (left > 0 && (r = in.read(buf, 0, (int) Math.min(buf.length, left))) > 0) { fos.write(buf, 0, r); left -= r; }
            }
            System.out.println("Received " + size + " bytes into received_" + args[0]);
        }
    }
}
```

**Sample output.**

```text
(client)  Received 18 bytes into received_notes.txt
(server)  Sent notes.txt (18 bytes)
```

The received file was compared with the original (`cmp`) and was identical.

**Program 2: multi-client chat server.** Each client gets its own thread; every message is broadcast to all clients.

```java
import java.io.*;
import java.net.*;
import java.util.*;

public class ChatServer {
    static final List<PrintWriter> clients = Collections.synchronizedList(new ArrayList<>());

    public static void main(String[] args) throws IOException {
        ServerSocket ss = new ServerSocket(7000);
        System.out.println("Chat server on port 7000");
        while (true) {
            Socket s = ss.accept();
            new Thread(() -> handle(s)).start();             // one thread per client
        }
    }
    static void handle(Socket s) {
        try (BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
             PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
            String name = in.readLine();
            clients.add(out);
            broadcast(name + " joined");
            String line;
            while ((line = in.readLine()) != null && !line.equals("bye"))
                broadcast(name + ": " + line);
            clients.remove(out);
            broadcast(name + " left");
        } catch (IOException e) { System.out.println("client error: " + e); }
    }
    static void broadcast(String msg) {
        System.out.println(msg);
        synchronized (clients) { for (PrintWriter w : clients) w.println(msg); }
    }
}
```

**Chat client.** One thread reads the keyboard and sends; another prints messages from the server.

```java
import java.io.*;
import java.net.*;

public class ChatClient {
    public static void main(String[] args) throws IOException {
        Socket s = new Socket("localhost", 7000);
        BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
        PrintWriter out = new PrintWriter(s.getOutputStream(), true);
        new Thread(() -> {                                     // print messages from others
            try { String m; while ((m = in.readLine()) != null) System.out.println(m); }
            catch (IOException e) { }
        }).start();
        BufferedReader kb = new BufferedReader(new InputStreamReader(System.in));
        System.out.print("Your name: ");
        String line;
        while ((line = kb.readLine()) != null) {             // first line is the name
            out.println(line);
            if (line.equals("bye")) break;
        }
        s.close();
    }
}
```

**Sample session (two clients, Asha and Ravi).**

```text
Chat server on port 7000
Asha joined
Ravi joined
Asha: hello all
Ravi: hi Asha
Asha left
Ravi left
```

**Other applications in this experiment.** Remote command execution (the server runs a received command with `ProcessBuilder` and returns its output; only for trusted lab use), and a simple calculator server.

**Result.** Files were transferred correctly, and several clients chatted at the same time through one server.

**Viva questions.**

- Why is the client list synchronised? (Several threads add, remove and iterate at the same time.)
- How else can a server handle many clients? (Thread pool, select/poll, Java NIO selectors.)
- How does the receiver know the file has ended? (The length is sent first.)

@topic 2. Simulation of sliding window protocol
**Aim.** Simulate the Go-Back-N sliding window protocol with lost frames.

**Concept.** **Sliding window** protocols let the sender transmit several frames before waiting for acknowledgements, improving link utilisation. Frames have sequence numbers; the **window** is the range of frames that may be outstanding.

- **Stop-and-wait**: window 1; send one frame and wait for its ACK.
- **Go-Back-N (GBN)**: sender window N; the receiver accepts only the **next in-order** frame and discards out-of-order frames; ACKs are **cumulative**. On a timeout, the sender **resends all frames from the oldest unacknowledged one**. With m-bit sequence numbers, N ≤ 2^m − 1.
- **Selective Repeat (SR)**: the receiver buffers out-of-order frames and ACKs each individually; the sender resends **only** the lost frames. Window ≤ 2^(m − 1).

**Algorithm (GBN simulation).**

1. base = 0, next = 0; while base < total:
2. Send frames while next < base + N.
3. The receiver accepts frame k only if k = expected; otherwise discards it and re-ACKs expected − 1.
4. If a cumulative ACK arrives, slide base to expected; otherwise (timeout), set next = base and resend.

**Program (Java).** 8 frames, window 4; the first transmissions of frames 2 and 5 are lost.

```java
import java.util.*;

// Go-Back-N ARQ simulation: window size N, frames lost with a fixed pattern.
public class GoBackN {
    public static void main(String[] args) {
        int total = 8, N = 4;
        Set<Integer> lostOnce = new HashSet<>(Arrays.asList(2, 5));  // first transmissions lost
        int base = 0, next = 0;                 // oldest unacknowledged frame, next to send
        int expected = 0;                       // receiver's next in-order frame
        while (base < total) {
            while (next < base + N && next < total) {   // send everything the window allows
                System.out.println("Sender: send frame " + next);
                if (lostOnce.remove(next)) System.out.println("   frame " + next + " LOST");
                else if (next == expected) {
                    System.out.println("   Receiver: frame " + next + " accepted, ACK " + next);
                    expected++;
                } else System.out.println("   Receiver: frame " + next + " out of order, discarded (re-ACK " + (expected - 1) + ")");
                next++;
            }
            if (expected > base) {              // cumulative ACK slides the window
                System.out.println("Sender: ACK up to " + (expected - 1) + ", window base -> " + expected);
                base = expected;
            } else {                            // timeout: go back N
                System.out.println("Sender: TIMEOUT on frame " + base + ", resend from " + base);
                next = base;
            }
        }
        System.out.println("All " + total + " frames delivered.");
    }
}
```

**Sample output.**

```text
Sender: send frame 0
   Receiver: frame 0 accepted, ACK 0
Sender: send frame 1
   Receiver: frame 1 accepted, ACK 1
Sender: send frame 2
   frame 2 LOST
Sender: send frame 3
   Receiver: frame 3 out of order, discarded (re-ACK 1)
Sender: ACK up to 1, window base -> 2
Sender: send frame 4
   Receiver: frame 4 out of order, discarded (re-ACK 1)
Sender: send frame 5
   frame 5 LOST
Sender: TIMEOUT on frame 2, resend from 2
Sender: send frame 2
   Receiver: frame 2 accepted, ACK 2
Sender: send frame 3
   Receiver: frame 3 accepted, ACK 3
Sender: send frame 4
   Receiver: frame 4 accepted, ACK 4
Sender: send frame 5
   Receiver: frame 5 accepted, ACK 5
Sender: ACK up to 5, window base -> 6
Sender: send frame 6
   Receiver: frame 6 accepted, ACK 6
Sender: send frame 7
   Receiver: frame 7 accepted, ACK 7
Sender: ACK up to 7, window base -> 8
All 8 frames delivered.
```

**Observation.** When frame 2 was lost, frames 3 and 4 were discarded although they arrived correctly, and had to be resent: GBN wastes bandwidth on errors, which Selective Repeat avoids at the cost of receiver buffering.

**Result.** All 8 frames were delivered in order despite losses.

**Viva questions.**

- Maximum GBN window with 3-bit sequence numbers? (7.) For SR? (4.)
- Why are GBN ACKs cumulative? (An ACK for k means all frames up to k arrived.)
- What is piggybacking? (Carrying an ACK inside a data frame going the other way.)

@topic 4. Simulation of routing protocols
**Aim.** Simulate distance vector and link state routing and print routing tables.

**Concept.**

- **Distance vector (DV)** (RIP): each router keeps a vector of best known distances to every destination and **exchanges it only with neighbours**. Update rule (Bellman–Ford): Dₓ(y) = min over neighbours v of [c(x, v) + Dᵥ(y)]. Simple, but slow to converge after failures (**count-to-infinity**, reduced by split horizon and poisoned reverse; RIP uses 16 as infinity).
- **Link state (LS)** (OSPF, IS-IS): each router **floods** link-state packets describing its links to **all** routers, so everyone has the full topology, then runs **Dijkstra's shortest path** algorithm locally. Faster convergence, more memory and computation.

**Network used.** Routers A–E with link costs A–B 2, A–C 5, A–D 1, B–C 3, B–D 2, C–D 3, C–E 1, D–E 1.

**Program (Java).**

```java
import java.util.*;

public class Routing {
    static final int INF = 999;
    static final String[] NAME = {"A", "B", "C", "D", "E"};
    static final int[][] COST = {          // link costs, INF = no direct link
        {0, 2, 5, 1, INF},
        {2, 0, 3, 2, INF},
        {5, 3, 0, 3, 1},
        {1, 2, 3, 0, 1},
        {INF, INF, 1, 1, 0}};

    public static void main(String[] args) {
        int n = COST.length;
        // ---- Distance vector (Bellman-Ford): each router repeatedly uses neighbours' vectors
        int[][] d = new int[n][n], hop = new int[n][n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { d[i][j] = COST[i][j]; hop[i][j] = COST[i][j] < INF ? j : -1; }
        boolean changed = true; int rounds = 0;
        while (changed) {
            changed = false; rounds++;
            for (int i = 0; i < n; i++)
                for (int v = 0; v < n; v++) {            // v is a neighbour of i
                    if (v == i || COST[i][v] >= INF) continue;
                    for (int j = 0; j < n; j++)
                        if (COST[i][v] + d[v][j] < d[i][j]) { d[i][j] = COST[i][v] + d[v][j]; hop[i][j] = v; changed = true; }
                }
        }
        System.out.println("Distance vector converged after " + rounds + " rounds");
        System.out.println("Routing table of A (destination, cost, next hop):");
        for (int j = 0; j < n; j++) System.out.println("  " + NAME[j] + "  " + d[0][j] + "  " + (j == 0 ? "-" : NAME[hop[0][j]]));

        // ---- Link state: A knows the whole topology and runs Dijkstra
        int src = 0; int[] dist = new int[n], prev = new int[n]; boolean[] done = new boolean[n];
        Arrays.fill(dist, INF); Arrays.fill(prev, -1); dist[src] = 0;
        for (int k = 0; k < n; k++) {
            int u = -1;
            for (int i = 0; i < n; i++) if (!done[i] && (u == -1 || dist[i] < dist[u])) u = i;
            done[u] = true;
            for (int v = 0; v < n; v++)
                if (COST[u][v] < INF && dist[u] + COST[u][v] < dist[v]) { dist[v] = dist[u] + COST[u][v]; prev[v] = u; }
        }
        System.out.println("Link state (Dijkstra) from A: destination, cost, path");
        for (int j = 0; j < n; j++) {
            Deque<String> path = new ArrayDeque<>();
            for (int x = j; x != -1; x = prev[x]) path.addFirst(NAME[x]);
            System.out.println("  " + NAME[j] + "  " + dist[j] + "  " + String.join("-", path));
        }
    }
}
```

**Sample output.**

```text
Distance vector converged after 3 rounds
Routing table of A (destination, cost, next hop):
  A  0  -
  B  2  B
  C  3  D
  D  1  D
  E  2  D
Link state (Dijkstra) from A: destination, cost, path
  A  0  A
  B  2  A-B
  C  3  A-D-E-C
  D  1  A-D
  E  2  A-D-E
```

**Observation.** Both methods agree: A reaches C at cost 3 through D (A–D–E–C), not directly at cost 5.

**DV versus LS.**

| Distance vector | Link state |
|---|---|
| shares distance vectors with neighbours | floods link states to all routers |
| knows only next hop and cost | knows the full topology |
| Bellman–Ford | Dijkstra |
| slow convergence, count-to-infinity | fast convergence |
| RIP | OSPF, IS-IS |

**Result.** The routing tables were computed and converged in 3 rounds for DV.

**Viva questions.**

- What is count-to-infinity? (After a failure, routers keep increasing distances via each other.)
- What is split horizon? (Do not advertise a route back to the neighbour you learnt it from.)
- Why does OSPF divide networks into areas? (To limit flooding and computation.)

@topic 5. Applications: DNS / HTTP / e-mail / multi-user chat
**Aim.** Implement simple DNS lookup, an HTTP client and server, and describe SMTP and multi-user chat.

**Concepts.**

- **DNS** maps host names to IP addresses using a distributed hierarchy (root, TLD, authoritative servers) over **UDP port 53** (TCP for large replies and zone transfers). Record types: A (IPv4), AAAA (IPv6), MX (mail), CNAME (alias), NS (name server). Queries are recursive (to the local resolver) or iterative (between servers).
- **HTTP** is a request-response protocol over **TCP port 80** (HTTPS: 443 with TLS). A request has a method line (`GET /index.html HTTP/1.1`), headers (Host is required in HTTP/1.1), a blank line and an optional body; the response has a status line (`HTTP/1.1 200 OK`), headers, a blank line and the body.
- **SMTP** sends mail over **TCP port 25** (587 for submission): commands HELO/EHLO, MAIL FROM, RCPT TO, DATA (end with a line containing "."), QUIT, with numeric replies (220, 250, 354, 221). POP3 (110) and IMAP (143) retrieve mail.
- **Multi-user chat**: a server with a thread per client broadcasts each message to all clients (see experiment 1c).

**Program (Java): DNS lookup, a name-table server, and an HTTP GET to a small HTTP server.**

```java
import java.io.*;
import java.net.*;
import java.util.*;

public class DnsHttp {
    public static void main(String[] args) throws Exception {
        // DNS: resolver lookups through the system resolver
        InetAddress local = InetAddress.getByName("localhost");
        System.out.println("localhost -> " + local.getHostAddress());
        // A simple name server simulation with a lookup table
        Map<String, String> zone = Map.of("www.example.edu", "10.0.0.10", "mail.example.edu", "10.0.0.25");
        for (String q : List.of("www.example.edu", "ftp.example.edu"))
            System.out.println("query " + q + " -> " + zone.getOrDefault(q, "NXDOMAIN"));

        // HTTP: a tiny server and a GET request to it over a TCP socket
        ServerSocket ss = new ServerSocket(8080);
        new Thread(() -> {
            try (Socket s = ss.accept();
                 BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
                 PrintWriter out = new PrintWriter(s.getOutputStream())) {
                String req = in.readLine(); String h; while (!(h = in.readLine()).isEmpty()) { }
                String body = "<h1>Hello from " + req.split(" ")[1] + "</h1>";
                out.print("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: " + body.length() + "\r\n\r\n" + body);
                out.flush();
            } catch (IOException e) { }
        }).start();
        try (Socket c = new Socket("localhost", 8080);
             PrintWriter out = new PrintWriter(c.getOutputStream());
             BufferedReader in = new BufferedReader(new InputStreamReader(c.getInputStream()))) {
            out.print("GET /index.html HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"); out.flush();
            String line; while ((line = in.readLine()) != null) System.out.println("  " + line);
        }
        ss.close();
    }
}
```

**Sample output.**

```text
localhost -> 127.0.0.1
query www.example.edu -> 10.0.0.10
query ftp.example.edu -> NXDOMAIN
  HTTP/1.1 200 OK
  Content-Type: text/html
  Content-Length: 31

  <h1>Hello from /index.html</h1>
```

**SMTP dialogue (example).**

```text
S: 220 mail.example.edu ESMTP
C: HELO client.example.edu
S: 250 Hello
C: MAIL FROM:<student@example.edu>
S: 250 OK
C: RCPT TO:<faculty@example.edu>
S: 250 OK
C: DATA
S: 354 End data with <CR><LF>.<CR><LF>
C: Subject: Lab record
C:
C: Please find the record attached.
C: .
S: 250 Queued
C: QUIT
S: 221 Bye
```

In Java, mail is usually sent with the JavaMail (Jakarta Mail) API instead of raw sockets.

**Result.** Names were resolved, the HTTP server answered the GET request, and the SMTP command sequence was studied.

**Viva questions.**

- Why does DNS use UDP? (Small, fast query-response; retries handle loss.)
- What does the Host header allow? (Several websites on one IP address, virtual hosting.)
- Difference between SMTP and IMAP? (SMTP sends mail; IMAP reads it on the server.)

@topic 6. Simulation of network management protocols
**Aim.** Simulate SNMP: a manager reading and writing values in an agent's MIB.

**Concept.** **SNMP (Simple Network Management Protocol)** manages devices (routers, switches, servers) over **UDP**: requests to agents on port **161**, traps to the manager on port **162**.

- **Manager**: the network management station that polls agents.
- **Agent**: software on a managed device that answers requests.
- **MIB (Management Information Base)**: a tree of managed objects, each identified by an **OID** (object identifier), e.g. `1.3.6.1.2.1.1.1.0` = sysDescr, `1.3.6.1.2.1.2.2.1.10.1` = ifInOctets for interface 1. Defined with SMI/ASN.1.
- **Operations**: GET (read a value), GETNEXT (next OID in order, used to walk tables), GETBULK (v2c), SET (write a value), TRAP/INFORM (agent sends an unsolicited alert, e.g. linkDown).
- **Versions**: SNMPv1 and v2c use community strings (like plain-text passwords); **SNMPv3** adds authentication and encryption (user-based security model).

**Program (Java).**

```java
import java.util.*;

// Simulates an SNMP manager polling an agent's MIB with GET, GETNEXT and SET, and a TRAP.
public class SnmpSim {
    static class Agent {
        // OIDs kept in a sorted map; string order matches OID order for this small MIB
        final TreeMap<String, String> mib = new TreeMap<>();
        final Set<String> writable = Set.of("1.3.6.1.2.1.1.5.0");      // sysName is read-write
        Agent() {
            mib.put("1.3.6.1.2.1.1.1.0", "Linux router 6.1");          // sysDescr
            mib.put("1.3.6.1.2.1.1.3.0", "123456");                    // sysUpTime (ticks)
            mib.put("1.3.6.1.2.1.1.5.0", "edge-router");               // sysName
            mib.put("1.3.6.1.2.1.2.2.1.10.1", "987654");               // ifInOctets.1
            mib.put("1.3.6.1.2.1.2.2.1.16.1", "456789");               // ifOutOctets.1
        }
        String get(String oid) { return mib.getOrDefault(oid, "noSuchObject"); }
        String getNext(String oid) { Map.Entry<String, String> e = mib.higherEntry(oid);
            return e == null ? "endOfMibView" : e.getKey() + " = " + e.getValue(); }
        String set(String oid, String v) {
            if (!writable.contains(oid)) return "notWritable";
            mib.put(oid, v); return "noError"; }
    }
    public static void main(String[] args) {
        Agent agent = new Agent();
        System.out.println("GET sysDescr      -> " + agent.get("1.3.6.1.2.1.1.1.0"));
        System.out.println("GET ifInOctets.1  -> " + agent.get("1.3.6.1.2.1.2.2.1.10.1"));
        System.out.println("GETNEXT 1.3.6.1.2.1.1.3.0 -> " + agent.getNext("1.3.6.1.2.1.1.3.0"));
        System.out.println("SET sysName=core1 -> " + agent.set("1.3.6.1.2.1.1.5.0", "core1")
                           + ", now " + agent.get("1.3.6.1.2.1.1.5.0"));
        System.out.println("SET sysUpTime     -> " + agent.set("1.3.6.1.2.1.1.3.0", "0"));
        System.out.println("Walk of the MIB:");
        String oid = "1"; String r;
        while (!(r = agent.getNext(oid)).equals("endOfMibView")) { System.out.println("  " + r); oid = r.split(" = ")[0]; }
        System.out.println("TRAP from agent -> linkDown on interface 1 (sent to manager on UDP 162)");
    }
}
```

**Sample output.**

```text
GET sysDescr      -> Linux router 6.1
GET ifInOctets.1  -> 987654
GETNEXT 1.3.6.1.2.1.1.3.0 -> 1.3.6.1.2.1.1.5.0 = edge-router
SET sysName=core1 -> noError, now core1
SET sysUpTime     -> notWritable
Walk of the MIB:
  1.3.6.1.2.1.1.1.0 = Linux router 6.1
  1.3.6.1.2.1.1.3.0 = 123456
  1.3.6.1.2.1.1.5.0 = core1
  1.3.6.1.2.1.2.2.1.10.1 = 987654
  1.3.6.1.2.1.2.2.1.16.1 = 456789
TRAP from agent -> linkDown on interface 1 (sent to manager on UDP 162)
```

**Real tools.** On Linux, `snmpget -v2c -c public 192.168.1.1 1.3.6.1.2.1.1.1.0` and `snmpwalk` query a real agent (net-snmp package).

**Result.** GET, GETNEXT, SET (including a write refused on a read-only object), an MIB walk and a trap were simulated.

**Viva questions.**

- Why does SNMP use UDP? (Low overhead; management must work even when the network is in trouble.)
- What is a trap? (An unsolicited notification from agent to manager.)
- How does GETNEXT allow a walk? (It returns the lexicographically next OID, so repeated calls visit every object.)

@topic 7. Study of network simulator packages (OPNET, NS-2, etc.)
**Aim.** Study network simulators and simulate a small network in NS-2, measuring throughput and packet drops.

**Network simulators.**

| Tool | Notes |
|---|---|
| **NS-2** | open-source discrete-event simulator; C++ core with **OTcl** scripts; NAM for animation; widely used in research and teaching |
| **NS-3** | successor to NS-2 (not compatible); scripts in C++ or Python; more realistic models; active development |
| **OPNET / Riverbed Modeler** | commercial, GUI-based, detailed device models; used in industry |
| **OMNeT++** | component-based C++ framework with IDE; INET library for protocols |
| **Cisco Packet Tracer, GNS3** | network emulation and device configuration practice |

**Discrete-event simulation.** The simulator keeps a list of future events (packet arrivals, timer expiries) ordered by time and processes them one by one, advancing the virtual clock.

**NS-2 script structure.**

1. Create the simulator object and open trace files.
2. Create nodes and links (bandwidth, delay, queue type such as DropTail or RED, queue limit).
3. Create transport agents (TCP, UDP) and attach them to nodes; connect source and sink agents.
4. Create applications (FTP over TCP, CBR over UDP) and schedule start/stop times.
5. Define a `finish` procedure that closes files and starts NAM; run the simulation.

**Program (NS-2 OTcl): two sources sharing a bottleneck link.**

```tcl
set ns [new Simulator]
set tf [open out.tr w];  $ns trace-all $tf
set nf [open out.nam w]; $ns namtrace-all $nf

set n0 [$ns node]; set n1 [$ns node]; set n2 [$ns node]; set n3 [$ns node]
$ns duplex-link $n0 $n2 2Mb 10ms DropTail
$ns duplex-link $n1 $n2 2Mb 10ms DropTail
$ns duplex-link $n2 $n3 1.7Mb 20ms DropTail       ;# bottleneck
$ns queue-limit $n2 $n3 10

# TCP flow n0 -> n3 with FTP
set tcp [new Agent/TCP];        $ns attach-agent $n0 $tcp
set sink [new Agent/TCPSink];   $ns attach-agent $n3 $sink
$ns connect $tcp $sink;         $tcp set fid_ 1
set ftp [new Application/FTP];  $ftp attach-agent $tcp

# UDP flow n1 -> n3 with CBR
set udp [new Agent/UDP];        $ns attach-agent $n1 $udp
set null [new Agent/Null];      $ns attach-agent $n3 $null
$ns connect $udp $null;         $udp set fid_ 2
set cbr [new Application/Traffic/CBR]
$cbr attach-agent $udp; $cbr set packetSize_ 1000; $cbr set rate_ 1mb

$ns at 0.1 "$cbr start"; $ns at 1.0 "$ftp start"
$ns at 4.0 "$ftp stop";  $ns at 4.5 "$cbr stop"
$ns at 5.0 "finish"

proc finish {} {
    global ns tf nf
    $ns flush-trace; close $tf; close $nf
    exec nam out.nam &
    exit 0
}
$ns run
```

Run with `ns lab7.tcl`.

**Trace file format.** Each line: event (`+` enqueue, `-` dequeue, `r` receive, `d` drop), time, from node, to node, packet type, size, flags, flow id, source, destination, sequence number, packet id. Example: `r 1.234 2 3 tcp 1040 ------- 1 0.0 3.0 25 120`.

**Analysis with awk (throughput of flow 1 and drops).**

```awk
# usage: awk -f analyse.awk out.tr
{ if ($1 == "r" && $4 == 3 && $8 == 1) bytes += $6
  if ($1 == "d") drops++ }
END { printf("TCP throughput = %.2f kbps\n", bytes * 8 / 3.0 / 1000)   # FTP ran for 3 s
      printf("Packets dropped = %d\n", drops) }
```

**Observations to record.** Throughput of TCP and UDP flows, the number of drops at the bottleneck queue, the effect of queue size and of using RED instead of DropTail, and TCP's congestion window behaviour (trace `cwnd_`). UDP (CBR) does not back off, so it takes its full rate and TCP adapts to what is left.

**Result.** The NS-2 workflow (script, trace, NAM, awk analysis) was studied and a two-flow bottleneck network was simulated.

**Viva questions.**

- What is discrete-event simulation? (Processing timed events in order rather than simulating continuous time.)
- Why does UDP take more bandwidth than TCP at the bottleneck? (UDP has no congestion control.)
- What is NAM? (Network Animator, the visualiser for NS-2 traces.)
