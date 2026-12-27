<div class="pb"></div>

## OOSE - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 20-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: domain model, SSD, interaction diagrams, GRASP · CO4: GoF design patterns</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. What is a System Sequence Diagram (SSD)? State its purpose. <span class="m">2 Marks</span>

An **SSD** shows, for one use-case scenario, the events actors send to the system (a **black box**) and its replies, in order.
**Purpose:** find the **system operations** (makeNewSale, enterItem, endSale, makePayment) to be designed.

### Q2. List any two GRASP patterns and state the purpose of each. <span class="m">2 Marks</span>

1. **Information Expert** - give a responsibility to the class with the needed data (Sale computes its total).
2. **Creator** - B creates A if B contains, records or closely uses A (Sale creates SalesLineItem).

### Q3. State the intent of the Singleton pattern. <span class="m">2 Marks</span>

Ensure a class has **only one instance** and give a **global access point** to it (`ServicesFactory.getInstance()`).

### Q4. What is the Facade pattern? Give one use. <span class="m">2 Marks</span>

**Facade** gives **one simple interface to a subsystem**, so clients depend only on it.
**Use:** a `POSRuleEngineFacade` through which all business rules are checked.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain how conceptual classes are identified for a domain model with a suitable example. <span class="m">6 Marks</span>

A **domain model** is a class diagram of real-world concepts with associations and attributes, **no operations**.

**Three strategies:**

1. **Reuse existing models** and analysis patterns.
2. **Category list:**

| Category | POS example |
|---|---|
| business transactions | Sale, Payment |
| line items | SalesLineItem |
| product of a transaction | Item |
| where recorded | Register |
| roles | Cashier, Customer |
| places | Store |
| descriptions | ProductDescription |
| catalogues | ProductCatalog |
| other systems | CreditAuthorizationSystem |

3. **Noun phrases** from the use case: "*Customer* arrives at *checkout* with *goods*… *Cashier* starts a new *sale*… *item identifier*… *receipt*"; filter out attributes and synonyms.

**Result:** Sale, Cashier, Customer, Store, SalesLineItem, Item, ProductDescription, ProductCatalog, Register, CashPayment.

**Guidelines:** use domain words; if it is not a number or text in the real world it is a class, not an attribute; add **description classes** when item data must exist without items.

### Q5 (B). Explain adding associations and attributes to a domain model with an example. <span class="m">6 Marks</span>

**Associations:** meaningful relationships worth remembering ("need-to-know"); drawn with a verb-phrase name, reading arrow and **multiplicity** (1, \*, 0..1, 1..\*). Common ones: line item of, recorded in, described by, contains, member of.

**Attributes:** simple data values (Sale.dateTime); primitive or value types (Money, Date); derived ones with `/`; **no foreign keys** - use associations.

```mermaid
classDiagram
  direction LR
  class ProductCatalog
  class ProductDescription{description; price; itemID}
  class Sale{dateTime; /total}
  class SalesLineItem{quantity}
  class CashPayment{amount}
  class Register
  class Store{name; address}
  ProductCatalog "1" -- "1..*" ProductDescription : contains
  ProductDescription "1" -- "*" SalesLineItem : describes
  Sale "1" -- "1..*" SalesLineItem : contained-in
  Sale "1" -- "1" CashPayment : paid-by
  Sale "*" -- "1" Register : captured-on
  Register "*" -- "1" Store : houses
```

### Q6 (A). Explain system sequence diagrams for a use case model with an example. <span class="m">6 Marks</span>

An **SSD** shows actors, the system as a black box and system events in time order for one scenario.

**Steps:**

1. Pick a scenario (main success scenario).
2. Draw the actor and `:System` lifelines.
3. Turn each actor step into a system event with parameters; replies as dashed arrows.
4. Use loop/alt frames.
5. Name events by intent (`enterItem`, not `scan`).
6. Write operation contracts for complex operations.

```mermaid
sequenceDiagram
  actor C as Cashier
  participant S as :System
  C->>S: makeNewSale()
  loop more items
    C->>S: enterItem(itemID, quantity)
    S-->>C: description, total
  end
  C->>S: endSale()
  S-->>C: total with taxes
  C->>S: makePayment(amount)
  S-->>C: change due, receipt
```

These system operations are later designed starting from the controller (Register).

### Q6 (B). Compare sequence diagrams and communication diagrams as interaction diagrams. <span class="m">6 Marks</span>

**Sequence:**

