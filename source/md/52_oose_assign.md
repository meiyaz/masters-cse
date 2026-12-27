
<div class="pb"></div>

## OOSE - Assignment I (Long Answers)

### A-I Q1. Explain OOAD. Discuss its typical activities, workflows and disciplines. <span class="m a">Assignment</span>

**OOAD:** *Object-oriented analysis* finds the objects (concepts) in the problem domain ("do the right thing"); *object-oriented design* defines software objects and how they collaborate to meet the requirements ("do the thing right").

**Typical activities (dice game example):**

1. **Define use cases** - "Play a Dice Game": player rolls two dice; total 7 wins.
2. **Domain model** - concepts Player, Die, DiceGame with attributes and associations.
3. **Interaction diagrams** - assign responsibilities: DiceGame sends `roll()` to each Die.
4. **Design class diagrams** - classes with methods: `DiceGame.play()`, `Die.roll()`, `Die.getFaceValue()`.

**Disciplines (workflows) in the Unified Process:** business modelling (domain model), requirements (use cases, supplementary spec), design (design model), implementation (code), test, deployment; plus configuration management, project management and environment. In iterative development **every iteration touches all disciplines**, with requirements heavier early and implementation and test heavier later.

### A-I Q2. Explain iterative development and the Unified Process. Discuss the role of UML and its mapping to different OOAD disciplines and artifacts. <span class="m a">Assignment</span>

**Iterative development:** the system is built in short **time-boxed iterations** (2–6 weeks); each includes requirements, design, code and test and ends with a tested, integrated partial system. Benefits: early risk reduction, early feedback, visible progress, manageable complexity.

**Unified Process (UP):** iterative, use-case driven, architecture-centric, risk-driven. Phases:

| Phase | Goal |
|---|---|
| Inception | vision, scope, business case, go/no-go |
| Elaboration | build core architecture, resolve high risks, most requirements |
| Construction | build remaining features |
| Transition | beta test, deploy |

**UML:** standard visual modelling language, used as sketch, blueprint or programming language.

| Discipline | UML artifact |
|---|---|
| Business modelling | domain model (class diagram, conceptual) |
| Requirements | use case diagrams, system sequence diagrams |
| Design | interaction diagrams, design class diagrams, package diagrams |
| Implementation / deployment | component and deployment diagrams |

### A-I Q3. Explain the goals of a good software design and discuss the importance of Design Patterns. Describe the MVC architecture with a suitable case study. <span class="m a">Assignment</span>

**Goals of good design:** low coupling, high cohesion, reusability, extensibility (open for extension, closed for modification), maintainability, encapsulation, and protected variations.

**Design patterns:** named, proven problem–solution pairs. Importance: reuse of expert experience, a shared vocabulary, fewer design errors, easier maintenance. Families: **GRASP** (Expert, Creator, Controller…) and **GoF** (creational, structural, behavioural).

**MVC:** **Model** = data and business logic; **View** = displays the model; **Controller** = takes user input and calls the model. The model never refers to the view (Model-View separation; Observer notifies views).

**Case study - Library web app:**

- Model: Book, Member, Loan; `LibraryService.issueBook()` with rule "max 3 books".
- View: `BookList.jsp`, issue form, mobile screen.
- Controller: `LoanController` handles POST /issue, calls the service, picks the view.

Flow: librarian submits form → controller → service updates Book and creates Loan → view shows new status. A new mobile view needs no change to model or controller.

### A-I Q4. Explain the Inception phase in OOAD. Discuss inception artifacts and the FURPS model for understanding and categorising requirements. <span class="m a">Assignment</span>

**Inception:** a short feasibility step (a few days to 2 weeks) to agree the vision and decide whether serious investigation is worthwhile. It is not the requirements phase: most use cases are only named, about 10% are written in detail.

**Artifacts (all only started):** vision and business case, use-case model, supplementary specification, glossary, risk list, prototypes, iteration plan, phase plan, development case.

