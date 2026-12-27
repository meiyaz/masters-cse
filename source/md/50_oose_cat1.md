<div class="pb"></div>

# 5. Object-Oriented Software Engineering (45125C01)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 09-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: OOAD, UP, UML, MVC · CO2: requirements & use cases</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define OOAD. List its typical activities. <span class="m">2 Marks</span>

**OOAD:** OO analysis finds the objects in the problem domain; OO design defines software objects and how they collaborate.
**Activities:** define use cases → domain model → interaction diagrams → design class diagrams.

### Q2. List the phases of the Unified Process (UP). <span class="m">2 Marks</span>

1. **Inception** - vision, business case, scope.
2. **Elaboration** - core architecture, high risks, most requirements.
3. **Construction** - build the remaining features.
4. **Transition** - beta test and deploy.

### Q3. Expand FURPS+. Name the categories it covers. <span class="m">2 Marks</span>

**F**unctional, **U**sability, **R**eliability, **P**erformance, **S**upportability, **+** (implementation, interface, operations, packaging, legal).

### Q4. Define a use case. Give one example. <span class="m">2 Marks</span>

A **use case** is a set of success and failure scenarios of an **actor using the system to reach a goal**.
**Example:** *Process Sale* - cashier records items, customer pays, system prints a receipt.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the phases of the Unified Process with the objectives of each phase. <span class="m">6 Marks</span>

UP is **iterative, use-case driven, architecture-centric and risk-driven**; work is done in 2–6-week time-boxed iterations grouped into four phases.

```plot
fig.set_size_inches(6.4,2.2)
ph=[('Inception',0,1,'#bee3f8'),('Elaboration',1,3,'#c6f6d5'),('Construction',3,7,'#fefcbf'),('Transition',7,9,'#fed7d7')]
it=['I1','E1','E2','C1','C2','C3','C4','T1','T2']
for n,a,b,c in ph: ax.add_patch(plt.Rectangle((a,1.1),b-a,0.8,facecolor=c,edgecolor='#4a5568'));ax.text((a+b)/2,1.5,n,ha='center',va='center',fontsize=10)
for i,s in enumerate(it): ax.add_patch(plt.Rectangle((i+0.05,0.2),0.9,0.7,facecolor='white',edgecolor='#2b6cb0'));ax.text(i+0.5,0.55,s,ha='center',va='center',fontsize=9)
ax.text(4.5,-0.2,'Iterations: every discipline runs in every iteration, with changing effort',ha='center',fontsize=8.5)
ax.set_xlim(-0.1,9.1);ax.set_ylim(-0.4,2);ax.axis('off')
```

| Phase | Objectives | Outputs |
|---|---|---|
| Inception | is it worth doing? vision, scope, rough estimate, key risks; ~10% of use cases detailed | vision, initial use-case model, glossary, risk list |
| Elaboration | build and test the core architecture; remove high risks; ~80% of requirements | architecture baseline, domain and design models |
| Construction | build and test the rest | beta system, user docs |
| Transition | beta tests, fixes, training, deployment | released product |

UP phases are not waterfall stages.

### Q5 (B). Explain iterative development and discuss its advantages over the waterfall model. <span class="m">6 Marks</span>

**Iterative development:** short fixed-length iterations, each with requirements, design, code and test, ending in a **tested partial system**; feedback shapes the next iteration. **Time-boxing:** cut scope, never extend the date.

```dot
rankdir=LR; node[shape=record];
a[label="{Iteration 1|Req · Design · Code · Test}"];b[label="{Iteration 2|Req · Design · Code · Test}"];c[label="{Iteration 3|Req · Design · Code · Test}"];d[label="…",shape=plaintext,style=""];
a->b->c->d; c->a[label="feedback and adaptation",style=dashed,constraint=false,color="#c05621",fontcolor="#c05621"];
```

**Waterfall:** all requirements, then all design, then code, then test.

| Basis | Iterative | Waterfall |
|---|---|---|
| Risks | tackled early | found late |
| Feedback | early, often | at the end |
| Change | expected | costly |
| Integration | continuous | big-bang at the end |
| Progress | working code each iteration | documents |
| Failure rate | lower | higher |

### Q6 (A). Explain the MVC architecture with a neat diagram and its role in good design. <span class="m">6 Marks</span>

- **Model:** domain data and business logic (Sale, ProductCatalog); knows nothing of the UI.
- **View:** shows model data; many views per model.
- **Controller:** takes user input and calls the model.

```dot
rankdir=LR; u[label="User",shape=circle];c[label="Controller"];m[label="Model",fillcolor="#fefcbf",color="#b7791f"];v[label="View",fillcolor="#e6fffa",color="#2c7a7b"];
u->c[label="input"]; c->m[label="invokes"]; c->v[label="selects view"]; m->v[label="notify (Observer)",style=dashed]; v->m[label="query state"]; v->u[label="displays"];
```

