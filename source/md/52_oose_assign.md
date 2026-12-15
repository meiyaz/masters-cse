
<div class="pb"></div>

## OOSE — Assignment I (Long Answers)

### A-I Q1. Explain OOAD. Discuss its typical activities, workflows and disciplines. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q1</b> (expanded) and sections 1–2 of <b>CAT-I Q8 (B)</b>. Add the introduction below.</div>

**Why OOAD:** systems are built from objects that combine data and behaviour, matching real-world concepts — giving low representational gap between the domain and software, better modularity, reuse and maintainability. **Key OO concepts:** object, class, encapsulation, inheritance, polymorphism, abstraction, message passing. **Analysis** emphasises *investigation of the problem and requirements* ("do the right thing"); **design** emphasises *a conceptual solution that satisfies the requirements* ("do the thing right").

### A-I Q2. Explain iterative development and the Unified Process. Discuss the role of UML and its mapping to different OOAD disciplines and artifacts. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (B)</b> (iterative development), <b>CAT-I Q5 (A)</b> (UP phases) and <b>CAT-I Q8 (A)</b> (UML and mapping).</div>

### A-I Q3. Explain the goals of a good software design and discuss the importance of Design Patterns. Describe the MVC architecture with a suitable case study. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (B)</b> (goals + patterns) and <b>CAT-I Q6 (A)</b> (MVC). Add the case study below.</div>

**MVC case study — Library Management web application**

- **Model:** Book {isbn, title, available}, Member {id, name}, Loan {dueDate}; LibraryService with `issueBook(memberId, isbn)`, business rule "max 3 books per member".
- **View:** `BookList.jsp` (catalogue), `IssueForm.html`, mobile app screen — all read the same model.
- **Controller:** `LoanController` receives POST /issue, validates input, calls `LibraryService.issueBook()`, chooses the success or error view.
- Flow: Librarian submits form → LoanController → LibraryService updates Book.available and creates Loan → controller returns view → view shows updated availability. A new Android view can be added without changing Model or Controller.

### A-I Q4. Explain the Inception phase in OOAD. Discuss inception artifacts and the FURPS model for understanding and categorising requirements. <span class="m a">Assignment</span>

<div class="ref">Write the inception part of <b>CAT-I Q9 (A)</b> (artifacts table) and <b>CAT-I Q7 (A)</b> (FURPS+). Add the points below.</div>

**Inception — purpose:** "Envision the product scope, vision and business case" — answer *Do the stakeholders have basic agreement on the vision, and is it worth investing in serious investigation?* It is **not** the requirements phase; it is a short **feasibility** step (a few days to two weeks) with one requirements workshop.

**Activities in inception:** short requirements workshop; identify most actors, goals and use cases; write ~10–20% of use cases in detail; identify the most influential quality requirements; build business case; prepare development environment; recommend what to do in elaboration.

**You know you didn't understand inception when** it lasts several weeks, most requirements are defined, estimates are expected to be reliable, the architecture is defined in detail, or no use cases are named.

**Types of requirements:** functional (behavioural) and non-functional (quality attributes); how they are recorded: Use-Case Model, Supplementary Specification, Glossary, Vision, Business Rules (domain rules, e.g., tax laws).

### A-I Q5. Explain the Use Case Model. Discuss different use case types and formats, goals and scope of a use case, elements of a use case, and the construction of Use Case Diagrams. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q4</b> (definition), <b>CAT-I Q7 (B)</b> (goals, scope, actors), <b>CAT-I Q9 (A)</b> (formats and elements) and the diagram of <b>CAT-I Q9 (B)</b>. Add the use case diagram construction steps below.</div>

**Use case types:** *black-box* (what the system does) vs *white-box* (internal workings — avoid in requirements); *essential* (UI-free intentions) vs *concrete* (UI details); by level — summary, user-goal, sub-function.

**Constructing a use case diagram**

1. Choose the **system boundary** (box with system name).
2. Identify **primary actors** and their **user goals** (actor-goal list).
3. Name each use case with a **verb phrase** (Process Sale, Handle Returns) and draw ovals inside the boundary.
4. Draw **associations** between actors and use cases; place primary actors on the left, supporting actors (external systems, shown with `<<actor>>` stereotype) on the right.
5. Add relationships only where helpful: `<<include>>` (common mandatory sub-function), `<<extend>>` (optional conditional behaviour), generalisation.
6. Keep the diagram simple — it is a context diagram; the **text** is the real requirement.

