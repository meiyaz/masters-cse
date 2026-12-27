@unit INTRODUCTION
@topic Introduction to OOAD; activities, workflows, disciplines | c1:Q1; c1:Q8 (B); a1:A-I Q1
**Object-oriented analysis (OOA)** finds and describes the **objects (concepts) in the problem domain**. In a library system, these are Book, Library, Patron.

**Object-oriented design (OOD)** defines **software objects** and how they **collaborate** to fulfil the requirements. A Book software object may have a `title` attribute and a `getChapter()` method.

**Implementation (OOP)** writes those designs in an object-oriented language (Java, C#, C++, Python).

Analysis emphasises "do the right thing" (what is needed); design emphasises "do the thing right" (a solution that meets the requirements).

**Key OOAD activities (Larman's dice game example).**

1. **Define use cases**: requirements as stories of use. "Play a Dice Game: the player rolls two dice; if the total is seven they win, otherwise they lose."
2. **Define a domain model**: a visual model of domain concepts (Player, Die, DiceGame) with attributes and associations. This is OOA.
3. **Assign object responsibilities and draw interaction diagrams**: e.g. a sequence diagram showing DiceGame sending `roll()` to each Die and asking `getFaceValue()`. This is OOD.
4. **Define design class diagrams**: the static view of software classes, with attributes and methods (`DiceGame.play()`, `Die.roll()`, `Die.getFaceValue()`).

**Workflows and disciplines (Unified Process).** A **discipline** is a set of activities and related artifacts in one subject area:

| Discipline | Concern |
|---|---|
| Business modelling | the domain model; understanding the business |
| Requirements | use cases, supplementary specification |
| Design | design model, architecture |
| Implementation | code |
| Test | verification |
| Deployment | delivering the system |
| Configuration and change management, project management, environment | supporting disciplines |

In iterative development, **all disciplines are performed in every iteration**, with emphasis shifting: requirements dominate early, implementation and test later.

**Why OOAD.** Models that mirror the domain (low representational gap) are easier to understand and change; objects encapsulate data and behaviour; responsibility assignment produces maintainable designs.

**Diagram.**

```dot
rankdir=LR; a[label="Use cases"];b[label="Domain model"];c[label="Interaction diagrams"];d[label="Design class diagrams"]; a->b->c->d;
```

**Exam tip.** Define OOA and OOD with an example, walk through the four activities using the dice game, and list the UP disciplines.

@topic Iterative development and the Unified Process | c1:Q2; c1:Q5 (A); c1:Q5 (B); a1:A-I Q2
**Waterfall versus iterative.** The waterfall model does all requirements, then all design, then coding and testing in sequence. It assumes requirements are known and stable, but in practice about 25% or more of requirements change, and problems are found late. **Iterative and incremental development** builds the system in a series of short, **time-boxed iterations** (typically 2–6 weeks). Each iteration includes requirements, design, implementation and testing, and ends with a **tested, integrated, executable** (partial) system. Feedback from each iteration guides the next.

**Benefits.** Early mitigation of high risks; early visible progress; early feedback and user engagement; managed complexity (small steps); learning within an iteration improves the next.

**Unified Process (UP).** A popular iterative process (the Rational Unified Process, RUP, is a refinement). Key practices:

- **Iterative and time-boxed**; do not extend the iteration, reduce its scope instead.
- **Use-case driven**: use cases drive requirements, design, testing.
- **Architecture-centric**: establish and validate the core architecture early.
- **Risk-driven**: tackle high-risk and high-value elements in early iterations.
- Continuously verify quality (test early, often and realistically); apply use cases and modelling (UML) as needed; manage requirements and change.

**UP phases.**

| Phase | Goal | Typical length |
|---|---|---|
| **Inception** | approximate vision, business case, scope, vague estimates; decide whether to continue | short (one or a few weeks) |
| **Elaboration** | refined vision; build and test the **core architecture** iteratively; resolve high risks; identify most requirements; realistic estimates | a few iterations |
| **Construction** | iterative implementation of the remaining, lower-risk elements; prepare for deployment | many iterations |
| **Transition** | beta tests, deployment, training | short |

Inception is not a requirements phase; elaboration is not a design phase; each phase contains iterations, each with all disciplines (shown in the UP "hump" chart).

**Agile UP.** Use a small set of artifacts, plan iteration by iteration, avoid big up-front design, model with sketches. **Misunderstandings to avoid**: "we do requirements in inception and design in elaboration" (that is waterfall).

**Diagrams.**

*UP phases and iterations*

```plot
fig.set_size_inches(6.4,2.2)
ph=[('Inception',0,1,'#bee3f8'),('Elaboration',1,3,'#c6f6d5'),('Construction',3,7,'#fefcbf'),('Transition',7,9,'#fed7d7')]
it=['I1','E1','E2','C1','C2','C3','C4','T1','T2']
for n,a,b,c in ph: ax.add_patch(plt.Rectangle((a,1.1),b-a,0.8,facecolor=c,edgecolor='#4a5568'));ax.text((a+b)/2,1.5,n,ha='center',va='center',fontsize=10)
for i,s in enumerate(it): ax.add_patch(plt.Rectangle((i+0.05,0.2),0.9,0.7,facecolor='white',edgecolor='#2b6cb0'));ax.text(i+0.5,0.55,s,ha='center',va='center',fontsize=9)
ax.text(4.5,-0.2,'Iterations: every discipline runs in every iteration, with changing effort',ha='center',fontsize=8.5)
ax.set_xlim(-0.1,9.1);ax.set_ylim(-0.4,2);ax.axis('off')
```

*Effort by discipline*

```plot
fig.set_size_inches(6,2.8)
x=np.linspace(0,4,200)
g=lambda m,s,h:h*np.exp(-((x-m)/s)**2)
for i,(n,y) in enumerate([('Requirements',g(1.0,0.6,0.9)+0.1),('Design',g(1.4,0.6,0.9)+0.1),('Implementation',g(2.5,0.7,0.95)+0.05),('Test',g(2.9,0.7,0.9)+0.1)]):
    ax.fill_between(x,3*(3-i),3*(3-i)+2*y,alpha=0.6);ax.text(-0.05,3*(3-i)+0.4,n,ha='right',fontsize=9)
for xx,n in [(0.5,'Inception'),(1.5,'Elaboration'),(2.5,'Construction'),(3.5,'Transition')]: ax.text(xx,12.3,n,ha='center',fontsize=9)
for xx in [1,2,3]: ax.axvline(xx,color='gray',lw=0.6,ls=':')
ax.set_xlim(0,4);ax.set_ylim(0,13);ax.set_xticks([]);ax.set_yticks([]);ax.spines['left'].set_visible(False);ax.set_xlabel('Time (phases) → height = effort')
```

**Exam tip.** Contrast waterfall and iterative development, list UP practices, and describe the four phases with their goals; draw the phases-disciplines chart.

@topic Introduction to UML; mapping disciplines to UML artifacts | c1:Q8 (A); a1:A-I Q2
**UML (Unified Modeling Language)** is a standard visual language (OMG) for specifying, constructing and documenting software systems. It is a notation, not a method.

**Three ways to use UML (Fowler).**

1. **UML as sketch**: informal, partial diagrams to explore ideas and communicate (Larman's agile modelling emphasis).
2. **UML as blueprint**: detailed diagrams for forward engineering (generating code) or reverse engineering (visualising code).
3. **UML as programming language**: complete executable models (model-driven architecture), still uncommon.

**Three perspectives.**

- **Conceptual**: diagrams describe things in the real world (domain model).
- **Specification (software)**: software abstractions or components, without commitment to implementation.
- **Implementation (software)**: software in a specific technology (e.g. Java classes).

The same class notation means different things in each perspective: "Sale" in the domain model is a real-world sale; "Sale" in a design class diagram is a software class.

**UML diagram types (UML 2).**

| Structural (static) | Behavioural (dynamic) |
|---|---|
| Class diagram | Use case diagram |
| Object diagram | Activity diagram |
| Component diagram | State machine diagram |
| Deployment diagram | Sequence diagram (interaction) |
| Package diagram | Communication diagram (interaction) |
| Composite structure diagram | Timing diagram, interaction overview diagram |
| Profile diagram | |

**Mapping UP disciplines to artifacts.**

| Discipline | Artifacts (UML and others) |
|---|---|
| Business modelling | **domain model** (UML class diagram, conceptual perspective) |
| Requirements | **use case model** (text, plus use case diagrams), **system sequence diagrams**, vision, supplementary specification, glossary, operation contracts |
| Design | **design model**: interaction diagrams (sequence, communication), **design class diagrams**, package diagrams; software architecture document; data model |
| Implementation | source code, deployment and component diagrams |
| Test, deployment | test cases, deployment diagrams |

**Diagram.**

```dot
rankdir=TB; u[label="UML diagrams"];s[label="Structural"];b[label="Behavioural"];i[label="Interaction"];
s1[label="Class · Object · Package\nComponent · Deployment",fillcolor="#ffffff"];b1[label="Use case · Activity\nState machine",fillcolor="#ffffff"];i1[label="Sequence · Communication\nTiming · Interaction overview",fillcolor="#ffffff"];
u->{s;b}; s->s1; b->b1; b->i; i->i1;
```

**Exam tip.** Define UML, list the three ways and the perspectives, give the diagram table, and map each discipline to its artifacts.

@topic Design patterns: goals of a good design | c1:Q6 (B); a1:A-I Q3
**Goals of a good object-oriented design.**

| Goal | Meaning |
|---|---|
| **Low coupling** | classes depend on few others, so a change in one affects few |
| **High cohesion** | each class has focused, related responsibilities |
| **Reusability** | classes can be used in other contexts |
| **Extensibility / flexibility** | new features can be added with little change to existing code (open-closed principle: open for extension, closed for modification) |
| **Maintainability and understandability** | design reflects the domain (low representational gap) and is easy to read |
| **Protected variations** | points of likely change are wrapped behind stable interfaces |
| **Information hiding / encapsulation** | internals are private; access through methods |

**Responsibility-driven design (RDD).** Think of objects as having **responsibilities** (contracts or obligations):

- **Doing** responsibilities: doing something itself (creating an object, calculating), initiating action in others, controlling and coordinating.
- **Knowing** responsibilities: knowing its private data, related objects, things it can derive or calculate.

Design is the assignment of responsibilities to classes, guided by patterns.

**What is a pattern?** A named, well-known **problem/solution pair** that can be applied in new contexts, with advice on how to apply it and discussion of its trade-offs. Patterns give a shared vocabulary ("use a Facade here").

**Pattern families.**

- **GRASP** (General Responsibility Assignment Software Patterns, Larman): nine basic principles for assigning responsibilities: Information Expert, Creator, Controller, Low Coupling, High Cohesion, Polymorphism, Pure Fabrication, Indirection, Protected Variations.
- **GoF (Gang of Four) patterns** (Gamma, Helm, Johnson, Vlissides, 1994): 23 patterns in three groups:
  - **Creational**: Singleton, Factory Method, Abstract Factory, Builder, Prototype.
  - **Structural**: Adapter, Facade, Composite, Decorator, Proxy, Bridge, Flyweight.
  - **Behavioural**: Observer, Strategy, State, Command, Template Method, Iterator, Visitor, Chain of Responsibility, Mediator, Memento, Interpreter.

**Exam tip.** List the design goals with meanings, explain RDD (doing and knowing), define a pattern, and name the GRASP and GoF groups.

@topic Introducing a case study and MVC architecture | c1:Q6 (A); a1:A-I Q3
**Case study: NextGen POS system** (Larman). A computerised **point-of-sale** application used in a store to record sales and handle payments. It includes hardware (computer, barcode scanner) and software, and interfaces to service applications: third-party tax calculator, inventory control, accounting, and payment authorisation services. It must be fault-tolerant (e.g. keep taking sales if remote services fail), support many client devices (thin web clients, touch screens, mobile), and allow different business rules per customer (a product line).

**Architectural layers in the case study.**

- **UI layer**: windows, web pages.
- **Application logic and domain objects layer**: software objects representing domain concepts (Sale, Payment) that fulfil requirements.
- **Technical services layer**: general-purpose objects for persistence, logging, external interfaces.

The book focuses on the domain layer, where OO design matters most.

**Model-View-Controller (MVC) architecture.**

| Part | Responsibility |
|---|---|
| **Model** | the domain/application data and logic (Sale, Register, ProductCatalog); knows nothing about the UI |
| **View** | presents the model to the user (windows, web pages); displays data and captures input |
| **Controller** | receives user input events from the view and calls the right operations on the model (handles system events) |

Flow: the user acts on the view → the controller interprets the action and calls the model → the model changes state → the view is updated (by pulling from the model or being notified).

**Model-View Separation principle.** Domain (model) objects **should not know about or directly call** UI (view) objects. Benefits: domain logic can be reused with different UIs, tested without a UI, and UI changes do not affect the model. When the model must inform the view of changes, use the **Observer (publish-subscribe)** pattern: views register as listeners with the model through an interface, so the model depends only on the interface, not on concrete UI classes.

**Diagram.**

*MVC*

```dot
rankdir=LR; u[label="User",shape=circle];c[label="Controller"];m[label="Model",fillcolor="#fefcbf",color="#b7791f"];v[label="View",fillcolor="#e6fffa",color="#2c7a7b"];
u->c[label="input"]; c->m[label="invokes"]; c->v[label="selects view"]; m->v[label="notify (Observer)",style=dashed]; v->m[label="query state"]; v->u[label="displays"];
```

**Exam tip.** Describe the NextGen POS case briefly, then define M, V and C with a flow diagram, and explain Model-View separation with Observer.

@unit INCEPTION
@topic Artifacts in inception | c1:Q9 (A); a1:A-I Q4
**Purpose of inception.** Establish a common vision and basic scope; decide whether the project is worth a serious investigation (in elaboration). It is short: "envision the product scope, vision and business case". Inception is **not** the place to define all requirements or a believable plan.

**Typical inception artifacts** (each started, not finished):

| Artifact | Content |
|---|---|
| **Vision and business case** | high-level goals, constraints, business case, executive summary |
| **Use-case model** | names of most use cases and actors; perhaps **10%** of use cases written in detail (the most important and risky) |
| **Supplementary specification** | architecturally significant non-functional requirements |
| **Glossary** | key domain terminology and data dictionary |
| **Risk list and risk management plan** | business, technical, resource and schedule risks and ideas to mitigate them |
| **Prototypes and proof-of-concepts** | to clarify vision and validate technical ideas |
| **Iteration plan** | what to do in the first elaboration iteration |
| **Phase plan and software development plan** | low-precision guess for elaboration length, tools, people, education |
| **Development case** | description of the UP steps and artifacts chosen for this project |

**Signs you do not understand inception.** It takes more than a few weeks; you try to define most requirements; you expect believable estimates; you define the architecture in detail; you never identify most use case names and actors.

**Inception in one sentence.** Do just enough investigation to decide whether to proceed, with a short requirements workshop and a few detailed use cases.

**Exam tip.** State the goal of inception, give the artifact table, and note that artifacts are only started, with about 10% of use cases detailed.

@topic Understanding requirements: the FURPS+ model | c1:Q3; c1:Q7 (A); a1:A-I Q4
**Requirements** are capabilities and conditions to which the system, and more broadly the project, must conform. In UP, requirements are found and refined iteratively (evolutionary requirements), not fixed up front.

**FURPS+ model (Grady, HP).**

| Category | Meaning | NextGen POS examples |
|---|---|---|
| **F**unctional | features, capabilities, security | record sales, handle payments, authorise users |
| **U**sability | human factors, help, documentation | text visible from one metre; avoid colours associated with colour blindness |
| **R**eliability | frequency of failure, recoverability, predictability | if the payment service fails, continue with local processing |
| **P**erformance | response times, throughput, accuracy, availability, resource usage | credit authorisation within 30 seconds 90% of the time |
| **S**upportability | adaptability, maintainability, internationalisation, configurability | support different tax rules via pluggable rules |

The **"+"** adds other factors:

- **Implementation**: resource limits, languages and tools, hardware.
- **Interface**: constraints from interfacing with external systems.
- **Operations**: system management in its operational setting.
- **Packaging**: e.g. a physical box, installation.
- **Legal**: licensing and laws.

**Functional versus non-functional.** F is functional (behavioural); URPS+ are mostly **non-functional** ("quality attributes" or "-ilities"), recorded in the **supplementary specification**. Many functional requirements are captured in use cases.

**Requirements artifacts in UP.** Use-case model, supplementary specification, glossary, vision, business rules (domain rules such as tax laws).

**Exam tip.** Expand FURPS+, give a table with definitions and examples for each letter and the "+" items, and say where each is recorded.

@topic Use case model: types and formats | c1:Q4; c1:Q9 (A); a1:A-I Q5
**Use case.** A collection of related success and failure **scenarios** that describe an **actor** using a system to achieve a **goal**. A **scenario** (use case instance) is one specific sequence of actions and interactions.

Example: **Process Sale**: "A customer arrives at a checkout with items to purchase. The cashier uses the POS system to record each purchased item. The system presents a running total and line-item details. The customer enters payment information, which the system validates and records. The system updates inventory. The customer receives a receipt and leaves with the items."

**Actors** are anything with behaviour: a person (role), computer system or organisation.

**Use case formats.**

| Format | Description | When |
|---|---|---|
| **Brief** | one-paragraph summary of the main success scenario | early requirements analysis, quick overview |
| **Casual** | informal paragraphs covering several scenarios, including alternatives | early analysis |
| **Fully dressed** | detailed structured template: all steps, variations, preconditions, guarantees | for the important use cases, in elaboration |

**Black-box use cases.** Describe system **responsibilities**, not internal workings: "The system records the sale", not "The system writes the sale to a database" or "generates an SQL INSERT".

**Essential style versus concrete style.** Write in **essential** style: express user **intentions** and system responsibilities, free of UI details. "Cashier identifies themselves; system authenticates" rather than "Cashier types ID and password into the dialog box and clicks OK". Concrete UI-specific use cases may be used later for UI design.

**Guidelines.** Write terse use cases; write black-box; take an actor and actor-goal perspective; start sentences with the subject ("Customer…", "System…").

**Use case model** = all written use cases (the main part) plus optional use case diagrams and the context of the system.

**Exam tip.** Define use case, scenario and actor, give the Process Sale brief example, compare the three formats in a table, and explain black-box and essential style with examples.

@topic Writing use cases: goals, scope, elements | c1:Q7 (B); c1:Q9 (A); a1:A-I Q5
**Finding use cases.**

1. Choose the **system boundary** (is it just the software, the hardware and software, or the whole business?).
2. Identify the **primary actors** (those whose goals are fulfilled by the system).
3. Identify the **goals** of each actor.
4. Define use cases that satisfy those goals (usually one use case per user goal), named starting with a verb ("Process Sale", "Handle Returns").

**Tests for useful use cases (at the level of elementary business processes).**

- **Boss test**: if your boss asks "what did you do all day?" and you say "logged in", the boss would not be happy, so "Log In" fails the test as a primary use case.
- **EBP (elementary business process) test**: a task done by one person in one place at one time, in response to a business event, which adds measurable business value and leaves data in a consistent state ("Approve Credit", "Process Sale").
- **Size test**: a use case is rarely a single step; fully dressed ones are typically 3–10 pages.

**Actors.**

- **Primary actor**: has user goals fulfilled through the system (Cashier).
- **Supporting actor**: provides a service to the system (payment authorisation service, tax calculator). Clarifies external interfaces.
- **Offstage actor**: has an interest in the behaviour but is not primary or supporting (the government tax agency). Ensures all interests are satisfied.

**Elements of a fully dressed use case (template sections).**

| Section | Content |
|---|---|
| Use case name | starts with a verb |
| Scope | the system under design |
| Level | user-goal or subfunction |
| Primary actor | calls on the system |
| **Stakeholders and interests** | who cares and what they want (Cashier wants accurate, fast entry; Customer wants proof of purchase; Company wants accurate records; Government wants taxes collected) |
| **Preconditions** | what must be true at the start (Cashier is identified and authenticated) |
| **Success guarantee (postconditions)** | what must be true on success (sale is saved, tax calculated, accounting and inventory updated, receipt generated) |
| **Main success scenario (basic flow)** | numbered steps of the typical, unconditional "happy path" |
| **Extensions (alternate flows)** | all other scenarios, branching from main steps (e.g. 3a. Invalid item ID…; *a. at any time, system fails…) |
| Special requirements | related non-functional requirements |
| Technology and data variations list | input/output variations (barcode scanner or keyboard) |
| Frequency of occurrence | how often it happens |
| Miscellaneous / open issues | anything unresolved |

**Exam tip.** Explain the boss, EBP and size tests with examples, define the three actor types, and list the fully dressed template sections with Process Sale examples.

@topic Use case diagrams; use cases in the UP context | c1:Q9 (A); c1:Q9 (B); a1:A-I Q5
**Use case diagram notation.**

- **System boundary**: a rectangle with the system name.
- **Use cases**: ovals inside the boundary, named with a verb phrase.
- **Actors**: stick figures (human) or boxes with «actor» (systems), outside the boundary; primary actors usually on the left, supporting actors on the right.
- **Associations**: lines between actors and the use cases they participate in.
- **Relationships**: `«include»` (one use case always includes another's behaviour), `«extend»` (optional extension at an extension point), and **generalisation** of actors or use cases (see Unit V).

**Example (NextGen POS).** Cashier → Process Sale, Handle Returns; Customer; System Administrator → Manage Users; Payment Authorization Service (supporting) ← Process Sale; Tax Calculator, Accounting System, HR System.

**Guidance.** Use case **text** is the important part; the diagram is just a context diagram or table of contents. Do not spend much time on diagrams or relationships.

**Use cases in the UP.**

- UP is **use-case driven**: use cases drive requirements, are the basis of design (use case realisations), testing (test cases from scenarios), user documentation, and iteration planning (iterations implement scenarios of use cases).
- **Use cases evolve across iterations**:

| Phase/iteration | Use case work |
|---|---|
| Inception | most names identified; about 10% written in detail |
| Elaboration iteration 1 | requirements workshop; about 30% detailed |
| Elaboration iterations 2–4 | 50% → 70% → about 80–90% detailed |
| Construction | remaining minor use cases written; changes as needed |

- Use cases are recorded in the **use-case model**; **system sequence diagrams** and **operation contracts** are derived from them in elaboration.
- Requirements workshops with stakeholders write and refine use cases iteratively.

**Diagram.**

*Use case diagram of NextGen POS*

```dot
rankdir=LR; node[fillcolor="#ffffff"];
ca[label="Cashier",shape=plaintext,style="",image=""];cu[label="Customer",shape=plaintext,style=""];mg[label="Manager",shape=plaintext,style=""];ad[label="System admin",shape=plaintext,style=""];
subgraph cluster_s{label="NextGen POS";style=rounded;node[shape=ellipse,fillcolor="#e8f4fd"];
ps[label="Process Sale"];hp[label="Handle Payment"];dc[label="Apply Discount"];pr[label="Process Return"];su[label="Start Up"];cio[label="Cash In / Out"];mu[label="Manage Users"]}
pay[label="Payment\nauthorisation service",shape=box];acc[label="Accounting",shape=box];inv[label="Inventory",shape=box];tax[label="Tax calculator",shape=box];
ca->ps[dir=none]; cu->ps[dir=none]; ca->pr[dir=none]; mg->su[dir=none]; ca->cio[dir=none]; ad->mu[dir=none];
ps->hp[label="«include»",style=dashed]; pr->hp[label="«include»",style=dashed]; dc->ps[label="«extend»",style=dashed];
hp->pay[dir=none]; ps->{acc;inv;tax}[dir=none];
```

**Exam tip.** Draw a POS use case diagram with boundary, actors, ovals and an include, then explain how use cases drive UP and evolve across iterations (with the percentages).

@topic Additional requirements and writing requirements for the case study | c1:Q9 (B)
**Other requirements artifacts** (beyond use cases):

1. **Supplementary specification**: requirements not captured in use cases, mainly the **URPS+** non-functional ones and system-wide functional ones. NextGen examples:
   - Logging and error handling: log all errors to persistent storage.
   - Pluggable rules: customise business rules at various points of scenarios.
   - Security: all usage requires user authentication.
   - Usability: text visible from 1 m on a 19-inch monitor; avoid colours associated with colour blindness; speed of entry is critical.
   - Reliability: if external services (payment, tax) fail, try local solutions to keep processing sales.
   - Performance: authorisation response within 30 s, 90% of the time.
   - Supportability: adaptability for different tax calculators; configurability.
   - Implementation constraints (e.g. Java technology), purchased components (tax calculator), interfaces (touch screen, barcode scanner, printer), domain rules, legal issues.
2. **Glossary (data dictionary)**: terms and definitions, with data attributes (format, validation rules). E.g. "Item ID: a code identifying an item, such as a UPC barcode".
3. **Vision**: the big picture: business case, problem statement, stakeholders and their goals, high-level features, system context.
4. **Business rules (domain rules)**: policies that apply across applications, such as "credit authorisation cases: card payments are subject to authorisation"; "discount rules for loyalty customers"; tax rules (who pays which tax at which rate).

**Fully dressed use case example: Process Sale (main success scenario, abbreviated).**

1. Customer arrives at the POS checkout with goods to purchase.
2. Cashier starts a new sale.
3. Cashier enters item identifier.
4. System records the sale line item and presents the item description, price and running total (price calculated from a set of price rules).
   - Cashier repeats steps 3–4 until done.
5. System presents the total with taxes calculated.
6. Cashier tells the customer the total and asks for payment.
7. Customer pays and System handles the payment.
8. System logs the completed sale and sends sale and payment information to the external accounting system (for accounting and commissions) and inventory system (to update inventory).
9. System presents the receipt.
10. Customer leaves with receipt and goods.

**Extensions (sample).**

- *a. At any time, the manager requests an override: the system enters manager-authorised mode…
- 3a. Invalid item ID: the system signals the error and rejects the entry.
- 3b. There are multiple items of the same category: the cashier can enter the item ID and quantity.
- 7a. Paying by cash: the cashier enters the cash amount tendered; the system shows the balance due and releases the cash drawer…
- 7b. Paying by credit: the system sends a payment authorisation request to the external service and receives approval…

**Exam tip.** List each supplementary artifact with NextGen examples, then write the Process Sale main scenario and a few extensions.

@unit ELABORATION
@topic System sequence diagrams | c2:Q1; c2:Q6 (A); a2:A-II Q1
**System sequence diagram (SSD).** A picture that shows, for **one particular scenario** of a use case, the **events that external actors generate**, their order, and **inter-system events**. The system is treated as a **black box** (`:System`); its internal objects are not shown.

**Why.** It identifies the **system events** (inputs) and hence the **system operations** the software must handle. These become the starting points for design (controllers) and for operation contracts.

**Notation.** Lifelines for the actor and `:System`; horizontal arrows for system events with parameters; dashed return arrows for important results; a **loop frame** for repetition.

**Process Sale SSD (main success scenario).**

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

**System operations**: `makeNewSale()`, `enterItem(itemID, quantity)`, `endSale()`, `makePayment(amount)`. Name system events at the level of **intent** ("enterItem", not "scan" or "keyPress"), so they stay valid if the UI changes.

**SSDs in UP.** Created in elaboration (sometimes inception) for the main scenarios of the use cases chosen for the iteration; part of the use-case model. Draw SSDs only for scenarios that need them, usually the main success scenario plus complex alternatives; inter-system SSDs also show interactions with external systems (e.g. the payment authorisation service).

**Operation contracts.** For complex system operations, a contract describes **detailed changes in the domain model objects** as a result of the operation. Sections: **operation** (name and parameters), **cross references** (use cases), **preconditions**, **postconditions**. Postconditions describe state changes in terms of:

- instance creation and deletion,
- attribute modification,
- associations formed and broken.

Example: **Contract CO2: enterItem(itemID: ItemID, quantity: integer)**

- Cross references: Process Sale.
- Preconditions: there is an underway sale.
- Postconditions:
  - a SalesLineItem instance *sli* was created (instance creation);
  - *sli* was associated with the current Sale (association formed);
  - *sli.quantity* became *quantity* (attribute modification);
  - *sli* was associated with a ProductDescription, based on the itemID match (association formed).

Postconditions are written in the past tense, describe state not actions, and use domain model vocabulary.

**Exam tip.** Define SSD, draw the Process Sale SSD with a loop frame, list the system operations, and write the enterItem contract.

@topic Domain model: concepts, associations, attributes | c2:Q5 (A); c2:Q5 (B); a2:A-II Q2
**Domain model.** A visual representation of **conceptual classes** (real-world objects) in a domain, drawn as a UML class diagram from the conceptual perspective with **no operations (methods)**. It shows conceptual classes, associations and attributes. It is a "visual dictionary" of the domain and inspires the names of software classes (lower representational gap).

**Finding conceptual classes.**

1. **Reuse or modify existing models** (published domain models and analysis patterns).
2. **Use a category list**:

| Category | NextGen POS examples |
|---|---|
| business transactions | Sale, Payment |
| transaction line items | SalesLineItem |
| product or service related to a transaction | Item |
| where is the transaction recorded? | Register, Ledger |
| roles of people or organisations | Cashier, Customer, Store, Manager |
| place of transaction | Store |
| noteworthy events | Sale, Payment |
| physical objects | Item, Register |
| descriptions of things | ProductDescription |
| catalogues | ProductCatalog |
| containers of things | Store |
| other collaborating systems | CreditAuthorizationService, AccountingSystem |
| records of finance, work, contracts | Receipt, Ledger |
| financial instruments | Cash, Check, LineOfCredit |
| schedules, manuals, documents | DailyPriceChangeList |

3. **Noun phrase identification**: find nouns in use case text (e.g. "Customer", "goods", "sale", "receipt") and consider each as a candidate. Watch for synonyms and ambiguity.

**Guidelines.**

- Use the vocabulary of the domain; exclude irrelevant or out-of-scope concepts.
- If X is not a number or text in the real world, it is probably a conceptual class, not an attribute (a destination airport is a class, not a string).
- **Description classes**: when items need a description independent of any instance (price, description of a product even when none are in stock), create a separate class: **ProductDescription** with description, price and itemID, described-by many Items. Avoids duplication and loss of information when instances are deleted.

**Associations.** A relationship between classes that indicates a meaningful connection worth remembering.

- Include associations for which knowledge of the relationship needs to be preserved for some duration ("**need-to-know**"), and those from the common associations list (A is a transaction related to B, A is a line item of B, A is contained in B, A is recorded in B…).
- Name with a verb phrase in UpperCamelCase ("Records-sale-of", "Contained-in"); optional reading direction arrow.
- **Multiplicity**: how many instances can be associated: `1`, `0..1`, `*` (zero or more), `1..*`, `1..40`. Example: Sale `1` - `1..*` SalesLineItem (Contained-in); Store `1` - `1..*` Register; ProductDescription `1` - `*` Item (Describes).
- Avoid too many associations; they are not data flows or foreign keys.

**Attributes.** A logical data value of an object.

- Include attributes that the requirements suggest need remembering: Sale.dateTime, SalesLineItem.quantity, ProductDescription.price.
- Attributes should be **simple data types** (Boolean, Date, Number, String, Time) or **data types** (value objects such as Address, Money, Quantity, Phone number, UPC). Use a separate data type class if the value has parts, operations, units, or other attributes.
- **No foreign keys**: relate classes with associations, not attributes (Cashier is associated with Register, not Register.cashierID).
- Show derived attributes with `/` (e.g. `/quantity`).

**Process Sale domain model summary.** Register Captures Sale; Sale Contained-in SalesLineItem; SalesLineItem Records-sale-of ProductDescription; ProductCatalog Contains ProductDescription; Sale Paid-by Payment; Store Houses Register; Customer and Cashier initiate/record; attributes: Sale(dateTime), SalesLineItem(quantity), ProductDescription(description, price, itemID), Payment(amount), Store(name, address).

**Diagram.**

*Partial domain model of the POS*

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

**Exam tip.** Define the domain model, give the category list and noun phrase methods, explain description classes with ProductDescription, and draw a small model with multiplicities and attributes (no methods, no foreign keys).

@topic Interaction diagrams | c2:Q6 (B); a2:A-II Q3
**Interaction diagrams** show how software objects interact by messages. Two kinds:

**1. Sequence diagrams.** Objects as lifelines across the top; messages as arrows down the page in **time order**.

- Lifeline box: `:Sale` (an instance), `s1:Sale` (named instance), `Sale` (class, for static methods).
- **Messages**: `msg(param)`; return values `subtotal = getSubtotal()`; **self-messages** to the same lifeline; **creation**: `create()` (or the «create» message) arrow to a new lifeline box; **destruction** with an X.
- **Execution specification (activation) bars** show when an object is active.
- **Frames** (combined fragments): `loop` (repetition with a guard), `alt` (mutually exclusive alternatives), `opt` (optional), `par` (parallel), `ref` (reference to another diagram), `sd` (diagram frame).
- **Synchronous** messages (filled arrowhead) versus **asynchronous** (open arrowhead); **found messages** (from an unknown sender, used to start).
- Polymorphism: show the call to an interface, then separate diagrams for each implementation.

**2. Communication diagrams.** Objects placed freely in a network; **links** between them; messages written along the links with **sequence numbers** showing order.

- Numbering: the first message is not numbered or is 1; nested messages use decimal numbering (1, 1.1, 1.2, 2…).
- Conditional messages: `1 [color = red]: calculate()`; mutually exclusive paths `1a`, `1b`.
- Iteration: `1 *[i = 1..n]: num = nextInt()`.
- Creation: `create` message with `«create»`.

**Example (makePayment).**

```dot
rankdir=LR; node[shape=box,fillcolor="#ffffff"]; r[label=":Register"];s[label=":Sale"];p[label=":Payment"];
r->s[label="1: makePayment(cashTendered)"]; s->p[label="1.1: create(cashTendered)"];
```

**Comparison.**

| Sequence diagrams | Communication diagrams |
|---|---|
| clearly show time order of messages | order shown only by numbers, harder to read |
| more UML notation options (frames) | fewer notation options |
| take horizontal space as objects are added | space-efficient; easy to add objects anywhere |
| good for documentation and tools | good for whiteboard sketching and showing links |

**Exam tip.** Draw the same scenario (e.g. makePayment or enterItem) in both notations, show a loop frame and nested numbering, and give the comparison table.

@topic GRASP patterns and use case realisations | c2:Q2; c2:Q8 (A); a2:A-II Q3; a2:A-II Q4
**Use case realisation.** How a use case is realised in the design model in terms of collaborating objects. Each **system operation** in the SSD becomes the starting message of an interaction diagram, sent to a **controller**; the operation contracts' postconditions show what the design must achieve.

**GRASP: nine responsibility assignment principles.**

| Pattern | Problem | Solution | NextGen example |
|---|---|---|---|
| **Information Expert** | what is a basic principle for assigning responsibilities? | give the responsibility to the class with the **information needed** to fulfil it | Sale knows its line items, so **Sale.getTotal()**; each SalesLineItem computes **getSubtotal()** from quantity and ProductDescription.price |
| **Creator** | who creates an instance of A? | B creates A if B **contains or aggregates** A, records A, closely uses A, or has the initialising data for A | **Sale creates SalesLineItem** (Sale contains line items) |
| **Controller** | what first object beyond the UI receives and coordinates a system operation? | an object representing the overall system/root object/device (**facade controller**, e.g. Register) or a use case scenario (**use case controller**, e.g. ProcessSaleHandler) | **Register** handles makeNewSale, enterItem, endSale, makePayment |
| **Low Coupling** | how to support low dependency and increased reuse? | assign responsibilities so coupling stays low | Sale creates Payment (not Register), so Register need not know Payment |
| **High Cohesion** | how to keep objects focused and manageable? | assign responsibilities so cohesion stays high | Register delegates payment creation to Sale rather than doing everything |
| **Polymorphism** | how to handle alternatives based on type? | assign responsibility for behaviour to the types for which it varies, using polymorphic operations | different tax calculator adapters with a common `getTaxes()` interface |
| **Pure Fabrication** | what object should have a responsibility when Expert violates cohesion or coupling? | invent a convenient class not in the domain | **PersistentStorage** for saving Sales |
| **Indirection** | how to avoid direct coupling? | introduce an intermediate object | TaxCalculatorAdapter between POS and external tax systems |
| **Protected Variations** | how to design so variations do not affect other elements? | identify points of predicted variation and wrap them with a **stable interface** | ITaxCalculatorAdapter; also a principle behind data encapsulation, interfaces and Law of Demeter |

**Controller guidelines.** A controller delegates work; it should not do much itself. **Bloated controllers** (one class handling too many events, doing work itself, with many attributes) violate cohesion; fix by adding use case controllers or delegating.

**Realising Process Sale (sketch).**

- `makeNewSale()`: Register (Controller) creates a Sale (Creator: Register records sales); Sale creates an empty collection for line items.
- `enterItem(id, qty)`: Register asks ProductCatalog for the ProductDescription (Expert: the catalog knows descriptions); Register sends `makeLineItem(desc, qty)` to Sale; Sale creates a SalesLineItem (Creator).
- `endSale()`: Sale.becomeComplete() sets isComplete = true (Expert).
- `getTotal()`: Sale sums subtotals of its line items, each asking its ProductDescription for the price (Expert, distributed).
- `makePayment(cash)`: Register sends to Sale; Sale creates Payment (Creator, Low Coupling); `getBalance()` = payment amount − total.

**Diagrams.**

*enterItem realisation*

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

*getTotal realisation*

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

**Exam tip.** Give the GRASP table with problem, solution and NextGen example, and draw at least the enterItem interaction showing Controller, Expert and Creator together.

@topic Design class diagrams in MVC layers; mapping design to code | c2:Q8 (B); a2:A-II Q4
**Design class diagrams (DCDs).** UML class diagrams from the **software perspective**: they show software classes with attributes (with types and visibility), **methods**, interfaces, and **associations with navigability** (arrows showing which class holds a reference to which), plus dependencies.

**Creating DCDs from interaction diagrams.**

1. Identify classes participating in the interaction diagrams.
2. Draw them with attributes taken from the domain model (with types).
3. Add **method names** from the messages each class receives (e.g. Sale receives `makeLineItem`, `getTotal`, `becomeComplete`, `makePayment`).
4. Add associations and **navigability** where one object sends messages to another (Register → Sale, Sale → SalesLineItem, SalesLineItem → ProductDescription).
5. Add dependency relationships (dashed arrows) for non-attribute visibility (parameters, local variables).

Conventions: omit create() constructors and simple get/set methods; show collection associations with multiplicity rather than as attributes; visibility marks `+` public, `-` private, `#` protected.

**DCDs in MVC/layered architecture.** Classes are placed in layers or packages:

- **UI / View layer**: ProcessSaleFrame (Swing/JavaFX/web pages).
- **Controller**: Register (facade controller) receiving system operations from the UI.
- **Domain / Model layer**: Sale, SalesLineItem, ProductCatalog, ProductDescription, Payment, Store.
- **Technical services**: persistence, logging.

The UI holds a reference to the controller (navigability UI → Register), never the other way round; the model notifies views via Observer when needed.

**Mapping designs to code.**

- **Class definitions from DCDs**: each class becomes a class with its attributes (fields), method signatures, and reference attributes for navigable associations.
- **Methods from interaction diagrams**: the sequence of messages in a diagram becomes the statements in a method.
- **Collections** for one-to-many associations (e.g. `List<SalesLineItem> lineItems`).
- **Exceptions and error handling** added as needed.
- **Order of implementation**: from **least-coupled to most-coupled** classes (e.g. Payment, ProductDescription first; then ProductCatalog, SalesLineItem; then Sale; then Register, Store), so each class can be compiled and unit-tested before those that depend on it.
- Test-driven development: write unit tests first.

**Example code (Java).**

```java
public class SalesLineItem {
    private int quantity;
    private ProductDescription description;

    public SalesLineItem(ProductDescription desc, int quantity) {
        this.description = desc;
        this.quantity = quantity;
    }
    public Money getSubtotal() {
        return description.getPrice().times(quantity);
    }
}

public class Sale {
    private List<SalesLineItem> lineItems = new ArrayList<>();
    private Date date = new Date();
    private boolean isComplete = false;
    private Payment payment;

    public void makeLineItem(ProductDescription desc, int quantity) {
        lineItems.add(new SalesLineItem(desc, quantity));
    }
    public Money getTotal() {
        Money total = new Money();
        for (SalesLineItem li : lineItems) total.add(li.getSubtotal());
        return total;
    }
    public void becomeComplete() { isComplete = true; }
    public void makePayment(Money cashTendered) {
        payment = new Payment(cashTendered);
    }
    public Money getBalance() {
        return payment.getAmount().minus(getTotal());
    }
}

public class Register {
    private ProductCatalog catalog;
    private Sale currentSale;

    public Register(ProductCatalog catalog) { this.catalog = catalog; }
    public void makeNewSale() { currentSale = new Sale(); }
    public void enterItem(ItemID id, int quantity) {
        ProductDescription desc = catalog.getProductDescription(id);
        currentSale.makeLineItem(desc, quantity);
    }
    public void endSale() { currentSale.becomeComplete(); }
    public void makePayment(Money cashTendered) {
        currentSale.makePayment(cashTendered);
    }
}
```

**Diagram.**

*Design class diagram*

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

**Exam tip.** Explain DCD elements (methods, navigability, visibility), show how methods come from messages, place classes in MVC layers, and give code for Sale and Register with the implementation order.

@unit DESIGN PATTERNS
@topic Pure Fabrication and Indirection | c2:Q9 (A); a2:A-II Q5
**Pure Fabrication.**

- **Problem**: which object should have a responsibility when solutions offered by Information Expert (and other patterns) would violate **High Cohesion** or **Low Coupling**?
- **Solution**: assign a highly cohesive set of responsibilities to an **artificial or convenience class** that does not represent a domain concept: something made up ("fabricated") to support high cohesion, low coupling and reuse.
- **Example**: saving Sale instances in a relational database. By Expert, Sale has the data, so Sale could save itself. But that would make Sale depend on database code (coupling), mix database tasks with sales logic (low cohesion), and the same database work would be duplicated in many classes (poor reuse). Solution: a **PersistentStorage** class (or a DAO, e.g. SaleDAO / repository) responsible for saving objects. Sale stays clean; PersistentStorage is cohesive and reusable.
- **Other examples**: TaxCalculatorAdapter, ServicesFactory, Iterator objects, Strategy objects. Most GoF patterns are pure fabrications.
- **Contraindication**: overuse leads to too many behaviour objects separated from the data they use (functions disguised as objects); use it only when there is a real cohesion or coupling problem.

**Indirection.**

- **Problem**: where to assign a responsibility to avoid direct coupling between two (or more) things? How to decouple objects so low coupling is supported and reuse potential remains higher?
- **Solution**: assign the responsibility to an **intermediate object** to mediate between other components or services, so they are not directly coupled.
- **Examples**:
  - **TaxCalculatorAdapter**: the POS system talks to adapter objects, which translate to the varying external tax calculator interfaces. The POS is not coupled to any particular tax product.
  - **PersistentStorage** is also an indirection between Sale and the database.
  - A **controller** is an indirection between the UI and the domain layer.
  - Observer listeners, Facade and Proxy objects.
- "Most problems in computer science can be solved by another level of indirection" (with the caveat that too much indirection adds complexity and can hurt performance).

**Relationship.** Pure Fabrication answers "what new class?" for cohesion/coupling reasons; Indirection answers "how to decouple?" by inserting an intermediary. They often apply together, and support **Protected Variations**.

**Diagrams.**

*Pure Fabrication*

```mermaid
classDiagram
  class PersistentStorage{
    <<pure fabrication>>
    +save(Object)
    +get(oid, Class) Object
  }
```

*Indirection*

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

**Exam tip.** For each, give problem, solution, the NextGen example (PersistentStorage, TaxCalculatorAdapter), benefits and contraindications.

@topic Singleton | c2:Q3; c2:Q7 (A); a2:A-II Q5
**Singleton (GoF creational pattern).**

- **Problem**: exactly **one instance** of a class is allowed (it is a "singleton"); objects need a **global and single point of access** to it.
- **Solution**: define a **static method** of the class that returns the singleton instance. Make the **constructor private** so no other code can create instances.
- **NextGen example**: there should be only one **ServicesFactory**, which creates adapters for external services; many objects throughout the system need access to it. `ServicesFactory.getInstance()` returns it. In UML, the class is marked with `1` in the top right corner, and `getInstance()` is underlined (static).

**Java code (lazy initialisation).**

```java
public class ServicesFactory {
    private static ServicesFactory instance;   // the single instance

    private ServicesFactory() { }               // private constructor

    public static synchronized ServicesFactory getInstance() {
        if (instance == null)
            instance = new ServicesFactory();   // created on first use
        return instance;
    }

    private ITaxCalculatorAdapter taxAdapter;
    public ITaxCalculatorAdapter getTaxCalculatorAdapter() { ... }
}

// use
ITaxCalculatorAdapter t = ServicesFactory.getInstance().getTaxCalculatorAdapter();
```

**Lazy versus eager initialisation.**

- **Lazy**: create the instance on the first `getInstance()` call (saves resources if never used); in multithreaded programs it must be **thread-safe** (`synchronized`, or double-checked locking with a `volatile` field).
- **Eager**: `private static final ServicesFactory instance = new ServicesFactory();` created when the class loads; simple and thread-safe.
- Another thread-safe idiom: the initialisation-on-demand holder class, or a single-element `enum` in Java.

**Why not make all methods static?** Instance methods allow subclassing and polymorphism (a subclass of the singleton can be used), remote access (RMI needs instances), and the class can later allow more than one instance with little change.

**Drawbacks.** It is a global state, which can hide dependencies and make **unit testing** harder; overuse leads to tight coupling. Dependency injection is often preferred in modern code.

**Diagram.**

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

**Exam tip.** Give problem and solution, draw the UML with `1` and underlined `getInstance()`, write the Java code, and discuss thread safety and drawbacks.

@topic Factory | c2:Q7 (B)
**Simple Factory (Concrete Factory).** A pure fabrication object responsible for creating other objects when creation is complex.

- **Problem**: who should be responsible for creating objects when there are special considerations, such as complex creation logic, a desire to separate creation responsibilities for better cohesion, choosing among implementations, and so on?
- **Solution**: create a **Pure Fabrication** object called a **Factory** that handles the creation.
- **NextGen example**: the POS must connect to different external services (tax calculator, accounting, inventory), each through an adapter. Which adapter class to use (e.g. TaxMasterAdapter or GoodAsGoldTaxProAdapter) depends on configuration. A **ServicesFactory** decides which class to instantiate by reading a system property and creating the object through reflection:

```java
public ITaxCalculatorAdapter getTaxCalculatorAdapter() {
    if (taxCalculatorAdapter == null) {
        String className = System.getProperty("taxcalculator.class.name");
        taxCalculatorAdapter =
            (ITaxCalculatorAdapter) Class.forName(className)
                                         .getDeclaredConstructor().newInstance();
    }
    return taxCalculatorAdapter;
}
```

- **Benefits**: separates the responsibility of complex creation into cohesive helper objects; hides potentially complex creation logic; allows performance strategies like caching and object recycling; supports **Protected Variations** (clients depend on interfaces, not concrete classes; new adapters can be added by configuration without changing client code).
- Factories are often accessed through a **Singleton**.

**Factory Method (GoF creational).**

- **Intent**: define an interface for creating an object, but **let subclasses decide which class to instantiate**.
- Structure: Creator declares `factoryMethod()` returning a Product (interface); ConcreteCreator overrides it to return a ConcreteProduct. Other Creator methods use the product through its interface.

```java
abstract class Dialog {
    abstract Button createButton();          // factory method
    void render() { Button b = createButton(); b.draw(); }
}
class WindowsDialog extends Dialog { Button createButton() { return new WindowsButton(); } }
class WebDialog     extends Dialog { Button createButton() { return new HtmlButton(); } }
```

**Abstract Factory (GoF)** creates **families of related objects** (e.g. a GUI toolkit factory producing Buttons and Windows of one look and feel) through one interface with a factory method per product.

**Diagram.**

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

**Exam tip.** State the problem and solution, give the ServicesFactory example with configuration-driven class choice, and distinguish Simple Factory, Factory Method and Abstract Factory.

@topic Facade | c2:Q4; c2:Q9 (B); a3:A-III Q1
**Facade (GoF structural pattern).**

- **Problem**: a common, unified interface to a disparate set of implementations or interfaces, such as within a **subsystem**, is required. There may be undesirable coupling to many things in the subsystem, or the implementation of the subsystem may change.
- **Solution**: define a **single point of contact** to the subsystem, a **facade object** that wraps the subsystem. It presents a single unified interface and is responsible for collaborating with the subsystem components.

**NextGen example: pluggable business rules.** Different stores want rules that can invalidate actions in a sale (e.g. "if a sale is paid with a gift certificate, only one item may be bought"; "no cash change for gift certificates"). The rule engine subsystem may be implemented in several ways (a rules engine product, Strategy objects, scripting). Define **POSRuleEngineFacade** (often a Singleton) with methods such as `isInvalid(SalesLineItem sli, Sale s)` and `isInvalid(Payment p, Sale s)`.

```java
public class Sale {
    public void makeLineItem(ProductDescription desc, int quantity) {
        SalesLineItem sli = new SalesLineItem(desc, quantity);
        if (POSRuleEngineFacade.getInstance().isInvalid(sli, this))
            return;                    // rule rejected it
        lineItems.add(sli);
    }
}
```

The domain objects depend only on the facade; the rules subsystem behind it can be changed freely.

**Benefits.**

- Hides subsystem complexity and reduces the number of objects clients deal with.
- **Low coupling** between clients and subsystem internals; supports **Protected Variations** (changes inside the subsystem do not affect clients).
- Provides a convenient layer entry point (common for layered architectures, where each layer is accessed through a facade).
- Does not prevent advanced clients from using subsystem classes directly if needed.

**Facade versus Adapter.** A facade **simplifies** a whole subsystem behind a new interface; an adapter **converts** one existing interface into another that clients expect.

**Diagram.**

```dot
rankdir=LR; s[label=":Sale"];f[label="POSRuleEngineFacade\nisInvalid(lineItem)",fillcolor="#fefcbf",color="#b7791f"];
subgraph cluster_h{label="Hidden subsystem";style="rounded,dashed"; rr[label="RuleRepository"];r1[label="Rule1"];r2[label="Rule2"]}
s->f; f->{rr;r1;r2};
```

**Exam tip.** Give problem and solution, draw clients → facade → subsystem classes, use the POSRuleEngineFacade example with code, and compare with Adapter.

@topic Publish-Subscribe (Observer) | c2:Q9 (B); a3:A-III Q1
**Observer / Publish-Subscribe / Delegation Event Model (GoF behavioural pattern).**

- **Problem**: different kinds of **subscriber (listener) objects** are interested in the state changes or events of a **publisher** object, and want to react in their own unique way when the publisher generates an event. Moreover, the publisher wants to maintain **low coupling** to the subscribers.
- **Solution**: define a **subscriber or listener interface**. Subscribers implement this interface. The publisher can **dynamically register** subscribers who are interested in an event and **notify** them when an event occurs.

**NextGen example.** A GUI window (SaleFrame) must refresh its display of the sale total whenever the total changes. By Model-View Separation, Sale must not know about SaleFrame directly.

```java
public interface PropertyListener {
    void onPropertyEvent(Object source, String name, Object value);
}

public class Sale {
    private List<PropertyListener> listeners = new ArrayList<>();
    private Money total;

    public void addPropertyListener(PropertyListener lis) { listeners.add(lis); }

    private void publishPropertyEvent(String name, Object value) {
        for (PropertyListener pl : listeners)
            pl.onPropertyEvent(this, name, value);
    }
    public void setTotal(Money newTotal) {
        total = newTotal;
        publishPropertyEvent("sale.total", total);
    }
}

public class SaleFrame1 extends JFrame implements PropertyListener {
    public void initialize(Sale sale) { sale.addPropertyListener(this); }
    public void onPropertyEvent(Object source, String name, Object value) {
        if (name.equals("sale.total")) saleTextField.setText(value.toString());
    }
}
```

**Steps.**

1. Define an interface (PropertyListener) with the handler operation.
2. The subscriber (SaleFrame1) implements it.
3. The subscriber registers itself with the publisher (`sale.addPropertyListener(this)`) when initialised.
4. When the publisher's state changes, it loops over its listeners and calls the handler.

**Benefits.** Publisher is coupled only to the interface, not to concrete subscribers (Protected Variations, Low Coupling); subscribers can be added or removed at run time; supports Model-View Separation; one event can reach many subscribers.

**Uses.** GUI event handling (Java Swing listeners, JavaScript event listeners), MVC frameworks, messaging systems (topic-based publish-subscribe with message brokers), reactive programming.

**Cautions.** Unexpected update cascades; memory leaks when subscribers forget to unregister; notification order not guaranteed.

**Diagram.**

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

**Exam tip.** Give problem and solution, draw the class diagram (Publisher with add/notify, Listener interface, concrete subscribers), write the Sale/SaleFrame code, and list benefits.

@unit UML DIAGRAMS
@topic State-chart and activity diagrams | a3:A-III Q2
**State machine (state-chart) diagrams.** Show the **lifecycle** of an object: its states and the **transitions** caused by events.

**Notation.**

- **State**: rounded rectangle (e.g. Idle, Active). Initial pseudo-state: filled circle; final state: bullseye.
- **Transition**: arrow labelled **event [guard] / action**. The transition fires when the event occurs and the guard condition is true; the action executes during the transition.
- States can have internal activities: `entry / action`, `do / activity`, `exit / action`.
- **Nested (composite) states**: substates inherit the transitions of their superstate; **history** pseudo-state (H) returns to the last active substate.
- Concurrent regions (orthogonal states) separated by dashed lines.

**Example: telephone.**

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Idle
  Idle --> Active : off hook / play dial tone
  Active --> Idle : on hook
  state Active {
    direction LR
    [*] --> PlayingDialTone
    PlayingDialTone --> Dialing : digit
    Dialing --> Connecting : digit [complete]
    Connecting --> Talking : connected
  }
```

**Example: Sale.** `[*] → WaitingForSale --makeNewSale--> EnteringItems --enterItem--> EnteringItems (self) --endSale--> WaitingForPayment --makePayment [amount ≥ total]--> [*]`.

**When to use.** For **state-dependent objects** that react differently to events depending on their state (a device, a use case's legal order of system events, a protocol, an order's lifecycle, a UI page flow). Not needed for objects whose behaviour does not depend on state.

**Activity diagrams.** Show **sequential and parallel activities** in a process (business workflow, data flow, an algorithm, a use case's steps).

**Notation.**

- **Action**: rounded rectangle. Initial node (filled circle); **activity final** node (bullseye) ends the whole activity; **flow final** (circle with X) ends one flow.
- **Control flow**: arrows.
- **Decision** node (diamond with guarded outgoing flows `[x > 0]`) and **merge** node (diamond that joins alternatives).
- **Fork** (bar splitting into parallel flows) and **join** (bar that waits for all incoming flows).
- **Swimlanes (partitions)** show who performs each action (Customer, Cashier, System).
- **Object nodes** (rectangles) show data/objects flowing between actions; signals (send and accept), time events (hourglass), and the "rake" symbol for a sub-activity.

**Example: Process Order.** Receive order → fork → [Fill order → Ship order] ∥ [Send invoice → Receive payment] → join → Close order; with a decision [priority] for overnight versus regular delivery.

**Statechart versus activity diagram.** A state machine follows **one object's states** over events; an activity diagram follows **a process's actions** and flows, possibly across many objects.

**Diagrams.**

*State chart of an order*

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

*Activity diagram: order processing*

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

**Exam tip.** Draw one example of each with the key notation (event [guard]/action; decision, fork/join, swimlanes), and explain when to use each.

@topic Component, deployment and object diagrams | a3:A-III Q3
**Component diagrams.** Show the **modular, replaceable parts** of a system and their dependencies through interfaces.

- **Component**: a rectangle with the «component» keyword or the component icon; it encapsulates its contents and is replaceable within its environment (e.g. a payment service, a web module, a library).
- **Provided interface**: a "lollipop" (ball) showing services the component offers.
- **Required interface**: a "socket" (half circle) showing services it needs.
- Ball-and-socket connectors join a required interface to a matching provided interface.
- **Ports** (small squares on the boundary) group interfaces; components can contain subcomponents.
- Example: `OrderService` provides `IOrder`, requires `IPayment` and `IInventory`; `PaymentGateway` provides `IPayment`.

Use: show the high-level structure of large systems, service-oriented and plug-in architectures, and reuse of components.

**Deployment diagrams.** Show the **physical deployment** of software artifacts onto hardware and execution environments.

- **Node**: a 3D box; two kinds:
  - **Device node**: physical computing resource (a server, PC, phone, POS terminal).
  - **Execution environment node (EEN)**: software environment running inside a device (an operating system, JVM, web server, database engine, application server, container).
- **Artifact**: a physical file (jar, war, exe, script, database schema) with the «artifact» keyword, deployed on a node.
- **Communication path**: line between nodes, labelled with the protocol (`«HTTP»`, `«JDBC»`, `«TCP/IP»`).
- Example: `POS Terminal (device) – «HTTP» – Web Server (Apache) → pos.war on Tomcat (EEN) – «JDBC» – DB Server (PostgreSQL)`.

Use: planning infrastructure, distribution, scalability and security; showing cloud and container deployment.

**Object diagrams.** Show a **snapshot of instances** (objects) and their links at a point in time.

- Object notation: `name : Class` underlined (e.g. `s1 : Sale`), with attribute **values** (`dateTime = 2026-03-01 10:00`).
- Links (instances of associations) between objects.
- Example: `s1 : Sale` linked to `li1 : SalesLineItem (quantity = 2)` and `li2 : SalesLineItem (quantity = 1)`, each linked to a `ProductDescription` object.

Use: illustrating complex class diagrams with a concrete example, checking that a class diagram allows the intended structures, and test-case data.

**Diagrams.**

*Component diagram*

```dot
rankdir=LR; node[shape=component,fillcolor="#e8f4fd"]; c[label="POS Client"];s[label="Sales Service"];p[label="Persistence"];
c->s[label="IPayment",arrowhead=odot]; s->p[label="IPersistence",arrowhead=odot];
```

*Deployment diagram*

```dot
rankdir=LR; node[shape=box3d,fillcolor="#edf2f7",color="#4a5568"];
t[label="«device» POS Terminal\n«exec env» JVM\nPOSClient.jar"];a[label="«device» App Server\n«exec env» Tomcat\npos.war"];d[label="«device» DB Server\n«DBMS» MySQL\nschema.sql"];
t->a[label="HTTP",dir=none]; a->d[label="JDBC",dir=none];
```

*Object diagram*

```dot
rankdir=LR; node[shape=record,fillcolor="#ffffff"];
s[label="{s1 : Sale|time = 10:05}"];l[label="{li1 : SalesLineItem|quantity = 2}"];p[label="{pd7 : ProductDescription|price = 40}"];
s->l[dir=none]; l->p[dir=none];
```

**Exam tip.** For each diagram, give the purpose, key notation and a small example, especially provided/required interfaces and device versus execution environment nodes.

@topic Use case relationships and generalisation | a3:A-III Q4
**Include relationship («include»).** A base use case **always** includes the behaviour of another use case at a specified point. Used to factor out **common, repeated** behaviour shared by several use cases (to avoid duplication), or to break a very long use case into parts.

- Example: "Process Sale", "Process Rental" and "Pay Bill" all **include** "Handle Credit Payment". In text: "Customer pays by credit: **include** Handle Credit Payment."
- Notation: dashed arrow from the **base** to the **included** use case, labelled «include».
- The included use case is often a **subfunction** level use case, not usually used alone.

**Extend relationship («extend»).** An extending use case adds **optional or conditional** behaviour to a base use case at a named **extension point**, without the base use case referring to (or knowing about) the extension.

- Use when the base use case **cannot be modified** (e.g. it is frozen or from a third party), or to show optional features.
- Example: "Handle Gift Certificate Payment" **extends** "Process Sale" at extension point "Payment" under the condition [customer pays with a gift certificate].
- Notation: dashed arrow from the **extending** use case to the **base**, labelled «extend», with an extension point and condition in a note.
- Larman's advice: in most cases, simply write the alternative as an **extension** in the base use case text; use the «extend» relationship only when the base cannot be changed.

**Generalisation.**

- **Use case generalisation**: a child use case inherits the behaviour and meaning of a parent and may add or override behaviour (e.g. "Pay by Card" and "Pay by Cash" specialise "Pay"). Solid line with a hollow triangle toward the parent.
- **Actor generalisation**: a child actor inherits the parent's use cases (e.g. Manager is a specialised Cashier and can do everything a Cashier can plus "Override Price").

**Comparison.**

| | Include | Extend | Generalisation |
|---|---|---|---|
| Behaviour | mandatory (always) | optional/conditional | specialisation |
| Arrow direction | base → included | extending → base | child → parent |
| Base aware of other? | yes | no | child knows parent |
| Purpose | reuse common steps | add optional behaviour without changing base | variants of a use case or actor |

**Guideline.** The **text** of use cases matters more than relationships; avoid "functional decomposition" with deep chains of includes, which loses user goals.

**Diagram.**

```dot
rankdir=LR; node[shape=ellipse];
ps[label="Process Sale"];hc[label="Handle Credit Payment"];gc[label="Handle Gift Certificate"];mp[label="Make Payment"];pc[label="Pay by Card"];
ps->hc[label="«include»",style=dashed]; gc->ps[label="«extend»",style=dashed]; pc->mp[arrowhead=onormal,label="generalisation"];
```

**Exam tip.** Define each relationship with a POS example, draw the arrow directions correctly, and give the comparison table.

@topic Domain model refinements, architecture, packaging | a3:A-III Q5
**Domain model refinements (later elaboration iterations).**

**1. Generalisation-specialisation (superclasses and subclasses).** Identify a superclass and subclasses when concepts share common attributes and associations. Example: `Payment` with subclasses `CashPayment`, `CreditPayment`, `CheckPayment`.

Tests for valid subclasses:

- **100% rule**: 100% of the superclass definition (all attributes and associations) must apply to the subclass.
- **Is-a rule**: all members of the subclass set must be members of the superclass set ("a CreditPayment is a Payment").

Create a subclass when it has additional attributes or associations of interest, is operated on or reacted to differently, or represents a different thing that behaves differently. Create a superclass when potential subclasses represent variations of a concept and share common attributes and associations. Abstract classes are shown in italics; use a superclass if every member must be a member of a subclass.

**2. Association classes.** When an attribute belongs to the **association** rather than either class, model it as an association class. Example: a Store authorises payments with many AuthorizationServices; each pair has a `merchantID`; so create the association class `ServiceContract` with `merchantID` attached to the Store–AuthorizationService association. Typical when the association is many-to-many and has its own data or lifetime.

**3. Composition and aggregation.**

- **Composition** (filled diamond on the whole's side): strong whole-part relationship; the part belongs to only one whole at a time, the whole creates and destroys its parts, parts' lifetimes are bound to the whole. Example: Sale ◆- SalesLineItem; Hand ◆- Finger.
- **Aggregation** (hollow diamond): a vague, weak whole-part relationship; Larman advises not to use it.
- Benefits of showing composition: clarifies creation (Creator pattern), deletion and copying operations.

**4. Other refinements.** Derived elements (`/total`), qualified associations (ProductCatalog with itemID qualifier gives at most one ProductDescription), reflexive associations, ordered elements `{ordered}`, roles and multiplicities, time intervals and product prices.

**Logical architecture and layers.** A **logical architecture** is the large-scale organisation of software classes into packages, subsystems and **layers**.

- **Layers**: coarse groupings of classes, packages or subsystems with a cohesive responsibility. Typical layers: **UI (presentation)**, **Application** (workflow, controllers, session state), **Domain** (business objects and rules), **Technical services** (persistence, security, logging), **Foundation** (low-level utilities, data structures).
- **Strict layering**: a layer calls only the layer directly below; **relaxed layering**: a layer may call any lower layer (common).
- Benefits: separation of concerns, reuse of lower layers, replacement of implementations (e.g. a new UI), development by separate teams, lower coupling.
- Guidelines: Model-View Separation (domain objects do not know UI objects); the UI layer should not contain application logic; upward communication uses Observer.

**Packaging (UML package diagrams).** A **package** groups related elements (folder notation); **dependencies** between packages are dashed arrows.

Package design guidelines:

- Package by **functionally cohesive** vertical and horizontal slices (classes that change together and are used together).
- Put a family of interfaces in a separate package (e.g. interfaces for adapters).
- Package by **work and by clusters of unstable classes**; most responsible (depended-on) packages should be the most **stable**.
- Factor out **independent types** into separate packages.
- Use factories to reduce dependency on concrete packages.
- **No cycles in packages**: if packages depend on each other in a cycle, they must be released together; break cycles by factoring out the classes in the cycle into a new package or by applying the dependency inversion principle (introduce interfaces).

**Diagram.**

*Layers as packages*

```dot
rankdir=TB; node[shape=tab,fillcolor="#e8f4fd"]; u[label="UI"];a[label="Application (controllers)"];d[label="Domain (Sale, Payment)"];t[label="Technical services"];f[label="Foundation"];
u->a->d->t->f[style=dashed];
```

**Exam tip.** Explain the 100% and is-a rules with the Payment hierarchy, give the ServiceContract association class example, distinguish composition from aggregation, then describe layers and the package guidelines with "no cycles".