**Role in good design:**

1. **Model-View separation** - logic testable and reusable without UI.
2. Low coupling, high cohesion.
3. Several views of the same data.
4. UI can change without touching business rules; teams work in parallel.
5. Fits layered architecture (Spring MVC, ASP.NET MVC, Django).

### Q6 (B). Analyse the goals of a good design and how design patterns help achieve them. <span class="m">6 Marks</span>

**Goals:** correctness, low coupling, high cohesion, reusability, extensibility (open-closed), understandability, robustness, protected variations.

**Design patterns** are named, proven solutions to recurring problems (GRASP, GoF).

| Goal | Patterns that help |
|---|---|
| Low coupling | Adapter, Facade, Observer, Indirection |
| High cohesion | Pure Fabrication, Controller, Strategy |
| Reuse | Template Method, Composite |
| Extensibility | Strategy, Factory, Decorator, Polymorphism |
| Protected variations | Adapter, Factory |
| Understandability | shared vocabulary of pattern names |
| Controlled creation | Singleton, Factory, Builder |

Patterns capture expert experience, but overuse adds needless complexity.

### Q7 (A). Explain the FURPS+ model with examples for each category of requirement. <span class="m">6 Marks</span>

Functional requirements go mostly in use cases; the others in the supplementary specification.

| Category | Meaning | POS example |
|---|---|---|
| Functional | features, security | record sales, tax, payments; authorised login |
| Usability | ease of use, help | text readable from 1 m |
| Reliability | failure, recovery | store payments locally if the service fails |
| Performance | speed, throughput | card authorised within 30 s, 90% of the time |
| Supportability | adaptability, maintenance | pluggable tax rules; English and Tamil |
| + Implementation | languages, tools | written in Java |
| + Interface | external systems | standard bar-code scanner |
| + Operations | running the system | daily backup |
| + Packaging | delivery | single installer |
| + Legal | rules, licences | GST compliance |

### Q7 (B). Explain the goals and scope of a use case and the different types of actors involved. <span class="m">6 Marks</span>

**Goals:** a use case should meet a **user goal** with visible value. Tests:

1. **Boss test** - "Logged in all day" would not satisfy the boss, so *Log In* is too small.
2. **EBP test** - one person, one place, one time, adds business value (*Process Sale*).
3. **Size test** - several steps, not one.

Goal levels: summary, **user goal** (best), sub-function.

**Scope:** the system under discussion; choosing the boundary decides what is inside (system duties) and outside (actors).

| Actor | Meaning | POS example |
|---|---|---|
| Primary | has goals met by the system; starts the use case | Cashier |
| Supporting | gives a service to the system | payment service, tax calculator |
| Offstage | interested but not involved | tax agency, owner |

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain UML and map the OOAD disciplines to the corresponding UML artifacts in detail. <span class="m">12 Marks</span>

**UML** is the OMG standard visual language for specifying, building and documenting software (Booch, Rumbaugh, Jacobson). It is a notation, not a method.

**Ways to use it:** sketch, blueprint, programming language (MDA).
**Perspectives:** conceptual, specification, implementation.

```dot
rankdir=TB; u[label="UML diagrams"];s[label="Structural"];b[label="Behavioural"];i[label="Interaction"];
s1[label="Class · Object · Package\nComponent · Deployment",fillcolor="#ffffff"];b1[label="Use case · Activity\nState machine",fillcolor="#ffffff"];i1[label="Sequence · Communication\nTiming · Interaction overview",fillcolor="#ffffff"];
u->{s;b}; s->s1; b->b1; b->i; i->i1;
```

**Mapping disciplines to artifacts:**

| Discipline | Artifacts | UML diagrams |
|---|---|---|
| Business modelling | domain model | class (conceptual), activity |
| Requirements | use-case model, SSDs, vision, glossary | use case, sequence (SSD), activity |
| Design | design model, architecture document | sequence, communication, design class, package, state machine |
| Implementation | code, database | component, deployment |
| Test | test cases | sequence |
| Deployment | deployment plan | deployment |

**POS flow:** use case *Process Sale* → SSD events makeNewSale, enterItem, endSale, makePayment → domain model (Register, Sale, SalesLineItem, ProductDescription) → interaction diagrams with GRASP → design class diagram → code.

**Benefits:** common language, visualisation, documentation, tool support, language independence.

### Q8 (B). Explain the typical activities, workflows and disciplines in OOAD with the goals of a good design (design patterns). <span class="m">12 Marks</span>

**1. Activities (dice game):**