**FURPS+ requirements model:**

| | Meaning | POS example |
|---|---|---|
| F - Functional | features | record sales, handle payments |
| U - Usability | ease of use | text readable from 1 m |
| R - Reliability | failure, recovery | continue sales if payment service fails |
| P - Performance | speed, throughput | authorise card in under 30 s |
| S - Supportability | maintainability, adaptability | pluggable tax rules |
| + | implementation, interface, operations, packaging, legal constraints | must use Java |

Functional requirements go into use cases; the rest into the supplementary specification.

### A-I Q5. Explain the Use Case Model. Discuss different use case types and formats, goals and scope of a use case, elements of a use case, and the construction of Use Case Diagrams. <span class="m a">Assignment</span>

**Use case:** a set of success and failure scenarios of an **actor** using the system to reach a **goal**. Use case model = all use cases + diagrams.

**Types:** black-box (what, not how) vs white-box; essential (no UI detail) vs concrete; levels - summary, user-goal, sub-function.

**Formats:** brief (one paragraph), casual (several paragraphs), fully dressed (full template).

**Goals and scope:** choose the system boundary, find primary actors and their goals; a good use case passes the **EBP / boss test** (one person, one sitting, business value).

**Elements (fully dressed):** name, scope, level, primary actor, stakeholders and interests, preconditions, success guarantee, main success scenario, extensions, special requirements, frequency.

**Constructing the diagram:**

1. Draw the system boundary box.
2. Place actors outside (primary left, supporting right).
3. Draw use cases as ovals named with verbs.
4. Connect actors to use cases; add «include»/«extend» only where useful.

```dot
rankdir=LR; ca[label="Cashier",shape=plaintext,style=""];mg[label="Manager",shape=plaintext,style=""];pay[label="Payment\nservice",shape=box];
subgraph cluster_s{label="POS system";style=rounded;node[shape=ellipse]; ps[label="Process Sale"];hr[label="Handle Returns"];mu[label="Manage Users"]}
ca->ps[dir=none]; ca->hr[dir=none]; mg->mu[dir=none]; ps->pay[dir=none];
```

<div class="pb"></div>

## OOSE - Assignment II (Long Answers)

### A-II Q1. Explain System Sequence Diagrams for Use Case Models. Describe the steps involved in identifying system events and developing SSDs with a suitable example. <span class="m a">Assignment</span>

**SSD:** for one scenario of a use case, shows the **events actors send to the system** (treated as a black box) and the replies. It identifies the **system operations** to design.

**Steps:**

1. Pick a use case scenario (usually the main success scenario).
2. Draw the actor and a `:System` lifeline.
3. From each step of the text, find events the actor sends; name them by intent (`enterItem`, not `scan`).
4. Add parameters, return values and loop frames.
5. Write operation contracts for complex operations.

**Example - Process Sale:**

```mermaid
sequenceDiagram
  actor C as Cashier
  participant S as :System
  C->>S: makeNewSale()
  loop more items
    C->>S: enterItem(id, qty)
    S-->>C: description, total
  end
  C->>S: endSale()
  S-->>C: total with taxes
  C->>S: makePayment(amount)
  S-->>C: change, receipt
```

**Contract (enterItem) postconditions:** a SalesLineItem was created, associated with the current Sale and with the matching ProductDescription; its quantity was set.

### A-II Q2. Explain Domain Modelling in detail. Discuss identifying concepts, adding associations, and adding attributes with a suitable case study. <span class="m a">Assignment</span>

**Domain model:** a class diagram of real-world **concepts**, their **associations** and **attributes** - no methods.

**Identifying concepts:** reuse existing models; use a **category list** (transactions, line items, roles, places, catalogues, descriptions…); **noun phrase** extraction from use cases. Use description classes (ProductDescription) when item data must exist without instances.

**Associations:** add "need-to-know" relationships; name with a verb phrase; show multiplicity (1, 0..1, \*, 1..\*).

**Attributes:** simple data types or value types (Date, Money); no foreign keys.

