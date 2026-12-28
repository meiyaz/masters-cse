@unit LIST OF EXPERIMENTS
@topic 1. Semaphores: ordering the letters A, B and C
**Aim.** Three processes Pa, Pb and Pc print only A, B and C. Using only semaphores, synchronise them so that (a) A and B are printed before any C, (b) B's and C's alternate, beginning with B, and (c) the number of B's and C's together is never more than the number of A's.

**Concept.** A **semaphore** is a counter with two indivisible operations. *P (wait)*: if the counter is 0, sleep, otherwise take one. *V (signal)*: add one and wake a sleeper. A semaphore that starts with 0 is used to wait for an event, and one that starts with 1 to take turns.

**Design.**

| Semaphore | Start | Meaning |
|---|---|---|
| avail | 0 | A's printed and not yet used by a B or C (rule c) |
| turnB | 1 | B may go (rule b) |
| turnC | 0 | C may go, only after a B (rules a, b) |

**Algorithm.**

```text
Pa: print A; V(avail)
Pb: P(turnB); P(avail); print B; V(turnC)
Pc: P(turnC); P(avail); print C; V(turnB)
```

*Why it is right.* (a) C needs turnC, which only B gives, and B needs an A. (b) turnB and turnC pass the turn to and fro. (c) Each B or C takes one *avail*, and each A gives one.

**Program (C, POSIX threads).**

```c
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <pthread.h>
#include <semaphore.h>
#define N 12                       /* number of A's; B's + C's = N */
sem_t avail;                       /* A's printed and not yet matched */
sem_t turnB, turnC;                /* whose turn: B or C */

void nap() { usleep(rand() % 2000); }

void *Pa(void *x) {
    for (int i = 0; i < N; i++) { nap(); putchar('A'); fflush(stdout); sem_post(&avail); }
    return NULL;
}
void *Pb(void *x) {
    for (int i = 0; i < N / 2; i++) {
        nap();
        sem_wait(&turnB);          /* rule b: B only after a C (or first) */
        sem_wait(&avail);          /* rules a, c: one A for each letter   */
        putchar('B'); fflush(stdout);
        sem_post(&turnC);
    }
    return NULL;
}
void *Pc(void *x) {
    for (int i = 0; i < N / 2; i++) {
        nap();
        sem_wait(&turnC);          /* rule b: C only after a B */
        sem_wait(&avail);
        putchar('C'); fflush(stdout);
        sem_post(&turnB);
    }
    return NULL;
}
int main() {
    pthread_t a, b, c;
    srand(getpid());
    sem_init(&avail, 0, 0); sem_init(&turnB, 0, 1); sem_init(&turnC, 0, 0);
    pthread_create(&a, NULL, Pa, NULL);
    pthread_create(&b, NULL, Pb, NULL);
    pthread_create(&c, NULL, Pc, NULL);
    pthread_join(a, NULL); pthread_join(b, NULL); pthread_join(c, NULL);
    printf("\n");
    return 0;
}
```

**How to run.** `gcc abc.c -o abc -lpthread` then `./abc`

**Sample output** (different each time)

```text
AABCAABCABACABACABACABAC
```

**Check these strings.** AACB: wrong, rule a. ABACAC: wrong, rule b. AABCABC: wrong, rule c (5 letters are fine, but at the end 4 B/C for 3 A). AABCAAABC, AAAABCBC, AB: right.

**Viva questions.**

1. *What happens if Pb does P(avail) before P(turnB)?* It may hold an A while waiting for its turn. With few A's, C cannot get one and all three stop: deadlock.
2. *Difference between a semaphore and a mutex?* A mutex is released by the thread that took it. A semaphore can be signalled by any thread.
3. *Why is a semaphore operation indivisible?* If two processes tested the counter together, both might pass.

@topic 2. Multithreading: the cigarette smokers problem with a monitor
**Aim.** Three smokers each have one of tobacco, paper and matches without limit. An agent puts two different things on the table. The smoker with the third takes them, smokes, and tells the agent. Write it in Java with **one monitor**, only synchronized methods, no semaphores, no busy waiting, and no sleeping inside the monitor.

**Concept.** A Java object is a **monitor**: only one thread at a time can be inside its *synchronized* methods. **wait()** gives up the monitor and sleeps. **notifyAll()** wakes the waiting threads. Always wait in a *while* loop, since another thread may have changed the state before we get in again.

**Design.**

```dot
rankdir=LR; a[label="Agent thread\nplace(missing)"];c[label="Control (monitor)\nmissing, smoking",fillcolor="#fff3cd"];s1[label="Smoker TOBACCO\ntake, finished"];s2[label="Smoker PAPER"];s3[label="Smoker MATCHES"]; a->c;s1->c;s2->c;s3->c;
```

