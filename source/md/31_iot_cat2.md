
<div class="pb"></div>

## IoT - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 19-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: IoT reference model & architecture · CO4: industrial automation</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define the IoT domain model. List its main entities. <span class="m">2 Marks</span>

The **IoT domain model** (IoT-A Architectural Reference Model) describes the **main concepts of an IoT system and their relationships**, independent of any technology, giving a common vocabulary for designers.

**Main entities:** **User** (human or active digital artefact), **Physical Entity**, **Virtual Entity**, **Augmented Entity** (PE + VE), **Device** (sensor, actuator, tag), **Resource** (on-device and network resource), **Service**.

### Q2. What is the purpose of the IoT information model? <span class="m">2 Marks</span>

The **IoT information model** defines, at a conceptual level, the **structure of the information** handled in an IoT system - mainly the **Virtual Entity** with its attributes, each attribute's values and **meta-data** (e.g., unit, accuracy, timestamp), and the links (associations) to the services that read or change those values. Its purpose is to let different components and applications **interpret and exchange IoT information consistently** (semantic interoperability).

### Q3. List any two technical design constraints in IoT. <span class="m">2 Marks</span>

1. **Limited energy and computing resources** on devices - battery life of years, kB of RAM, low-power MCU; protocols and software must be lightweight.
2. **Constrained, unreliable communication** - low bandwidth, high loss, small frame sizes (127 bytes in IEEE 802.15.4), intermittent connectivity of sleeping nodes.
(Others: security with limited resources, scalability, heterogeneity, harsh deployment environment, long lifetime and remote updates.)

### Q4. What is SOCRADES? State its objective. <span class="m">2 Marks</span>

**SOCRADES** (Service-Oriented Cross-layer infRAstructure for Distributed smart Embedded devices) is a European research project/architecture that brings **SOA and web services (DPWS) down to industrial field devices**.

**Objective:** to integrate shop-floor devices directly with enterprise systems (ERP, MES) - the **Enterprise-Integrated Web of Things** - so that business processes can discover and use device services in real time, making manufacturing more flexible and agile.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the IoT domain model with a neat diagram. <span class="m">6 Marks</span>

<pre>
                       +--------+
                       |  User  |  (Human user / Active digital artefact)
                       +--------+
                 invokes/   |  interacts with
                 subscribes |
                     v      v
 +---------+   exposes  +--------------------+  represents  +-----------------+
 | Service |----------->|  Virtual Entity    |------------->| Physical Entity |
 +---------+  (relates  +--------------------+  (1..*)      +-----------------+
      |        to VE)            \  together = Augmented Entity  /    ^
      | exposes                                                        | attached to /
      v                                                                | monitors
 +----------+    hosted on   +-----------------------------+          |
 | Resource |--------------->| Device: Sensor | Actuator |  |----------+
 +----------+                |         Tag                 |
 (on-device / network)       +-----------------------------+
</pre>

**Concepts**

- **User** - human or *active digital artefact* (software agent, service) that wants to interact with a physical entity.
- **Physical Entity (PE)** - an identifiable part of the physical world relevant to the user (a room, a pallet, a car, a patient).
- **Virtual Entity (VE)** - the digital representation of the PE (e.g., database record, 3D model, avatar); may be *active* (software agent) or *passive* (data). Every VE represents exactly one PE.
- **Augmented Entity** - the combination of PE and its VE(s).
- **Device** - technical artefact that bridges physical and digital worlds: **sensors** (measure), **actuators** (change), **tags** (identify - RFID, barcode, read by a reader sensor).
- **Resource** - software component that provides data from or actuation on a PE: *on-device resource* (hosted on the device) or *network resource* (on a server, e.g., a database).
- **Service** - exposes resources through well-defined, standard interfaces (e.g., REST); services are associated with VEs so users can find them via the entity.

**Interaction:** the user interacts with the PE through services that access resources hosted on devices which sense/act on the PE.

### Q5 (B). Explain the IoT information model and the functional model. <span class="m">6 Marks</span>

**Information model** (UML-style):

