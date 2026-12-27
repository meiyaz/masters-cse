@@ 1 2 | What is the waterfall model? State one drawback.
The **waterfall model** does requirements, design, implementation, testing and maintenance **in strict sequence**, each finished before the next. Drawback: requirement changes found late are very costly to handle.

@@ 1 2 | What is timeboxing in iterative development?
**Timeboxing** fixes the **length of each iteration** (typically 2–6 weeks). If work cannot be finished, scope is reduced rather than the date being moved.

@@ 1 2 | What is the Model-View-Controller (MVC) pattern?
**MVC** separates an application into the **Model** (data and business logic), **View** (user interface) and **Controller** (handles input and updates model and view), so each can change independently.

@@ 2 2 | What is the Inception phase?
**Inception** is the first, short UP phase: establish a **common vision and scope**, the business case, key use cases (about 10% in detail), main risks and a rough estimate - and decide whether the project is worth studying further.

@@ 2 2 | What is an actor? Name its types.
An **actor** is anything with behaviour that interacts with the system - a person, system or device. Types: **primary actor** (goal fulfilled by the system), **supporting actor** (provides a service), **offstage actor** (has an interest, e.g. tax agency).

@@ 2 2 | What are the use case formats?
1. **Brief** - one-paragraph summary of the main success scenario.
2. **Casual** - several informal paragraphs covering various scenarios.
3. **Fully dressed** - all steps and variations in detail with preconditions, postconditions, extensions and special requirements.

@@ 3 2 | What is a domain model?
A **domain model** is a visual representation of **conceptual classes** (real-world objects) in a domain, with their **associations and attributes**, drawn as a UML class diagram without operations.

@@ 3 2 | What is the Controller pattern in GRASP?
**Controller** assigns the responsibility for handling a **system event** (from the UI) to a non-UI class that represents the whole system (façade controller) or a use case scenario (session controller).

@@ 3 2 | What is a design class diagram (DCD)?
A **DCD** shows **software classes** with their attributes, **methods**, types, visibility and navigable associations and dependencies - the specification used for coding, unlike the conceptual domain model.

@@ 4 2 | What is a design pattern?
A **design pattern** is a **named, reusable solution to a common design problem in a context**, with its trade-offs. Example: Singleton, Factory, Facade (Gang of Four patterns).

@@ 4 2 | What is the Publish-Subscribe (Observer) pattern?
**Observer** defines a **one-to-many dependency**: when the subject (publisher) changes state, all registered observers (subscribers) are notified automatically, keeping them loosely coupled.

@@ 4 2 | What is the Factory pattern?
A **Factory** is an object responsible for **creating other objects** when creation logic is complex, hiding which concrete class is made and keeping the client code independent of it.

@@ 5 2 | What is an activity diagram?
An **activity diagram** shows the **flow of actions** in a business process or operation, with start and end nodes, actions, decisions, merges, fork and join bars (parallel flow) and swimlanes for who does what.

@@ 5 2 | What is a state chart diagram?
A **state chart (state machine) diagram** shows the **states of an object** during its life and the **transitions** between them, triggered by events and guarded by conditions. Example: a Sale is Open → Paid → Closed.

@@ 5 2 | What is a deployment diagram?
A **deployment diagram** shows the **physical nodes** (servers, devices, execution environments) and the **artifacts** deployed on them, with the communication paths between nodes.

@@ 5 2 | What is a component diagram?
A **component diagram** shows the system's **modular parts (components)** and their **provided and required interfaces** and dependencies, e.g. a Payment component providing IPayment.

@@ 5 2 | Differentiate include and extend relationships.
- **Include:** a base use case **always** uses the included one (common behaviour, e.g. Login).
- **Extend:** an extending use case adds behaviour to the base **only under some condition** at an extension point (e.g. Apply Discount).

@@ 4 6 | Explain the Adapter pattern with an example.
**Problem:** a class needs to use another class or external service whose **interface is incompatible**, or several similar services have different interfaces.

**Solution:** create an **Adapter** that converts the original interface into the one the client expects.

```mermaid
classDiagram
  direction LR
  class Register
  class ITaxCalculatorAdapter{<<interface>> +getTaxes(Sale)}
  class TaxMasterAdapter{+getTaxes(Sale)}
  class GoodAsGoldTaxProAdapter{+getTaxes(Sale)}
  Register --> ITaxCalculatorAdapter
  ITaxCalculatorAdapter <|.. TaxMasterAdapter
  ITaxCalculatorAdapter <|.. GoodAsGoldTaxProAdapter
  TaxMasterAdapter --> TaxMaster
  GoodAsGoldTaxProAdapter --> GoodAsGoldTaxPro
```