The agent stores the ingredient that is **missing** on the table. Exactly the smoker who owns it can go on.

**Program (Java).**

```java
import java.util.concurrent.ThreadLocalRandom;

enum Item { TOBACCO, PAPER, MATCHES }

class Control {                                    // the monitor
    private Item missing = null;                   // ingredient NOT on the table
    private boolean smoking = false;

    /* agent: put two things on the table, then wait till the smoker has finished */
    public synchronized void place(Item notPlaced) throws InterruptedException {
        missing = notPlaced;
        System.out.println("Agent places everything except " + notPlaced);
        notifyAll();
        while (missing != null || smoking) wait();
    }
    /* smoker: wait until the table holds what I do not have */
    public synchronized void take(Item mine) throws InterruptedException {
        while (missing != mine) wait();
        missing = null;                            // the table is empty again
        smoking = true;
        System.out.println("  Smoker with " + mine + " takes them and smokes");
    }
    public synchronized void finished(Item mine) {
        smoking = false;
        System.out.println("  Smoker with " + mine + " has finished");
        notifyAll();                               // wake the agent
    }
}
class Agent extends Thread {
    private final Control c; private final int rounds;
    Agent(Control c, int rounds) { this.c = c; this.rounds = rounds; }
    public void run() {
        try {
            for (int i = 0; i < rounds; i++)
                c.place(Item.values()[ThreadLocalRandom.current().nextInt(3)]);
        } catch (InterruptedException e) { }
    }
}
class Smoker extends Thread {
    private final Control c; private final Item mine;
    Smoker(Control c, Item mine) { this.c = c; this.mine = mine; setDaemon(true); }
    public void run() {
        try {
            while (true) {
                c.take(mine);
                Thread.sleep(ThreadLocalRandom.current().nextInt(100));   // smoking, outside the monitor
                c.finished(mine);
            }
        } catch (InterruptedException e) { }
    }
}
public class Smokers {
    public static void main(String[] a) throws InterruptedException {
        Control c = new Control();
        for (Item i : Item.values()) new Smoker(c, i).start();
        Agent g = new Agent(c, 4);
        g.start(); g.join();
        System.out.println("Agent stops");
    }
}
```

**How to run.** `javac Smokers.java` then `java Smokers`

**Sample output**

```text
Agent places everything except PAPER
  Smoker with PAPER takes them and smokes
  Smoker with PAPER has finished
Agent places everything except TOBACCO
  Smoker with TOBACCO takes them and smokes
  Smoker with TOBACCO has finished
Agent stops
```

**Viva questions.**

1. *Why notifyAll() and not notify()?* notify() might wake a smoker who cannot go on, and the right one would sleep for ever.
2. *Why is the sleep outside the monitor?* A thread that sleeps inside keeps the lock, and nobody else can enter.
3. *Why while and not if around wait()?* The condition must be tested again after waking.
4. *Why are the smokers daemon threads?* They run for ever, and the program should end when the agent stops.

@topic 3. Multiple sleeping barbers
**Aim.** Simulate several barbers in one shop with a fixed number of waiting chairs, in multithreaded Java, with a Customer class and a Barber class.

**Concept.** A barber sleeps when nobody waits. A customer who finds all chairs taken leaves. It models servers and a **bounded queue**: barbers are worker threads, customers are requests, chairs are the queue.

**Algorithm.**

```text
Customer: if all chairs are taken, leave
          else sit, wake a barber, wait until the hair is cut
Barber:   repeat
            while nobody waits and the shop is open, sleep
            take the first customer, cut the hair, tell him
```

**Program (Java).**

