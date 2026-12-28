@unit DISTRIBUTED DATABASES
@topic Distributed database architecture
A **distributed database (DDB)** is one logical database whose data is stored at several sites connected by a network. The software that manages it, and hides the distribution from the user, is the **distributed DBMS (DDBMS)**.

**Example.** A bank keeps Salem accounts on the Salem server and Chennai accounts on the Chennai server. A manager in Salem can still ask for the total of all accounts with one query.

**Distributed versus centralised.**

| Point | Centralised | Distributed |
|---|---|---|
| Data location | one site | many sites |
| Site failure | whole system stops | other sites keep working |
| Local queries | cross the network | answered locally, faster |
| Growth | bigger machine | add a site |
| Control and security | simple | harder, many sites |
| Design, recovery | simple | complex |

**Reference architecture (four schema levels).**

```dot
rankdir=TB; e1[label="External schema 1\n(user view)"];e2[label="External schema 2"];e3[label="External schema n"];g[label="Global conceptual schema\n(whole database, one logical design)",fillcolor="#fff3cd"];f[label="Fragmentation and allocation schema\n(which piece is at which site)",fillcolor="#fff3cd"];l1[label="Local conceptual\nschema, site 1"];l2[label="Local conceptual\nschema, site 2"];i1[label="Local internal\nschema + DB 1",shape=cylinder];i2[label="Local internal\nschema + DB 2",shape=cylinder]; e1->g;e2->g;e3->g;g->f;f->l1;f->l2;l1->i1;l2->i2;
```

**Types of system.**

- **Homogeneous**: every site runs the same DBMS software and the sites cooperate. Easy to design.
- **Heterogeneous**: sites run different DBMSs or schemas. Needs gateways to translate queries.
- **Federated / multidatabase**: independent databases, each with its own users, joined by a layer on top.

**Architectures.**

1. **Client/server**: clients send queries, one or more servers hold the data.
2. **Peer-to-peer**: every site is both client and server, and each can run global transactions.
3. **Multidatabase**: a global layer over autonomous local DBMSs.

**Transparency** (what the DDBMS hides):

- *Location*: the user need not know where the data is.
- *Fragmentation*: the user need not know the table is split.
- *Replication*: the user need not know there are copies.
- *Naming*: names are unique across the system.

**Exam tip.** Define DDB and DDBMS, draw the schema levels, compare with centralised in a table, and list the transparencies.

@topic Distributed data storage: fragmentation, replication, allocation
There are two ways to store a relation across sites, and they are normally combined: **split it** (fragmentation) and **copy it** (replication).

**Fragmentation.** Take this relation:

| acc_no | branch | balance |
|---|---|---|
| A1 | Salem | 500 |
| A2 | Chennai | 900 |
| A3 | Salem | 700 |