**Example (NextGen POS):** the POS must work with different tax calculators. Each adapter implements getTaxes(sale) and calls its external system's own API.

```java
interface ITaxCalculatorAdapter { List<TaxLine> getTaxes(Sale s); }
class TaxMasterAdapter implements ITaxCalculatorAdapter {
  public List<TaxLine> getTaxes(Sale s) { /* call TaxMaster API, convert result */ }
}
```

**Benefits:** Protected Variations - the system is protected from changes in external services; supports Low Coupling and Polymorphism. Adapters are usually created by a **Factory**.

@@ 5 12 | Explain UML state chart and activity diagrams with a suitable example for each.
**1. State chart diagram:**

Shows the life cycle of one object - its states, events, transitions, guard conditions and actions.

**Elements:** initial state (●), state (rounded box), transition arrow labelled *event [guard] / action*, final state (◉), composite (nested) states.

**Example - telephone line:**

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Idle
  Idle --> Active : off hook
  Active --> Idle : on hook
  state Active {
    direction LR
    [*] --> DialTone
    DialTone --> Dialing : digit
    Dialing --> Talking : complete
  }
```

**Example - Sale object:** ● → Open --addItem--> Open --endSale--> Awaiting payment --makePayment [amount ≥ total]--> Paid → ◉.

**Use:** for event-driven objects (devices, orders, UI screens, protocols).

**2. Activity diagram:**

Shows the sequence and parallelism of actions in a process.

**Elements:** start (●), action, decision ◇ with guards, merge, **fork and join** bars for parallel actions, end (◉), object flows, **swimlanes** (partitions) for responsibility.

**Example - order processing:**

```mermaid
flowchart TB
  subgraph Customer
    A([Start]) --> B[Place order]
    K[Receive goods] --> Z([End])
  end
  subgraph Sales
    C{In stock?}
    D[Send invoice]
    G[Close order]
    N[Notify customer]
  end
  subgraph Warehouse
    E[Pack and ship]
  end
  B --> C
  C -- no --> N
  C -- yes --> D
  C -- yes --> E
  D --> G
  E --> G
  G --> K
```

**3. Comparison:**

| State chart | Activity diagram |
|---|---|
| behaviour of one object | flow of a process across objects |
| driven by events | driven by completion of actions |
| shows states | shows actions and decisions |
| no swimlanes | swimlanes show responsibility |

**When to use:** state charts for reactive objects, activity diagrams for business processes, use case flows and algorithms.

@@ 5 12 | Explain UML component, deployment and package diagrams with examples.
**1. Package diagram:**

- Groups model elements (classes, use cases) into **packages** shown as folders, with **dependencies** between them.
- Used for logical architecture layers.

```dot
rankdir=LR; node[shape=tab,fillcolor="#e8f4fd"]; u[label="UI"];d[label="Domain\nSales · Payments · Products"];t[label="Technical services\nPersistence · Logging"]; u->d->t[style=dashed];
```

**2. Component diagram:**

- A **component** is a replaceable, modular part with **provided interfaces** (lollipop ○—) and **required interfaces** (socket —( ).
- Shows how components are wired.

```dot
rankdir=LR; node[shape=component,fillcolor="#e8f4fd"]; w[label="Web UI"];c[label="Cart Service"];p[label="Payment"];d[label="Database"];
w->c[label="ICart",arrowhead=odot]; c->p[label="IPayment",arrowhead=odot]; c->d[label="IDB",arrowhead=odot];
```

**3. Deployment diagram:**

- Shows **nodes** - device nodes (hardware) and execution environment nodes (OS, JVM, web server) - with **artifacts** (jar, war, exe) deployed on them and communication paths (protocols).

```dot
rankdir=LR; node[shape=box3d,fillcolor="#edf2f7",color="#4a5568"];
c[label="«device» Client PC\n«browser» Chrome"];a[label="«device» App Server\n«exec env» Tomcat\nartifact: pos.war"];d[label="«device» DB Server\n«DBMS» MySQL\nartifact: posdb"];
c->a[label="HTTPS",dir=none]; a->d[label="JDBC",dir=none];
```

**4. Comparison:**

| Diagram | Shows | View |
|---|---|---|
| Package | logical grouping and layering | logical / design |
| Component | modules and interfaces | implementation |
| Deployment | hardware, runtime and artifacts | physical / deployment |

**Use in UP:** packages for the logical architecture in elaboration; components and deployment for the implementation and deployment views of the architecture (4+1 view).