**Case study - Library:**

- Concepts: Library, BookTitle, Book (copy), Member, Loan, Fine.
- Associations: BookTitle 1 - 1..\* Book; Member 1 - 0..3 Loan; Loan \* - 1 Book; Loan 1 - 0..1 Fine.
- Attributes: BookTitle {isbn, title}, Book {copyNo, status}, Member {id, name}, Loan {issueDate, dueDate}, Fine {amount}.

```mermaid
classDiagram
  direction LR
  class BookTitle{isbn; title}
  class Book{copyNo; status}
  class Loan{issueDate; dueDate}
  class Member{id; name}
  class Fine{amount}
  BookTitle "1" -- "1..*" Book
  Book "1" -- "*" Loan
  Loan "*" -- "1" Member
  Loan "1" -- "0..1" Fine
```

### A-II Q3. Explain Interaction Diagrams and GRASP Design Patterns. Discuss the importance of GRASP patterns in developing effective object-oriented design models. <span class="m a">Assignment</span>

**Interaction diagrams** show objects exchanging messages:

- **Sequence diagram** - lifelines across the top, messages in time order, frames (loop, alt, opt).
- **Communication diagram** - objects linked freely, messages numbered (1, 1.1, 2).

**GRASP patterns:**

| Pattern | Rule | POS example |
|---|---|---|
| Information Expert | give the job to the class with the data | Sale computes `getTotal()` |
| Creator | B creates A if B contains A | Sale creates SalesLineItem |
| Controller | first object after UI handles a system event | Register |
| Low Coupling / High Cohesion | keep dependencies few, classes focused | Sale creates Payment, not Register |
| Polymorphism | type-based behaviour in subtypes | tax adapters |
| Pure Fabrication | invent a class to keep cohesion | PersistentStorage |
| Indirection | intermediate object to decouple | adapter |
| Protected Variations | stable interface around change | ITaxCalculatorAdapter |

**Importance:** a methodical way to assign responsibilities, gives low coupling and high cohesion, a shared vocabulary, and a base for GoF patterns.

### A-II Q4. Explain Use Case Realizations using GRASP Patterns. Describe Design Class Diagrams in each MVC layer and explain the process of mapping design models to source code. <span class="m a">Assignment</span>

**Use case realisation:** how a use case is carried out by collaborating objects; each system operation from the SSD starts an interaction diagram at the controller.

- `makeNewSale`: Register (Controller) creates Sale (Creator).
- `enterItem`: Register gets ProductDescription from ProductCatalog (Expert); Sale creates SalesLineItem (Creator).
- `endSale`, `getTotal`: Sale (Expert) sums line-item subtotals.
- `makePayment`: Sale creates Payment (Low Coupling).

**Design class diagrams by layer:** View - SaleFrame; Controller - Register; Model - Sale, SalesLineItem, ProductCatalog, Payment. DCDs show methods, attribute types and navigability arrows (Register → Sale → SalesLineItem → ProductDescription).

**Mapping to code:** classes and fields from the DCD; methods from messages in interaction diagrams; one-to-many associations as collections; implement from least coupled to most coupled class.

```java
public class Sale {
    private List<SalesLineItem> items = new ArrayList<>();
    public void makeLineItem(ProductDescription d, int q) { items.add(new SalesLineItem(d, q)); }
    public Money getTotal() { Money t = new Money(); for (SalesLineItem i : items) t.add(i.getSubtotal()); return t; }
}
```

### A-II Q5. Explain the design patterns Pure Fabrication, Indirection and Singleton with suitable examples. Develop a Design Class Diagram and skeleton code for a given case study using these patterns. <span class="m a">Assignment</span>

- **Pure Fabrication:** when Expert would hurt cohesion or coupling, invent a non-domain class. E.g. AppointmentDAO saves appointments, so Appointment stays free of database code.
- **Indirection:** put an intermediate object between two parts to avoid direct coupling. E.g. an `INotifier` interface between the service and SMS/e-mail providers.
- **Singleton:** exactly one instance with a global access point: private constructor and static `getInstance()`. E.g. one DBConnection.