```java
import java.util.*;
import java.util.concurrent.ThreadLocalRandom;

class Shop {                                              // the monitor
    private final int chairs;
    private final Queue<Customer> waiting = new LinkedList<>();
    private boolean open = true;
    int served = 0, lost = 0;
    Shop(int chairs) { this.chairs = chairs; }

    /* customer: true if a waiting chair was free */
    synchronized boolean enter(Customer c) {
        if (waiting.size() == chairs) {
            lost++; System.out.println("Customer " + c.id + " leaves, no free chair"); return false;
        }
        waiting.add(c);
        System.out.println("Customer " + c.id + " sits, waiting = " + waiting.size());
        notifyAll();                                       // wake a sleeping barber
        return true;
    }
    /* customer: wait until the hair is cut */
    synchronized void waitForCut(Customer c) throws InterruptedException { while (!c.done) wait(); }

    /* barber: sleep until a customer comes; null when the shop is closed */
    synchronized Customer next(int barber) throws InterruptedException {
        while (waiting.isEmpty() && open) {
            System.out.println("Barber " + barber + " sleeps"); wait();
        }
        return waiting.poll();
    }
    synchronized void finish(int barber, Customer c) {
        c.done = true; served++;
        System.out.println("Barber " + barber + " finished customer " + c.id);
        notifyAll();
    }
    synchronized void close() { open = false; notifyAll(); }
}
class Customer extends Thread {
    final int id; private final Shop s; boolean done = false;
    Customer(int id, Shop s) { this.id = id; this.s = s; }
    public void run() {
        try { if (s.enter(this)) s.waitForCut(this); } catch (InterruptedException e) { }
    }
}
class Barber extends Thread {
    private final int id; private final Shop s;
    Barber(int id, Shop s) { this.id = id; this.s = s; }
    public void run() {
        try {
            Customer c;
            while ((c = s.next(id)) != null) {
                Thread.sleep(60 + ThreadLocalRandom.current().nextInt(60));   // cutting, outside the monitor
                s.finish(id, c);
            }
        } catch (InterruptedException e) { }
    }
}
public class BarberShop {
    public static void main(String[] a) throws InterruptedException {
        int barbers = 2, chairs = 3, customers = 10;
        Shop s = new Shop(chairs);
        List<Thread> bs = new ArrayList<>(), cs = new ArrayList<>();
        for (int i = 1; i <= barbers; i++) { Barber b = new Barber(i, s); bs.add(b); b.start(); }
        for (int i = 1; i <= customers; i++) {
            Customer c = new Customer(i, s); cs.add(c); c.start();
            Thread.sleep(ThreadLocalRandom.current().nextInt(40));
        }
        for (Thread t : cs) t.join();
        s.close();
        for (Thread t : bs) t.join();
        System.out.println("Served " + s.served + ", lost " + s.lost);
    }
}
```

**How to run.** `javac BarberShop.java` then `java BarberShop`

**Sample output** (part)

```text
Barber 1 sleeps
Customer 1 sits, waiting = 1
Barber 1 sleeps
Customer 2 sits, waiting = 1
...
Customer 7 sits, waiting = 3
Customer 8 leaves, no free chair
Barber 2 finished customer 3
...
Served 8, lost 2
```

A barber who is woken for a customer already taken by the other one goes back to sleep. That is why "Barber 1 sleeps" can appear twice.

**Try this.** Change barbers to 1 and see how many leave. Change chairs to 10.

**Viva questions.**

1. *Where is mutual exclusion needed?* In the queue of waiting customers and in the counters.
2. *Can a customer starve?* No. The queue is first in, first out.
3. *Where is this used in real systems?* Thread pools of web servers: when the queue is full, the server answers "503 busy".

@topic 4. Network operating systems: setting up and testing a LAN
**Aim.** Set up a small LAN and do four exercises: (1) identify the hardware, (2) check the network settings and TCP/IP, (3) share resources, (4) test the connections.

**Needs.** Two or more computers (Windows or Linux), a switch or router, Cat 5e or Cat 6 cables with RJ-45 plugs.

```dot
graph G{s[label="Switch / router\n192.168.1.1",fillcolor="#fff3cd"];a[label="PC 1\n192.168.1.10"];b[label="PC 2\n192.168.1.11"];p[label="Printer\n192.168.1.20"];i[label="Internet",shape=ellipse]; s--a[label="Cat 6"];s--b;s--p;i--s}
```

**Exercise 1. Identify LAN hardware.**

| Part | How to know it | Work |
|---|---|---|
| NIC | RJ-45 socket with two lights, or built in | joins the PC to the network; has a 48-bit MAC address |
| Switch | many RJ-45 ports | sends a frame only to the right port |
| Router | one WAN port and some LAN ports | joins two networks |
| Access point | antennas | wireless entry |
| UTP cable | 4 twisted pairs, RJ-45 | Cat 5e: 1 Gbit/s, Cat 6: 1 to 10 Gbit/s, up to 100 m |
| Fibre | thin, LC or SC plug | long distance |

*Colour order T568B*: white-orange, orange, white-green, blue, white-blue, green, white-brown, brown. Same order at both ends: **straight** cable (PC to switch). T568A at one end: **crossover** (PC to PC, old devices).

*See the card by command*

| | Windows | Linux |
|---|---|---|
| List of cards | `getmac /v` | `ip link`, `lspci \| grep -i ethernet` |
| Speed | adapter status window | `sudo ethtool eth0` |

**Exercise 2. Settings and TCP/IP.**

| Work | Windows | Linux |
|---|---|---|
| See the settings | `ipconfig /all` | `ip addr`, `ip route` |
| Get a new DHCP address | `ipconfig /release`, `/renew` | `sudo dhclient -r`, `sudo dhclient` |
| Set by hand | `netsh interface ip set address "Ethernet" static 192.168.1.10 255.255.255.0 192.168.1.1` | `sudo ip addr add 192.168.1.10/24 dev eth0` |