```mermaid
sequenceDiagram
  participant R as :Register
  participant S as :Sale
  participant L as :SalesLineItem
  R->>S: makeLineItem(desc, qty)
  S->>L: create(desc, qty)
```

**Communication:**

```dot
rankdir=LR; node[shape=box,fillcolor="#ffffff"]; r[label=":Register"];s[label=":Sale"];l[label=":SalesLineItem"];
r->s[label="1: makeLineItem(desc, qty)"]; s->l[label="1.1: create(desc, qty)"];
```

| Basis | Sequence | Communication |
|---|---|---|
| Layout | objects in columns, time downwards | objects anywhere, linked |
| Order | by vertical position | by numbers 1, 1.1, 2 |
| Strength | clear order, frames (loop, alt) | saves space, shows links |
| Weakness | uses width | order harder to follow |
| Best for | documentation, complex flows | whiteboard sketches |

### Q7 (A). Explain the Singleton pattern with its structure and sample code. <span class="m">6 Marks</span>

**Problem:** only one instance is allowed (factory, logger, configuration) and everyone needs access to it.
**Solution:** private constructor and a static `getInstance()`.

```mermaid
classDiagram
  class ServicesFactory{
    <<singleton>>
    -ServicesFactory instance$
    -ServicesFactory()
    +getInstance()$ ServicesFactory
    +getTaxCalculatorAdapter() ITaxCalculatorAdapter
  }
```

```java
public class ServicesFactory {
    private static ServicesFactory instance;
    private ServicesFactory() { }
    public static synchronized ServicesFactory getInstance() {
        if (instance == null) instance = new ServicesFactory();   // lazy
        return instance;
    }
}
ITaxCalculatorAdapter t = ServicesFactory.getInstance().getTaxCalculatorAdapter();
```

**Variants:** eager creation, double-checked locking, enum singleton.
**Pros:** controlled access, can implement interfaces. **Cons:** hidden global state, harder testing.

### Q7 (B). Explain the Factory pattern with a suitable example. <span class="m">6 Marks</span>

**Problem:** who creates objects when creation is complex (choosing classes, reading configuration)?
**Solution:** a **Factory** (pure fabrication) handles creation; GoF **Factory Method** lets subclasses decide the class.

```mermaid
classDiagram
  class ServicesFactory{+getTaxCalculatorAdapter()}
  class ITaxCalculatorAdapter{<<interface>> +getTaxes(Sale)}
  class TaxMasterAdapter{+getTaxes(Sale)}
  class GoodAsGoldTaxProAdapter{+getTaxes(Sale)}
  ServicesFactory ..> ITaxCalculatorAdapter : creates
  ITaxCalculatorAdapter <|.. TaxMasterAdapter
  ITaxCalculatorAdapter <|.. GoodAsGoldTaxProAdapter
```

```java
interface Payment { void pay(Money amount); }
class CashPayment   implements Payment { public void pay(Money m) { } }
class CreditPayment implements Payment { public void pay(Money m) { } }
class PaymentFactory {
    static Payment create(String type) {
        switch (type) {
            case "CASH":   return new CashPayment();
            case "CREDIT": return new CreditPayment();
            default: throw new IllegalArgumentException(type);
        }
    }
}
Payment p = PaymentFactory.create("CASH");
```

**Benefits:** creation kept out of business logic, clients use interfaces, new types added in one place.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the GRASP patterns (Information Expert, Creator, Controller, Low Coupling, High Cohesion) with use case realizations. <span class="m">12 Marks</span>

**GRASP** guides how to assign responsibilities; a **use-case realisation** shows how objects carry out each system operation.

1. **Creator:** B creates A if B contains, records or closely uses A. Register creates Sale; Sale creates SalesLineItem.
2. **Information Expert:** give the job to the class with the data. Sale `getTotal()`, SalesLineItem `getSubtotal()`, ProductDescription knows price.
3. **Controller:** the first object after the UI that handles a system event - a facade controller (Register) or use-case controller (ProcessSaleHandler). Avoid bloated controllers.
4. **Low Coupling:** Sale creates Payment, so Register need not know Payment.
5. **High Cohesion:** Register delegates payments and saving instead of doing everything.

**Realisations - Process Sale:**

(a) makeNewSale:

```dot
rankdir=LR; node[shape=box,fillcolor="#ffffff"]; r[label=":Register"];s[label=":Sale"];l[label="lineItems : List<SalesLineItem>"];
r->s[label="create()"]; s->l[label="create()"];
```