**Case study - Hospital appointments (DCD):**

```mermaid
classDiagram
  direction LR
  class AppointmentCtrl
  class AppointmentService
  class INotifier{<<interface>> +send()}
  class SmsNotifier{+send()}
  class AppointmentDAO
  class DBConnection{<<singleton>> +getInstance()$}
  AppointmentCtrl --> AppointmentService
  AppointmentService --> INotifier
  INotifier <|.. SmsNotifier
  AppointmentService --> AppointmentDAO
  AppointmentDAO --> DBConnection
```

```java
class DBConnection {                       // Singleton
    private static DBConnection inst;
    private DBConnection() { }
    static synchronized DBConnection getInstance() {
        if (inst == null) inst = new DBConnection(); return inst; }
}
class AppointmentDAO {                     // Pure Fabrication
    void save(Appointment a) { DBConnection.getInstance(); /* INSERT ... */ }
}
interface INotifier { void send(String msg, String to); }   // Indirection
class AppointmentService {
    private AppointmentDAO dao = new AppointmentDAO();
    private INotifier n;
    AppointmentService(INotifier n) { this.n = n; }
    void book(Appointment a) { dao.save(a); n.send("Confirmed", a.phone()); }
}
```

<div class="pb"></div>

## OOSE - Assignment III (Long Answers)

### A-III Q1. Explain the Facade and Publish-Subscribe design patterns with suitable examples. <span class="m a">Assignment</span>

**Facade:** provides **one simple interface to a subsystem**, hiding its classes. Clients depend only on the facade (low coupling, protected variations).
*Example:* `POSRuleEngineFacade.isInvalid(lineItem, sale)` - Sale calls only the facade; the rule engine behind it can change.

**Publish-Subscribe (Observer):** subscribers register with a publisher through a **listener interface**; the publisher notifies all of them when an event occurs, without knowing their classes.
*Example:* SaleFrame implements `PropertyListener` and registers with Sale; when the total changes, Sale calls `onPropertyEvent()` and the window refreshes.

```java
interface PropertyListener { void onPropertyEvent(Object src, String name, Object val); }
class Sale {
    private List<PropertyListener> ls = new ArrayList<>();
    void addListener(PropertyListener l) { ls.add(l); }
    void setTotal(Money t) { for (PropertyListener l : ls) l.onPropertyEvent(this, "total", t); }
}
```

| Facade | Observer |
|---|---|
| structural | behavioural |
| simplifies access to a subsystem | spreads change notifications |
| one entry point | many subscribers |

### A-III Q2. Explain State-Chart diagrams and Activity diagrams with suitable examples. <span class="m a">Assignment</span>

**State-chart diagram:** the **life cycle of one object** - states (rounded boxes), transitions labelled `event [guard] / action`, initial and final states. Used for state-dependent objects.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> New
  New --> Paid : pay / invoice
  Paid --> Shipped : ship
  Shipped --> Delivered : deliver
  Delivered --> [*]
  New --> Cancelled : cancel
  Paid --> Cancelled : cancel / refund
```

**Activity diagram:** the **flow of actions in a process** - actions, decisions (diamonds), fork/join bars for parallel work, swimlanes for who does what.

```mermaid
flowchart TB
  subgraph Customer
    A([Start]) --> B[Place order]
    K[Receive order] --> Z([End])
  end
  subgraph System
    C{In stock?}
    D[Charge card]
    F[Ship order]
    N[Notify customer] --> Z2([End])
  end
  subgraph Warehouse
    E[Pack items]
  end
  B --> C
  C -- no --> N
  C -- yes --> D
  C -- yes --> E
  D --> F
  E --> F
  F --> K