Note for each PC: IP address, mask, gateway, DNS, MAC address. With the mask 255.255.255.0, all PCs must have the same first three numbers.

**Exercise 3. Share resources.**

*Windows*: right click the folder → Properties → Sharing → Share → choose users and Read or Read/Write. From the other PC open `\\192.168.1.10\notes` or type `net use Z: \\192.168.1.10\notes`.

*Linux (Samba)*: add to /etc/samba/smb.conf, then restart.

```text
[notes]
   path = /srv/notes
   read only = no
   valid users = ravi
```

```text
sudo smbpasswd -a ravi
sudo systemctl restart smbd
```

*Printer*: share it from the PC, or add it by its IP address.

**Exercise 4. Test the connections.**

| Step | Command | If it fails |
|---|---|---|
| 1. own TCP/IP | `ping 127.0.0.1` | TCP/IP is damaged |
| 2. own card | `ping 192.168.1.10` | wrong address or driver |
| 3. gateway | `ping 192.168.1.1` | cable, switch, mask |
| 4. outside | `ping 8.8.8.8` | router, provider |
| 5. names | `ping www.vmkvec.ac.in`, `nslookup www.vmkvec.ac.in` | DNS |
| Path | `tracert 8.8.8.8` (Linux: `traceroute`) | shows where it stops |
| Open ports | `netstat -an` (Linux: `ss -tln`) | |

**Record sheet.**

| PC | Name | IP | Mask | Gateway | MAC | Ping to gateway |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |

**Viva questions.**

1. *Difference between a switch and a hub?* A hub repeats to all ports; a switch learns MAC addresses.
2. *What is an address like 169.254.x.x?* The PC found no DHCP server and chose an address by itself (APIPA).
3. *Ping to 8.8.8.8 works, but not to a name. Why?* DNS is wrong.
4. *How is a network OS different from a distributed OS?* The user knows which machine he uses.

@topic 5. Real-time operating system: alarm clock
**Aim.** Write a real-time alarm clock: set the time, set the alarm time (this enables the alarm), sound the alarm when the time comes, repeat it every 10 seconds until acknowledged, acknowledgement disables it, and end by a command from the user interface.

**Concept.** A real-time program is divided into **tasks** that share data under a mutex. The clock task must run **exactly** once a second. *sleep(1)* drifts, since the work also takes time. So the task waits for an **absolute** time: next = next + 1 s.

**Tasks and shared data.**

```dot
rankdir=LR; u[label="User interface\nset, alarm, ack, exit"];c[label="Command task"];d[label="Shared data + mutex\nnow, alarm_at,\nenabled, active",shape=cylinder,fillcolor="#fff3cd"];k[label="Clock task\nevery second"];s[label="Display:\ntime, ALARM"]; u->c->d;k->d[dir=both];k->s;
```

**States of the alarm.**

```dot
rankdir=LR; a[label="Disabled"];b[label="Enabled"];c[label="Active\nsounds every 10 s",fillcolor="#f8d7da"]; a->b[label="alarm time set"];b->c[label="time reached"];c->a[label="acknowledged"];c->b[label="new alarm time"];
```

**Program (C, Linux).**

```c
#include <stdio.h>
#include <string.h>
#include <pthread.h>
#include <time.h>
#include <unistd.h>

static int now = 0, alarm_at = -1;        /* seconds of the day; -1: no alarm time */
static int enabled = 0, active = 0, since = 0, running = 1;
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;

static void show(const char *s) { printf("%s\n", s); fflush(stdout); }     /* the user interface */
static void show_time(const char *s, int t) {
    printf("%s %02d:%02d:%02d\n", s, t / 3600, t / 60 % 60, t % 60); fflush(stdout);
}
/* current time, and the alarm time while the alarm is enabled */
static void show_clock(void) {
    if (enabled) printf("Time %02d:%02d:%02d   [alarm %02d:%02d:%02d]\n", now / 3600, now / 60 % 60, now % 60,
                        alarm_at / 3600, alarm_at / 60 % 60, alarm_at % 60);
    else printf("Time %02d:%02d:%02d\n", now / 3600, now / 60 % 60, now % 60);
    fflush(stdout);
}
/* clock task: runs exactly once a second, without drift */
static void *clock_task(void *x) {
    struct timespec next; clock_gettime(CLOCK_MONOTONIC, &next);
    for (;;) {
        next.tv_sec += 1;                                               /* absolute time */
        clock_nanosleep(CLOCK_MONOTONIC, TIMER_ABSTIME, &next, NULL);
        pthread_mutex_lock(&m);
        if (!running) { pthread_mutex_unlock(&m); return NULL; }
        now = (now + 1) % 86400;
        show_clock();
        if (enabled && !active && now == alarm_at) { active = 1; since = 0; }
        if (active) { if (since % 10 == 0) show("*** ALARM ***"); since++; }   /* again every 10 s */
        pthread_mutex_unlock(&m);
    }
}
/* command task: messages from the user interface */
int main(void) {
    pthread_t t; char line[80]; int h, mi, s;
    pthread_create(&t, NULL, clock_task, NULL);
    while (fgets(line, sizeof line, stdin)) {
        pthread_mutex_lock(&m);
        if (sscanf(line, "set %d:%d:%d", &h, &mi, &s) == 3) { now = h * 3600 + mi * 60 + s; show_time("Clock set to", now); }
        else if (sscanf(line, "alarm %d:%d:%d", &h, &mi, &s) == 3) {
            alarm_at = h * 3600 + mi * 60 + s; enabled = 1; active = 0; show_time("Alarm enabled for", alarm_at);
        }
        else if (strncmp(line, "ack", 3) == 0 && active) { active = 0; enabled = 0; show("Alarm acknowledged, disabled"); }
        else if (strncmp(line, "exit", 4) == 0) { running = 0; pthread_mutex_unlock(&m); break; }
        pthread_mutex_unlock(&m);
    }
    pthread_mutex_lock(&m); running = 0; pthread_mutex_unlock(&m);
    pthread_join(t, NULL); show("Bye");
    return 0;
}
```