1. **Horizontal**: split by rows with a selection. Salem site keeps σ branch='Salem' (A1, A3), Chennai site keeps σ branch='Chennai' (A2). Rebuild with **union**.
2. **Vertical**: split by columns with a projection. Every piece keeps the **primary key** (acc_no, branch) and (acc_no, balance). Rebuild with a **join** on the key.
3. **Derived horizontal**: split a child table by the fragments of its parent (keep each Salem customer's loans at Salem). It uses a semijoin.
4. **Mixed (hybrid)**: horizontal followed by vertical, or the reverse.

```dot
rankdir=LR; a[label="ACCOUNT\n(global table)",fillcolor="#fff3cd"];h1[label="Salem rows\nA1, A3"];h2[label="Chennai rows\nA2"];s1[label="Salem site",shape=cylinder];s2[label="Chennai site",shape=cylinder]; a->h1[label="branch = Salem"];a->h2[label="branch = Chennai"];h1->s1;h2->s2;
```

**Three rules of correct fragmentation.**

- **Completeness**: every row (or column) of R is in at least one fragment.
- **Reconstruction**: R can be rebuilt from the fragments.
- **Disjointness**: no row is in two horizontal fragments (only the key repeats in vertical ones).

**Replication.** A copy of a fragment is kept at more than one site.

| Scheme | Reads | Updates | Availability |
|---|---|---|---|
| Full replication | fastest | slowest, all copies change | highest |
| Partial replication | good | moderate | good |
| No replication | may be remote | simplest | lowest |

**Allocation** decides which site stores which fragment. The aim is to put data where it is used most, balancing read cost, update cost and storage. Rule of thumb: replicate a fragment when reads are many and updates are few.

**Exam tip.** Show horizontal and vertical fragmentation on a small table with the rebuild operation, state the three rules, then compare the replication schemes.

@topic Distributed transactions and their management
A **distributed transaction** reads or writes data at two or more sites. Example: move Rs. 500 from A1 at Salem to A2 at Chennai. It is divided into **subtransactions**, one per site, and all must commit or none.

**System structure at each site.**

- **Transaction manager (TM)**: runs the local subtransactions, keeps the log, and handles concurrency at that site.
- **Transaction coordinator (TC)**: starts the transaction, splits it, sends the parts to sites, and leads the commit or abort.

```dot
rankdir=TB; c[label="Coordinator (Salem)\nstarts transaction T",fillcolor="#fff3cd"];p1[label="TM Salem\nA1 = A1 - 500"];p2[label="TM Chennai\nA2 = A2 + 500"];d1[label="Salem DB + log",shape=cylinder];d2[label="Chennai DB + log",shape=cylinder]; c->p1;c->p2;p1->d1;p2->d2;
```

**Extra failures** compared with a single machine: a site fails, a message is lost, a link fails, or the network is **partitioned** into groups that cannot talk.

**Two-phase commit (2PC)** gives atomicity.

1. **Voting phase.** The coordinator writes *prepare T* to its log and asks every site to prepare. Each site writes *ready T* and replies yes, or writes *no T* and replies no.
2. **Decision phase.** All yes: the coordinator writes *commit T* and tells everyone to commit. Any no, or a timeout: it writes *abort T* and tells everyone to abort. Sites obey and acknowledge.

```mermaid
sequenceDiagram
  participant C as Coordinator
  participant S as Salem
  participant H as Chennai
  C->>S: prepare T
  C->>H: prepare T
  S-->>C: ready
  H-->>C: ready
  Note over C: write commit T in the log
  C->>S: commit T
  C->>H: commit T
  S-->>C: ack
  H-->>C: ack
```

**Weakness: blocking.** If the coordinator dies after the sites voted ready, they must wait, holding their locks. **Three-phase commit** adds a pre-commit step to avoid this, assuming no network partition.

**Concurrency control across sites.**

- **Single lock manager**: one site grants all locks. Simple, but a bottleneck and single point of failure.
- **Distributed lock manager**: each site locks its own data. For copies: **primary copy**, **majority** (lock more than half), **biased** (read lock one copy, write lock all) or **quorum** (Qr + Qw > S and 2Qw > S).
- **Timestamping**: each site makes a unique stamp as (local counter, site id).

**Quorum example.** S = 5 copies, Qw = 3, Qr = 3: 3 + 3 = 6 > 5 and 2 × 3 = 6 > 5, so every read meets the latest write.

**Deadlock** can span sites, so local wait-for graphs are joined into a global graph to find cycles.

**Exam tip.** Draw the coordinator and participants, write the two phases of 2PC with log records, and state the blocking problem.

@topic Distributed query processing
In one machine the main cost is disk access. Across sites, the main cost is usually **data sent over the network**, so the optimiser tries to move as few bytes as possible.

**Four steps.**

```dot
rankdir=LR; a[label="Query on\nglobal tables"];b[label="1. Decomposition\nSQL to algebra"];c[label="2. Localisation\nreplace tables by fragments"];d[label="3. Global optimisation\nbest order and sites"];e[label="4. Local optimisation\neach site picks its access path"]; a->b->c->d->e;
```

**Localisation example.** SELECT * FROM account WHERE branch='Salem' becomes σ branch='Salem' (ACC_salem ∪ ACC_chennai). The Chennai fragment can never match, so it is dropped and the query runs at one site.

**Worked example: choosing where to join.**

- EMPLOYEE at site 1: 10 000 rows of 100 bytes = 1 000 000 bytes.
- DEPARTMENT at site 2: 100 rows of 35 bytes = 3500 bytes.
- The query joins them on the department number and needs 40 bytes per result row, 10 000 rows = 400 000 bytes, wanted at site 3.

| Strategy | Data sent | Bytes |
|---|---|---|
| 1. Send both tables to site 3, join there | 1 000 000 + 3500 | 1 003 500 |
| 2. Send EMPLOYEE to site 2, join, send result to site 3 | 1 000 000 + 400 000 | 1 400 000 |
| 3. Send DEPARTMENT to site 1, join, send result to site 3 | 3500 + 400 000 | **403 500** |

Strategy 3 wins.

**Semijoin** reduces it further when only some rows match. To compute R ⋈ S with R at site 1 and S at site 2:

1. Send only the join column of S to site 1.
2. At site 1 keep the rows of R that match (R ⋉ S).
3. Send these fewer rows to site 2 and finish the join.

It pays when size of the join column + size of the reduced R is less than size of the whole R. Example: R = 1 000 000 bytes, join column = 400 bytes, 10% of R matches = 100 000 bytes. Cost 100 400 bytes instead of 1 000 000.

**Exam tip.** Write the four steps, then work one numeric comparison of three strategies and finish with the semijoin.

@topic Event-condition-action model and active databases
A normal database is **passive**: it acts only when a user or program asks. An **active database** also reacts by itself, using rules in the **event-condition-action (ECA)** form.

- **Event**: what triggers the rule (INSERT, UPDATE, DELETE, a time, or a signal from a program).
- **Condition**: checked when the event occurs. If it is empty, it is taken as true.
- **Action**: SQL statements or a program run when the condition is true.

```dot
rankdir=LR; e[label="Event\nstock updated",fillcolor="#fff3cd"];c[label="Condition\nqty below 10?",shape=diamond];a[label="Action\ninsert a reorder row"];n[label="Do nothing"]; e->c;c->a[label="true"];c->n[label="false"];
```

**Example trigger (Oracle style).**

```sql
CREATE TRIGGER reorder
AFTER UPDATE OF qty ON stock        -- event
FOR EACH ROW
WHEN (NEW.qty < 10)                 -- condition
BEGIN
  INSERT INTO purchase_order(item, ordered_on)   -- action
  VALUES (:NEW.item, SYSDATE);
END;
```

**Design issues.**

1. **Activation**: rules can be switched on, switched off, dropped, or grouped into rule sets.
2. **Before, after or instead of** the triggering statement.
3. **Row level or statement level**: once per changed row or once per statement.
4. **When the condition is considered**: *immediate* (same transaction, at once), *deferred* (at the end of the transaction) or *detached* (separate transaction).
5. **Rule order**: when several rules fire together, a priority or creation order decides.

**Implementation issues.**

- **Termination**: rule A fires rule B, which fires A again, for ever. Draw a triggering graph; no cycle means it will stop. Systems also limit the nesting depth.
- **Confluence**: the final state should not depend on the order of firing.
- **Overhead**: every update now does extra checking, so conditions must be cheap and indexed.
- **Debugging**: actions happen silently, so good documentation is needed.

**Uses.** Notification (low stock, low balance), enforcing integrity rules, keeping derived totals and materialised views up to date, audit logs.

**Exam tip.** Explain E, C and A with one trigger in SQL, then give the design issues and the termination problem.

@topic Open database connectivity (ODBC)
**ODBC** is a standard C-language interface that lets one program talk to any relational database without being rewritten. The program calls ODBC functions; a **driver** for that database translates them.

**Why.** Without it, a program written for Oracle calls Oracle's own library and must be changed for MySQL. With ODBC you only change the driver and the data source name.

**Four parts.**

```dot
rankdir=TB; a[label="Application\ncalls ODBC functions, sends SQL",fillcolor="#fff3cd"];m[label="Driver manager\nloads the right driver"];d1[label="MySQL driver"];d2[label="Oracle driver"];d3[label="SQL Server driver"];s1[label="MySQL",shape=cylinder];s2[label="Oracle",shape=cylinder];s3[label="SQL Server",shape=cylinder]; a->m;m->d1->s1;m->d2->s2;m->d3->s3;
```

- **Application**: connects, sends SQL, reads results.
- **Driver manager**: loads and unloads drivers, passes calls to them.
- **Driver**: translates the calls for one DBMS and returns results and errors in a standard form.
- **Data source**: the database itself, identified by a **DSN (data source name)**.

**Steps in a program.**

1. Allocate an environment handle and a connection handle: SQLAllocHandle.
2. Connect: SQLConnect(dsn, user, password).
3. Allocate a statement handle and run SQL: SQLExecDirect.
4. Bind columns and read rows: SQLBindCol, SQLFetch.
5. Commit or roll back: SQLEndTran.
6. Free the handles and disconnect: SQLDisconnect, SQLFreeHandle.

```c
SQLConnect(dbc, "college", SQL_NTS, "user", SQL_NTS, "pwd", SQL_NTS);
SQLExecDirect(stmt, "SELECT name, mark FROM student", SQL_NTS);
SQLBindCol(stmt, 1, SQL_C_CHAR, name, sizeof(name), &len);
SQLBindCol(stmt, 2, SQL_C_LONG, &mark, 0, &len);
while (SQLFetch(stmt) == SQL_SUCCESS)
    printf("%s %d\n", name, mark);
```

**ODBC versus JDBC.**

| Point | ODBC | JDBC |
|---|---|---|
| Language | C interface, usable from many languages | Java only |
| Style | function calls and handles | classes and objects |
| Drivers | native code, installed on each machine | mostly pure Java, no installation |
| Platform | depends on the driver | any machine with a JVM |

**Exam tip.** Draw the four-part architecture, list the six steps, and add the comparison with JDBC.
@unit OBJECT ORIENTED DATABASES
@topic Introduction to object-oriented databases and approaches
An **object-oriented database (OODB)** stores **objects**, the same objects a program uses in Java or C++, instead of flat rows. An object has data (attributes), behaviour (methods) and a permanent identity.

**Why relational tables are not enough.** Engineering drawings, multimedia, maps and software designs have nested structure, many types and long links. Storing one car design may need dozens of tables and joins. Also, the program thinks in objects and the database in rows, so code must keep converting: this is the **impedance mismatch**.

**Core ideas.**

| Idea | Meaning | Example |
|---|---|---|
| Object identity (OID) | system-given id that never changes, even if all values change | two students with the same name are still two objects |
| Complex object | attributes can be sets, lists or other objects | a Department has a set of Teachers |
| Encapsulation | data is reached through methods | account.withdraw(500) |
| Class | group of objects with the same structure | Student |
| Inheritance | a subclass reuses its parent | PGStudent is a Student |
| Overriding, late binding | the right version of a method is picked at run time | display() for each shape |
| Extensibility | users can add new types | Polygon, Image |

**Three approaches.**

1. **Extend an object-oriented language with persistence** (pure OODBMS): Java or C++ objects are saved directly. Examples: ObjectStore, db4o, Versant.
2. **Extend the relational model with object features** (object-relational, ORDBMS): SQL plus user-defined types, inheritance, collections. Examples: Oracle, PostgreSQL.
3. **Object-relational mapping (ORM)**: keep a normal relational database and let a library convert. Example: Hibernate.

```dot
rankdir=LR; p[label="Object program"];a[label="Pure OODBMS\nstores objects as they are"];b[label="ORDBMS\nSQL with object types"];c[label="ORM library\nconverts objects to rows"];r[label="Relational DBMS",shape=cylinder]; p->a;p->b;p->c;c->r;
```

**Must-have features (OODB Manifesto).** Eight from the object side: complex objects, identity, encapsulation, types or classes, inheritance, overriding with late binding, computational completeness, extensibility. Five from the database side: persistence, secondary storage management, concurrency, recovery, ad hoc queries.

**Advantages**: natural modelling, fast navigation by pointers, no mismatch. **Drawbacks**: no single strong mathematical base, weaker standards, less mature tools, smaller market.

**Exam tip.** Start with the impedance mismatch, explain OID and the object ideas in a table, then the three approaches.

@topic Modeling and design of object databases
Design starts from a **class diagram** and turns each class, relationship and inheritance link into the database schema.

**Relationships in an object database** are stored as **references (OIDs)**, not as foreign key values. The ODMG standard keeps both directions in step using **inverse** relationships.

**Example: a college.**

```mermaid
classDiagram
  direction LR
  class Person{name; address}
  class Student{regno; cgpa()}
  class Teacher{salary}
  class Course{code; title}
  Person <|-- Student
  Person <|-- Teacher
  Teacher "1" -- "*" Course : teaches
  Student "*" -- "*" Course : takes
```

**The same design in ODL (Object Definition Language).**

```text
class Person (extent persons) {
  attribute string name;
  attribute struct Addr {string street, string city} address;
};
class Teacher extends Person (extent teachers) {
  attribute float salary;
  relationship set<Course> teaches inverse Course::taught_by;
};
class Course (extent courses key code) {
  attribute string code;
  attribute string title;
  relationship Teacher taught_by inverse Teacher::teaches;
  relationship set<Student> taken_by inverse Student::takes;
};
class Student extends Person (extent students key regno) {
  attribute string regno;
  relationship set<Course> takes inverse Course::taken_by;
  float cgpa();
};
```

- **extent**: the set of all objects of the class, like a table name for queries.
- **key**: attribute that must be unique.
- **relationship ... inverse**: a two-way link kept consistent by the system.
- **attribute** may hold a struct, set, bag, list or array.

**Design steps.**

1. Find the classes, attributes and methods.
2. Decide the inheritance tree (keep it shallow).
3. Map 1:1 to a single reference, 1:N to a set on one side and a reference on the other, M:N to a set on both sides.
4. Declare inverses, extents and keys.
5. Decide **clustering**: store objects that are used together on the same page.

**Same relationship in both worlds.**

| Relationship | Relational | Object |
|---|---|---|
| 1:N | foreign key in the N side | set of references and inverse |
| M:N | separate table with two keys | set of references on both sides |
| Inheritance | extra tables and joins | extends |
| Multi-valued attribute | separate table | set or list attribute |

**Exam tip.** Draw a small class diagram and write its ODL, pointing out extent, key and inverse.

@topic Persistence
**Persistence** means an object lives longer than the program that created it. A normal (**transient**) object disappears when the program ends; a **persistent** object stays in the database and can be used again by any program.

**Ways to make an object persistent.**

| Way | How | Remark |
|---|---|---|
| By class | all objects of a class declared persistent are saved | simple, not flexible |
| By creation | a special call creates a persistent object: new(db) Student() | clear, used in C++ bindings |
| By marking | created normally, then marked persistent before the program ends | flexible |
| By reachability | anything reachable from a named root object is saved automatically | natural, used in Java bindings |

**Persistence by reachability.**

```dot
rankdir=LR; r[label="Root: college",fillcolor="#fff3cd"];d[label="Dept CSE"];s1[label="Student Ravi"];s2[label="Student Priya"];x[label="Temp object\n(not reachable, not saved)",fillcolor="#f8d7da"]; r->d;d->s1;d->s2;
```

**Naming and finding objects.** A program enters the database through a **named root** or through a class **extent**, then follows references to other objects.

**OID and pointer swizzling.** On disk, a reference is an OID. In memory, following it needs a real address. **Swizzling** converts the OID into a memory pointer when the object is loaded.

- *Eager*: convert all references as soon as the object is loaded.
- *Lazy*: convert only when the reference is first followed.

After swizzling, following a link is as quick as a normal pointer, which is why object databases are fast for navigation.

**Example with an ORM (Java, JPA style).**

```java
EntityManager em = factory.createEntityManager();
em.getTransaction().begin();
Student s = new Student("23CS01", "Ravi");  // transient
em.persist(s);                              // now persistent
em.getTransaction().commit();               // written to disk
```

**Garbage collection.** An object that no root can reach any more can be deleted by the system.

**Exam tip.** Define transient and persistent, list the four ways with one line each, and explain swizzling.

@topic Query languages: OQL and object SQL
**OQL (Object Query Language)** is the ODMG query language. It looks like SQL but works on objects, follows references with a dot, and can call methods.

**Basic query.**

```sql
SELECT s.name
FROM   s IN students
WHERE  s.address.city = "Salem";
```

**Path expressions** replace joins. "Names of teachers of courses titled Networks":

```sql
SELECT c.taught_by.name
FROM   c IN courses
WHERE  c.title = "Networks";
```

A path cannot pass straight through a set, so give the set its own variable. "Titles of courses taken by Ravi":

```sql
SELECT c.title
FROM   s IN students, c IN s.takes
WHERE  s.name = "Ravi";
```

**More features.**

- **Method in a query**: WHERE s.cgpa() > 8.0
- **Struct result**: SELECT struct(n: s.name, g: s.cgpa()) FROM s IN students
- **Aggregates**: count(students), avg(SELECT t.salary FROM t IN teachers)
- **Quantifiers**: for all c in s.takes : c.credits = 3, and exists c in s.takes : c.code = "C05"
- **Result types**: a bag by default, a set with DISTINCT, a list with ORDER BY.

**Object features in SQL (SQL:1999 onwards, Oracle style).**

```sql
CREATE TYPE addr_t AS OBJECT (street VARCHAR2(30), city VARCHAR2(20));
CREATE TYPE student_t AS OBJECT (regno VARCHAR2(10), name VARCHAR2(30), address addr_t);
CREATE TABLE student OF student_t;
INSERT INTO student VALUES ('23CS01', 'Ravi', addr_t('Fort Road', 'Salem'));
SELECT s.name FROM student s WHERE s.address.city = 'Salem';
```

**SQL versus OQL.**

| Point | SQL | OQL |
|---|---|---|
| Works on | tables of rows | extents of objects |
| Join | join condition on keys | path expression |
| Methods | not in classic SQL | can be called |
| Result | table | bag, set, list, struct or object |
| Update | INSERT, UPDATE, DELETE | done through methods in the program |

**Exam tip.** Write three OQL queries: a simple one, one with a path, one through a set, then compare with SQL.

@topic Transactions and concurrency in object databases
Object database transactions still need the **ACID** properties: atomicity, consistency, isolation, durability. The difference is the work they carry.

| Business transaction | Design (object) transaction |
|---|---|
| ends in milliseconds | may last hours or days |
| touches a few rows | touches a large, linked design |
| can be redone if aborted | redoing it loses a day's work |
| users compete | users cooperate |

**Long-duration transactions.** Strict two-phase locking would block a colleague for the whole day, and an abort would throw away hours of work. So other models are used.

1. **Nested transactions**: a transaction has child transactions. A child can fail and be retried without aborting the parent. The parent's commit makes everything final.
2. **Check-out / check-in**: the designer copies an object to a private workspace, works on it, then checks it in as a new version. This is how Git works.
3. **Sagas**: a chain of short transactions, each with a **compensating transaction** that undoes it if a later step fails.
4. **Cooperative groups**: members of a team may see each other's uncommitted work.

**Locking on objects: granularity.** Locks can be put on the database, a class, an object or an attribute.

```dot
rankdir=TB; d[label="Database"];c1[label="Class Student"];c2[label="Class Course"];o1[label="Object Ravi"];o2[label="Object Priya"]; d->c1;d->c2;c1->o1;c1->o2;
```

**Intention locks** let a transaction lock one object without checking every other one: to write *Ravi*, take IX on the database, IX on class Student, then X on Ravi.

| Held \ asked | IS | IX | S | SIX | X |
|---|---|---|---|---|---|
| IS | yes | yes | yes | yes | no |
| IX | yes | yes | no | no | no |
| S | yes | no | yes | no | no |
| SIX | yes | no | no | no | no |
| X | no | no | no | no | no |

**Extra needs of objects.**

- Locking a class for a query should also lock its **subclasses**.
- Locking a **composite object** (a car) should lock its parts (engine, wheels) in one step.
- **Semantic locking**: two method calls that commute, such as two deposits, may run together.

**Exam tip.** Contrast short and long transactions, explain nested transactions and check-out/check-in, and give the intention lock table.

@topic Multi-version locks and recovery
**Idea of multiversion concurrency control (MVCC).** A write does not overwrite the old value. It creates a **new version**. A reader is given the version that was correct when it started, so **readers never block writers and writers never block readers**.

**Multiversion two-phase locking** uses three lock modes on an item X:

- **Read (R)**, **Write (W)** and **Certify (C)**.
- While T holds a write lock, the old committed version stays readable by others. T works on a new version.
- Before commit, T must upgrade its write locks to certify locks. Certify waits for all readers to finish, then the new version replaces the old one.

| Held \ asked | Read | Write | Certify |
|---|---|---|---|
| Read | yes | yes | no |
| Write | yes | no | no |
| Certify | no | no | no |

In ordinary locking, read and write conflict. Here they do not, and only the short certify step waits.

**Example.**

1. X = 100. T1 takes a write lock and prepares X' = 150.
2. T2 reads X and gets 100 at once, without waiting.
3. T1 asks for the certify lock. It waits until T2 has finished reading.
4. T1 commits. X is now 150.

**Multiversion timestamp ordering.** Each version Xk has a write stamp W-TS and a read stamp R-TS. A read by T gets the version with the largest W-TS not above TS(T), so reads never fail. A write by T is rejected if a younger transaction has already read the version that T would replace.

**Versions as a design feature.** In design databases old versions are kept on purpose: version 1, version 2, and alternatives branching from version 2. A **configuration** is one consistent choice of versions of all parts.

```dot
rankdir=LR; v1[label="Gear v1"];v2[label="Gear v2"];v3[label="Gear v3"];v2a[label="Gear v2.1\n(alternative)"]; v1->v2->v3;v2->v2a;
```

**Recovery.** Failures: transaction failure, system crash, media failure.

- **Write-ahead log (WAL)**: write the log record to disk before changing the object. The log holds the old value (for undo) and the new value (for redo).
- **After a crash**: redo the transactions that committed, undo those that did not.
- **Checkpoint**: save the state regularly so only the recent log is needed.
- **Shadow paging**: keep the old page and write to a new one; commit switches the pointer.
- **Media failure**: restore the last backup and redo from the log.
- For long transactions, **savepoints** and versions let the user go back a little instead of losing everything.

**Exam tip.** Give the certify-lock table and the four-step example, then the log-based recovery rules.
@unit EMERGING SYSTEMS
@topic Enhanced data models
The basic relational model handles simple, flat data. Newer applications need more, so several **enhanced data models** were added.

**1. Enhanced ER (EER) model.** ER plus:

- **Specialisation**: split a class into subclasses (Employee into Engineer and Clerk).
- **Generalisation**: the reverse, combine common parts into a superclass.
- **Attribute inheritance**: a subclass gets all attributes of its superclass.
- **Category (union type)**: an owner can be a Person or a Company.
- **Aggregation**: treat a relationship as an object that can take part in another relationship.

```dot
rankdir=TB; p[label="EMPLOYEE\neno, name, salary",fillcolor="#fff3cd"];d[label="d",shape=circle];e[label="ENGINEER\nskill"];c[label="CLERK\ntyping speed"];m[label="MANAGER\nbudget"]; p->d[arrowhead=none];d->e;d->c;d->m;
```

*Constraints on specialisation*: **disjoint (d)** means an entity is in only one subclass; **overlapping (o)** allows more than one. **Total** means every entity must be in some subclass; **partial** means it need not be.

**2. Object-relational model.** SQL tables plus user-defined types, arrays, nested tables, inheritance and methods. Good when data is mostly tabular with some complex values.

**3. Active model.** Tables plus event-condition-action rules.

**4. Temporal model.** Every row carries the time when it was true.

**5. Spatial model.** Points, lines and polygons with operators such as *distance* and *overlaps*.

**6. Multimedia model.** Images, audio and video with content-based search.

**7. Deductive model.** Facts plus logic rules that derive new facts, including recursion.

**8. Semi-structured model.** XML and JSON: the data carries its own labels, and records need not have the same fields.

| Model | Extra thing it stores | Example use |
|---|---|---|
| Object-relational | complex types | product design |
| Active | rules | stock alerts |
| Temporal | time | salary history |
| Spatial | location | maps |
| Deductive | logic rules | family tree, routes |
| Semi-structured | tagged data | web data exchange |

**Exam tip.** Draw one EER specialisation with d/o and total/partial, then list the other models with one use each.

@topic Client/server model
In the **client/server model** the work is divided: the **client** asks, the **server** answers. The client shows screens and takes input. The server stores data and runs queries for many clients.

**Two-tier.** Client talks directly to the database server.

**Three-tier.** An application server sits between them and holds the business rules.

```dot
rankdir=LR; subgraph cluster_a{label="Two-tier";color="#9bb8d3";a1[label="Client\nscreens + rules"];a2[label="DB server",shape=cylinder];a1->a2[label="SQL"]} subgraph cluster_b{label="Three-tier";color="#9bb8d3";b1[label="Client\nscreens only"];b2[label="Application server\nbusiness rules",fillcolor="#fff3cd"];b3[label="DB server",shape=cylinder];b1->b2[label="request"];b2->b3[label="SQL"]}
```

| Point | Two-tier | Three-tier |
|---|---|---|
| Business rules | in every client | in the middle tier |
| Changing a rule | update every PC | update one server |
| Users supported | tens to a few hundred | thousands |
| Security | clients reach the database | database is hidden |
| Speed of building | quick | more work |
| Example | office billing software | internet banking |

**What each side does in a database system.**

- *Client*: user interface, checks input, prepares the request, shows the result.
- *Server*: checks permission, optimises and runs SQL, controls concurrency, keeps the log and recovers.

**Kinds of server.** *Transaction (query) server*: client sends SQL, gets rows. *Data server*: client gets pages or objects and works on them locally, common in object databases.

**Fat and thin clients.** A fat client does much of the work itself. A thin client, such as a browser, only displays.

**Reducing network trips.** Use **stored procedures** (one call runs many statements at the server), connection pooling, and fetch rows in blocks.

**Advantages**: shared data, central control and backup, clients can be any platform. **Drawbacks**: server is a single point of failure and a bottleneck, network dependence, server cost.

**Exam tip.** Draw two-tier and three-tier side by side and compare them in a table.

@topic Data warehousing
A **data warehouse** is a subject-oriented, integrated, time-variant and non-volatile collection of data that supports management decisions (W. H. Inmon).

- **Subject-oriented**: organised by sales, customer, product, not by application.
- **Integrated**: data from many sources in one format (M/F, 0/1 and male/female all become one code).
- **Time-variant**: keeps years of history.
- **Non-volatile**: data is loaded and read, not updated by users.

**Architecture.**

```dot
rankdir=LR; s1[label="Billing DB",shape=cylinder];s2[label="CRM",shape=cylinder];s3[label="Files"];e[label="ETL\nextract, clean,\ntransform, load",fillcolor="#fff3cd"];w[label="Data warehouse\n+ metadata",shape=cylinder];m1[label="Sales mart"];m2[label="Finance mart"];o[label="OLAP, reports,\ndata mining"]; s1->e;s2->e;s3->e;e->w;w->m1->o;w->m2->o;
```

A **data mart** is a small warehouse for one department.

**OLTP versus OLAP.**

| Point | OLTP (daily database) | OLAP (warehouse) |
|---|---|---|
| Purpose | run the business | analyse the business |
| Data | current, detailed | historical, summarised |
| Query | short, a few rows | long, millions of rows |
| Work | read and write | mostly read |
| Design | normalised ER | star or snowflake |
| Users | clerks, customers | managers, analysts |

**Star schema.** One big **fact table** with numbers, surrounded by **dimension tables** that describe them.

```dot
layout=neato; f[label="SALES (fact)\ntime_id, item_id,\nstore_id, units, amount",fillcolor="#fff3cd",pos="0,0!"];t[label="TIME\nday, month, year",pos="0,1.5!"];i[label="ITEM\nname, brand, type",pos="-3,0!"];s[label="STORE\ncity, state",pos="3,0!"];f->t[arrowhead=none];f->i[arrowhead=none];f->s[arrowhead=none];
```

**Snowflake schema**: dimensions are normalised further (STORE points to a CITY table). Saves space, needs more joins. **Fact constellation**: several fact tables share dimensions.

**OLAP operations** on the data cube:

- **Roll-up**: city to state (less detail).
- **Drill-down**: year to month (more detail).
- **Slice**: fix one dimension (year = 2026).
- **Dice**: pick a sub-cube (2025 to 2026, Salem and Erode).
- **Pivot**: rotate rows and columns.

**Exam tip.** Give Inmon's four features, the architecture with ETL, OLTP versus OLAP, and a star schema.

@topic Data mining
**Data mining** finds useful, previously unknown patterns in large data. It is one step of **KDD (knowledge discovery in databases)**.

```dot
rankdir=LR; a[label="Data"];b[label="Selection"];c[label="Cleaning"];d[label="Transformation"];e[label="Data mining",fillcolor="#fff3cd"];f[label="Evaluation"];g[label="Knowledge"]; a->b->c->d->e->f->g;
```

**Main tasks.**

| Task | Question it answers | Method | Example |
|---|---|---|---|
| Classification | which class? | decision tree, naive Bayes | loan: safe or risky |
| Clustering | which ones are alike? | k-means | customer groups |
| Association rules | what goes together? | Apriori | bread and butter |
| Regression | what number? | linear regression | next month's sales |
| Outlier detection | what is unusual? | distance, density | card fraud |

**Association rules: worked example.** Five bills:

| Bill | Items |
|---|---|
| 1 | bread, butter, milk |
| 2 | bread, butter |
| 3 | bread, milk |
| 4 | butter, milk |
| 5 | bread, butter, milk |

Rule: bread → butter.

- **Support** = bills with both / all bills = 3 / 5 = 60% (bills 1, 2, 5).
- **Confidence** = bills with both / bills with bread = 3 / 4 = 75%.
- **Lift** = confidence / support of butter = 0.75 / 0.8 = 0.94. Below 1, so bread does not really raise the chance of butter here.

**Apriori idea.** If an item set is frequent, all its subsets are frequent. So build sets of size 1, keep the frequent ones, join them to get size 2, and so on, dropping any set with an infrequent subset. With minimum support 60%: all three single items have support 4/5; all three pairs have support 3/5; the triple has 2/5 and is dropped.

**k-means steps.** Choose k centres, put each point with its nearest centre, move each centre to the mean of its points, repeat until nothing changes.

**Warehouse and mining.** The warehouse gives clean, integrated, historical data; mining works on it. OLAP answers questions you ask. Mining finds questions you did not think of.

**Exam tip.** Draw the KDD steps, list the tasks, and work support and confidence on a small table.

@topic Web databases
A **web database** is a database that users reach through a web browser. Shopping sites, ticket booking and result portals are all web databases.

**How a request travels.**

```mermaid
sequenceDiagram
  participant B as Browser
  participant W as Web server
  participant A as Application (PHP, JSP)
  participant D as Database
  B->>W: HTTP request: /result?reg=23CS01
  W->>A: run the page
  A->>D: SELECT * FROM result WHERE reg = ?
  D-->>A: rows
  A-->>W: HTML or JSON
  W-->>B: page shown
```

**Ways to connect the web and the database.**

1. **CGI**: the server starts a new program for every request. Simple but slow.
2. **Server-side scripts**: PHP, JSP, ASP.NET run inside the server. Fast and common.
3. **Application servers and ORM**: Java, Python or Node services with connection pools.
4. **Web services (REST)**: the server returns JSON or XML, and the page or mobile app shows it.

**Kinds of data on the web.**

- **Structured**: tables behind the site.
- **Semi-structured**: XML, JSON, HTML. Tags describe the data and the shape can vary.
- **Unstructured**: text, images, video.
- **Surface web**: pages a search engine can reach. **Deep web**: pages made only when a form is submitted, such as your exam result.

**Issues to handle.**

| Issue | Answer |
|---|---|
| HTTP forgets the user between requests | sessions and cookies |
| Thousands of users at once | connection pooling, caching, replicas |
| SQL injection | prepared statements, never join user text into SQL |
| Privacy | HTTPS, hashing passwords, access control |
| Heavy pages | cache results, paginate |

**SQL injection example.** If the code joins text, the input `' OR '1'='1` makes the condition always true and shows every row. With `WHERE reg = ?` the same input is only a string that matches nothing.

**Exam tip.** Draw the four-part flow, list the connection methods, and explain sessions and SQL injection.

@topic Mobile databases
A **mobile database** lets a user keep and use data on a phone or laptop that moves, loses signal, and later joins back to the main database. Example: a field salesman takes orders in a village without network, and they upload when he reaches town.

**Architecture.**

```dot
rankdir=TB; c[label="Fixed hosts:\ncorporate database server",shape=cylinder,fillcolor="#fff3cd"];b1[label="Base station 1\n(mobile support station)"];b2[label="Base station 2"];m1[label="Phone A\nlocal database"];m2[label="Phone B\nlocal database"];m3[label="Laptop C\nlocal database"]; c->b1[dir=both,label="fixed network"];c->b2[dir=both];b1->m1[dir=both,style=dashed,label="wireless"];b1->m2[dir=both,style=dashed];b2->m3[dir=both,style=dashed];
```

- **Fixed host**: normal server on a wired network.
- **Mobile support station**: connects mobile units in its area (**cell**).
- **Mobile unit**: device with its own small database, such as SQLite.
- **Handoff**: moving from one cell to the next while work continues.

**Special problems.**

| Problem | Way to handle it |
|---|---|
| Frequent disconnection | cache data on the device, work offline, synchronise later |
| Low and uneven bandwidth | send only changes, compress |
| Small battery | fewer transmissions, selective tuning |
| Small memory and screen | keep only needed rows |
| Changing location | location-dependent queries ("nearest ATM") |
| Theft | encryption, remote wipe |

**Data delivery.** *Pull*: the phone asks. *Push (broadcast)*: the server keeps sending popular data in a cycle and any number of phones listen, like a **broadcast disk**. Hot items are repeated more often.

**Transactions.** Long and often broken by disconnection. The common model is **two-tier replication**: *tentative* transactions run on the phone, then are run again on the server when connected. If the server rejects one, the user is told.

**Synchronisation conflicts.** Two users change the same row offline. Rules: latest time wins, server wins, field-by-field merge, or ask the user.

**Exam tip.** Draw fixed hosts, base stations and mobile units, then give the problems and answers table and explain tentative transactions.
@unit DATABASE DESIGN ISSUES
@topic Entity-relationship model
The **ER model** describes data as **entities**, their **attributes** and the **relationships** between them. It is drawn before any table is made.

**Parts.**

| Part | Symbol | Example |
|---|---|---|
| Entity | rectangle | STUDENT |
| Weak entity | double rectangle | DEPENDENT of an employee |
| Attribute | oval | name |
| Key attribute | underlined | regno |
| Multivalued attribute | double oval | phone numbers |
| Derived attribute | dashed oval | age from date of birth |
| Relationship | diamond | ENROLS |

**Cardinality.** 1:1 (person and passport), 1:N (department and students), M:N (students and courses). **Participation** is total (every loan must have a customer) or partial.

**Example.**

```dot
graph G{layout=neato; s[label="STUDENT",pos="0,0!",fillcolor="#fff3cd"];e[label="ENROLS",shape=diamond,pos="2.4,0!"];c[label="COURSE",pos="4.8,0!",fillcolor="#fff3cd"];w[label="WORKS\nUNDER",shape=diamond,pos="0,-1.5!"];d[label="DEPT",pos="2.4,-1.5!",fillcolor="#fff3cd"];a1[label="regno (key)",shape=ellipse,pos="-1,1.1!"];a2[label="name",shape=ellipse,pos="0.7,1.1!"];a3[label="mark",shape=ellipse,pos="2.4,1.2!"];a4[label="code (key)",shape=ellipse,pos="4.1,1.1!"];a5[label="title",shape=ellipse,pos="5.8,1.1!"]; s--e[label="M"];e--c[label="N"];s--w[label="N"];w--d[label="1"];s--a1;s--a2;e--a3;c--a4;c--a5}
```

**Converting ER to tables.**

1. Each strong entity becomes a table: STUDENT(<u>regno</u>, name).
2. A weak entity becomes a table with the owner's key added.
3. 1:1: put the key of one side as a foreign key in the other, preferably on the total side.
4. 1:N: put the key of the 1 side as a foreign key in the N side: STUDENT(<u>regno</u>, name, deptno).
5. M:N: make a new table with both keys and the relationship's attributes: ENROLS(<u>regno, code</u>, mark).
6. Multivalued attribute: a separate table PHONE(<u>regno, phone</u>).
7. Derived attribute: not stored.

**Design steps.** Requirements, then ER diagram (conceptual), then tables (logical), then indexes and files (physical).

**Exam tip.** Draw one full ER diagram with keys and cardinality, then list the seven conversion rules with the resulting tables.

@topic Normalization
**Normalization** splits a badly designed table into smaller ones so that each fact is stored once. It removes three anomalies:

- **Insertion**: cannot add a course until a student joins it.
- **Deletion**: deleting the last student loses the course details.
- **Update**: a changed fee must be corrected in many rows.

**Functional dependency (FD)** X → Y: if two rows agree on X they must agree on Y. regno → name.

**Normal forms.**

| Form | Rule |
|---|---|
| 1NF | every cell holds one value |
| 2NF | 1NF, and no non-key attribute depends on only part of the key |
| 3NF | 2NF, and no non-key attribute depends on another non-key attribute |
| BCNF | for every FD X → Y, X is a super key |
| 4NF | BCNF, and no independent multivalued facts together |
| 5NF | no lossless join decomposition is left except on keys |

**Worked example.** R(regno, course, name, dept, hod, mark), key (regno, course). FDs: regno → name, dept; dept → hod; (regno, course) → mark.

1. **1NF**: all values are single, so yes.
2. **2NF**: name and dept depend on regno alone, part of the key. Split: STUDENT(<u>regno</u>, name, dept, hod) and RESULT(<u>regno, course</u>, mark).
3. **3NF**: in STUDENT, regno → dept → hod is transitive. Split: STUDENT(<u>regno</u>, name, dept) and DEPT(<u>dept</u>, hod).
4. **BCNF**: every left side is now a key, so it is in BCNF too.

```dot
rankdir=TB; r[label="R(regno, course, name, dept, hod, mark)",fillcolor="#f8d7da"];s[label="STUDENT(regno, name, dept, hod)"];m[label="RESULT(regno, course, mark)",fillcolor="#d4edda"];s2[label="STUDENT(regno, name, dept)",fillcolor="#d4edda"];d[label="DEPT(dept, hod)",fillcolor="#d4edda"]; r->s[label="2NF"];r->m;s->s2[label="3NF"];s->d;
```

**Attribute closure** finds keys. (regno, course)⁺ = {regno, course} → add name, dept (from regno) → add hod (from dept) → add mark. All attributes are reached, so (regno, course) is a key.

**A good decomposition** is **lossless** (R1 ∩ R2 is a key of R1 or R2, so joining gives back exactly R) and **dependency preserving** (each FD can be checked in one table). 3NF always allows both. BCNF always allows lossless but may lose a dependency.

**When BCNF differs from 3NF.** R(student, subject, teacher) with teacher → subject and (student, subject) → teacher. It is in 3NF because subject is part of a key, but not in BCNF because teacher is not a super key.

**Exam tip.** State the anomalies, define 1NF to BCNF, and take one table through all steps.

@topic Database security
**Database security** protects data against unauthorised reading, changing or destroying. The three goals are **confidentiality, integrity and availability**.

**Layers of protection.**

```dot
rankdir=LR; a[label="Physical\nlocked server room"];b[label="Network\nfirewall, TLS"];c[label="Operating system\naccounts, patches"];d[label="DBMS\nlogin, privileges",fillcolor="#fff3cd"];e[label="Data\nencryption"]; a->b->c->d->e;
```

**1. Discretionary access control (DAC).** The owner gives and takes privileges.

```sql
GRANT SELECT, UPDATE (mark) ON result TO staff WITH GRANT OPTION;
REVOKE UPDATE ON result FROM staff CASCADE;
```

WITH GRANT OPTION lets staff pass the right on. CASCADE takes it back from everyone who got it through them.

**2. Role-based access control (RBAC).** Give privileges to a role, and the role to users: CREATE ROLE exam_cell; GRANT exam_cell TO ravi. Easy when people change jobs.

**3. Mandatory access control (MAC).** Every row and user has a level: Top Secret > Secret > Confidential > Unclassified. **Bell-LaPadula rules**:

- *No read up*: a user can read only data at or below his level.
- *No write down*: a user can write only at or above his level, so secrets do not leak down.

**4. Views** hide rows and columns: CREATE VIEW pub AS SELECT regno, name FROM student.

**5. Encryption**: of stored files, of columns such as card numbers, and of network traffic. Passwords are stored as salted hashes.

**6. Audit trail**: a log of who did what and when.

**Threats and answers.**

| Threat | Answer |
|---|---|
| SQL injection | prepared statements, input checks |
| Privilege abuse | least privilege, audit |
| Stolen backup | encrypted backups |
| Inference from statistics | limit small groups, add noise |
| Denial of service | rate limits, replicas |

**Statistical database problem.** Each total is harmless, but "average salary of women professors in CSE" may be one person. Fix: refuse queries over fewer than n rows, limit overlapping queries, or add small random noise.

**Exam tip.** Cover DAC with GRANT and REVOKE, MAC with the two Bell-LaPadula rules, RBAC, views, encryption and audit.

@topic Integrity and consistency
**Integrity** means the data obeys the rules of the real world. **Consistency** means the database goes from one correct state to another, even with many users and with failures.

**Integrity constraints.**

| Constraint | Rule | SQL |
|---|---|---|
| Domain | value is of the right type and range | CHECK (mark BETWEEN 0 AND 100) |
| Entity | primary key is unique and not null | PRIMARY KEY (regno) |
| Referential | foreign key matches an existing row or is null | FOREIGN KEY (dept) REFERENCES dept |
| Key | candidate key is unique | UNIQUE (email) |
| General (semantic) | any business rule | ASSERTION or trigger |

```sql
CREATE TABLE student (
  regno CHAR(8) PRIMARY KEY,
  name  VARCHAR(30) NOT NULL,
  email VARCHAR(40) UNIQUE,
  age   INT CHECK (age >= 17),
  dept  CHAR(4) REFERENCES dept(code)
        ON DELETE SET NULL ON UPDATE CASCADE
);
```

**When a referenced row is deleted**: RESTRICT or NO ACTION refuses, CASCADE deletes the children too, SET NULL and SET DEFAULT change the foreign key.

**When it is checked**: IMMEDIATE (after each statement) or DEFERRED (at commit). Deferred is needed when two tables refer to each other.

**Consistency with many users.** Without control these happen:

- **Lost update**: two users read 100, both write, one change vanishes.
- **Dirty read**: reading a value that is later rolled back.
- **Unrepeatable read**: the same row read twice gives different values.
- **Phantom**: the same query run twice gives extra rows.

| Isolation level | Dirty read | Unrepeatable read | Phantom |
|---|---|---|---|
| Read uncommitted | possible | possible | possible |
| Read committed | no | possible | possible |
| Repeatable read | no | no | possible |
| Serializable | no | no | no |

**Consistency across copies.** *Strong*: every read sees the latest write. *Eventual*: copies become equal after some time. The **CAP theorem** says that when the network is partitioned, a system must choose between consistency and availability.

**Exam tip.** List the constraints with SQL, the delete actions, then the isolation table.

@topic Database tuning
**Tuning** means adjusting the database so that it meets its response time and throughput goals. It goes on for the life of the system, because the data and the load keep changing.

**Steps.**

```dot
rankdir=LR; a[label="Measure\n(slow query log,\nCPU, disk, waits)"];b[label="Find the\nbottleneck"];c[label="Change\none thing"];d[label="Measure\nagain"]; a->b->c->d;d->b[label="not enough",constraint=false];
```

**1. Tune the queries (biggest gain).**

- Select only needed columns, not `*`.
- Do not put a function on an indexed column: write `d >= '2026-01-01'` instead of `YEAR(d) = 2026`.
- Avoid a leading wildcard: LIKE '%kumar' cannot use an index.
- Replace correlated subqueries by joins when they run once per row.
- Read the plan with EXPLAIN.

**2. Tune the indexes.**

- Index columns used in WHERE, JOIN and ORDER BY.
- B+ tree for ranges, hash for equality only, bitmap for few distinct values in a warehouse.
- One **clustered** index per table, on the most used range.
- Drop unused indexes; each one slows inserts.

**Example of the gain.** A table has 1 000 000 rows, 100 rows per page = 10 000 pages. A full scan reads 10 000 pages. A B+ tree with 200 keys per node needs 3 levels (200³ = 8 000 000) plus one data page, about 4 reads.

**3. Tune the design.**

- **Denormalise**: keep a total or a copied name to avoid a costly join.
- **Partition**: *horizontal* by date or region, *vertical* to move rarely used wide columns away.
- **Materialised view**: store a heavy summary and refresh it.

**4. Tune transactions.** Keep them short, lock rows not tables, pick the lowest safe isolation level, avoid hot spots.

**5. Tune the system.** Buffer pool size (more hits, less disk), log on a separate disk, SSD, RAID 10 for heavy writes, connection pool size.

**Exam tip.** Give the measure-change-measure cycle, then points under query, index, design, transaction and system, with the page-read example.

@topic Query optimization and research issues
**Query optimization** picks the cheapest way to run a query. SQL says *what* is wanted; the optimiser decides *how*.

**Steps.** Parse, translate to relational algebra, make equivalent plans, estimate the cost of each, run the cheapest.

**Heuristic (rule-based) optimization.**

1. Do **selections** as early as possible.
2. Do **projections** early to drop columns.
3. Turn a selection over a cross product into a **join**.
4. Do the most restrictive joins first.

**Example.** "Names of CSE students who scored above 90."

```dot
rankdir=TB; subgraph cluster_a{label="Before";color="#e0a0a0";a1[label="π name"];a2[label="σ dept='CSE' and mark>90 and join condition"];a3[label="×"];a4[label="STUDENT"];a5[label="RESULT"];a1->a2->a3->a4;a3->a5} subgraph cluster_b{label="After";color="#8fbf9f";b1[label="π name"];b2[label="⋈ regno"];b3[label="σ dept='CSE'"];b4[label="σ mark>90"];b5[label="STUDENT "];b6[label="RESULT "];b1->b2;b2->b3->b5;b2->b4->b6}
```

With 1000 students and 5000 results, the cross product makes 5 000 000 rows. If 100 students are in CSE and 250 results are above 90, the second plan joins only 100 with 250 rows.

**Cost-based optimization.** The catalogue keeps statistics: number of rows n, blocks b, distinct values V(A). Estimated size of σ A=v is n / V(A). Example: 1000 students, 10 departments gives 1000 / 10 = 100 rows.

**Join methods (block counts br = 100, bs = 400, memory M = 12 blocks).**

| Method | Cost in block transfers | Value |
|---|---|---|
| Nested loop, block, worst case | br × bs + br | 40 100 |
| Block nested loop with M blocks | ⌈br/(M-2)⌉ × bs + br | 10 × 400 + 100 = 4100 |
| Sort-merge, already sorted | br + bs | 500 |
| Hash join | 3 (br + bs) | 1500 |

**Left-deep join trees** are preferred because the result of one join can be piped to the next. For n tables there are n! left-deep orders, so **dynamic programming** (System R) builds the best plan for small sets first.

**Research issues.**

- Adaptive and learned optimisers that correct wrong estimates while running.
- Self-tuning (autonomous) databases.
- Query processing on GPUs, new memory and SSD.
- Big data, streams, and queries over many clouds.
- Privacy-preserving queries, and energy-aware processing.
- Natural language to SQL.

**Exam tip.** State the four heuristics, draw the tree before and after with row counts, and compare join costs.

@topic Design of temporal databases
A normal table keeps only the present. A **temporal database** also keeps the past (and planned future), so you can ask "What was Ravi's salary in June 2024?"

**Two kinds of time.**

- **Valid time**: when the fact was true in the real world.
- **Transaction time**: when the fact was stored in the database.

| Type | Valid time | Transaction time |
|---|---|---|
| Snapshot | no | no |
| Valid-time (historical) | yes | no |
| Transaction-time (rollback) | no | yes |
| Bitemporal | yes | yes |

**Tuple versioning (1NF).** Each version is a row with start and end:

| emp | salary | from | to |
|---|---|---|---|
| Ravi | 30 000 | 2024-01-01 | 2025-01-01 |
| Ravi | 38 000 | 2025-01-01 | 2026-04-01 |
| Ravi | 45 000 | 2026-04-01 | 9999-12-31 |

The interval includes *from* and excludes *to*. 9999-12-31 means "until changed".

```plot
ax.barh([0,0,0],[12,15,9],left=[0,12,27],height=.45,color=['#9ec5e8','#5d9bd3','#2b6cb0']);
for x,s in [(6,'30 000'),(19.5,'38 000'),(31.5,'45 000')]: ax.text(x,0,s,ha='center',va='center',color='black' if x<10 else 'white',fontsize=10)
ax.set_yticks([0]);ax.set_yticklabels(['Ravi']);ax.set_xticks([0,12,27]);ax.set_xticklabels(['Jan 2024','Jan 2025','Apr 2026']);ax.set_ylim(-.7,.7);ax.set_xlabel('Valid time')
```

**Attribute versioning (non-1NF).** One row per employee, and the salary cell holds a list of (value, from, to). No repeated columns, but it needs nested types.

**Operations on versions.** *Update*: close the old row (set *to*) and insert a new one. *Delete*: only close the row. *Correct a mistake*: in a bitemporal table, the wrong row also stays, closed in transaction time, so an auditor can see what we believed earlier.

**Queries (SQL:2011 style).**

```sql
CREATE TABLE emp (name VARCHAR(20), salary INT, d1 DATE, d2 DATE,
                  PERIOD FOR validity (d1, d2));
SELECT salary FROM emp
WHERE name = 'Ravi' AND d1 <= DATE '2024-06-15' AND d2 > DATE '2024-06-15';
```

For system-versioned tables: SELECT * FROM emp FOR SYSTEM_TIME AS OF TIMESTAMP '2025-02-01 00:00:00'.

**Interval relations** used in conditions: before, meets, overlaps, during, starts, finishes, equals (Allen).

**Design issues.** The key must include time (name, d1); intervals of the same key must not overlap; **coalescing** joins touching rows with equal values; **temporal join** joins only when periods overlap; tables grow fast, so archive old versions and index on time.

**Exam tip.** Define valid and transaction time, give the four types, and show the salary table with one time query.

@topic Spatial databases
A **spatial database** stores objects that have a place and a shape, and can answer questions such as "hospitals within 5 km" or "roads crossing this lake". Used in maps, GPS, city planning, farming and telecom.

**Data types.**

- **Point**: a bus stop (x, y).
- **Line**: a road, a list of points.
- **Polygon (region)**: a district.
- **Vector** data stores shapes as coordinates; **raster** data stores a grid of cells, such as a satellite image.

**Relations and operations.**

| Kind | Examples |
|---|---|
| Topological | inside, overlaps, touches, disjoint |
| Metric | distance, area, length |
| Directional | north of, left of |
| Construction | buffer, union, intersection |

**Queries.**

1. **Range**: all ATMs inside this rectangle.
2. **Nearest neighbour**: the closest ATM to me.
3. **Spatial join**: pairs of villages and rivers that touch.

```sql
SELECT name FROM hospital
WHERE ST_DWithin(location, ST_MakePoint(78.15, 11.66)::geography, 5000);
```

**Why a B+ tree is not enough.** It orders one dimension. Sorting by x puts points with near x together, even when their y is far.

**R-tree.** The common spatial index. Each object is covered by its **minimum bounding rectangle (MBR)**, and near rectangles are grouped into a bigger one, up to the root.

```dot
rankdir=TB; r[label="Root: R1 | R2",fillcolor="#fff3cd"];a[label="R1: A | B | C"];b[label="R2: D | E"];o1[label="Hospital A"];o2[label="School B"];o3[label="Park C"];o4[label="ATM D"];o5[label="Bank E"]; r->a;r->b;a->o1;a->o2;a->o3;b->o4;b->o5;
```

- **Search**: start at the root and go into every rectangle that overlaps the query window.
- **Insert**: choose the child whose rectangle grows least; split a full node.
- **Two steps**: *filter* with rectangles, then *refine* with exact shapes.

**Quadtree.** Divide the area into four equal parts, and divide again any part that holds too many points. Simple, but unbalanced when the data is clustered.

| Point | R-tree | Quadtree |
|---|---|---|
| Splits | data (rectangles may overlap) | space (four equal parts) |
| Balanced | yes | not always |
| Good for | disk databases | in-memory, images |

**Exam tip.** List types and queries, say why a B+ tree fails, then draw an R-tree and explain search with filter and refine.
@unit CURRENT ISSUES
@topic Rules and knowledge bases
A **knowledge base** stores not only facts but also the **rules** that people use to reason with them. A database tells you what is stored. A knowledge base can also tell you what follows from it.

**Example.** Facts: *Ravi is a student. Ravi has 60% attendance.* Rule: *IF attendance is below 75% THEN the student is not allowed for the exam.* The system concludes that Ravi is not allowed, although nobody stored that.

**Parts of a knowledge base system.**

```dot
rankdir=LR; u[label="User"];i[label="Interface"];e[label="Inference engine\napplies the rules",fillcolor="#fff3cd"];k[label="Rules",shape=cylinder];f[label="Facts\n(database)",shape=cylinder];x[label="Explanation:\nwhy and how"]; u->i[dir=both];i->e[dir=both];e->k[dir=both];e->f[dir=both];e->x->i;
```

**Ways to represent knowledge.**

| Way | Example |
|---|---|
| Production rules | IF fever AND rash THEN suspect measles |
| Logic | grandparent(X, Z) if parent(X, Y) and parent(Y, Z) |
| Semantic network | Dog *is-a* Animal, Dog *has* Tail |
| Frames | a CAR with slots colour, engine, owner |
| Ontology | classes and relations shared on the web (OWL) |

**Reasoning.**

- **Forward chaining**: start with the facts, fire every rule that matches, add the new facts, repeat. *Data driven.* Good for alerts.
- **Backward chaining**: start with the goal and look for rules that prove it. *Goal driven.* Good for questions and diagnosis.

**Forward chaining example.** Facts: A, B. Rules: R1: A and B → C. R2: C → D. R1 gives C, then R2 gives D. Backward from D: need C, needs A and B, both are facts, so D is true.

**Rules in databases** appear as constraints (must be true), triggers (do something) and deductive rules (derive something).

| Database | Knowledge base |
|---|---|
| large number of facts, few types | fewer facts, many types and rules |
| answers what is stored | answers what can be concluded |
| exact values | may hold uncertain knowledge |
| changed by users | changed by experts |

**Exam tip.** Draw the inference engine diagram, show forward and backward chaining on the same small rule set.

@topic Active and deductive databases
Both add rules to a database, but for different reasons. An **active** database *does* something by itself. A **deductive** database *concludes* something by itself.

| Point | Active | Deductive |
|---|---|---|
| Rule form | event, condition, action | head if body (logic) |
| Started by | an event such as INSERT | a query |
| Effect | changes data or informs | derives new facts, no change |
| Language | SQL triggers | Datalog |
| Use | alerts, integrity, audit | recursion, reasoning |

**Active database** rules are covered with the ECA model in Unit I: event, condition, action, with immediate, deferred or detached execution.

**Deductive database** = stored facts + rules + inference.

- **EDB (extensional database)**: facts actually stored, e.g. parent(mani, ravi).
- **IDB (intensional database)**: facts derived by rules, e.g. ancestor.

**Datalog example.**

```text
parent(mani, ravi).
parent(ravi, kavin).
parent(kavin, meera).
ancestor(X, Y) :- parent(X, Y).
ancestor(X, Y) :- parent(X, Z), ancestor(Z, Y).
?- ancestor(mani, Y).
```

Read `:-` as "if" and the comma as "and".

**Bottom-up (naive) evaluation.**

1. Round 1 (first rule): (mani, ravi), (ravi, kavin), (kavin, meera).
2. Round 2 (second rule): (mani, kavin), (ravi, meera).
3. Round 3: (mani, meera).
4. Round 4: nothing new, stop. Answer: ravi, kavin, meera.

```dot
rankdir=LR; a[label="mani"];b[label="ravi"];c[label="kavin"];d[label="meera"]; a->b->c->d;a->c[style=dashed,color="#c2560a",label="round 2"];b->d[style=dashed,color="#c2560a",label="round 2"];a->d[style=dashed,color="#0a7a4b",label="round 3"];
```

**Semi-naive evaluation** uses only the facts that were new in the last round, so it does not repeat work. **Top-down** starts from the query. **Magic sets** rewrite the rules so that bottom-up looks only at what the query needs.

**Safety.** Every variable in the head or in a negated part must also appear in a positive body part, otherwise the answer could be infinite. **Stratified negation**: a rule may use NOT p only if p is fully computed first.

**In SQL** the same recursion is written with WITH RECURSIVE:

```sql
WITH RECURSIVE anc(x, y) AS (
  SELECT x, y FROM parent
  UNION
  SELECT p.x, a.y FROM parent p JOIN anc a ON p.y = a.x)
SELECT y FROM anc WHERE x = 'mani';
```

**Exam tip.** Compare the two in a table, then work the ancestor example round by round.

@topic Parallel databases
A **parallel database** uses many processors and disks working together so that one big query finishes faster and more queries run at the same time.

**Two measures.**

- **Speed-up** = time on one unit / time on n units, same problem. Ideal: n.
- **Scale-up** = time for the small problem on the small system / time for a problem n times bigger on a system n times bigger. Ideal: 1.

Example: a scan takes 100 s on one processor and 14 s on eight. Speed-up = 100 / 14 = 7.1. It is below 8 because of start-up cost, interference and skew.

**Architectures.**

| Architecture | Shared | Good | Bad |
|---|---|---|---|
| Shared memory | memory and disks | very fast communication | bus becomes the limit, about 32 to 64 processors |
| Shared disk | only disks | a node can fail, others take over | disk network is the limit |
| Shared nothing | nothing | scales to thousands | data placement is critical |
| Hierarchical | mix of these | flexible | complex |

```dot
rankdir=TB; subgraph cluster_a{label="Shared nothing";color="#9bb8d3";n[label="Interconnection network",fillcolor="#fff3cd"];p1[label="P1 + memory"];p2[label="P2 + memory"];p3[label="P3 + memory"];d1[label="Disk 1",shape=cylinder];d2[label="Disk 2",shape=cylinder];d3[label="Disk 3",shape=cylinder];n->p1->d1;n->p2->d2;n->p3->d3}
```

**Data partitioning (n disks).**

| Method | Rule | Full scan | Point query | Range query |
|---|---|---|---|---|
| Round robin | row i to disk i mod n | best | all disks | all disks |
| Hash | disk h(key) | good if hash is even | one disk | all disks |
| Range | by value ranges | good | one disk | a few disks |

**Skew** means some disks get more rows. Fixes: a balanced range vector made from a histogram, or many virtual processors.

**Kinds of parallelism.**

1. **Interquery**: different queries on different processors. More throughput.
2. **Intraquery**: one query split up.
   - *Intraoperation*: one operator on all partitions together, such as parallel sort or parallel hash join.
   - *Interoperation*: different operators together, as a **pipeline** or independently.

**Parallel hash join.** Hash both tables on the join column with the same function, so matching rows reach the same processor. Each processor then joins only its own part.

**Parallel and distributed compared.** Parallel: nodes in one room, fast network, one owner, aim is speed. Distributed: nodes far apart, slow network, local control, aim is sharing and availability.

**Exam tip.** Define speed-up and scale-up with a number, draw the architectures, and compare the three partitioning methods.

@topic Multimedia and image databases
A **multimedia database** stores and searches text, images, audio, video and graphics.

**What makes it difficult.**

- **Size**: one minute of HD video at 5 Mbit/s is 5 × 60 / 8 = 37.5 MB.
- **Time**: audio and video must arrive steadily, or they stop and start.
- **Meaning**: the machine sees pixels, the user wants "a red car at sunset". This is the **semantic gap**.
- **Similarity**: exact match is useless, so results are ranked by likeness.

**Architecture.**

```dot
rankdir=LR; m[label="Image, audio,\nvideo"];f[label="Feature extraction\ncolour, texture, shape,\npitch, motion",fillcolor="#fff3cd"];v[label="Feature vectors\n+ index",shape=cylinder];b[label="Media files\n(BLOBs)",shape=cylinder];d[label="Metadata\ntitle, date, tags",shape=cylinder];q[label="Query image\nor words"];r[label="Ranked results"]; m->f->v;m->b;m->d;q->v->r;q->d->r;
```

**Storage.** Small items as **BLOBs** inside the table. Large ones as files with a link in the table. Streams are striped over disks and buffered, so playback stays smooth.

**Image database: searching images.**

1. **By text**: tags and captions. Easy, but tagging is slow and personal.
2. **By content (CBIR, content-based image retrieval)**: the user gives a sample image and the system compares features.

| Feature | How it is described |
|---|---|
| Colour | histogram: share of each colour |
| Texture | roughness, direction, contrast |
| Shape | outline, area, corners |
| Layout | where things are placed |
| Learned features | vector from a neural network |

**Worked example.** Histograms as (red, green, blue) shares. Query Q = (0.6, 0.3, 0.1). Image A = (0.5, 0.4, 0.1), image B = (0.1, 0.3, 0.6).

- Distance to A = |0.6-0.5| + |0.3-0.4| + |0.1-0.1| = 0.2
- Distance to B = 0.5 + 0 + 0.5 = 1.0

A is nearer, so A is shown first.

**Indexing.** Feature vectors have many dimensions, so R-trees work only for a few dimensions. For more, use dimension reduction or approximate nearest neighbour indexes.

**Audio and video.** Audio: pitch, loudness, speech turned into text. Video: cut into **shots**, choose **key frames**, then search them like images.

**Uses.** Medical scans, face search, e-commerce "similar products", news archives, digital libraries.

**Exam tip.** Give the four difficulties, draw the feature extraction architecture, and work one histogram distance.

@topic Text databases
A **text database** stores documents such as articles, laws, e-mails and web pages, and finds the ones about a topic. This is **information retrieval (IR)**.

| Point | Relational database | Text database |
|---|---|---|
| Data | rows and columns | free text |
| Query | exact conditions | a few key words |
| Result | all rows that match | documents ranked by relevance |
| Correctness | exact | judged by precision and recall |

**Preparing text.**

1. **Tokenise**: split into words.
2. **Remove stop words**: the, is, of.
3. **Stemming**: connect, connected, connection become *connect*.
4. **Build the index.**

**Inverted index.** For each word, the list of documents that contain it.

| Word | Documents |
|---|---|
| database | D1, D2 |
| index | D2, D3 |
| parallel | D1 |

Query "database AND index" = {D1, D2} ∩ {D2, D3} = D2.

**Ranking with TF-IDF.**

- **TF** = how often the term is in this document.
- **IDF** = log(N / number of documents with the term). Rare words count more.
- Weight = TF × IDF.

Example with N = 1000 documents and log base 10. "database" is in 10 documents: IDF = log 100 = 2. "system" is in 500: IDF = log 2 = 0.3. A document has "database" 3 times and "system" 5 times: weights 6 and 1.5. So "database" matters more, though it occurs fewer times.

**Vector space model.** Each document and the query is a vector of weights. Similarity is the cosine of the angle between them. 1 means same direction, 0 means nothing in common.

**Measuring quality.** 20 documents are relevant. The system returns 10, of which 8 are relevant.

- **Precision** = 8 / 10 = 80% (how clean the result is).
- **Recall** = 8 / 20 = 40% (how much was found).

Returning more documents raises recall and usually lowers precision.

**Other index methods.** *Signature files*: a small bit pattern per document, quick to scan, with some false matches. *Suffix trees*: for phrases and substrings.

**Problems.** *Synonymy*: car and automobile. *Polysemy*: bank (money or river). Answers: thesaurus, latent semantic indexing, and embeddings that place words of near meaning close together.

**Exam tip.** Show the four preparation steps, a small inverted index, TF-IDF with numbers, then precision and recall.