<div class="pb"></div>

## OOSE — Assignment II (Long Answers)

### A-II Q1. Explain System Sequence Diagrams for Use Case Models. Describe the steps involved in identifying system events and developing SSDs with a suitable example. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q1</b> and <b>CAT-II Q6 (A)</b> (steps and Process Sale SSD). Add the second example below.</div>

**Second example — ATM: Withdraw Cash SSD**

<pre>
  :Customer                         :ATM System                 :Bank System
     |-- insertCard(cardNo) -------------->|                          |
     |<- - - prompt PIN - - - - - - - - - -|                          |
     |-- enterPIN(pin) ------------------->|-- verifyPIN(card,pin) -->|
     |                                     |<- - - ok - - - - - - - - |
     |-- selectWithdraw(amount) ---------->|-- debit(acct, amount) -->|
     |                                     |<- - - approved - - - - - |
     |<- - - dispense cash, receipt - - - -|                          |
     |-- takeCard() ---------------------->|                          |
</pre>

System events: `insertCard`, `enterPIN`, `selectWithdraw`, `takeCard`.
**SSDs and contracts:** for complex system operations write **operation contracts**: Operation, Cross-references, Preconditions, **Postconditions** (instances created/deleted, associations formed/broken, attributes modified). E.g., `enterItem` post-conditions: a SalesLineItem instance sli was created; sli was associated with the current Sale; sli.quantity became quantity; sli was associated with a ProductDescription based on itemID match.

### A-II Q2. Explain Domain Modelling in detail. Discuss identifying concepts, adding associations, and adding attributes with a suitable case study. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (A)</b> (identifying concepts) and <b>CAT-II Q5 (B)</b> (associations and attributes, with POS diagram). Add the library case study below.</div>

**Case study — Library system domain model**

- *Concepts (category list + nouns):* Library, Book (copy), BookTitle (description class), Member, Librarian, Loan, Reservation, Fine.
- *Associations:* Library **Holds** 1..\* Book; Book **Is-copy-of** 1 BookTitle; Member **Borrows** 0..3 Book via Loan; Loan **Records** 1 Book; Member **Places** \* Reservation **For** 1 BookTitle; Librarian **Issues** \* Loan; Loan **Incurs** 0..1 Fine.
- *Attributes:* BookTitle {isbn, title, author}; Book {copyNo, status}; Member {memberId, name, address}; Loan {issueDate, dueDate, returnDate}; Fine {amount}.

<pre>
 BookTitle 1 <--Is-copy-of-- 1..* Book  1 <--Records-- 0..1 Loan  * --Borrows-- 1 Member
   isbn, title                 copyNo,status       issueDate,dueDate          memberId,name
       ^ 1                                            | 0..1
       | For                                          v Incurs
   * Reservation -- * Places -- 1 Member            Fine (amount)
</pre>

### A-II Q3. Explain Interaction Diagrams and GRASP Design Patterns. Discuss the importance of GRASP patterns in developing effective object-oriented design models. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q6 (B)</b> (interaction diagrams) and <b>CAT-II Q8 (A)</b> (GRASP with realisations). Add the remaining GRASP patterns and importance below.</div>

**Other GRASP patterns:** **Polymorphism** — when behaviour varies by type, assign it to the types using polymorphic operations (e.g., different tax adapters implement `getTaxes()`); **Pure Fabrication** and **Indirection** (CAT-II Q9 A); **Protected Variations** — identify points of predicted variation and create a stable interface around them.

**Importance:** GRASP gives a **methodical, explainable way** to assign responsibilities — the hardest step of object design; leads to designs with low coupling and high cohesion; forms the foundation for understanding GoF patterns; provides a shared vocabulary for design discussions; reduces "God classes" and fragile code.

### A-II Q4. Explain Use Case Realizations using GRASP Patterns. Describe Design Class Diagrams in each MVC layer and explain the process of mapping design models to source code. <span class="m a">Assignment</span>

<div class="ref">Write the realisations of <b>CAT-II Q8 (A)</b> and all of <b>CAT-II Q8 (B)</b>.</div>