**How to run.** `gcc alarm.c -o alarm -lpthread`, then `./alarm` and type the commands.

**Sample output**

```text
set 09:59:57
Clock set to 09:59:57
alarm 10:00:00
Alarm enabled for 10:00:00
Time 09:59:58   [alarm 10:00:00]
Time 09:59:59   [alarm 10:00:00]
Time 10:00:00   [alarm 10:00:00]
*** ALARM ***
Time 10:00:01   [alarm 10:00:00]
...
Time 10:00:10   [alarm 10:00:00]
*** ALARM ***
ack
Alarm acknowledged, disabled
Time 10:00:11
exit
Bye
```

**On Simple_OS.** The same design is used, only the calls change. Look up the exact names in the header file of your kit.

| Here (POSIX) | Simple_OS |
|---|---|
| pthread_create | create a task with its stack and priority |
| pthread_mutex_lock, unlock | semaphore wait, signal |
| clock_nanosleep, absolute | wait until the next period |
| fgets from the terminal | receive a message from the graphical interface |
| printf | send a message to the graphical interface |

Give the clock task a **higher priority** than the command task.

**Viva questions.**

1. *Hard or soft real time?* Soft: a late second is a nuisance, not an accident.
2. *Why a mutex?* Both tasks use the time and the alarm data.
3. *Why absolute time?* No drift: an error in one second is not added to the next.
4. *What is priority inversion?* A high-priority task waits for a mutex held by a low one, while a middle one runs. Cure: priority inheritance.

@topic 6. Transactions and concurrency (database operating system)
**Aim.** For a banking application: (1) try the concurrency options, (2) show the conflict between two clients and how it is solved, (3) show the effect of nested transactions.

**Concept.**

| Option | Idea | ObjectStore's name for a like idea |
|---|---|---|
| Pessimistic | lock before writing, others wait | page locks, read and write |
| Optimistic | work without a lock, check the version when saving | check on commit |
| Time limit on locks | give up after some time; also ends deadlocks | lock timeout |
| Multiversion read | readers see the old version, no waiting | MVCC |

**Nested transaction.** A child inside a parent. If the child fails, only its work is undone. If the child commits, its changes still depend on the parent: if the parent aborts, they are undone also.

**Design.** Each transaction has an **undo log** (a stack). Abort = undo from the top. When a child commits, its log is added to the parent's. Locks are kept by the top transaction until the end (strict two-phase locking).

ObjectStore is a commercial product, so this program shows the same ideas in plain Java. If your laboratory has ObjectStore or any SQL database, repeat the exercises there.

**Program (Java).**

