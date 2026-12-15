
<div class="pb"></div>

## OOSE — CAT-II Question Paper — Max. Marks 50

<div class="paper">Date: 20-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: domain model, SSD, interaction diagrams, GRASP · CO4: GoF design patterns</div>

<div class="part">PART A — Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. What is a System Sequence Diagram (SSD)? State its purpose. <span class="m">2 Marks</span>

An **SSD** is a UML sequence diagram that shows, for **one scenario of a use case**, the **events that external actors generate to the system** (treated as a **black box**), their order, and system responses — plus inter-system events.

**Purpose:** to identify the **system events / system operations** (e.g., `makeNewSale()`, `enterItem(id, qty)`, `endSale()`, `makePayment(amount)`) that the software must handle; these become the starting points for operation contracts and for object design (interaction diagrams).

### Q2. List any two GRASP patterns and state the purpose of each. <span class="m">2 Marks</span>

1. **Information Expert** — assign a responsibility to the class that **has the information** needed to fulfil it (e.g., Sale computes its total because it knows its line items).
2. **Creator** — assign class B the responsibility to **create** instances of class A if B contains/aggregates, records, closely uses, or has the initialising data for A (e.g., Sale creates SalesLineItem).
(Others: Controller, Low Coupling, High Cohesion, Polymorphism, Pure Fabrication, Indirection, Protected Variations.)

### Q3. State the intent of the Singleton pattern. <span class="m">2 Marks</span>

**Intent:** ensure that a class has **exactly one instance** and provide a **global point of access** to it (e.g., `ServicesFactory.getInstance()`), with the instance usually created lazily on first request.

### Q4. What is the Facade pattern? Give one use. <span class="m">2 Marks</span>

**Facade** (structural GoF pattern) provides **a single unified, simplified interface to a set of interfaces in a subsystem**, so clients depend only on the facade instead of many subsystem classes — reducing coupling.

**Use:** a `RuleEngineFacade` in the POS system through which all "pluggable business rules" (e.g., "no more than one gift certificate per sale") are checked; or a `HomeTheaterFacade.watchMovie()` that turns on projector, amplifier and player.

<div class="part">PART B — Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain how conceptual classes are identified for a domain model with a suitable example. <span class="m">6 Marks</span>

**Domain model** — a visual representation of **conceptual classes (real-world things)** in a domain, with associations and attributes; drawn as a UML class diagram **without operations** (conceptual perspective). Also called a conceptual model.

A **conceptual class** = an idea, thing or object, described by its **symbol** (name), **intension** (definition) and **extension** (set of examples).

**Three strategies to find conceptual classes**

1. **Reuse or modify existing models** — published domain models and analysis patterns (e.g., for finance, inventory, health).
2. **Use a category list** — check categories against the domain:

| Category | POS examples | Airline examples |
|---|---|---|
| Business transactions | Sale, Payment | Reservation |
| Transaction line items | SalesLineItem | — |
| Product/service related to a transaction | Item | Flight, Seat |
| Where is the transaction recorded? | Register, Ledger | FlightManifest |
| Roles of people/organisations | Cashier, Customer, Store | Passenger, Airline |
| Place of transaction | Store | Airport |
| Noteworthy events | Sale, Payment | Flight |
| Physical objects | Item, Register | Airplane |
| Descriptions of things | ProductDescription | FlightDescription |
| Catalogs | ProductCatalog | FlightCatalog |
| Containers of things | Store, Bin | Airplane |
| Other collaborating systems | CreditAuthorizationSystem | AirTrafficControl |
| Financial instruments | Cash, Check | — |

3. **Noun phrase identification (linguistic analysis)** — underline nouns in the fully dressed use case text: "*Customer* arrives at *POS checkout* with *goods*… *Cashier* starts a new *sale*… enters *item identifier*… *System* records *sale line item* and presents *item description*, *price*, and *running total*… *payment*… *receipt*". Candidates are filtered (some nouns are attributes, e.g., price; some are synonyms).