<pre>
 +----------------+ 1   *  +-----------+ 1   *  +------------+  *  +-----------+
 | Virtual Entity |------->| Attribute |------->| ValueContainer|-->| MetaData  |
 | entityType     |        | attrName  |        |  Value        |   | name,type,|
 | identifier     |        | attrType  |        |  MetaData     |   | value     |
 +----------------+        +-----------+        +---------------+   +-----------+
         | 0..*
         v
 +---------------------+          +----------------------+
 | Association         |--------->| Service Description  |
 | (attribute <-> svc) |          | (interface, location)|
 +---------------------+          +----------------------+
</pre>

- A VE has an identifier, an entity type and attributes (e.g., room: temperature, occupancy).
- Each attribute has values, each value can carry **metadata** (unit, accuracy, time).
- An **association** links an attribute of a VE to the service that provides it (e.g., temperature ← "sensor 12 read service").
- Service descriptions, resource descriptions and device descriptions are also part of the model.

**Functional model** - identifies **Functionality Groups (FGs)** and their interactions:

<pre>
 +----------------------------------------------------------------+
 |                         Application                            |
 +----------------------------------------------------------------+
 | Management |  IoT Process Management                | Security |
 |            |  Service Organisation                  |          |
 |            |  Virtual Entity     |   IoT Service    |          |
 |            |  Communication                         |          |
 +----------------------------------------------------------------+
 |                           Device                               |
 +----------------------------------------------------------------+
</pre>

- **Device FG:** sensing, actuation, processing, storage on devices.
- **Communication FG:** abstracts many communication technologies; end-to-end, network and hop-to-hop communication.
- **IoT Service FG:** IoT services and their resolution (lookup, discovery of services).
- **Virtual Entity FG:** VE-level access and VE resolution (find VEs and their associations).
- **Service Organisation FG:** composition and orchestration of services.
- **IoT Process Management FG:** links IoT to business process modelling/execution.
- **Management FG** (transversal): configuration, fault, reporting, member, state.
- **Security FG** (transversal): authentication, authorisation, key exchange, trust & reputation, identity management.
- **Application FG:** user applications on top.

### Q6 (A). Explain the communication model of the IoT reference model. <span class="m">6 Marks</span>

The **communication model** describes how the entities of the domain model communicate across heterogeneous networks. It is based on the **ISO/OSI stack**, adapted to IoT (inherent heterogeneity, constrained devices, unreliable links).

<pre>
  IoT-A interoperability stack            Two-node / multi-hop view
 +----------------------------+       User --- Service --- Resource --- Device
 | Application / End-to-End   |         \__ End-to-end communication __/
 | Network & ID (routing,     |       hop    hop     gateway     hop
 |   identifiers, addressing) |   [D]---[D]---[GW]======[Router]---[Server]
 | Link (MAC, 802.15.4, BLE,  |   constrained net   unconstrained Internet
 |   802.11, cellular)        |
 | Physical                   |
 +----------------------------+
</pre>

**Layers / communication types**

1. **Physical and link (hop-to-hop) communication** - many technologies (IEEE 802.15.4, BLE, Wi-Fi, LoRa, cellular); handles framing, MAC, local reliability, fragmentation.
2. **Network and ID (network communication)** - routing across heterogeneous networks; separates **identifiers** (who the thing is) from **locators** (where it is) to support mobility; uses IPv6/6LoWPAN, gateways that translate between constrained and unconstrained networks.
3. **End-to-end communication** - reliable transport between end points, plus **application-layer protocol translation** at gateways (e.g., CoAP ↔ HTTP), caching for sleeping nodes, and security end to end.
4. **Interaction patterns:** request/response (CoAP/HTTP REST), publish/subscribe (MQTT), event notification, push/pull.

**Channel model:** communication between two devices passes through several "channels" (radio links, gateways, the Internet) each with its own delays and losses; the model makes these explicit so designers can choose suitable QoS, security and caching.

### Q6 (B). Compare the functional view and the information view of the IoT reference architecture. <span class="m">6 Marks</span>