```java
import java.util.*;
import java.util.concurrent.locks.*;

class Conflict extends RuntimeException { Conflict(String m) { super(m); } }

class Account {
    final String name; int balance; int version = 0;
    final ReentrantReadWriteLock lock = new ReentrantReadWriteLock();
    Account(String n, int b) { name = n; balance = b; }
}
/* a transaction with an undo log; a child transaction has its own log */
class Tx {
    private final Tx parent;
    private final Deque<Runnable> undo = new ArrayDeque<>();
    private final Set<Account> held = new LinkedHashSet<>();
    Tx() { this(null); }
    private Tx(Tx p) { parent = p; }
    Tx child() { return new Tx(this); }
    private Tx top() { return parent == null ? this : parent.top(); }

    /* option 1: pessimistic. Take the write lock first, give up after a time limit */
    void write(Account a, int newBalance) {
        try {
            if (!top().held.contains(a)) {
                if (!a.lock.writeLock().tryLock(200, java.util.concurrent.TimeUnit.MILLISECONDS))
                    throw new Conflict("lock on " + a.name + " not given in time");
                top().held.add(a);                       // locks are kept by the top transaction
            }
        } catch (InterruptedException e) { throw new Conflict("interrupted"); }
        int old = a.balance;
        undo.push(() -> { a.balance = old; });
        a.balance = newBalance; a.version++;
    }
    void commit() {
        if (parent != null) {                            // child: its undo log goes to the parent
            Iterator<Runnable> i = undo.descendingIterator();
            while (i.hasNext()) parent.undo.push(i.next());
        } else release();
    }
    void abort() { while (!undo.isEmpty()) undo.pop().run(); if (parent == null) release(); }
    private void release() { for (Account a : held) a.lock.writeLock().unlock(); held.clear(); }
}
public class BankTx {
    /* option 2: optimistic. Read a version, and write only if it is still the same */
    static boolean optimisticAdd(Account a, int amount, int pause) throws InterruptedException {
        int seen, bal;
        synchronized (a) { seen = a.version; bal = a.balance; }
        Thread.sleep(pause);                              // the user thinks
        synchronized (a) {
            if (a.version != seen) return false;          // someone was faster
            a.balance = bal + amount; a.version++; return true;
        }
    }
    static void transfer(String who, Account from, Account to, int amt) {
        for (int turn = 1; turn <= 5; turn++) {
            Tx t = new Tx();
            try {
                t.write(from, from.balance - amt);
                Thread.sleep(50);
                t.write(to, to.balance + amt);
                t.commit(); System.out.println(who + " committed in try " + turn); return;
            } catch (Conflict e) {
                t.abort(); System.out.println(who + " aborted: " + e.getMessage());
                try { Thread.sleep(who.equals("T1") ? 20 : 150); } catch (InterruptedException x) { return; }
            } catch (InterruptedException e) { t.abort(); return; }
        }
    }
    public static void main(String[] x) throws Exception {
        Account a = new Account("A", 1000), b = new Account("B", 1000);

        System.out.println("-- 1. optimistic: two clients change A at the same time");
        boolean[] r = new boolean[2];
        Thread c1 = new Thread(() -> { try { r[0] = optimisticAdd(a, 100, 30); } catch (InterruptedException e) { } });
        Thread c2 = new Thread(() -> { try { r[1] = optimisticAdd(a, 200, 60); } catch (InterruptedException e) { } });
        c1.start(); c2.start(); c1.join(); c2.join();
        System.out.println("client 1 " + (r[0] ? "saved" : "refused") + ", client 2 " + (r[1] ? "saved" : "refused") + ", A = " + a.balance);

        System.out.println("-- 2. pessimistic: opposite transfers (deadlock, solved by the time limit)");
        Thread t1 = new Thread(() -> transfer("T1", a, b, 100)), t2 = new Thread(() -> transfer("T2", b, a, 300));
        t1.start(); t2.start(); t1.join(); t2.join();
        System.out.println("A = " + a.balance + ", B = " + b.balance + ", total = " + (a.balance + b.balance));

        System.out.println("-- 3. nested: the child fails, the parent goes on");
        Tx p = new Tx(); p.write(a, a.balance - 50);
        Tx c = p.child();
        c.write(b, b.balance + 9999); System.out.println("inside the child B = " + b.balance);
        c.abort(); System.out.println("child aborted,   B = " + b.balance);
        Tx d = p.child(); d.write(b, b.balance + 50); d.commit();
        p.commit(); System.out.println("parent committed: A = " + a.balance + ", B = " + b.balance);
        Tx q = new Tx(); Tx e = q.child(); e.write(a, 0); e.commit(); q.abort();
        System.out.println("child committed but parent aborted: A = " + a.balance);
    }
}
```

**How to run.** `javac BankTx.java` then `java BankTx`

**Output**

```text
-- 1. optimistic: two clients change A at the same time
client 1 saved, client 2 refused, A = 1100
-- 2. pessimistic: opposite transfers (deadlock, solved by the time limit)
T1 aborted: lock on B not given in time
T2 aborted: lock on A not given in time
T1 committed in try 2
T2 committed in try 2
A = 1300, B = 800, total = 2100
-- 3. nested: the child fails, the parent goes on
inside the child B = 10799
child aborted,   B = 800
parent committed: A = 1250, B = 850
child committed but parent aborted: A = 1250
```

*Check*: A = 1100 - 100 + 300 = 1300, B = 1000 + 100 - 300 = 800. The total 2100 does not change in the transfers.

**The same with SQL (PostgreSQL, MySQL).** Nested work is done with a savepoint.