```

**Difference:** state chart - one object, driven by events; activity diagram - a process, possibly many objects, driven by flow.

### A-III Q3. Explain Component diagrams, Deployment diagrams and Object diagrams with neat diagrams. <span class="m a">Assignment</span>

**Component diagram:** replaceable software parts and their interfaces - provided (lollipop) and required (socket).

```dot
rankdir=LR; node[shape=component,fillcolor="#e8f4fd"]; c[label="POS Client"];s[label="Sales Service"];p[label="Persistence"];
c->s[label="IPayment",arrowhead=odot]; s->p[label="IPersistence",arrowhead=odot];
```

**Deployment diagram:** physical nodes (devices, execution environments), the artifacts deployed on them, and communication paths.

```dot
rankdir=LR; node[shape=box3d,fillcolor="#edf2f7",color="#4a5568"];
t[label="«device» POS Terminal\n«exec env» JVM\nPOSClient.jar"];a[label="«device» App Server\n«exec env» Tomcat\npos.war"];d[label="«device» DB Server\n«DBMS» MySQL\nschema.sql"];
t->a[label="HTTP",dir=none]; a->d[label="JDBC",dir=none];
```

**Object diagram:** a snapshot of instances and links at one moment, with attribute values (`s1 : Sale` underlined).

```dot
rankdir=LR; node[shape=record,fillcolor="#ffffff"];
s[label="{s1 : Sale|time = 10:05}"];l[label="{li1 : SalesLineItem|quantity = 2}"];p[label="{pd7 : ProductDescription|price = 40}"];
s->l[dir=none]; l->p[dir=none];
```

Uses: components - architecture and reuse; deployment - infrastructure planning; objects - examples and testing class diagrams.

### A-III Q4. Explain Use Case relationships and Generalisation in OOAD with suitable examples. <span class="m a">Assignment</span>

- **Include:** a base use case **always** uses another's behaviour; factors out common steps. Process Sale «include» Handle Credit Payment.
- **Extend:** adds **optional, conditional** behaviour at an extension point; the base does not refer to it. Handle Gift Certificate «extend» Process Sale at "Payment".
- **Generalisation:** a child use case or actor inherits from a parent. Pay by Cash / Card / UPI specialise Make Payment; Manager specialises Cashier.

```dot
rankdir=LR; node[shape=ellipse];
ps[label="Process Sale"];hc[label="Handle Credit Payment"];gc[label="Handle Gift Certificate"];mp[label="Make Payment"];pc[label="Pay by Card"];
ps->hc[label="«include»",style=dashed]; gc->ps[label="«extend»",style=dashed]; pc->mp[arrowhead=onormal,label="generalisation"];
```

| | Include | Extend | Generalisation |
|---|---|---|---|
| Behaviour | mandatory | optional | specialised |
| Arrow | base → included | extending → base | child → parent |

### A-III Q5. Explain Domain Model Refinements, Software Architecture and Packaging of Model Elements in OOAD. <span class="m a">Assignment</span>

**Domain model refinements:**

- **Generalisation:** Payment ← CashPayment, CreditPayment; check the **100% rule** and **is-a rule**; abstract classes in italics.
- **Association classes:** attributes of a relationship, e.g. ServiceContract {merchantID} on Store–AuthorizationService.
- **Composition:** strong whole–part with shared lifetime (Sale ◆- SalesLineItem).
- Also: qualified associations, derived attributes (/total), states modelled as a separate hierarchy.

**Software architecture (layers):**

```dot
rankdir=TB; node[shape=tab,fillcolor="#e8f4fd"]; u[label="UI"];a[label="Application (controllers)"];d[label="Domain (Sale, Payment)"];t[label="Technical services"];f[label="Foundation"];
u->a->d->t->f[style=dashed];
```

Each layer uses the layers below; the domain does not know the UI (Model-View separation).

**Packaging:** UML packages (folder icons) group related elements and give namespaces; dependencies are dashed arrows. Guidelines: keep packages cohesive, put interfaces in separate packages, keep stable packages most depended on, and **avoid cyclic dependencies**.