**Resulting POS conceptual classes:** Sale, Cashier, CashPayment, Customer, Store, SalesLineItem, Item, ProductDescription, ProductCatalog, Register, Manager.

**Guidelines:** use domain vocabulary (map-maker strategy); exclude irrelevant features; do not add things that are not there; if something is not a number or text in the real world, it is probably a class, not an attribute (e.g., Store, Flight destination → Airport); add **description classes** (ProductDescription) when information about items must exist even when no items are in stock.

### Q5 (B). Explain adding associations and attributes to a domain model with an example. <span class="m">6 Marks</span>

**Associations** — a relationship between classes indicating a meaningful, interesting connection that needs to be **remembered** for some duration ("need-to-know").

- **Notation:** line between classes with a **name** (verb phrase, e.g., *Records-current*), optional **reading direction arrow**, **multiplicity** (1, \*, 0..1, 1..\*), and optional **roles**.
- **Common associations list:** A is a transaction related to B (CashPayment — Sale); A is a line item of B (SalesLineItem — Sale); A is a product for B (Item — SalesLineItem); A is recorded/logged/captured in B (Sale — Register); A is a member of B (Cashier — Store); A is described by B (Item — ProductDescription); A contains B; A uses or manages B; A is next to B.
- **Guidelines:** focus on need-to-know associations; prefer conceptual relationships over implementation; avoid too many associations; name with TypeName-VerbPhrase-TypeName.

**Attributes** — logical data values of an object (e.g., Sale.dateTime).

- Show in the second compartment: `dateTime : DateTime`; derived attributes with `/` (e.g., `/quantity`).
- Use **primitive data types** (number, string, boolean, date, time) or simple data types (Address, Color, Money, Quantity, PhoneNumber, UPC); a complex concept should be a **conceptual class with an association**, not an attribute.
- **No foreign keys** as attributes (do not write Cashier.registerID — use an association).

**POS example (partial domain model)**

<pre>
 +------------------+ 1   Records-sale-of  0..1 +--------------------+
 | ProductCatalog   |<>--------------------------| ProductDescription |
 +------------------+ 1 contains  1..*           | description:Text   |
                                                  | price : Money      |
                                                  | itemID : ItemID    |
                                                  +--------------------+
                                                          ^ 1 Describes
                                                          | *
 +---------------+ 1  Contained-in  1..* +-------------------+
 |     Sale      |<>---------------------| SalesLineItem     |
 | dateTime      |                       | quantity: Integer |
 | /total : Money|                       +-------------------+
 +---------------+
   | 1 Paid-by                    * Captured-on  1
   v 1                     Sale ------------------> Register (id)
 +---------------+
 | CashPayment   |         Register -- 1 Houses -- * -- Store (name, address)
 | amount: Money |         Cashier  -- * Works-on -- 1 -- Register
 +---------------+
</pre>

### Q6 (A). Explain system sequence diagrams for a use case model with an example. <span class="m">6 Marks</span>

**SSD** — for a particular scenario of a use case, shows the external actors, the **system as a black box** (`:System`), and the **system events** (messages) in time order. Created during requirements/early elaboration; one SSD for the main success scenario plus frequent or complex alternatives.

**Steps to draw an SSD**

1. Pick one use-case scenario (e.g., main success scenario of *Process Sale*).
2. Draw lifelines for the primary actor and `:System`; add supporting external systems if needed.
3. Read the use case text; each step where the actor acts on the system becomes a **system event** message with parameters; system responses are dashed return arrows.
4. Use **loop/alt frames** (interaction frames) for repetition and alternatives.
5. Name system events at the **intent level** (e.g., `enterItem(itemID, quantity)`, not `scan()`); start names with a verb.
6. Record the operations in the glossary; later write **operation contracts** for complex ones.

**SSD — Process Sale scenario**