```sql
BEGIN;
UPDATE account SET balance = balance - 50 WHERE name = 'A';
SAVEPOINT child;
UPDATE account SET balance = balance + 9999 WHERE name = 'B';
ROLLBACK TO child;          -- only the child is undone
UPDATE account SET balance = balance + 50 WHERE name = 'B';
COMMIT;
```

*Conflict*: open two windows. In both: BEGIN; then update A in the first and B in the second, then B in the first and A in the second. The database finds the deadlock and aborts one.

**Viva questions.**

1. *When is optimistic better?* When conflicts are rare, mostly reading.
2. *How does a time limit help in a deadlock?* One transaction gives up, frees its locks and tries again.
3. *Why different waiting times before trying again?* Otherwise both would meet in the same deadlock again (livelock).
4. *Is a committed child permanent?* Only when the top transaction commits.

@topic 7a. Distributed operating system: RMI lottery application
**Aim.** Design an RMI application. `java LotteryClient n` asks the server for n sets of lottery numbers, where n is the money to spend in pounds. Give specification, design, code, test and documentation.

**Concept.** **RMI (Remote Method Invocation)** lets a Java program call a method of an object on another machine. The **registry** is a name service. The **stub** on the client packs the arguments (marshalling) and sends them.

**1. Specification.**

- Input: a whole number n from 1 to 100, and the host name (optional).
- Output: n lines, each with 6 different numbers from 1 to 49, in rising order.
- Errors: wrong input, server not running.
- Many clients may ask at the same time.

**2. Design.**

```mermaid
sequenceDiagram
  participant C as LotteryClient
  participant R as RMI registry
  participant S as LotteryServer
  S->>R: rebind("lottery", object)
  C->>R: lookup("lottery")
  R-->>C: stub
  C->>S: draw(n)
  Note over S: n times: take random numbers<br/>until 6 different ones
  S-->>C: list of n lines
```

**3. Code: interface (Lottery.java).**

```java
import java.rmi.Remote;
import java.rmi.RemoteException;
import java.util.List;

public interface Lottery extends Remote {
    List<List<Integer>> draw(int n) throws RemoteException;      // n lines of 6 numbers from 1 to 49
}
```

**Server (LotteryServer.java).**

```java
import java.rmi.RemoteException;
import java.rmi.registry.*;
import java.rmi.server.UnicastRemoteObject;
import java.security.SecureRandom;
import java.util.*;

public class LotteryServer extends UnicastRemoteObject implements Lottery {
    private final SecureRandom rnd = new SecureRandom();
    public LotteryServer() throws RemoteException { super(); }

    public List<List<Integer>> draw(int n) throws RemoteException {
        if (n < 1 || n > 100) throw new IllegalArgumentException("n must be 1 to 100");
        List<List<Integer>> all = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            TreeSet<Integer> line = new TreeSet<>();             // no repeats, sorted
            while (line.size() < 6) line.add(1 + rnd.nextInt(49));
            all.add(new ArrayList<>(line));
        }
        System.out.println("Served a request for " + n + " line(s)");
        return all;
    }
    public static void main(String[] a) throws Exception {
        Registry r = LocateRegistry.createRegistry(1099);
        r.rebind("lottery", new LotteryServer());
        System.out.println("LotteryServer is ready");
    }
}
```

**Client (LotteryClient.java).**

```java
import java.rmi.registry.*;
import java.util.List;

public class LotteryClient {
    public static void main(String[] a) {
        try {
            int n = Integer.parseInt(a[0]);                      // pounds to spend
            String host = a.length > 1 ? a[1] : "localhost";
            Lottery l = (Lottery) LocateRegistry.getRegistry(host, 1099).lookup("lottery");
            int i = 1;
            for (List<Integer> line : l.draw(n)) System.out.println("Line " + i++ + ": " + line);
        } catch (ArrayIndexOutOfBoundsException | NumberFormatException e) {
            System.out.println("Usage: java LotteryClient <pounds> [host]");
        } catch (Exception e) { System.out.println("Error: " + e.getMessage()); }
    }
}
```

**4. How to run.** `javac *.java`. In one window `java LotteryServer`, in another `java LotteryClient 3`. For another machine: `java LotteryClient 3 192.168.1.10`.

**Sample output**

```text
Line 1: [36, 37, 40, 41, 45, 48]
Line 2: [4, 10, 14, 21, 34, 44]
Line 3: [8, 12, 15, 26, 28, 40]
```

**5. Test.**

| Test | Expected | Result |
|---|---|---|
| java LotteryClient 3 | 3 lines, 6 different numbers from 1 to 49 | pass |
| java LotteryClient x | usage message | pass |
| java LotteryClient 500 | error: n must be 1 to 100 | pass |
| server stopped | error: connection refused | pass |

**Viva questions.**