### A-II Q5. Explain the design patterns Pure Fabrication, Indirection and Singleton with suitable examples. Develop a Design Class Diagram and skeleton code for a given case study using these patterns. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (A)</b> (Pure Fabrication, Indirection) and <b>CAT-II Q7 (A)</b> (Singleton). Then add the combined case study below.</div>

**Case study — Hospital appointment system using all three patterns**

<pre>
 +------------------+        +----------------------+       <<interface>>
 | AppointmentCtrl  |------->| AppointmentService   |------> INotifier
 | (controller)     |        | + book(p, d, slot)   |        + send(msg, to)
 +------------------+        +----------+-----------+          ^        ^
                                        |                  SmsNotifier  EmailNotifier
                                        v
                             +----------------------+    (Indirection: service talks to
                             | AppointmentDAO       |     notifier/DB through interfaces)
                             | (Pure Fabrication)   |
                             | + save(Appointment)  |
                             +----------+-----------+
                                        | uses
                                        v
                             +----------------------+
                             | DBConnection         |  (Singleton)
                             | - instance {static}  |
                             | + getInstance()      |
                             +----------------------+
</pre>

```java
public class DBConnection {                                  // Singleton
    private static DBConnection instance;
    private Connection conn;
    private DBConnection() { conn = DriverManager.getConnection(URL, USER, PWD); }
    public static synchronized DBConnection getInstance() {
        if (instance == null) instance = new DBConnection();
        return instance; }
    public Connection get() { return conn; }
}

public class AppointmentDAO {                                // Pure Fabrication
    public void save(Appointment a) {
        Connection c = DBConnection.getInstance().get();
        // INSERT INTO appointment(...) VALUES(...)
    }
}

public interface INotifier { void send(String msg, String to); }   // Indirection
public class SmsNotifier implements INotifier { public void send(String m, String to) { /* SMS API */ } }

public class AppointmentService {
    private AppointmentDAO dao = new AppointmentDAO();
    private INotifier notifier;                                    // intermediary
    public AppointmentService(INotifier n) { notifier = n; }
    public void book(Patient p, Doctor d, Slot s) {
        Appointment a = new Appointment(p, d, s);
        dao.save(a);
        notifier.send("Appointment confirmed " + s, p.getPhone());
    }
}
```

Appointment, Patient and Doctor remain clean domain classes (high cohesion); the DAO handles persistence (Pure Fabrication); the notifier interface decouples the service from SMS/e-mail providers (Indirection); a single shared DB connection object (Singleton).

<div class="pb"></div>

## OOSE — Assignment III (Long Answers)

### A-III Q1. Explain the Facade and Publish-Subscribe design patterns with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (B)</b> in full.</div>

### A-III Q2. Explain State-Chart diagrams and Activity diagrams with suitable examples. <span class="m a">Assignment</span>

**A. State-chart (state machine) diagram** — shows the **life cycle of an object**: its states, the **events** that cause **transitions**, and actions. Used for objects with state-dependent behaviour (Sale, Order, Phone, use-case/session controllers).