<pre>
  :Cashier                               :System
     |                                       |
     |------ makeNewSale() ----------------->|
     |                                       |
  +--|--- loop [more items] ----------------|----+
  |  |------ enterItem(itemID, quantity) --->|    |
  |  |<- - - description, total - - - - - - -|    |
  +--|---------------------------------------|----+
     |------ endSale() --------------------->|
     |<- - - total with taxes - - - - - - - -|
     |------ makePayment(amount) ----------->|
     |<- - - change due, receipt - - - - - - |
     |                                       |
</pre>

**Relationship to use cases:** the use case text is the source; the SSD is a visual summary of the **system operations** the system must support: `makeNewSale`, `enterItem`, `endSale`, `makePayment`. These are later realised by object designs (Controller → Register).

### Q6 (B). Compare sequence diagrams and communication diagrams as interaction diagrams. <span class="m">6 Marks</span>

**Interaction diagrams** show how objects interact by sending messages; UML has two main types — **sequence** and **communication** diagrams — that convey the same information in different layouts.

**Sequence diagram (enterItem):**

<pre>
 :Register              :Sale                  :SalesLineItem
    | makeLineItem(desc,qty)|                          |
    |---------------------->| create(desc, qty)         |
    |                       |-------------------------->|
    |                       | add(sli)  (to lineItems)  |
</pre>

**Communication diagram (same interaction):**

<pre>
              enterItem(id, qty)
                     |
                     v
              +-------------+  1: makeLineItem(desc, qty)  +--------+
              | :Register   |----------------------------->| :Sale  |
              +-------------+                              +--------+
                                                               |  1.1: create(desc, qty)
                                                               v
                                                      +------------------+
                                                      | sl: SalesLineItem|
                                                      +------------------+
</pre>

| Basis | Sequence diagram | Communication diagram |
|---|---|---|
| Layout | **Fence format**: objects in columns, time flows downwards along lifelines | **Network/graph format**: objects placed anywhere, linked by lines |
| Ordering | Shown by vertical position — clear time order | Shown by **sequence numbers** (1, 1.1, 1.2, 2) |
| Strength | Easy to see message order, activation bars, frames (loop, alt, opt) | Space-efficient; easy to add new objects; shows **links (structural relationships)** |
| Weakness | Uses horizontal space; adding objects on the right is awkward | Harder to follow sequence; fewer notation options |
| Notation for conditions/loops | Interaction frames (loop, alt, opt, par) | Guards `[cond]` and iteration `*` on messages |
| Best for | Documentation, complex flows, tool-generated diagrams | Whiteboard sketching, showing object structure |
| UML tool support | Strong | Moderate |

### Q7 (A). Explain the Singleton pattern with its structure and sample code. <span class="m">6 Marks</span>

**Problem:** exactly **one instance** of a class is allowed (e.g., ServicesFactory, Logger, configuration, connection pool), and objects need a **global, single access point** without passing references everywhere.

**Solution:** define a **static method** that returns the single instance; make the constructor **private**.

<pre>
 +-------------------------------------------+
 |              ServicesFactory               |
 +-------------------------------------------+
 | - instance : ServicesFactory  {static}      |
 | - taxAdapter : ITaxCalculatorAdapter        |
 +-------------------------------------------+
 | - ServicesFactory()                        |
 | + getInstance() : ServicesFactory {static} |
 | + getTaxCalculatorAdapter()                |
 +-------------------------------------------+
   UML: underline static members; "1" in top-right shows one instance
</pre>

**Sample code (Java, lazy and thread-safe):**

```java
public class ServicesFactory {
    private static ServicesFactory instance;          // the single instance
    private ITaxCalculatorAdapter taxAdapter;

    private ServicesFactory() { }                     // no outside creation

    public static synchronized ServicesFactory getInstance() {
        if (instance == null)
            instance = new ServicesFactory();         // lazy initialisation
        return instance;
    }

    public ITaxCalculatorAdapter getTaxCalculatorAdapter() {
        if (taxAdapter == null) {
            String cls = System.getProperty("taxcalculator.class.name");
            taxAdapter = (ITaxCalculatorAdapter) Class.forName(cls)
                              .getDeclaredConstructor().newInstance();
        }
        return taxAdapter;
    }
}
// client
ITaxCalculatorAdapter t = ServicesFactory.getInstance().getTaxCalculatorAdapter();
```