1. *Why must the interface extend Remote, and the method throw RemoteException?* It marks the object as remote, and the network may fail at any call.
2. *What is marshalling?* Changing objects into bytes for sending. The objects must be Serializable.
3. *RMI and RPC?* RMI is object oriented and can pass objects; RPC calls procedures.
4. *Why a TreeSet?* It allows no repeats and keeps the numbers sorted.

@topic 7b. Distributed operating system: detecting P and Q with vector clocks
**Aim.** Two processes talk by messages. P is a condition on the state of the first and Q on the second. Neither is stable (each may become false again). Design a **superposed computation** that finds whether P and Q hold together in some possible interleaving. It may read but not change the underlying system.

**Assumptions.** No shared clock, reliable channels, each process knows its own condition.

**Idea.** Two local states can happen at the same time **if and only if** neither happened before the other, that is, their vector clocks are **concurrent**.

**Algorithm.**

1. Each process keeps a vector clock. Its own number goes up at each send and receive. So all states between two message events have the same vector (an **interval**).
2. When the condition is true, for the first time in an interval, the process sends its vector to the **detector**.
3. The detector keeps one queue for each process and looks at the two heads s (from process 0) and t (from process 1):
   - s[0] ≤ t[0]: s ended before t began. Remove s.
   - t[1] ≤ s[1]: t ended before s began. Remove t.
   - otherwise they are concurrent: **P and Q can hold together**.
4. If a queue becomes empty: not found (so far).

*Why can we remove?* If s is before t, it is also before every later state of that process, so s can never be a partner.

```mermaid
sequenceDiagram
  participant A as Process 0
  participant B as Process 1
  Note over A: P true, vector (1,0)
  Note over B: Q true, vector (0,1)
  A->>B: message (1,0)
  Note over A: P false, (2,0)
  Note over B: (1,2)
  Note over A,B: concurrent: found
```

**Program (Java).**

```java
import java.util.*;

/* Two processes with vector clocks. The detector only reads; it never changes them. */
class Proc {
    final int id; final int[] vc = new int[2];
    boolean pred = false;
    final Deque<int[]> report = new ArrayDeque<>();          // stamps sent to the detector
    private boolean first = true;                            // first true state since the last message
    Proc(int id) { this.id = id; vc[id] = 1; }

    void set(boolean value) { pred = value; look(); }        // local event: the predicate changes
    int[] send() { int[] m = vc.clone(); vc[id]++; first = true; look(); return m; }
    void receive(int[] m) { for (int k = 0; k < 2; k++) vc[k] = Math.max(vc[k], m[k]); vc[id]++; first = true; look(); }

    private void look() { if (pred && first) { report.add(vc.clone()); first = false; } }
}
public class Detect {
    /* state s of process i happened before state t of process j */
    static boolean before(int[] s, int i, int[] t) { return s[i] <= t[i]; }

    static String detect(Proc p, Proc q) {
        while (!p.report.isEmpty() && !q.report.isEmpty()) {
            int[] s = p.report.peek(), t = q.report.peek();
            if (before(s, 0, t)) p.report.poll();            // s is over before t begins
            else if (before(t, 1, s)) q.report.poll();
            else return "P and Q can hold together: P at " + Arrays.toString(s) + ", Q at " + Arrays.toString(t);
        }
        return "P and Q never hold together";
    }
    public static void main(String[] a) {
        Proc p = new Proc(0), q = new Proc(1);
        p.set(true);                                         // P holds ...
        int[] m = p.send();
        p.set(false);                                        // ... and ends after sending
        q.set(true);                                         // Q holds before the message arrives
        q.receive(m);
        System.out.println("Run 1: " + detect(p, q));

        Proc r = new Proc(0), s = new Proc(1);
        r.set(true); r.set(false);                           // P ends before the message is sent
        int[] n = r.send();
        s.receive(n);
        s.set(true);                                         // Q begins after it is received
        System.out.println("Run 2: " + detect(r, s));
    }
}
```

**How to run.** `javac Detect.java` then `java Detect`

**Output**

```text
Run 1: P and Q can hold together: P at [1, 0], Q at [0, 1]
Run 2: P and Q never hold together
```

*Run 1*: Q is true before the message arrives, so it overlaps with P. *Run 2*: P ends before the message is sent, and Q begins only after it is received. So P is always over before Q begins.

**Superposition.** The added code only adds a vector to each message and a report. It never delays or changes the work of the two processes.

**Viva questions.**

1. *Why are Lamport's clocks not enough?* C(a) < C(b) does not tell that a happened before b, so concurrent states cannot be recognised.
2. *What does "possibly" mean?* The conditions hold together in at least one order that fits the messages, not surely in the order that really happened.
3. *Messages used?* At most one report for each interval, and the vector on each message.
4. *Where is it used?* Debugging of distributed programs: "were two sites ever in the critical section together?"