**Elements:** initial pseudo-state (filled circle), states (rounded rectangles), transitions labelled `event [guard] / action`, final state (bull's-eye), entry/exit/do activities, composite (nested) states, history states.

**Example — Order object**

<pre>
   (*) --> [ New ] --pay [amount ok] / sendInvoice--> [ Paid ] --ship--> [ Shipped ]
              |                                         |                   |
              | cancel                                  | cancel / refund   | deliver
              v                                         v                   v
          [ Cancelled ] -----------------------------> (o)            [ Delivered ] --> (o)
</pre>

**Example — telephone:** Idle --off hook--> Active {nested: PlayingDialTone → Dialling → Connecting → Talking} --on hook--> Idle.

**B. Activity diagram** — shows **sequential and parallel activities** in a process — business workflows, use-case flows, algorithms. Like a flowchart with concurrency.

**Elements:** start node, action (rounded rectangle), decision/merge (diamond with guards), **fork/join** (thick bars for parallel flows), **swimlanes (partitions)** for responsibility, object nodes (data flowing), end node, signals.

**Example — Process Sale / order fulfilment with swimlanes**

<pre>
 | Customer          | Cashier/System            | Warehouse            |
 | (*)               |                           |                      |
 | place order ----> | check stock               |                      |
 |                   |   <in stock?>--no--> notify customer --> (o)     |
 |                   |    yes                    |                      |
 |                   | ====== fork ======        |                      |
 |                   | charge card   | ---------> pack items            |
 |                   | ====== join ====== <------                       |
 | receive goods <---| ship order                |                      |
 |       (o)         |                           |                      |
</pre>

**Comparison:** state machine — one object, event-driven, focus on states; activity diagram — many objects or a process, flow-driven, focus on actions and parallelism.

### A-III Q3. Explain Component diagrams, Deployment diagrams and Object diagrams with neat diagrams. <span class="m a">Assignment</span>

**A. Component diagram** — shows **modular, replaceable parts** of a system and their dependencies through **provided interfaces** (lollipop ○) and **required interfaces** (socket ⊂). Used for architecture and organising code (JARs, DLLs, services).

<pre>
  +-------------------+  IPayment   +------------------+
  | <<component>>     |----O)-------| <<component>>    |
  |  POS Client (UI)  |  required/  | Sales Service    |---O) ITax ---+
  +-------------------+  provided   +------------------+              |
                                          |  IPersistence      +------------------+
                                          +------O)------------| <<component>>    |
                                                               | Tax Adapter      |
                                       +------------------+    +------------------+
                                       | <<component>>    |
                                       | Persistence (DB) |
                                       +------------------+
</pre>

**B. Deployment diagram** — shows the **physical architecture**: **nodes** (devices — hardware; execution environments — OS, JVM, web server), **artifacts** (files: .jar, .war, .exe, database schema) deployed on them, and **communication paths** (protocols).

<pre>
 +------------------------+     HTTP/TLS     +----------------------------+    JDBC    +-------------------+
 | <<device>> POS Terminal|----------------->| <<device>> App Server      |----------->| <<device>> DB Srv |
 |  <<execution env>> JVM |                  |  <<exec env>> Tomcat       |            |  <<exec env>>     |
 |   [POSClient.jar]      |                  |   [SalesService.war]       |            |   MySQL           |
 +------------------------+                  +----------------------------+            |  [pos_schema.sql] |
                                                                                       +-------------------+
</pre>

**C. Object diagram** — a **snapshot of instances** and links at a specific moment; uses class-diagram notation with underlined `objectName : ClassName` and attribute values. Used to illustrate examples, test cases, and to validate class diagrams.

<pre>
 +--------------------+        +-------------------------+
 | s1 : Sale          |------->| sli1 : SalesLineItem    |-----> +-----------------------------+
 | time = 10:05       |        | quantity = 2            |       | pd7 : ProductDescription    |
 | isComplete = false |        +-------------------------+       | itemID = 7, price = 40.00   |
 +--------------------+------->| sli2 : SalesLineItem    |--+    +-----------------------------+
                               | quantity = 1            |  +--> | pd9 : ProductDescription ... |
                               +-------------------------+
</pre>

### A-III Q4. Explain Use Case relationships and Generalisation in OOAD with suitable examples. <span class="m a">Assignment</span>

**1. Include relationship (`<<include>>`)** — a base use case **always** incorporates the behaviour of another (inclusion) use case at a specified point; used to factor out **common, mandatory sub-functions** shared by several use cases and avoid duplication.
*Example:* Process Sale, Process Rental and Process Return all `<<include>>` **Handle Credit Payment**. In text: "Customer pays. Include *Handle Credit Payment*."

**2. Extend relationship (`<<extend>>`)** — an extending use case **adds optional/conditional behaviour** to a base use case at an **extension point**, **without the base text referring to it**. Used when the base use case should not be modified (e.g., third-party additions).
*Example:* **Handle Gift Certificate Payment** extends Process Sale at extension point "Payment" when the customer presents a gift certificate. Base use case declares `Extension Points: Payment in step 7`.

**3. Generalisation** — a child use case **inherits** the behaviour and meaning of a parent use case and specialises it; similarly, a child **actor** inherits the associations of the parent actor.
*Example (use case):* Make Payment ← Pay by Cash, Pay by Card, Pay by UPI.
*Example (actor):* Cashier and Manager both specialise Store Employee; Manager can do everything a Cashier can plus overrides.