| Basis | Functional view | Information view |
|---|---|---|
| Concern | *What functions* the system offers and how components interact | *What information* is handled and how it flows and is stored |
| Derived from | Functional model (Functionality Groups) | Information model (VE, attributes, metadata, service descriptions) |
| Main elements | Functional components (FCs) inside FGs: Device, Communication, IoT Service (IoT Service, IoT Service Resolution), VE (VE Resolution, VE & IoT Service Monitoring), Service Organisation, Process Management, Management, Security | Information types (VE descriptions, service and resource descriptions, measured values, metadata), information flows, storage and handling |
| Shows | Components, interfaces, dependencies | **Information life cycle and flow patterns** - push, request/response, subscribe/notify, publish/subscribe |
| Diagram types | Component diagrams | Sequence diagrams of information flow, class diagrams of information structures |
| Example | "VE Resolution FC returns the service that provides the temperature of room 3" | "The temperature value (23 °C, ±0.5, 10:02) of VE room 3 is pushed every minute to subscribed applications" |
| Main users | Developers designing modules and APIs | Data architects, integrators |

**Relation:** both views describe the same system; the functional view says **which component** does something; the information view says **which data** it uses and how that data moves between those components.

### Q7 (A). Explain service-oriented architecture-based device integration in industrial automation. <span class="m">6 Marks</span>

**Problem:** traditional automation follows the **ISA-95 pyramid** - field devices → PLC/SCADA → MES → ERP - with proprietary fieldbuses and custom gateways at each level. Integration is rigid, expensive and slow to change.

**SOA approach:** every device (or its controller) exposes its functions as **web services** with standard interfaces; enterprise applications discover and call them directly. The pyramid becomes a **flat network of services**.

<pre>
   ERP / MES / Business processes (BPEL, web services)
                |  SOAP/REST over IP
   +----------------------------------------------+
   |  Integration middleware (device management,  |
   |  service discovery, event brokering, security)|
   +----------------------------------------------+
        |  DPWS / OPC UA / REST          |
   [Smart PLC]   [Robot]   [Sensor]   [Legacy device + gateway]
</pre>

**Key technologies:** **DPWS** (Devices Profile for Web Services - WS-Discovery, WS-Eventing, WS-Addressing on embedded devices), **OPC UA** (service-oriented industrial standard), REST/CoAP for constrained devices.

**Integration layers:** device-level services (read sensor, start conveyor); gateways/mediators wrap legacy devices as services; middleware for discovery, eventing, device management and security; process layer orchestrates services.

**Benefits:** plug-and-play device integration (auto-discovery), reuse of device functions in many processes, real-time visibility in ERP, easy reconfiguration of production lines, reduced integration cost, vendor independence.
**Challenges:** real-time guarantees, resource limits on devices, security, legacy equipment.

### Q7 (B). Explain how SOCRADES realizes the enterprise-integrated Web of Things. <span class="m">6 Marks</span>

**Aim:** let enterprise applications use shop-floor devices **as easily as web services** - making devices part of the enterprise IT ("Enterprise-Integrated Web of Things").

**SOCRADES Integration Architecture (SIA)**

<pre>
  Enterprise applications (ERP, MES, dashboards, mashups)
        |  web services / REST
  +-------------------------------------------------------------+
  | SIA middleware                                              |
  |  Application Interface | Business Process Monitoring        |
  |  Device Management     | Service Discovery | Service Mgmt   |
  |  Cross-layer Service Catalogue | Security | Device Monitoring|
  +-------------------------------------------------------------+
        |  DPWS / REST            |  Gateway / Service Mediator
   [DPWS devices]              [legacy devices (OPC, Modbus)]
</pre>

**How it works**

1. **Devices offer services** via **DPWS** or **REST** (smart devices) - e.g., a robot exposes "getStatus" and "startOperation"; legacy devices are wrapped by a **gateway/service mediator**.
2. **Discovery:** devices announce themselves (WS-Discovery); the middleware registers them in a **service catalogue** with their descriptions; enterprise apps query by type/capability.
3. **Eventing:** devices publish events (WS-Eventing) - e.g., "temperature too high" - to the middleware, which forwards them to subscribed business processes.
4. **Device and service management:** life-cycle, firmware updates, monitoring of service quality.
5. **Business process integration:** composite services and BPEL processes invoke device services directly; ERP sees real-time data (e.g., completed parts).
6. **Security:** authentication and access control across layers.
7. **REST/web mashups:** devices also exposed as web resources so they can be used in browsers and mashups (Web of Things).