**Variants:** *eager initialisation* (`private static final ServicesFactory instance = new ServicesFactory();`), *double-checked locking* with `volatile`, *enum singleton* in Java, *static holder class*.

**Consequences:** controlled access, reduced namespace pollution, can allow subclassing; **but** hidden global state, harder unit testing, concurrency care needed. Why not all static methods? A Singleton instance can implement interfaces, be subclassed and be passed as an object.

### Q7 (B). Explain the Factory pattern with a suitable example. <span class="m">6 Marks</span>

**Problem:** who should create objects when creation logic is complex (choosing among classes, reading configuration), and we want to keep **cohesion** high and hide creation details from clients?

**Solution (Simple/Concrete Factory — Larman):** create a **Pure Fabrication** object called a **Factory** that handles creation. (GoF **Factory Method**: define an interface for creating an object, but let subclasses decide which class to instantiate.)

**Example — POS external services adapters:** the POS must use different tax calculators (TaxMaster, GoodAsGoldTaxPro) and accounting systems, chosen at run time.

<pre>
        +---------------------------+
        |     ServicesFactory       |
        +---------------------------+
        | getTaxCalculatorAdapter() |------creates-----+
        | getAccountingAdapter()    |                  v
        +---------------------------+     <<interface>> ITaxCalculatorAdapter
                                           + getTaxes(Sale): List<TaxLineItem>
                                              ^                     ^
                                   TaxMasterAdapter      GoodAsGoldTaxProAdapter
</pre>

**Code (payment example — Factory Method style):**

```java
interface Payment { void pay(Money amount); }
class CashPayment   implements Payment { public void pay(Money m) { /* cash */ } }
class CreditPayment implements Payment { public void pay(Money m) { /* card */ } }
class UpiPayment    implements Payment { public void pay(Money m) { /* UPI  */ } }

class PaymentFactory {
    public static Payment createPayment(String type) {
        switch (type) {
            case "CASH":   return new CashPayment();
            case "CREDIT": return new CreditPayment();
            case "UPI":    return new UpiPayment();
            default: throw new IllegalArgumentException(type);
        }
    }
}
// client code does not know concrete classes
Payment p = PaymentFactory.createPayment("UPI");
p.pay(total);
```

**Benefits:** separates complex creation from business logic (high cohesion); clients depend on interfaces (low coupling); new types added in one place (protected variations); can cache objects or read class names from properties (data-driven design). **Liabilities:** extra classes; a large switch may need Abstract Factory or reflection.

**Related:** Abstract Factory (families of related objects), Singleton (factory itself is often a singleton), Builder.

<div class="part">PART C — Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the GRASP patterns (Information Expert, Creator, Controller, Low Coupling, High Cohesion) with use case realizations. <span class="m">12 Marks</span>

**GRASP** (General Responsibility Assignment Software Patterns) — principles for assigning **responsibilities** (doing and knowing) to classes while designing interaction diagrams. A **use-case realisation** describes how a use case is realised in the design model using collaborating objects (interaction diagrams starting from system operations of the SSD).

**1. Creator**
*Problem:* who creates an instance of A? *Solution:* B creates A if B **contains/aggregates** A, **records** A, **closely uses** A, or **has the initialising data** for A.
*Example:* Sale contains SalesLineItems → **Sale creates SalesLineItem**; Register records Sales → **Register creates Sale**.

**2. Information Expert**
*Problem:* what is a general principle for assigning responsibilities? *Solution:* give it to the class that **has the information** needed.
*Example:* who knows the sale total? Sale knows its line items → `Sale.getTotal()`; each SalesLineItem knows its quantity and ProductDescription → `getSubtotal()`; ProductDescription knows `price`.

