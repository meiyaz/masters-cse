@unit INTRODUCTION
@topic Introduction to OOAD; activities, workflows, disciplines | c1:Q1; c1:Q8 (B); a1:A-I Q1
- OO analysis = objects of the problem domain; OO design = software objects and collaborations. Activities: use cases → domain model → interaction diagrams → design class diagrams.

@topic Iterative development and the Unified Process | c1:Q2; c1:Q5 (A); c1:Q5 (B); a1:A-I Q2
- Time-boxed iterations; inception, elaboration, construction, transition; risk-driven, use-case-driven, architecture-centric.

@topic Introduction to UML; mapping disciplines to UML artifacts | c1:Q8 (A); a1:A-I Q2
- UML as sketch, blueprint or programming language; structural and behavioural diagrams; requirements → use case diagrams and SSDs, design → interaction and class diagrams.

@topic Design patterns: goals of a good design | c1:Q6 (B); a1:A-I Q3
- Low coupling, high cohesion, reuse, extensibility, protected variations; GRASP and GoF patterns.

@topic Introducing a case study and MVC architecture | c1:Q6 (A); a1:A-I Q3
- NextGen POS case study; Model, View, Controller; Model-View separation via Observer.

@unit INCEPTION
@topic Artifacts in inception | c1:Q9 (A); a1:A-I Q4
- Vision & business case, use-case model (~10% detailed), supplementary specification, glossary, risk list, prototypes, iteration plan.

@topic Understanding requirements: the FURPS+ model | c1:Q3; c1:Q7 (A); a1:A-I Q4
- Functional, usability, reliability, performance, supportability + implementation, interface, operations, packaging, legal.

@topic Use case model: types and formats | c1:Q4; c1:Q9 (A); a1:A-I Q5
- Brief, casual, fully dressed; black-box, essential style.

@topic Writing use cases: goals, scope, elements | c1:Q7 (B); c1:Q9 (A); a1:A-I Q5
- Boss test, EBP test, size test; primary, supporting, offstage actors; sections of a fully dressed use case.

@topic Use case diagrams; use cases in the UP context | c1:Q9 (A); c1:Q9 (B); a1:A-I Q5
- System boundary, actors, ovals, include/extend; UP is use-case-driven; use cases refined across iterations.

@topic Additional requirements and writing requirements for the case study | c1:Q9 (B)
- Supplementary specification, glossary, vision, business rules; Process Sale fully dressed use case.

@unit ELABORATION
@topic System sequence diagrams | c2:Q1; c2:Q6 (A); a2:A-II Q1
- Black-box system events per scenario; system operations makeNewSale, enterItem, endSale, makePayment; operation contracts.

@topic Domain model: concepts, associations, attributes | c2:Q5 (A); c2:Q5 (B); a2:A-II Q2
- Category list, noun phrases, description classes; need-to-know associations with multiplicity; simple attribute types, no foreign keys.

@topic Interaction diagrams | c2:Q6 (B); a2:A-II Q3
- Sequence (time order, frames) vs communication (links, numbered messages).

@topic GRASP patterns and use case realisations | c2:Q2; c2:Q8 (A); a2:A-II Q3; a2:A-II Q4
- Information Expert, Creator, Controller, Low Coupling, High Cohesion, Polymorphism, Pure Fabrication, Indirection, Protected Variations.

@topic Design class diagrams in MVC layers; mapping design to code | c2:Q8 (B); a2:A-II Q4
- DCDs with methods and navigability; code from DCDs and interaction diagrams; implement from least to most coupled class.

@unit DESIGN PATTERNS
@topic Pure Fabrication and Indirection | c2:Q9 (A); a2:A-II Q5
- Made-up classes (PersistentStorage, DAO) for cohesion; intermediaries (adapters, controllers) for low coupling.

@topic Singleton | c2:Q3; c2:Q7 (A); a2:A-II Q5
- One instance, static getInstance(), private constructor; thread safety.

@topic Factory | c2:Q7 (B)
- Pure-fabrication object that hides complex creation; Factory Method lets subclasses choose the class.

@topic Facade | c2:Q4; c2:Q9 (B); a3:A-III Q1
- One simple interface to a subsystem (POSRuleEngineFacade).

@topic Publish-Subscribe (Observer) | c2:Q9 (B); a3:A-III Q1
- Listener interface, register and notify; GUI refresh when Sale total changes.

@unit UML DIAGRAMS
@topic State-chart and activity diagrams | a3:A-III Q2
- State machine: states, event [guard] / action. Activity: actions, decisions, fork/join, swimlanes.

@topic Component, deployment and object diagrams | a3:A-III Q3
- Components with provided/required interfaces; nodes, artifacts, communication paths; object snapshots.

@topic Use case relationships and generalisation | a3:A-III Q4
- include (mandatory common), extend (optional at extension point), generalisation of use cases and actors.

@topic Domain model refinements, architecture, packaging | a3:A-III Q5
- Super/subclasses (100% and is-a rules), association classes, composition; layered architecture; packages without cycles.