**Result:** cross-layer integration from field level to enterprise, faster reaction to events, flexible reconfiguration, and reuse of device functions - the core idea of the Enterprise-Integrated Web of Things.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the IoT reference architecture: functional view, information view, deployment and operational view, and other relevant architectural views. <span class="m">12 Marks</span>

**Reference architecture** - a template derived from the reference model, described by **views** (structural aspects) and **perspectives** (quality aspects), following Rozanski & Woods.

**1. Functional view** - functional components grouped into FGs:

<pre>
 +----------------------------------------------------------------------+
 |                          Application                                 |
 +----------------------------------------------------------------------+
 | Mgmt FG        | IoT Process Mgmt: Process Modelling, Process Exec.  | Security FG     |
 | Configuration  | Service Organisation: Orchestration, Composition,   | Authorisation   |
 | Fault          |   Choreography                                      | Key Exchange &  |
 | Member         | Virtual Entity: VE Resolution, VE & IoT Service     |  Mgmt           |
 | Reporting      |   Monitoring, VE Service    | IoT Service: IoT Svc,  | Trust & Reput.  |
 | State          |                             | IoT Svc Resolution     | Identity Mgmt   |
 |                | Communication: Hop-to-Hop, Network, End-to-End      | Authentication  |
 +----------------------------------------------------------------------+
 |                               Device                                 |
 +----------------------------------------------------------------------+
</pre>

- **IoT Service FG:** *IoT Service FC* (exposes resources), *IoT Service Resolution FC* (discovery, lookup, name resolution of service descriptions).
- **VE FG:** *VE Resolution* (find VEs and associations), *VE & IoT Service Monitoring* (create associations automatically), *VE Service* (access VE attributes).
- **Communication FG:** hop-to-hop, network and end-to-end communication FCs.
- **Service Organisation**, **Process Management**, **Management** and **Security** FGs as in CAT-II Q5 (B).

**2. Information view**

- *Information description:* VE descriptions, service and resource descriptions, associations.
- *Information handling:* how information is collected, stored, filtered, aggregated, and deleted.
- *Information flow patterns:* **push**, **request/response**, **subscribe/notify**, **publish/subscribe** (via a broker).

<pre>
 App --subscribe(temp of Room3)--> VE Service --> Resolution --> IoT Service --> Device
 App <--------- notify(23.4 C, 10:05) ------------------------------------------
</pre>

**3. Deployment and operational view**

- Maps components onto real hardware and networks: **devices** (motes, smartphones), **gateways**, **edge servers**, **cloud** data centres.
- Key choices: which communication technology for which device; where to host resources (on-device vs. network resource); where to store information (local vs. cloud); where to run resolution and analytics.
- Example - parking lot: sensors on each space (802.15.4) → gateway at the lot (6LoWPAN to IP) → cloud platform with resolution and storage → mobile app.

<pre>
 [Sensor nodes]--802.15.4--[Gateway]--3G/Ethernet--[Cloud: IoT services, VE resolution, DB]--[Apps]
</pre>

**4. Other relevant views and perspectives**

- **Physical entity view** - the PEs of interest and their relationship to devices (where sensors are placed).
- **IoT context view** - context and domain model of the specific system: stakeholders, external entities.
- **Perspectives (cross-cutting qualities):** *evolution and interoperability*, *availability and resilience*, *trust, security and privacy*, *performance and scalability*. Each perspective gives design choices (e.g., for scalability: distributed resolution, caching; for privacy: pseudonymisation).

**Summary:** functional view = *what* components; information view = *which* data and flows; deployment view = *where* things run; perspectives = *how well*.

### Q8 (B). Discuss the real-world design constraints of IoT: technical design constraints, and data representation and visualisation. <span class="m">12 Marks</span>

**1. Technical design constraints (hardware is popular again)**