**3. Controller**
*Problem:* what first object beyond the UI layer receives and coordinates a system operation? *Solution:* an object representing either the **overall system/device/subsystem** (**façade controller**, e.g., Register, POSSystem) or a **use-case scenario** (**use-case/session controller**, e.g., ProcessSaleHandler).
*Guideline:* the UI should not contain business logic; the controller delegates work to domain objects. *Bloated controller* (too many responsibilities) → add more controllers.

**4. Low Coupling** — assign responsibilities so that (unnecessary) coupling stays low. Coupling measures how strongly one element depends on others. *Example:* should Register create Payment and pass it to Sale, or should Sale create Payment? Letting **Sale create Payment** avoids coupling Register to Payment → lower coupling.

**5. High Cohesion** — keep each class's responsibilities focused and related. *Example:* if Register did payment creation, sale processing, and database saving, it would lose cohesion; delegating to Sale (and persistence to another class) keeps Register cohesive.

**Use-case realisations — Process Sale**

*(a) makeNewSale:*

<pre>
 :Register                    (Controller)
    | makeNewSale()
    |----create()-----> :Sale              (Creator: Register records Sale)
                          |--create()----> lineItems : List<SalesLineItem>
</pre>

*(b) enterItem(itemID, qty):*

<pre>
 :Register --1: desc = getProductDescription(itemID)--> :ProductCatalog  (Expert: catalog knows descriptions)
     |                                                      |-1.1: d = get(itemID)-> :Map
     |--2: makeLineItem(desc, qty)--> :Sale
                                        |-2.1: create(desc, qty)--> sl:SalesLineItem   (Creator)
                                        |-2.2: add(sl)-----------> lineItems:List
</pre>

*(c) endSale and getTotal:*

<pre>
 :Register --endSale()--> :Sale  (sets isComplete = true; Expert)
 :Sale --getTotal()--> loop[each] :SalesLineItem --getSubtotal()--> :ProductDescription --getPrice()
     tot = tot + sli.getSubtotal()          (Information Expert at each level)
</pre>

*(d) makePayment(cashTendered):*

<pre>
 :Register --makePayment(cash)--> :Sale --create(cash)--> :Payment   (Low Coupling: Register not coupled to Payment)
</pre>

**Resulting design class (partial):** Register {endSale(), enterItem(id, qty), makeNewSale(), makePayment(cash)}; Sale {isComplete, time; getTotal(), makeLineItem(), makePayment()}; SalesLineItem {quantity; getSubtotal()}; ProductCatalog {getProductDescription(id)}; ProductDescription {description, price, itemID}.

### Q8 (B). Explain design class diagrams in each MVC layer and mapping design to code, with skeleton code for a case study. <span class="m">12 Marks</span>

**Design Class Diagram (DCD)** — software (implementation/specification perspective) class diagram showing classes with **attributes, methods (with parameters and return types), associations with navigability, dependencies and interfaces**. Created in parallel with interaction diagrams: methods come from messages received.

**DCDs in each MVC (logical) layer — POS case study**

<pre>
 ---------------- VIEW / UI layer -----------------------------------------
  ProcessSaleFrame (Swing/JavaFX/Web page)
  - register : Register
  + onEnterItem(), onEndSale(), onPay(), update(Observable)  (observer of Sale)
 ---------------- CONTROLLER layer (application) --------------------------
  Register
  - currentSale : Sale ; - catalog : ProductCatalog
  + makeNewSale() ; + enterItem(id:ItemID, qty:int) ; + endSale()
  + makePayment(cashTendered: Money)
 ---------------- MODEL / DOMAIN layer -------------------------------------
  Sale {- isComplete: boolean; - time: DateTime; - lineItems: List<SalesLineItem>;
        - payment: Payment ; + getTotal(): Money; + makeLineItem(); + makePayment(); + getBalance()}
  SalesLineItem {- quantity:int; - description: ProductDescription; + getSubtotal(): Money}
  ProductCatalog {- descriptions: Map<ItemID, ProductDescription>; + getProductDescription(id)}
  ProductDescription {- description:String; - price:Money; - itemID:ItemID}
  Payment {- amount: Money; + getAmount()}
 ---------------- TECHNICAL SERVICES (persistence, logging) ----------------
  PersistenceFacade, Logger