(b) enterItem(id, qty):

```mermaid
sequenceDiagram
  participant R as :Register
  participant P as :ProductCatalog
  participant S as :Sale
  participant L as :SalesLineItem
  R->>P: 1: desc = getProductDescription(id)
  R->>S: 2: makeLineItem(desc, qty)
  S->>L: 2.1: create(desc, qty)
  S->>S: 2.2: add(sl) to lineItems
```

(c) endSale / getTotal:

```mermaid
sequenceDiagram
  participant S as :Sale
  participant L as :SalesLineItem
  participant D as :ProductDescription
  loop each line item
    S->>L: st = getSubtotal()
    L->>D: pr = getPrice()
  end
  Note over S: total = sum of subtotals
```

(d) makePayment:

```dot
rankdir=LR; node[shape=box,fillcolor="#ffffff"]; r[label=":Register"];s[label=":Sale"];p[label=":Payment"];
r->s[label="makePayment(cash)"]; s->p[label="create(cash)"];
```

**Design classes:** Register {makeNewSale, enterItem, endSale, makePayment}; Sale {getTotal, makeLineItem, makePayment}; SalesLineItem {getSubtotal}; ProductCatalog {getProductDescription}.

### Q8 (B). Explain design class diagrams in each MVC layer and mapping design to code, with skeleton code for a case study. <span class="m">12 Marks</span>

A **design class diagram** shows software classes with attributes, methods, navigable associations and interfaces; methods come from messages in interaction diagrams.

```mermaid
classDiagram
  direction TB
  class ProcessSaleFrame{<<View>> register; onEnterItem(); onEndSale(); update()}
  class Register{<<Controller>> currentSale; catalog; makeNewSale(); enterItem(id, qty); endSale(); makePayment(amt)}
  class Sale{lineItems; payment; getTotal(); makeLineItem(); makePayment(); getBalance()}
  class SalesLineItem{quantity; getSubtotal()}
  class ProductCatalog{descriptions; getProductDescription(id)}
  class ProductDescription{description; price; itemID}
  class Payment{amount}
  class PersistenceFacade{<<Tech service>>}
  ProcessSaleFrame --> Register
  Register --> Sale
  Register --> ProductCatalog
  Sale "1" *-- "1..*" SalesLineItem
  Sale --> Payment
  SalesLineItem --> ProductDescription
  ProductCatalog --> ProductDescription
  Sale ..> PersistenceFacade
```

Navigability: Register → Sale, Register → ProductCatalog, Sale → SalesLineItem, SalesLineItem → ProductDescription, Sale → Payment.

**Mapping to code:**

1. Classes, fields and method signatures from the DCD; navigable associations become reference fields.
2. One-to-many associations become collections.
3. Method bodies come from interaction-diagram messages.
4. Implement from least to most coupled (Payment … Register), test first.

```java
public class SalesLineItem {
    private int quantity; private ProductDescription description;
    public SalesLineItem(ProductDescription d, int q) { description = d; quantity = q; }
    public Money getSubtotal() { return description.getPrice().times(quantity); }
}
public class Sale {
    private List<SalesLineItem> lineItems = new ArrayList<>();
    private boolean isComplete; private Payment payment;
    public void makeLineItem(ProductDescription d, int q) { lineItems.add(new SalesLineItem(d, q)); }
    public Money getTotal() { Money t = new Money(); for (SalesLineItem s : lineItems) t.add(s.getSubtotal()); return t; }
    public void becomeComplete() { isComplete = true; }
    public void makePayment(Money cash) { payment = new Payment(cash); }
}
public class Register {
    private ProductCatalog catalog; private Sale currentSale;
    public Register(ProductCatalog c) { catalog = c; }
    public void makeNewSale() { currentSale = new Sale(); }
    public void enterItem(ItemID id, int qty) {
        currentSale.makeLineItem(catalog.getProductDescription(id), qty); }
    public void endSale() { currentSale.becomeComplete(); }
    public void makePayment(Money cash) { currentSale.makePayment(cash); }
}
```

The UI only calls `register.enterItem(...)` - Model-View separation is kept.

### Q9 (A). Explain the Pure Fabrication and Indirection patterns with suitable examples. <span class="m">12 Marks</span>

**A. Pure Fabrication**

- **Problem:** Information Expert would hurt cohesion or coupling.
- **Solution:** give the duties to an **invented class** that is not a domain concept.
- **Example:** saving a Sale. If Sale saved itself it would hold SQL (low cohesion), depend on the database, and the code would repeat in many classes. So create **PersistentStorage**.