```dot
rankdir=LR; a[label="Use cases"];b[label="Domain model"];c[label="Interaction diagrams"];d[label="Design class diagrams"]; a->b->c->d;
```

1. **Use case:** player rolls two dice; total 7 wins.
2. **Domain model:** Player *Rolls* Die; DiceGame *Includes* Die.
3. **Interaction diagram:** `DiceGame.play()` sends `roll()` and `getFaceValue()` to each Die.
4. **Design class diagram:** DiceGame {die1, die2; play()}, Die {faceValue; roll(), getFaceValue()}.
5. Implement and test.

**2. Disciplines (UP):**

| Discipline | Purpose |
|---|---|
| Business modelling | domain model |
| Requirements | use cases, supplementary spec, vision |
| Design | object design, architecture |
| Implementation | code and unit test |
| Test | integration and system test |
| Deployment | release |
| Config. & change mgmt, project mgmt, environment | support |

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

**3. Goals of good design:** correctness, low coupling, high cohesion, reuse, extensibility, maintainability, protected variations.

**4. Patterns:**

- **GRASP:** Information Expert, Creator, Controller, Low Coupling, High Cohesion, Polymorphism, Pure Fabrication, Indirection, Protected Variations.
- **GoF:** creational (Singleton, Factory), structural (Adapter, Facade, Composite), behavioural (Observer, Strategy, Command).
- *Examples:* Adapter for different tax calculators; Observer to refresh the UI when Sale changes; Strategy for pricing rules; Factory to create adapters.

### Q9 (A). Explain the elements/sections of a fully dressed use case and the use cases in the UP context with UP artifacts in inception. <span class="m">12 Marks</span>

**Formats:** brief, casual, **fully dressed**.

| Section | Content |
|---|---|
| Name | starts with a verb |
| Scope | system under design |
| Level | user goal or sub-function |
| Primary actor | Cashier |
| Stakeholders and interests | who cares and what they want |
| Preconditions | true before start |
| Success guarantee | true after success |
| Main success scenario | numbered happy-path steps |
| Extensions | alternate flows (3a, *a) |
| Special requirements | non-functional needs |
| Technology and data variations | input methods, data formats |
| Frequency | how often |
| Open issues | unresolved questions |

**Guidelines:** essential style (no UI details), black-box, terse, actor-goal view.

**Use cases in UP:** UP is **use-case driven** - use cases drive requirements, iteration planning, design (realisations), tests and manuals. In inception most are named and ~10% detailed; in elaboration most become fully dressed.

**Inception artifacts:**

| Artifact | Comment |
|---|---|
| Vision and business case | goals, constraints |
| Use-case model | actors, names, ~10% detailed |
| Supplementary specification | non-functional needs |
| Glossary | key terms |
| Risk list | business, technical, schedule risks |
| Prototypes | test ideas |
| Iteration plan | first elaboration iteration |
| Phase / development plan | rough estimates |
| Development case | tailored process |

Inception decides go/no-go; it does not define all requirements.

### Q9 (B). Write a fully dressed use case for the "Process Sale" scenario of a case study (e.g., POS) and draw the corresponding use case diagram. <span class="m">12 Marks</span>

**UC1: Process Sale**

- **Scope:** NextGen POS application. **Level:** user goal. **Primary actor:** Cashier.
- **Stakeholders:** Cashier (fast, accurate entry); Customer (quick checkout, receipt); Company (correct records, stock, payments); Tax authority (correct tax); Payment service (correct request format).
- **Preconditions:** Cashier is logged in.
- **Success guarantee:** sale saved with correct tax; accounting and inventory updated; payment recorded; receipt printed.

**Main success scenario:**

1. Customer arrives with items.
2. Cashier starts a new sale.
3. Cashier enters an item identifier.
4. System records the line item and shows description, price and running total.
   *Repeat 3–4 for all items.*
5. System shows the total with tax.
6. Cashier tells the customer the total and asks for payment.
7. Customer pays; System handles the payment.
8. System logs the sale and sends details to Accounting and Inventory.
9. System prints the receipt.
10. Customer leaves with goods and receipt.

**Extensions:**

- *a. Manager override at any time.
- 3a. Invalid item id → error, entry rejected.
- 3b. Many identical items → enter id and quantity.
- 4a. Price disputed → Cashier overrides price.
- 7a. Cash → enter amount, System shows change.
- 7b. Card → System requests authorisation; if refused, ask for another method.

**Special requirements:** touch screen, text readable from 1 m, authorisation within 30 s.
**Technology variations:** scanner or keyboard; UPC/EAN codes.
**Frequency:** nearly continuous.

**Use case diagram:**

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

Primary actors are on the left, supporting systems on the right, use cases inside the boundary.
