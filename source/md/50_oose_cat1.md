
<div class="pb"></div>

# 5. Object-Oriented Software Engineering (45125C01)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 09-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: OOAD, UP, UML, MVC · CO2: requirements & use cases</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define OOAD. List its typical activities. <span class="m">2 Marks</span>

**OOAD (Object-Oriented Analysis and Design):** *OO analysis* finds and describes the **objects/concepts in the problem domain** (e.g., Book, Library, Patron); *OO design* defines **software objects and how they collaborate** to fulfil the requirements; finally they are implemented in an OO language.

**Typical activities (Larman's dice game example):** (1) define use cases, (2) define a domain model, (3) assign object responsibilities and draw interaction diagrams, (4) define design class diagrams - followed by implementation and testing.

### Q2. List the phases of the Unified Process (UP). <span class="m">2 Marks</span>

1. **Inception** - approximate vision, business case, scope, vague estimates.
2. **Elaboration** - refined vision, iterative implementation of the core architecture, resolution of high risks, most requirements identified.
3. **Construction** - iterative implementation of the remaining lower-risk elements; preparation for deployment.
4. **Transition** - beta tests, deployment to users.

### Q3. Expand FURPS+. Name the categories it covers. <span class="m">2 Marks</span>

**FURPS+** = **F**unctional, **U**sability, **R**eliability, **P**erformance, **S**upportability, **+** (additional).

- **Functional** - features, capabilities, security.
- **Usability** - human factors, help, documentation.
- **Reliability** - frequency of failure, recoverability, predictability.
- **Performance** - response times, throughput, accuracy, availability, resource usage.
- **Supportability** - adaptability, maintainability, internationalisation, configurability.
- **+** - implementation (languages, tools), interface (to external systems), operations, packaging, legal (licensing).

### Q4. Define a use case. Give one example. <span class="m">2 Marks</span>

A **use case** is a collection of related success and failure **scenarios** that describe an **actor using a system to achieve a goal**. (A scenario is one specific sequence of actions and interactions.) Use cases are text documents, not diagrams.

**Example:** *Process Sale* - a customer arrives at a POS checkout with items; the cashier records each item, the system shows the running total, the customer pays and the system records the sale and prints a receipt. (Other examples: Withdraw Cash at an ATM, Borrow Book.)

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the phases of the Unified Process with the objectives of each phase. <span class="m">6 Marks</span>

The **Unified Process (UP)** is an **iterative, incremental, use-case-driven, architecture-centric and risk-driven** software development process. Development is organised into short **time-boxed iterations** (2–6 weeks), grouped into four phases; each ends with a milestone.

<pre>
   Inception   Elaboration          Construction            Transition
  |--[i1]--|--[e1]--[e2]--|--[c1]--[c2]--[c3]--[c4]--|--[t1]--[t2]--|
  milestone:  Lifecycle      Lifecycle          Initial Operational     Product
              Objectives     Architecture       Capability              Release
  Disciplines (Business modelling, Requirements, Design, Implementation, Test,
  Deployment ...) run in every iteration with varying effort.
</pre>

| Phase | Objectives | Key outputs |
|---|---|---|
| **Inception** (short, ~1 week) | Decide feasibility: is the project worth doing? Establish vision, business case, scope; identify most actors and use cases (≈10% in detail); rough cost and schedule estimate; identify key risks | Vision & business case, use-case model (initial), supplementary specification, glossary, risk list, prototypes, iteration plan |
| **Elaboration** (2–4 iterations) | Build and test the **core architecture**; resolve high risks; discover and stabilise most requirements (≈80% of use cases detailed); realistic estimates | Executable architecture baseline, domain model, design model, software architecture document, data model |
| **Construction** | Build the remaining features iteratively; integrate and test; prepare for release | Working beta system, user documentation, test results |
| **Transition** | Deploy the system to users: beta testing, fixing defects, training, data conversion, tuning | Released product, final documentation |

**Note:** UP phases are *not* waterfall stages - every phase contains requirements, design, coding and testing in different proportions.

### Q5 (B). Explain iterative development and discuss its advantages over the waterfall model. <span class="m">6 Marks</span>

**Iterative and incremental development:** development is organised into a series of short, fixed-length **iterations** (e.g., 3 weeks); each iteration includes its own requirements analysis, design, implementation and testing, and ends in a **tested, integrated, executable partial system**. The system grows incrementally; feedback from each iteration (users, tests, developers) guides the next - "embrace change".

<pre>
 Iteration 1        Iteration 2        Iteration 3       ...
 [Req|Des|Code|Test][Req|Des|Code|Test][Req|Des|Code|Test]
        |                  |                  |
   partial system 1   partial system 2   partial system 3 ... final
        <---- feedback & adaptation ---->
</pre>

**Time-boxing:** the iteration end date is fixed; if needed, scope is reduced, not the date extended.

**Waterfall (sequential) model:** do all requirements first, then all design, then implement, then test - each phase completed before the next.

| Basis | Iterative (UP) | Waterfall |
|---|---|---|
| Risk handling | High risks (architecture, technology) tackled **early** | Risks discovered late (integration/test) |
| Feedback | Early and frequent user feedback on working software | Users see the product only at the end |
| Requirements change | Expected and accommodated | Costly; requirements assumed stable |
| Integration | Continuous; problems found early | "Big-bang" integration at end |
| Progress visibility | Measurable - working, tested code each iteration | Documents, hard to measure |
| Quality | Testing every iteration → fewer defects | Testing late |
| Learning | Team learns and improves process each iteration | Little feedback into process |
| Failure rate | Lower; research shows waterfall projects have high failure rates | Higher |

**Advantages summarised:** less project failure, better productivity and lower defect rates; early visible progress; early mitigation of risks; managed complexity (small chunks); learning within an iteration improves later ones; system more closely meets real needs.

### Q6 (A). Explain the MVC architecture with a neat diagram and its role in good design. <span class="m">6 Marks</span>

**Model–View–Controller (MVC)** separates an interactive application into three kinds of objects:

- **Model** - domain objects holding data and business logic (e.g., Sale, ProductCatalog). Independent of UI.
- **View** - presentation of model data to the user (screens, web pages, reports). Several views may show the same model.
- **Controller** - receives user input (button clicks, requests), interprets it and invokes operations on the model; selects views.

<pre>
         user input                 
  User ------------> +------------+   invokes operations   +-------------+
   ^                 | Controller |----------------------->|    Model    |
   |                 +------------+                        | (domain     |
   |                       | selects view                  |  objects,   |
   |   displays            v                               |  data, rules)|
   +---------------- +------------+  <--- notify change --- +-------------+
                     |    View    |  ---- query state ----->
                     +------------+      (Observer pattern)
</pre>

**Flow:** user acts on the view → controller handles the event → model changes → model notifies registered views (Observer) → views query the model and refresh.

**Role in good design**

1. **Separation of concerns / Model–View Separation principle** - domain objects do not know about UI classes, so business logic can be tested and reused independently.
2. **Low coupling, high cohesion** - each part has a focused responsibility.
3. **Multiple views** of the same data (table, chart, mobile, web) without changing the model.
4. **Easier maintenance and change** - UI can be redesigned without touching business rules; parallel development by UI and domain teams.
5. Supports **layered architecture** (UI layer → application/controller → domain → technical services). Used in frameworks like Spring MVC, ASP.NET MVC, Django (MTV).

### Q6 (B). Analyse the goals of a good design and how design patterns help achieve them. <span class="m">6 Marks</span>

**Goals of good design**

1. **Correctness** - meets the requirements.
2. **Low coupling** - classes depend little on each other; changes stay local.
3. **High cohesion** - each class has a focused, related set of responsibilities.
4. **Reusability** - components can be reused in other contexts.
5. **Maintainability and extensibility** - easy to modify and add features (open–closed principle).
6. **Understandability / simplicity** - clear structure, meaningful names.
7. **Robustness and efficiency** - handles errors; adequate performance.
8. **Protected variations** - stable interfaces around points of likely change.

**Design patterns** - named, proven solutions to recurring design problems in a context (Gang of Four: creational, structural, behavioural; GRASP for responsibility assignment).

| Goal | How patterns help | Examples |
|---|---|---|
| Low coupling | Introduce interfaces/intermediaries so clients do not depend on concrete classes | Adapter, Facade, Observer, Indirection |
| High cohesion | Give each class one responsibility; move unrelated duties to helper classes | Pure Fabrication, Controller, Strategy |
| Reuse | Package common solutions | Template Method, Composite |
| Extensibility | Add new behaviour without changing existing code | Strategy, Factory, Decorator, Polymorphism |
| Protected variations | Hide varying parts behind stable interfaces | Adapter (for different tax services), Factory |
| Understandability | Shared vocabulary ("use a Facade here") | All patterns |
| Controlled creation | Centralise object creation | Singleton, Factory, Builder |

**Analysis:** patterns capture expert experience, speed up design, reduce errors and improve communication; but overusing them adds unnecessary complexity, so they should be applied where the problem actually exists.

### Q7 (A). Explain the FURPS+ model with examples for each category of requirement. <span class="m">6 Marks</span>

Requirements are capabilities and conditions the system (project) must conform to. FURPS+ (from HP) is a checklist for categorising them; functional requirements go mainly in **use cases**, the others in the **Supplementary Specification**.

| Category | Meaning | Example (POS system - NextGen) |
|---|---|---|
| **F – Functional** | Features, capabilities, security | Record sale items, calculate tax, handle cash/credit payment; only authorised cashiers can log in |
| **U – Usability** | Human factors, aesthetics, help, documentation | Text visible from 1 metre; colour-blind-safe colours; cashier can complete a sale without looking at the screen often |
| **R – Reliability** | Frequency of failure, recoverability, predictability | If the external payment service fails, store payment locally and forward later; system availability 99.9% |
| **P – Performance** | Response time, throughput, accuracy, availability, resource use | Authorise credit payment within 30 s in 90% of cases; item lookup < 1 s |
| **S – Supportability** | Adaptability, maintainability, internationalisation, configurability | Tax rules pluggable for different countries; support English and Tamil; easy to add new payment types |
| **+ Implementation** | Resource limits, languages, tools, hardware | Must be written in Java; runs on Linux terminals |
| **+ Interface** | Constraints from interfacing with external systems | Use standard bar-code scanner interface; tax calculator API |
| **+ Operations** | System management in operational setting | Daily backup at closing time |
| **+ Packaging** | Delivery form | Installable via a single installer |
| **+ Legal** | Licensing, regulations | Comply with GST rules; open-source licence terms |

**Quality attributes** (URPS+) are often called non-functional requirements; they strongly influence the architecture.

### Q7 (B). Explain the goals and scope of a use case and the different types of actors involved. <span class="m">6 Marks</span>

**Goals of a use case:** each use case should satisfy a **user goal** - something the actor wants to achieve that delivers **observable value**. Larman's tests for a useful use case:

1. **Boss test** - "What did you do all day?" "Logged in!" - the boss would not be happy → *Log In* is not a good elementary business process (EBP).
2. **EBP test** - a task performed by one person in one place at one time, in response to a business event, that adds measurable business value and leaves data consistent (e.g., *Process Sale*, *Approve Credit*).
3. **Size test** - usually several steps, not a single step (e.g., *Enter Item ID* alone is too small).

Goals exist at levels - summary goals (e.g., *Manage Store*), **user goals** (EBP level - best level for use cases), sub-functions (e.g., *Pay by Credit*, reused via include).

**Scope of a use case:** the **System under Discussion (SuD)** - what the use case describes. Scope can be an organisation (business use case) or a software system (system use case). Choosing the system boundary decides what is inside (the system's responsibilities) and outside (actors).

**Types of actors** - an actor is anything with behaviour, including the SuD itself when it calls on other systems:

| Actor type | Description | POS example |
|---|---|---|
| **Primary actor** | Has user goals fulfilled through the SuD; initiates the use case | Cashier |
| **Supporting actor** | Provides a service to the SuD (often an external system) | Payment authorisation service, tax calculator |
| **Offstage actor** | Has an interest in the behaviour but is not directly involved | Tax agency (government), store owner |

Identifying all three ensures all interests are captured, all external interfaces are known, and the system boundary is clear.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain UML and map the OOAD disciplines to the corresponding UML artifacts in detail. <span class="m">12 Marks</span>

**UML (Unified Modeling Language)** - a standard **visual language for specifying, constructing and documenting** the artifacts of software systems (OMG standard; Booch, Rumbaugh, Jacobson). UML is a notation, not a method.

**Three ways to apply UML:** (1) **sketch** - informal, to explore ideas (agile modelling); (2) **blueprint** - detailed diagrams for forward or reverse engineering; (3) **programming language** - executable models (MDA).

**Three perspectives:** **conceptual** (real-world things in the domain model), **specification** (software abstractions/interfaces), **implementation** (classes in a particular technology).

**UML diagram types**

<pre>
 UML diagrams
 |-- Structural: Class, Object, Package, Component, Deployment, Composite structure
 |-- Behavioural: Use case, Activity, State machine
      |-- Interaction: Sequence, Communication, Timing, Interaction overview
</pre>

**Mapping UP disciplines → artifacts → UML diagrams**

| UP discipline | Main artifacts | UML diagrams used |
|---|---|---|
| **Business modelling** | Domain model (conceptual classes), business process models | **Class diagram** (conceptual perspective), **activity diagram** |
| **Requirements** | Use-case model (actors, use cases, SSDs), vision, supplementary specification, glossary | **Use case diagram**, **sequence diagram** (System Sequence Diagram), activity diagram |
| **Design** | Design model (design classes, interactions), software architecture document, data model | **Sequence / communication diagrams**, **design class diagram**, **package diagram**, **state machine diagram**, component diagram |
| **Implementation** | Source code, database, executables | Component and **deployment diagrams**; code generated from class diagrams |
| **Test** | Test cases, test plans | Sequence diagrams for test scenarios |
| **Deployment** | Deployment plan | **Deployment diagram** |
| **Project management / environment** | Iteration plans, risks | (not UML) |

**Sample flow (POS):** use-case *Process Sale* (requirements) → SSD shows system events `makeNewSale`, `enterItem`, `endSale`, `makePayment` → domain model shows Register, Sale, SalesLineItem, ProductDescription → in design, interaction diagrams assign responsibilities (GRASP) → design class diagram with methods → code.

**Artifact relationships (UP domain-model → use-case → design-model):** the domain model inspires names of software classes (low representational gap); SSD system operations become the starting messages of interaction diagrams; operation contracts describe state changes.

**Benefits of UML:** common language among stakeholders, visualisation of complex systems, documentation, tool support (code generation, reverse engineering), independent of process and language.

### Q8 (B). Explain the typical activities, workflows and disciplines in OOAD with the goals of a good design (design patterns). <span class="m">12 Marks</span>

**1. Typical OOAD activities (Larman - dice game example)**

<pre>
 Define use cases --> Define domain model --> Define interaction --> Define design
 ("Play a Dice Game")  (Player, Die,           diagrams              class diagrams
                        DiceGame)              (who does what)        (methods, attributes)
</pre>

1. **Define use cases** - requirements as stories: "Player requests to roll the dice; system presents results; if total is 7 player wins".
2. **Define a domain model** - conceptual classes and associations: Player *Rolls* Die; DiceGame *Includes* Die; Player *Plays* DiceGame.
3. **Assign object responsibilities and draw interaction diagrams** - `DiceGame.play()` sends `roll()` and `getFaceValue()` to Die objects.
4. **Define design class diagrams** - DiceGame {die1, die2: Die; play()}, Die {faceValue: int; roll(), getFaceValue()}.
5. **Implement and test.**

**2. Workflows / disciplines (Unified Process)**

A **discipline** (formerly workflow) is a set of activities and artifacts in one subject area. In UP:

| Discipline | Purpose |
|---|---|
| Business modelling | Understand the domain; domain model |
| Requirements | Use cases, supplementary specification, vision |
| Design | Object design, architecture |
| Implementation | Code and unit test |
| Test | Integration and system testing |
| Deployment | Release to users |
| Configuration & change management | Version control, change requests |
| Project management | Plans, risks |
| Environment | Tools and process customisation |

<pre>
 Effort ^      Inception  Elaboration  Construction  Transition
        | Req   ###        #####         ##             #
        | Des   #          ######        ####           #
        | Impl  .          ###           ########       ##
        | Test  .          ##            #######        ###
        +-----------------------------------------------------> time
  (all disciplines happen in every iteration; relative effort shifts)
</pre>

**3. Goals of a good design** - correctness, **low coupling**, **high cohesion**, reusability, extensibility, maintainability, understandability, protected variations - stable interfaces around points of likely change, robustness and adequate efficiency.

**4. How design patterns achieve these goals**

- **GRASP patterns** (responsibility assignment): Information Expert (put behaviour with the data), Creator, Controller, Low Coupling, High Cohesion, Polymorphism, Pure Fabrication, Indirection, Protected Variations.
- **GoF patterns:** creational (Singleton, Factory Method, Abstract Factory, Builder, Prototype), structural (Adapter, Facade, Composite, Decorator, Proxy), behavioural (Observer, Strategy, Command, Template Method, State).
- *Examples:* Adapter lets NextGen POS talk to different tax calculators through one interface (protected variations); Observer (publish–subscribe) lets the UI refresh when Sale changes without the Sale knowing the UI (low coupling, MVC); Strategy for pricing rules (extensibility); Factory hides creation of adapters (cohesion).

**Conclusion:** OOAD activities move from understanding the problem (use cases, domain model) to designing collaborating objects (interactions, classes), performed iteratively across UP disciplines, guided by principles and patterns that lead to a maintainable, flexible design.

### Q9 (A). Explain the elements/sections of a fully dressed use case and the use cases in the UP context with UP artifacts in inception. <span class="m">12 Marks</span>

**Use case formats:** *brief* (one paragraph, main success scenario), *casual* (several paragraphs, main and alternate scenarios), **fully dressed** (all steps and variations in detail, with supporting sections).

**Sections of a fully dressed use case (Cockburn template)**

| Section | Content |
|---|---|
| Use case name | Start with a verb: *Process Sale* |
| **Scope** | System under design (e.g., NextGen POS application) |
| **Level** | User goal or sub-function |
| **Primary actor** | Who calls on the system (Cashier) |
| **Stakeholders and interests** | Who cares and what they want (customer, store, tax agency…) |
| **Preconditions** | What must be true before start (cashier identified and authenticated) |
| **Success guarantee (postconditions)** | What must be true on success (sale saved, tax correct, inventory updated, receipt generated) |
| **Main success scenario** | Typical, unconditional "happy path" - numbered steps |
| **Extensions (alternate flows)** | Branches from the main scenario: success or failure, labelled 3a, 3b … *a (any step) |
| **Special requirements** | Related non-functional requirements (touch screen, response time) |
| **Technology and data variations list** | Varying I/O methods and data formats (bar-code scanner, keyboard; UPC code scheme) |
| **Frequency of occurrence** | How often (nearly continuous) |
| **Miscellaneous / open issues** | Unresolved questions |

**Guidelines:** write in **essential style** (intentions, no UI details - "Cashier enters item identifier" not "clicks button"); write **black-box** use cases (what the system does, not how); write terse; take an actor-and-goal perspective.

**Use cases in the UP context**

- Use cases are **central** - UP is **use-case-driven**: requirements are recorded in use cases; iteration planning chooses use-case scenarios to implement; design realises use cases (use-case realisations); tests are based on scenarios; user manuals are organised by use cases.
- Use cases are **refined across iterations**: in inception, most use cases are named, ~10% written in detail; in elaboration, most are written fully dressed; in construction, remaining details are added.

**UP artifacts started in inception (with level of detail)**

| Artifact | Comment |
|---|---|
| **Vision and business case** | High-level goals, constraints, business case, executive summary |
| **Use-case model** | Most actors and use-case names; ~10% detailed |
| **Supplementary specification** | Non-functional requirements (briefly) |
| **Glossary** | Key domain terms, data dictionary |
| **Risk list and risk management plan** | Business, technical, resource and schedule risks |
| **Prototypes and proof-of-concepts** | To clarify vision and test technical ideas |
| **Iteration plan** | What to do in the first elaboration iteration |
| **Phase plan & software development plan** | Low-precision estimate for elaboration duration, tools, people |
| **Development case** | Description of UP steps and artifacts customised for this project |

Inception is short: its aim is **not** to define all requirements but to decide whether to continue (go/no-go) and to set the direction.

### Q9 (B). Write a fully dressed use case for the "Process Sale" scenario of a case study (e.g., POS) and draw the corresponding use case diagram. <span class="m">12 Marks</span>

**Use Case UC1: Process Sale**

- **Scope:** NextGen POS application
- **Level:** User goal
- **Primary actor:** Cashier
- **Stakeholders and interests:**
  - *Cashier:* quick, error-free item entry; cash in the drawer must tally at the end of the shift.
  - *Customer:* fast checkout, clear display of each item and price, a receipt to support returns.
  - *Store / company:* every sale recorded correctly, payments authorised, books and stock kept up to date, happy customers.
  - *Salesperson:* commission credited for each sale.
  - *Store manager:* ability to override prices or resume sales and to investigate problems.
  - *Tax authority (GST):* correct tax collected on every sale.
  - *Payment authorisation service:* requests received in the agreed format and protocol.
- **Preconditions:** the Cashier has logged in and been authenticated.
- **Success guarantee:** the sale is stored with correct tax; accounting, inventory and commissions are updated; payment approvals are recorded; a receipt is produced.

**Main success scenario (basic flow):**

1. A customer comes to the checkout counter with items to buy.
2. The Cashier begins a new sale on the System.
3. The Cashier enters the identifier of an item.
4. The System records a line item and shows its description, price and the running total (price obtained from the pricing rules).
   *Steps 3–4 are repeated for each item until the Cashier signals the end of entry.*
5. The System shows the total including tax.
6. The Cashier informs the customer of the amount and requests payment.
7. The customer pays; the System handles the payment.
8. The System logs the finished sale and sends sale and payment details to the external Accounting and Inventory systems.
9. The System prints the receipt.
10. The customer leaves with the goods and the receipt.

**Extensions (alternative flows):**

- *a. Manager override at any step: System switches to manager mode; Manager performs the override (e.g., price change, resume suspended sale); System returns to cashier mode.
- *b. System crash at any step: Cashier restarts and logs in; System restores the last saved state of the sale.
- 3a. Unknown item identifier: System shows an error and rejects the entry.
- 3b. Several identical items: Cashier enters the identifier once together with the quantity.
- 3c. Customer wants an item removed: Cashier enters its identifier for removal; System deletes the line and updates the total (manager approval above a price limit).
- 3d. Customer abandons the purchase: Cashier cancels the sale.
- 4a. Customer disputes the displayed price: Cashier enters an override price; System shows the revised total.
- 5a. Customer claims a discount (staff, loyalty card): Cashier enters the customer ID; System applies the discount rules.
- 6a. Customer does not have enough cash: customer chooses another payment method or cancels.
- 7a. Cash payment: Cashier enters the amount tendered; System shows the change due and opens the drawer; Cashier stores the cash and returns the change; System records the payment.
- 7b. Card payment: customer provides card details; System requests approval from the external Payment Authorisation Service. 7b-2a. Approval refused: System reports it and the Cashier asks for another payment method. On approval the System records it and captures the customer's signature/PIN.
- 9a. Gift receipt requested: System prints a receipt without prices.

**Special requirements:** touch-screen UI on a large flat panel; text visible from 1 m; credit authorisation response within 30 s 90% of the time; robust recovery when external services fail; language internationalisation.

**Technology and data variations:** item identifier entered by bar-code scanner or keyboard; identifier may be UPC, EAN, JAN or SKU; credit account captured by card reader or keyboard; signature on paper receipt or digital capture.

**Frequency of occurrence:** could be nearly continuous.

**Open issues:** What are the tax-law variations? Explore remote-service recovery. What customisation is needed for different businesses? Must a cashier take the cash drawer when logging out?

**Use case diagram**

<pre>
                    +---------------------------------------------+
                    |               NextGen POS                   |
                    |                                             |
   O                |    ( Process Sale )------<<include>>--+     |
  /|\ Cashier ------+--->      ^                            v     |
  / \               |          | <<extend>>        ( Handle Payment ) ----+--> [Payment
                    |    ( Apply Discount )                 ^     |       |   Authorization
   O                |                                       |     |       |   Service]
  /|\ Customer -----+    ( Process Return ) --<<include>>---+     |       |   <<actor>>
  / \               |                                             |       +--> [Accounting
                    |    ( Manage Users )                         |           System]
   O                |    ( Cash In / Cash Out )                   |       +--> [Tax Calculator]
  /|\ Manager ------+--->( Start Up )                             |       +--> [Inventory
  / \               |                                             |           System]
   O                |                                             |
  /|\ System Admin -+--->( Manage Users )                         |
  / \               +---------------------------------------------+
</pre>

Primary actors (Cashier, Manager, System Administrator) are on the left; supporting actors (Payment Authorisation Service, Accounting, Inventory, Tax Calculator) are on the right; the system boundary box contains the use cases.