</pre>

Associations with arrows show **visibility**: Register → Sale (1), Register → ProductCatalog (1), Sale → SalesLineItem (1..\*), SalesLineItem → ProductDescription (1), Sale → Payment (0..1), ProductCatalog → ProductDescription (1..\*).

**Mapping design to code**

1. **Class definitions from DCDs:** each class → Java class; attributes → fields; methods → method signatures; associations with navigability → **reference attributes** (role names become field names).
2. **Collection classes for multi-valued associations:** `List<SalesLineItem> lineItems = new ArrayList<>();`
3. **Method bodies from interaction diagrams:** messages sent in an interaction diagram become statements in the method (e.g., the enterItem diagram → code of `Register.enterItem`).
4. **Order of implementation:** from **least coupled to most coupled** classes — Payment, ProductDescription, ProductCatalog, SalesLineItem, Sale, Register — with test-first development (unit tests).
5. **Exceptions and error handling** added as needed.

**Skeleton code (Java)**

```java
public class ProductDescription {
    private ItemID id;  private Money price;  private String description;
    public ProductDescription(ItemID id, Money price, String description) {
        this.id = id; this.price = price; this.description = description; }
    public ItemID getItemID() { return id; }
    public Money getPrice()   { return price; }
    public String getDescription() { return description; }
}

public class ProductCatalog {
    private Map<ItemID, ProductDescription> descriptions = new HashMap<>();
    public ProductDescription getProductDescription(ItemID id) { return descriptions.get(id); }
}

public class SalesLineItem {
    private int quantity;  private ProductDescription description;
    public SalesLineItem(ProductDescription desc, int quantity) {
        this.description = desc; this.quantity = quantity; }
    public Money getSubtotal() { return description.getPrice().times(quantity); }
}

public class Payment {
    private Money amount;
    public Payment(Money cashTendered) { this.amount = cashTendered; }
    public Money getAmount() { return amount; }
}

public class Sale {
    private List<SalesLineItem> lineItems = new ArrayList<>();
    private Date date = new Date();  private boolean isComplete = false;  private Payment payment;
    public void makeLineItem(ProductDescription desc, int qty) { lineItems.add(new SalesLineItem(desc, qty)); }
    public Money getTotal() {
        Money total = new Money();
        for (SalesLineItem sli : lineItems) total.add(sli.getSubtotal());
        return total; }
    public void becomeComplete() { isComplete = true; }
    public void makePayment(Money cashTendered) { payment = new Payment(cashTendered); }
    public Money getBalance() { return payment.getAmount().minus(getTotal()); }
}

public class Register {                       // controller
    private ProductCatalog catalog;  private Sale currentSale;
    public Register(ProductCatalog catalog) { this.catalog = catalog; }
    public void makeNewSale() { currentSale = new Sale(); }
    public void enterItem(ItemID id, int quantity) {
        ProductDescription desc = catalog.getProductDescription(id);
        currentSale.makeLineItem(desc, quantity); }
    public void endSale() { currentSale.becomeComplete(); }
    public void makePayment(Money cashTendered) { currentSale.makePayment(cashTendered); }
}
```

UI code (view) only calls `register.enterItem(...)` and displays `sale.getTotal()` — Model–View separation is maintained.

### Q9 (A). Explain the Pure Fabrication and Indirection patterns with suitable examples. <span class="m">12 Marks</span>

**A. Pure Fabrication (GRASP)**