```mermaid
classDiagram
  class PersistentStorage{
    <<pure fabrication>>
    +save(Object)
    +get(oid, Class) Object
  }
```

```java
public class PersistentStorage {
    public void save(Object o) { /* map to table, run SQL */ }
}
storage.save(currentSale);
```

- Other examples: ServicesFactory, adapters, Strategy objects.
- **Caution:** too many fabrications split behaviour from data.

**B. Indirection**

- **Problem:** how to avoid direct coupling between two parts?
- **Solution:** put an **intermediate object** between them.
- **Example:** TaxCalculatorAdapter between Sale and external tax products.

```mermaid
classDiagram
  direction LR
  class Sale
  class ITaxCalculatorAdapter{<<interface>> +getTaxes(Sale)}
  class TaxMasterAdapter{+getTaxes(Sale)}
  class TaxMaster{<<external system>>}
  Sale ..> ITaxCalculatorAdapter : uses
  ITaxCalculatorAdapter <|.. TaxMasterAdapter
  TaxMasterAdapter --> TaxMaster : socket protocol
```

- Other examples: PersistentStorage, the Controller between UI and domain, Observer, Facade, Proxy.
- **Benefit:** lower coupling, easy replacement of services; **cost:** extra objects and calls.

Pure Fabrication decides *which made-up class* takes a duty; Indirection decides *how to decouple*; the intermediary is often a pure fabrication.

### Q9 (B). Discuss the Facade and Publish-Subscribe patterns with suitable examples. <span class="m">12 Marks</span>

**A. Facade**

- **Problem:** clients need one interface to a varied subsystem and should not couple to its parts.
- **Solution:** a facade object is the **single point of contact** and delegates inside.

```dot
rankdir=LR; s[label=":Sale"];f[label="POSRuleEngineFacade\nisInvalid(lineItem)",fillcolor="#fefcbf",color="#b7791f"];
subgraph cluster_h{label="Hidden subsystem";style="rounded,dashed"; rr[label="RuleRepository"];r1[label="Rule1"];r2[label="Rule2"]}
s->f; f->{rr;r1;r2};
```

```java
public class POSRuleEngineFacade {
    private static POSRuleEngineFacade instance;
    private List<IRule> rules = RuleLoader.load("rules.xml");
    public static synchronized POSRuleEngineFacade getInstance() {
        if (instance == null) instance = new POSRuleEngineFacade();
        return instance; }
    public boolean isInvalid(SalesLineItem sli, Sale sale) {
        for (IRule r : rules) if (r.violates(sli, sale)) return true;
        return false; }
}
```

- Other uses: compiler facade, home-theatre facade, service layer.
- **Benefits:** hides complexity, low coupling, subsystem can change freely.

**B. Publish-Subscribe (Observer)**

- **Problem:** many subscribers want to react to a publisher's events, but the publisher should stay loosely coupled.
- **Solution:** subscribers implement a **listener interface** and register; the publisher notifies them all.

```mermaid
classDiagram
  class PropertyListener{<<interface>> +onPropertyEvent(source, name, value)}
  class SaleFrame1{+onPropertyEvent()}
  class SaleTotalLogger{+onPropertyEvent()}
  class Sale{<<publisher>> -listeners; +addPropertyListener(lis); -publishPropertyEvent()}
  PropertyListener <|.. SaleFrame1
  PropertyListener <|.. SaleTotalLogger
  Sale o--> "*" PropertyListener : notifies
```

```java
public interface PropertyListener { void onPropertyEvent(Object src, String name, Object v); }
public class Sale {
    private List<PropertyListener> ls = new ArrayList<>();
    public void addPropertyListener(PropertyListener l) { ls.add(l); }
    public void setTotal(Money t) { for (PropertyListener l : ls) l.onPropertyEvent(this, "sale.total", t); }
}
public class SaleFrame1 extends JFrame implements PropertyListener {
    public void initialize(Sale s) { s.addPropertyListener(this); }
    public void onPropertyEvent(Object src, String n, Object v) {
        if (n.equals("sale.total")) totalTextField.setText(v.toString()); }
}
```

- Variants: message brokers (JMS, Kafka, MQTT), Java listeners.
- **Benefits:** loose coupling, subscribers added at run time, supports MVC. **Risks:** update cascades, leaks if not unsubscribed.

**Facade** simplifies calls *into* a subsystem; **Observer** spreads events *out* to many objects.