| Constraint | Detail | Design response |
|---|---|---|
| **Devices & networks** | 8/16/32-bit MCUs, kB RAM, small flash | Lightweight OS (Contiki, RIOT, FreeRTOS), compact protocols (CoAP, MQTT-SN) |
| **Energy** | Battery for 5–10 years or energy harvesting | Duty cycling, sleep modes, low-power radios, edge filtering to send less |
| **Communication** | Low bandwidth, lossy links, 127-byte frames, intermittent links | 6LoWPAN header compression, store-and-forward, retries, mesh routing (RPL) |
| **Functional & non-functional requirements** | Sensing accuracy, sampling rate, latency, reliability | Choose sensors and network to match; redundancy |
| **Security** | Limited crypto capability, physical access to devices | Lightweight crypto (AES-CCM, ECC), secure boot, key management |
| **Scalability & heterogeneity** | Millions of devices, many vendors | Standards, gateways, device management platforms |
| **Environment & deployment** | Heat, dust, water, remote locations | Rugged hardware, remote management and OTA updates |
| **Cost** | Device unit cost must be very low | Simple hardware; intelligence in gateways/cloud |
| **Real-time / timing** | Control loops need determinism | Edge processing, time-synchronised networks (TSN, TSCH) |

**Deployment issues:** placement of sensors for coverage, calibration, battery replacement, mobility, maintenance over long lifetimes.

**2. Data representation**

- **Requirement:** data must be compact on constrained links, yet self-describing and interoperable for applications.
- **Formats:** plain text/CSV (simple), **XML** (verbose, self-describing; EXI = compressed XML), **JSON** (lightweight, web-friendly), **CBOR** (binary JSON, for CoAP), **SenML** (Sensor Measurement Lists - name, unit, value, time).
- *SenML example:* `[{"bn":"urn:dev:mac:0024befffe804ff1/","bt":1.276e9,"n":"temp","u":"Cel","v":23.1}]`
- **Semantics:** units (UCUM), metadata (accuracy, location, time), ontologies (W3C SSN/SOSA), linked data (RDF, JSON-LD) so machines can understand meaning.
- **Data handling:** aggregation (averages), compression, filtering at edge, time-stamping and synchronisation.

**3. Visualisation**

- **Goal:** turn large, fast data streams into understandable information for humans to monitor and decide.
- **Techniques:** time-series line charts, gauges and single-value KPIs, **heat maps** (e.g., temperature across a building), **geographic maps** (vehicle positions, sensor networks on GIS), dashboards with alarms, 3D/digital-twin views, network topology graphs.
- **Requirements:** real-time updates, drill-down from overview to detail, aggregation for scale, clear alarms and colours, access from web and mobile.
- **Tools:** Grafana, Kibana, ThingSpeak, Node-RED dashboards, Power BI.
- **Example:** a smart-building dashboard shows floor plans coloured by temperature (heat map), energy use per hour (line chart), and alerts when CO₂ exceeds limits.

### Q9 (A). Explain IMC-AESOP: from the Web of Things to the Cloud of Things, with its architecture. <span class="m">12 Marks</span>

**IMC-AESOP** (ArchitecturE for Service-Oriented Process monitoring and control) - European project (2010–2013) that applied SOA and cloud ideas to **large-scale process industries** (oil & gas, mining, district heating) to build the next generation of **SCADA/DCS** systems.

**From Web of Things to Cloud of Things**

- **Web of Things (SOCRADES):** devices expose web services and integrate with enterprise systems.
- **Cloud of Things (IMC-AESOP):** tens of thousands of devices and their services are managed as a **"cloud" of services**, partly in the device/edge layer ("in-network cloud") and partly in data centres ("in-cloud"); monitoring and control functions are themselves services that can be composed, scaled and migrated dynamically.

<pre>
   Enterprise (ERP, business intelligence) -------------------------+
                                                                    |
   +--------------- CLOUD (virtualised SCADA/DCS services) --------+|
   | Historian | Alarm | Configuration | Data processing | Simulation|
   | Topology | Model repository | HMI | Lifecycle mgmt | Discovery |
   +---------------------------------------------------------------+
                         ^  service bus / event bus
   +----------- IN-NETWORK CLOUD (cyber-physical devices) ----------+
   |  smart PLCs, sensors, actuators offering DPWS/OPC UA services |
   +---------------------------------------------------------------+
                     Physical process (plant)