<pre>
   ( Process Sale ) ----<<include>>----> ( Handle Credit Payment )
          ^
          :  <<extend>>  (extension point: Payment)
   ( Handle Gift Certificate Payment )

           ( Make Payment )                  [Store Employee]
           ^      ^      ^                     ^         ^
   (Pay Cash)(Pay Card)(Pay UPI)          [Cashier]   [Manager]
</pre>

| | Include | Extend | Generalisation |
|---|---|---|---|
| Behaviour | Mandatory, always executed | Optional, conditional | Specialised variant |
| Arrow direction | Base → included | Extending → base | Child → parent |
| Base knows the other? | Yes (calls it) | No | Child knows parent |
| Purpose | Reuse common steps | Add features without changing base | Model variations |

**Guideline (Larman):** prefer simple text; use include mainly for repeated sub-functions or long use cases; use extend sparingly; avoid deep functional decomposition with relationships.

### A-III Q5. Explain Domain Model Refinements, Software Architecture and Packaging of Model Elements in OOAD. <span class="m a">Assignment</span>

**A. Domain model refinements** (in later elaboration iterations)

1. **Generalisation–specialisation (conceptual superclasses/subclasses)** — e.g., Payment ← CashPayment, CreditPayment, CheckPayment. Rules: **100% rule** (subclass conforms to all of the superclass's attributes and associations) and **Is-a rule**. Create subclasses when they have additional attributes/associations or are handled differently.
2. **Abstract conceptual classes** (italic name) — every member must also be a member of a subclass (e.g., *Payment*).
3. **Modelling changing states** — do not model states as subclasses; use a separate state hierarchy (PaymentState ← Unauthorized, Authorized).
4. **Association classes** — when an association has attributes, e.g., Store — AuthorizationService with association class **ServiceContract** {merchantID}.
5. **Aggregation and composition** — composition (filled diamond): whole–part with lifetime dependence (Sale ◆— SalesLineItem); aggregation (hollow) for weaker whole–part.
6. **Time intervals and product prices** — model price history with ProductPrice {price, dateRange}.
7. **Association role names, qualified associations** (ProductCatalog [itemID] → ProductDescription), **reflexive associations**, **derived elements** (/total).

**B. Software architecture (logical architecture and layers)**

- **Architecture:** the large-scale organisation of software classes into packages/subsystems/layers and the decisions about their collaboration (*the set of significant decisions*).
- **Layered architecture:** each layer uses only the services of layers below.

<pre>
 +----------------------------------------------+
 | UI (Presentation): Swing / Web / Mobile      |
 +----------------------------------------------+
 | Application (Controllers, sessions, workflow)|
 +----------------------------------------------+
 | Domain (Sale, Payment, Register ...)         |
 +----------------------------------------------+
 | Technical Services (Persistence, Logging,    |
 |  Security, external service adapters)       |
 +----------------------------------------------+
 | Foundation (utilities, data structures, net) |
 +----------------------------------------------+
</pre>

- **Strict vs relaxed layering**; **Model–View Separation principle** (domain objects do not know UI); **Observer** used for upward notification.
- Architectural patterns: Layers, MVC, Client–Server, Microservices, Pipes and Filters, Broker.
- Architectural decisions recorded in a **Software Architecture Document (SAD)** with views: logical, process, deployment, data, use-case views; driven by quality requirements (performance, availability, security).

**C. Packaging of model elements (UML packages)**

- A **package** (tabbed folder icon) groups related elements — classes, use cases, diagrams — and provides a **namespace**. Packages can be nested; dependencies drawn as dashed arrows.

<pre>
 +---------+          +-----------+          +-------------------+
 |   UI    |- - - - ->|  Domain   |- - - - ->| Technical Services|
 | Swing,  |          |  Sales,   |          |  Persistence,     |
 | Web     |          |  Payments,|          |  Logging          |
 +---------+          |  Pricing  |          +-------------------+
                      +-----------+
</pre>

- **Guidelines:** package **functionally cohesive** vertical and horizontal slices (classes strongly related); put a **family of interfaces** in a separate package; package by work and by clusters of unstable classes; most responsible (stable) packages should be most stable; **avoid cyclic dependencies** between packages (use dependency inversion with interfaces); factor out independent types; use factories to reduce dependency on concrete packages.
- Benefits: manage complexity, team ownership, parallel development, independent builds and releases, clear architecture.