*Problem:* What object should have a responsibility when assigning it to a domain class (Information Expert) would **violate High Cohesion or Low Coupling**, or other goals?

*Solution:* assign a highly cohesive set of responsibilities to an **artificial or convenience class that does not represent a problem-domain concept** — something "made up" (fabricated) to support high cohesion, low coupling and reuse.

*Example — saving a Sale in a database:* by Information Expert, Sale has the data, so Sale could save itself. But then:

- Sale must contain **database-oriented code** (SQL/JDBC) → low cohesion;
- Sale is **coupled** to the database interface;
- saving objects is a general task — the same code would be duplicated in many classes.

Solution: invent a **PersistentStorage** (or `SaleDAO`, `PersistenceFacade`) class.

<pre>
   +---------------------------+
   |    PersistentStorage      |   <-- pure fabrication (not a domain concept)
   +---------------------------+
   | + save(Object)            |
   | + get(oid, Class) : Object|
   +---------------------------+
        uses JDBC / ORM
   Sale stays a pure domain class (high cohesion).
</pre>

```java
public class PersistentStorage {
    public void save(Object obj) { /* map object to table, execute SQL */ }
    public Object get(OID oid, Class<?> type) { /* load from DB */ return null; }
}
storage.save(currentSale);
```

*Other examples:* ServicesFactory, TaxCalculatorAdapter, Strategy objects, Observer subjects, **all GoF patterns that introduce helper objects** (Adapter, Strategy, Command) are pure fabrications.

*Benefits:* high cohesion, reuse, low coupling. *Contraindication:* overuse leads to "function objects" — behaviour separated from the data in many tiny classes; use Expert by default and fabrications when there is a clear reason.

**B. Indirection (GRASP)**

*Problem:* where to assign a responsibility to **avoid direct coupling** between two (or more) things? How to de-couple objects so that low coupling is supported and reuse potential remains high?

*Solution:* assign the responsibility to an **intermediate object** that mediates between the other components or services so that they are not directly coupled. "Most problems in computer science can be solved by another level of indirection."

*Example 1 — TaxCalculatorAdapter:* the POS needs taxes from different external tax products with different APIs. Instead of Sale calling each product directly, an adapter object acts as the intermediary:

<pre>
  :Sale --getTaxes(sale)--> :TaxMasterAdapter --TCP socket protocol--> TaxMaster system
   (Sale depends only on the ITaxCalculatorAdapter interface)
</pre>

*Example 2 — PersistentStorage* is also an indirection between Sale and the database.
*Example 3 — Controller* — the UI does not talk directly to domain objects but via Register.
*Example 4 — Observer/Event bus, Facade, Proxy, Mediator* — all add an intermediate object.

*Benefits:* lower coupling between components; easier replacement of external services; supports **Protected Variations**. *Cost:* extra objects and calls (slight performance cost).

**Relationship:** Pure Fabrication answers *which class gets an awkward responsibility* (a made-up one), Indirection answers *how to decouple* (put something in between). The intermediary created for Indirection is often a Pure Fabrication.

### Q9 (B). Discuss the Facade and Publish-Subscribe patterns with suitable examples. <span class="m">12 Marks</span>

**A. Facade (GoF — structural)**

*Context/Problem:* a common, unified interface to a **disparate set of implementations or interfaces** — such as a subsystem — is needed; there may be undesirable coupling to many things in the subsystem, or the implementation may change.

*Solution:* define **a single point of contact** to the subsystem — a facade object that wraps the subsystem. The facade presents a simple interface and delegates to the internal components. Clients are coupled only to the facade.

**POS example — pluggable business rules:** stores may need rules such as "when a gift certificate is used, only one item can be bought", "a new sale may not exceed a limit for a particular customer". Rules are implemented in a rule-engine subsystem; domain objects call only the facade:

<pre>
         :Sale                       +-------------------------------+
           | isInvalid(lineItem)     |   POSRuleEngineFacade         |
           |------------------------>|  + isInvalid(SalesLineItem,   |
                                     |              Sale) : boolean  |
                                     +---------------|---------------+
                                        delegates to | (hidden)
                         +---------------+------------+-------------+
                         | RuleRepository | Rule1    | Rule2  | XML rule loader
</pre>

```java
public class POSRuleEngineFacade {
    private static POSRuleEngineFacade instance;            // usually a Singleton
    private List<IRule> rules = RuleLoader.load("rules.xml");
    public static synchronized POSRuleEngineFacade getInstance() {
        if (instance == null) instance = new POSRuleEngineFacade();
        return instance; }
    public boolean isInvalid(SalesLineItem sli, Sale sale) {
        for (IRule r : rules) if (r.violates(sli, sale)) return true;
        return false; }
}
// in Sale.makeLineItem(...)
if (POSRuleEngineFacade.getInstance().isInvalid(sli, this)) return;
```

*Other uses:* compiler facade (`compile()` hides scanner, parser, code generator); home-theatre facade; JDBC/Hibernate session as a facade to persistence; service layer facade in web applications.

*Benefits:* hides subsystem complexity; low coupling; the subsystem can change freely (protected variations); layering. *Note:* facades are often accessed via Singleton.

**B. Publish–Subscribe / Observer (GoF — behavioural)**

*Problem:* different kinds of **subscriber objects** are interested in state changes or events of a **publisher object**, and want to react in their own way when the publisher generates an event. The publisher should maintain **low coupling** to the subscribers.

*Solution:* define a **subscriber (listener) interface**. Subscribers implement it. The publisher can dynamically **register** subscribers interested in an event and **notifies** them when the event occurs.

**POS example — updating the GUI when the sale total changes (Model–View separation):**

<pre>
  <<interface>> PropertyListener
     + onPropertyEvent(source, name, value)
            ^                         ^
   SaleFrame1 (GUI window)      SaleTotalLogger
            ^ registers                ^ registers
            |  addPropertyListener()   |
         +---------------------------------------+
         | Sale  (publisher)                     |
         | - listeners : List<PropertyListener>  |
         | + addPropertyListener(l)              |
         | - publishPropertyEvent(name, value)   |
         +---------------------------------------+
</pre>

```java
public interface PropertyListener { void onPropertyEvent(Object src, String name, Object value); }

public class Sale {
    private List<PropertyListener> listeners = new ArrayList<>();
    private Money total;
    public void addPropertyListener(PropertyListener l) { listeners.add(l); }
    private void publishPropertyEvent(String name, Object value) {
        for (PropertyListener l : listeners) l.onPropertyEvent(this, name, value); }
    public void setTotal(Money t) { total = t; publishPropertyEvent("sale.total", total); }
}

public class SaleFrame1 extends JFrame implements PropertyListener {
    private Sale sale;
    public void initialize(Sale s) { sale = s; sale.addPropertyListener(this); }
    public void onPropertyEvent(Object src, String name, Object value) {
        if (name.equals("sale.total")) totalTextField.setText(value.toString()); }
}
```

*Sequence:* (1) SaleFrame1 subscribes to Sale; (2) Sale's total changes; (3) Sale publishes event to all listeners through the interface; (4) the frame refreshes the display.

*Variants:* **event channel / message broker** (publish–subscribe over a topic, e.g., JMS, Kafka, MQTT) — publisher and subscribers do not know each other at all; Java's listener model (ActionListener), C# events.

*Benefits:* loose coupling (publisher knows only the interface), dynamic addition of subscribers, supports MVC and protected variations. *Liabilities:* unexpected update cascades, memory leaks if subscribers are not removed, harder debugging.

**Facade vs Publish–Subscribe:** Facade *simplifies access* to a subsystem (client calls inward through one object); Publish–Subscribe *distributes events outward* to many interested objects without coupling. Both reduce coupling and are often combined (a facade publishing events).