</pre>

**Architecture - service groups**

1. **Alarms** - alarm configuration, processing, presentation.
2. **Configuration and deployment** - automatic configuration of devices and services.
3. **Control** - control execution as services (soft-PLC).
4. **Data management** - **historian**, sensor data processing, event processing (CEP).
5. **Discovery** - find devices and services dynamically.
6. **Lifecycle management** - versioning, upgrades.
7. **HMI** - operator interfaces as services (web/mobile).
8. **Model** - process and system models, topology.
9. **Migration** - moving legacy systems to the new architecture via mediators.
10. **Simulation** - predictive simulation for decision support.
11. **Security** - authentication, authorisation across layers.

**Key features**

- **Event-driven SOA** with publish/subscribe, very large scale (thousands of devices, millions of events).
- **Collaboration** between in-network (devices) and in-cloud services - time-critical functions stay close to the process; heavy analytics run in the cloud.
- Use of **DPWS and OPC UA**, interoperability with legacy systems through gateways.
- **Cross-layer integration** with ERP and business systems; real-time KPIs.
- Migration strategy from legacy DCS/SCADA.

**Use cases in the project:** district heating network monitoring (Finland), oil lubrication system (LKAB mining), plant energy optimisation, distributed control.

**Benefits:** flexibility, scalability, faster engineering and reconfiguration, cost reduction, better visibility and decision making.

### Q9 (B). Compare the SOCRADES and IMC-AESOP architectures for industrial automation. <span class="m">12 Marks</span>

**Introduction:** both are European research architectures that use **SOA in industrial automation**; SOCRADES (2006–2009) is the earlier "Web of Things" step; IMC-AESOP (2010–2013) builds on it toward the "Cloud of Things".

<pre>
 SOCRADES (SIA)                         IMC-AESOP
 ERP / MES                              Enterprise (ERP, BI)
   | web services                         |
 SIA middleware: discovery, device      Cloud services: historian, alarms,
   mgmt, service catalogue, BPM           configuration, HMI, simulation
   | DPWS / REST                          | event / service bus
 DPWS devices + gateways (legacy)       In-network cloud: DPWS/OPC UA devices
</pre>

| Basis | SOCRADES | IMC-AESOP |
|---|---|---|
| Full form | Service-Oriented Cross-layer infRAstructure for Distributed smart Embedded devices | ArchitecturE for Service-Oriented Process monitoring and control |
| Paradigm | **Enterprise-Integrated Web of Things** | **Cloud of Things** (Web of Things + cloud) |
| Main goal | Integrate shop-floor devices with enterprise applications | Build next-generation SCADA/DCS for large process plants |
| Domain | Discrete manufacturing (assembly lines, robots) | Process industry (oil & gas, mining, district heating) |
| Scale | Hundreds of devices | Tens of thousands of devices, very high event rates |
| Core technology | DPWS on devices, REST; SIA middleware | DPWS, OPC UA, event-driven service bus, cloud services |
| Middleware | SOCRADES Integration Architecture (device mgmt, discovery, service catalogue, business process monitoring) | Service groups: alarms, historian, configuration, control, discovery, HMI, lifecycle, migration, model, simulation, security |
| Location of services | Devices + enterprise middleware | **In-network cloud** (devices) + **in-cloud** (data centre) |
| Monitoring & control | Mainly monitoring and integration; control stays in PLCs | Monitoring **and** control functions as services |
| Event handling | WS-Eventing | Large-scale CEP, publish/subscribe |
| Legacy integration | Gateways / service mediators | Mediators plus explicit **migration** strategy |
| Analytics | Basic business process monitoring | Historian, data processing, simulation, predictive analytics |
| Outcome | Proved devices can be first-class enterprise services | Proved cloud-based, scalable SCADA/DCS feasible |

**Similarities:** both use SOA and web services down to devices; cross-layer integration from field to ERP; plug-and-play discovery; security considerations; gateway approach for legacy devices.

**Conclusion:** SOCRADES answered *how to connect devices to the enterprise*; IMC-AESOP answered *how to run plant-wide monitoring and control at very large scale using cloud services* - an evolution consistent with Industry 4.0.
