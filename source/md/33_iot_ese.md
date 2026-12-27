<div class="pb"></div>

## IoT - Semester Exam Question Paper - Max. Marks 100

<div class="paper">M.E. Degree Examinations, Jan 2026 · 45125C09 · 3 hours · Part A: 5 × 2 = 10 · Part B: 5 × 6 = 30 · Part C: 5 × 12 = 60 (answer either (A) or (B))</div>

<div class="part">PART A - Answer ALL (5 × 2 = 10 Marks)</div>

### Q1. Define global IoT market. <span class="m">2 Marks</span>

The **global IoT market** is the worldwide trade in IoT devices, connectivity, platforms, analytics and services across sectors (industry, health, cities, homes), with value chains spread across many countries and companies.

### Q2. Differentiate between local area networking and wide area networking in IoT (any two points). <span class="m">2 Marks</span>

| Local area networking | Wide area networking |
|---|---|
| short range (metres to ~100 m): Zigbee, BLE, Wi-Fi | long range (km): cellular, NB-IoT, LoRaWAN |
| connects devices to a nearby gateway | connects gateways/devices to the cloud |
| often unlicensed, very low power | licensed or LPWAN, operator subscription |

### Q3. What is meant by communication model in IoT? <span class="m">2 Marks</span>

The **communication model** (IoT reference model) describes how users, services and devices exchange information across **different networks**, using an interoperability stack (link, network/ID, end-to-end) with gateways joining constrained and unconstrained networks.

### Q4. Define service-oriented architecture (SOA) in the context of IoT. <span class="m">2 Marks</span>

In IoT, **SOA** means each device or system exposes its functions as **loosely coupled, discoverable services** with standard interfaces (DPWS, OPC UA, REST), so applications can find, call and combine them.

### Q5. State two limitations of traditional building automation systems. <span class="m">2 Marks</span>

1. **Separate proprietary subsystems** (HVAC, lighting, security) that do not share data.
2. **Fixed schedules and few sensors**, so energy is wasted in empty rooms.

<div class="part">PART B - Answer ALL (5 × 6 = 30 Marks)</div>

### Q6 (A). Explain the global context of M2M evolving towards IoT. Why is standardization important? <span class="m">6 Marks</span>

**Global context:**

- Early **M2M**: vertical, single-purpose solutions (meters, fleet tracking) over SMS/GPRS.
- **Drivers:** cheap sensors and radios, IPv6, cloud; urbanisation, energy and climate, ageing population; new service-based business models.
- **Result:** horizontal **IoT** platforms where data from many devices and owners is shared across applications worldwide.

```dot
rankdir=LR; a[label="Vertical M2M silos"];b[label="Connected M2M"];c[label="IoT\n(IP, platforms)"];d[label="Web / Cloud of Things"]; a->b->c->d;
```

**Why standardisation is important:**

1. **Interoperability** - devices and platforms from different vendors work together.
2. **Lower cost** - economies of scale, less custom integration.
3. **No vendor lock-in** - users can switch suppliers.
4. **Faster growth** of ecosystems and markets.
5. **Security and privacy** built in consistently.
6. **Global roaming** and long device lifetimes.

**Bodies:** ETSI M2M / oneM2M, IETF (6LoWPAN, CoAP), 3GPP (NB-IoT), IEEE (802.15.4), W3C (Web of Things), OMA (LwM2M).

### Q6 (B). Apply the concept of IoT value chain to a smart healthcare or smart city application. <span class="m">6 Marks</span>

**Smart healthcare - remote patient monitoring:**

```dot
rankdir=LR; node[shape=cds,fillcolor="#e6fffa",color="#2c7a7b",margin="0.18,0.08"];
a[label="Inputs"];b[label="Production / Processing"];c[label="Packaging"];d[label="Distribution & Marketing"]; a->b->c->d[style=invis];
```

| Stage | In remote patient monitoring | Actors |
|---|---|---|
| **Inputs** | wearable ECG, BP, glucose and fall sensors; hospital records; pharmacy data | device makers, hospitals |
| **Production / processing** | data sent through the home gateway to a cloud platform; cleaned, stored, analysed (alerts, trends) | network operators, platform and analytics providers |
| **Packaging** | information products: patient dashboard, risk score, medication reminders, doctor reports | app developers, health-IT firms |
| **Distribution & marketing** | apps for patients and families, APIs to hospitals and insurers; subscription or per-patient fee | hospitals, insurers, service providers |

**Value created:** early detection, fewer hospital visits, lower cost of care; the same data serves the doctor, family, insurer and researchers (with consent).

### Q7 (A). Illustrate an IoT architecture outline with a neat diagram. <span class="m">6 Marks</span>

<div class="ref">Write <b>CAT-I Q7 (A)</b>.</div>

### Q7 (B). Analyze the importance of analytics in M2M and IoT systems. <span class="m">6 Marks</span>

Raw sensor data has little value until analysed; analytics turns it into decisions.

| Type | Question | Example |
|---|---|---|
| Descriptive | what happened? | energy dashboard |
| Diagnostic | why? | root cause of a pump trip |
| Predictive | what will happen? | bearing failure in 10 days |
| Prescriptive | what to do? | schedule maintenance at night |

**Importance:**

1. **Reduces data volume** - filter and aggregate at the edge.
2. **Real-time action** - stream processing and complex event processing trigger alarms or control.
3. **Predictive maintenance** - less downtime.
4. **Optimisation** - energy, routes, inventory.
5. **New business models** - selling insights (data as a service).
6. **Combining sources** - IoT + enterprise + open data gives context M2M silos lacked.

**Where:** edge (low latency), fog, cloud (big data, machine learning).

### Q8 (A). Explain the functional model of IoT reference architecture. <span class="m">6 Marks</span>

The **functional model** (IoT-A) groups functions into **Functionality Groups (FGs)**:

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="8">
<tr><td colspan="4" bgcolor="#bee3f8">Application</td></tr>
<tr><td rowspan="4" bgcolor="#fefcbf">Management</td><td colspan="2" bgcolor="#e8f4fd">Process management</td><td rowspan="4" bgcolor="#fed7d7">Security</td></tr>
<tr><td colspan="2" bgcolor="#e8f4fd">Service organisation</td></tr>
<tr><td bgcolor="#e8f4fd">Virtual entity</td><td bgcolor="#e8f4fd">IoT service</td></tr>
<tr><td colspan="2" bgcolor="#e8f4fd">Communication</td></tr>
<tr><td colspan="4" bgcolor="#c6f6d5">Device</td></tr></table>>];
```

| FG | Role |
|---|---|
| Device | sensing, actuation, local processing |
| Communication | hop-to-hop, network and end-to-end communication |
| IoT service | IoT services and their resolution (discovery, lookup) |
| Virtual entity | access to VEs and their associations with services |
| Service organisation | composition and orchestration of services |
| Process management | linking IoT to business processes |
| Management (transversal) | configuration, fault, reporting, member, state |
| Security (transversal) | authentication, authorisation, keys, trust, identity |
| Application | user applications on top |

### Q8 (B). Analyze the impact of technical design constraints on IoT system performance. <span class="m">6 Marks</span>

| Constraint | Impact on performance | Design response |
|---|---|---|
| Limited energy | short battery life, nodes asleep most of the time → high latency | duty cycling, low-power radios, send less |
| Small CPU and memory | slow processing, no heavy protocols or crypto | lightweight OS and protocols (CoAP, MQTT-SN) |
| Low bandwidth, lossy links | low throughput, packet loss, retries | 6LoWPAN compression, mesh routing, local caching |
| Scale (millions of devices) | server and network overload | horizontal platforms, edge aggregation |
| Heterogeneity | integration delays, errors | standards, gateways, semantic models |
| Harsh environment | faults, sensor drift | redundancy, calibration, rugged hardware |
| Security limits | attacks, data leaks | light crypto, secure boot, updates |
| Real-time needs | missed deadlines if cloud is used | edge processing |

**Conclusion:** these constraints trade off latency, accuracy, lifetime and cost; good designs balance them for each application.

### Q9 (A). Illustrate an industrial automation use case using SOA-based IoT architecture. <span class="m">6 Marks</span>

**Use case - predictive maintenance on a bottling line:**

```dot
rankdir=TB; erp[label="ERP (SAP)\nwork orders, spare parts"];mes[label="MES\nproduction schedule"];m[label="SOA middleware\ndiscovery · eventing · service registry · security",fillcolor="#fefcbf",color="#b7791f"];
{erp;mes}->m[label="SOAP / REST",dir=both];
m->{p[label="Smart PLC\ngetState(), stopLine()"];v[label="Vibration sensor\nevent: highVibration"];r[label="Robot\ngetCycleCount()"];l[label="Legacy motor\nvia gateway mediator"]}[label="DPWS / OPC UA",dir=both,fontsize=9];
```

1. Each device **exposes services** (getTemperature, getState, stopLine) and **publishes events**.
2. New devices are found by **WS-Discovery** and registered.
3. The vibration sensor sends a **highVibration** event.
4. Middleware forwards it to the MES/ERP business process.
5. ERP creates a **maintenance work order**, reserves the bearing, and the MES reschedules production; the PLC service slows the line.

**Benefits:** no custom point-to-point integration; devices are plug-and-play; real-time data reaches business systems; the line can be reconfigured easily.

### Q9 (B). Explain how IMC-AESOP moves from Web of Things to Cloud of Things. <span class="m">6 Marks</span>

- **Web of Things (SOCRADES):** devices expose web services (DPWS) and are integrated with the enterprise.
- **IMC-AESOP** goes further for **large process plants** (thousands of devices): devices and their services form a **Cloud of Things**, partly **in-network** (smart devices, PLCs) and partly **in-cloud** (data centres).

```dot
rankdir=TB; e[label="Enterprise systems"];c[label="Cloud: historian, alarms, HMI,\nsimulation, configuration, topology",shape=cylinder];n[label="In-network cloud: smart PLCs, sensors (DPWS, OPC UA)",fillcolor="#fefcbf",color="#b7791f"];p[label="Physical process",shape=box3d,fillcolor="#edf2f7",color="#4a5568"];
e->c[dir=both]; c->n[label="service / event bus",dir=both]; n->p[dir=both];
```

**Key steps:**

1. SCADA/DCS functions become **services** (alarms, control, data management, discovery, lifecycle, HMI, simulation, migration).
2. **Time-critical control** stays near the process; analytics and history run in the cloud.
3. **Event-driven architecture** handles very many events.
4. **Migration** of legacy systems via mediators.

**Result:** scalable, flexible plant-wide monitoring and control integrated with business systems.

### Q10 (A). Apply building automation concepts to improve energy efficiency in a commercial building. <span class="m">6 Marks</span>

**Building: a 10-floor office.**

1. **Occupancy-based HVAC:** PIR/CO₂ sensors per zone; set back temperature in empty rooms and after hours (saves 20–30% HVAC energy).
2. **Demand-controlled ventilation:** fresh-air rate set by CO₂ level instead of a fixed rate.
3. **Lighting control:** occupancy sensors, daylight harvesting (dim near windows), schedules, LED with DALI.
4. **Sub-metering and dashboards:** meters per floor and load; find waste and set targets.
5. **Fault detection and diagnostics:** analytics find stuck dampers or simultaneous heating and cooling.
6. **Optimal start/stop:** start HVAC just in time for occupancy based on weather.
7. **Demand response:** reduce load during grid peaks; use on-site solar and storage.
8. **Integration:** room booking and access control tell HVAC/lighting which rooms are used.

```dot
rankdir=LR; s[label="Sensors\noccupancy, CO₂, temperature,\nlux, meters"];b[label="BMS / IoT platform",fillcolor="#fefcbf",color="#b7791f"];a[label="Actuators\nVAV, chiller, lights"];x[label="Analytics, schedules,\ngrid signals",shape=note,fillcolor="#ffffff",color="#718096"];
s->b->a; x->b[style=dashed];
```

### Q10 (B). Describe the key features of phase one commercial building automation systems. <span class="m">6 Marks</span>

(Phase one = building automation as used today.)

1. **Separate subsystems** - HVAC, lighting, security, fire, lifts from different vendors.
2. **Proprietary or fieldbus protocols** - BACnet, LonWorks, KNX, Modbus, DALI, joined by gateways.
3. **On-premise BMS** - a local server and operator workstation; little remote access.
4. **Schedule and set-point control** - HVAC 8 am – 6 pm, fixed temperatures.
5. **Few, wired sensors** - one thermostat per zone; costly to add more.
6. **Limited data use** - alarms and trends only; no deep analytics.
7. **Reactive maintenance** - faults found by complaints.

```dot
rankdir=TB; b[label="On-premise BMS server + console",fillcolor="#fefcbf",color="#b7791f"];
{h[label="HVAC (BACnet)"];l[label="Lighting (DALI)"];s[label="Security"];f[label="Fire"]}->b[dir=none];
```

**Result:** energy waste, high integration cost, vendor lock-in, weak security.

<div class="part">PART C - Answer ALL (5 × 12 = 60 Marks)</div>

### Q11 (A). Describe M2M towards IoT in the global context. Include technological, economic, and social drivers. <span class="m">12 Marks</span>

**From M2M to IoT:**

- **M2M:** devices send data to one company's server for one purpose (telemetry, SCADA, meters); proprietary, vertical silos.
- **IoT:** billions of things on IP networks; data shared across applications and organisations; horizontal platforms and services.

```dot
rankdir=LR; a[label="Isolated M2M\n(one application)"];b[label="Connected M2M\n(vertical silo)"];c[label="Internet of Things\n(IP, platforms)"];d[label="Web / Cloud of Things\n(web services, AI)"]; a->b->c->d;
```

**1. Technological drivers:**

- Cheap, small, low-power sensors and microcontrollers.
- Low-power radios and networks: BLE, Zigbee/Thread, LoRaWAN, NB-IoT, 5G.
- IPv6 and 6LoWPAN - an address for every thing; CoAP, MQTT.
- Cloud computing, big data and AI for storage and analysis.
- Smartphones as user interfaces and gateways.
- Standards (oneM2M, IETF, 3GPP, W3C).

**2. Economic drivers:**

- Need for efficiency: predictive maintenance, asset tracking, energy saving.
- New business models: **product-as-a-service**, pay per use, data monetisation.
- Falling cost of connectivity and devices.
- Competition and globalisation; global value chains.
- Information marketplaces and platform ecosystems.

**3. Social / societal drivers (global challenges):**

- **Urbanisation** - smart cities for traffic, water, waste.
- **Ageing population** - remote health care and assisted living.
- **Climate and energy** - smart grids, efficient buildings.
- **Food and water security** - precision agriculture.
- **Safety and security** - disaster monitoring.
- Consumer demand for convenience (smart homes, wearables).

**Barriers:** security and privacy, interoperability, regulation, skills.

**Summary:** technology made IoT possible, economics makes it profitable, and social needs make it necessary.

### Q11 (B). Evaluate the emerging industrial structure for IoT. Discuss the roles of device manufacturers, platform providers, and service providers. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-I Q6 (B)</b>. Add the roles and evaluation below.</div>

**Roles:**

| Actor | Role | Examples |
|---|---|---|
| **Device manufacturers** | make sensors, modules, gateways and smart products; embed security and firmware updates; move into services | Bosch, Siemens, Texas Instruments, Quectel |
| **Connectivity providers** | cellular, LPWAN and fixed networks; SIM and device management | Jio, Vodafone, LoRa operators |
| **Platform providers** | horizontal platforms: device registry, data storage, rules, analytics, APIs, security | AWS IoT, Azure IoT Hub, ThingWorx |
| **Service providers / integrators** | build vertical applications and run them for customers (energy, fleet, health); sell outcomes | Accenture, utility service firms, start-ups |
| **Data brokers / analytics firms** | combine and sell information | data marketplaces |

**Evaluation:**

- **Strengths:** specialisation lowers costs; shared platforms make new applications cheap; open APIs create ecosystems.
- **Weaknesses:** platform dominance and lock-in; value captured mostly by platform owners; interoperability gaps; security responsibility spread across many actors.
- **Trend:** device makers and operators move up the stack into platforms and services; platforms move down into edge devices.

### Q12 (A). With a suitable example, explain the working of devices, gateways, and networking in an IoT system. <span class="m">12 Marks</span>

**Example - smart agriculture (greenhouse):**

```dot
rankdir=TB; subgraph cluster_f{label="Field devices";style=rounded; s1[label="Soil moisture"];s2[label="Temp / humidity"];s3[label="Light"];a1[label="Valve actuator",fillcolor="#e6fffa",color="#2c7a7b"];a2[label="Fan",fillcolor="#e6fffa",color="#2c7a7b"]}
m[label="802.15.4 / Zigbee mesh (local network)",shape=plaintext,style=""];
g[label="Gateway\nprotocol translation · filtering · local rules",fillcolor="#fefcbf",color="#b7791f"];c[label="IoT cloud platform\nstorage · analytics · rules · dashboard",shape=cylinder];app[label="Farmer's mobile app"];
{s1;s2;s3}->m[dir=none]; m->{a1;a2}[dir=back]; m->g[dir=both]; g->c[label="4G / NB-IoT / broadband",dir=both]; c->app[dir=both];
```

**1. Devices:**

- Microcontroller (e.g. ARM Cortex-M), sensors, actuators, radio, battery or solar power.
- Sense moisture/temperature every few minutes, sleep in between to save energy, send small readings, and receive commands (open valve).
- Constrained: kB of RAM, low data rate, must run for years.

**2. Gateway:**

- Joins the local sensor network to the Internet.
- **Protocol translation:** Zigbee → MQTT/HTTP over IP.
- **Aggregation and filtering:** averages readings, sends only changes.
- **Local control (edge):** opens the valve if moisture < threshold even if the Internet is down.
- **Security:** device authentication, TLS to the cloud, firewall.
- **Device management:** firmware updates, configuration.

**3. Networking:**

- **Local:** IEEE 802.15.4 / Zigbee or Thread mesh (low power, multi-hop), BLE, Wi-Fi.
- **Wide area:** cellular (4G, NB-IoT, LTE-M), LoRaWAN, broadband, satellite.
- **IP and protocols:** IPv6/6LoWPAN, RPL routing; CoAP (request/response) or MQTT (publish/subscribe).

**Data flow:** sensor reading → mesh → gateway (filter, rule) → MQTT over 4G → cloud (store, analyse, forecast weather) → app alert / automatic irrigation command back to the valve.

**Benefits:** water saving, higher yield, remote monitoring.

### Q12 (B). Propose a knowledge management framework using IoT analytics for a smart enterprise system. <span class="m">12 Marks</span>

**Goal:** turn IoT data into **knowledge** that people and systems use for decisions (DIKW: data → information → knowledge → wisdom).

**Proposed framework (smart manufacturing enterprise):**

```stack
# Knowledge management framework (smart enterprise)
6. Decision and action: dashboards, alerts, ERP/MES workflows, automatic control
5. Knowledge: ontology / knowledge graph, rules, ML models, lessons learnt
4. Analytics: descriptive, diagnostic, predictive, prescriptive
3. Information: cleaned, contextualised data (time, location, asset, units)
2. Data management: time-series DB, data lake, stream processing
1. Data acquisition: sensors, machines, gateways (edge filtering)
Cross-cutting: security, privacy, governance, data quality
```

1. **Acquisition:** machines, energy meters, RFID, environmental sensors; edge gateways filter and time-stamp.
2. **Data management:** stream processing (real-time), data lake (history), metadata catalogue.
3. **Information:** add context - which machine, product, shift; use standard models (SenML, OPC UA information model).
4. **Analytics:** KPIs (OEE), root-cause analysis, failure prediction, optimisation.
5. **Knowledge representation:** ontologies (SSN/SOSA), a knowledge graph linking assets, faults, causes and fixes; rules ("vibration > X and temp > Y → bearing wear"); trained models stored and versioned.
6. **Knowledge use and sharing:** recommendations to operators, automatic work orders, lessons stored back in the knowledge base (feedback loop), search by engineers.

**Example:** vibration data + maintenance history → model predicts bearing failure → knowledge graph links the fault to the fix and spare part → ERP creates a work order → after repair the result updates the model.

**Benefits:** fewer failures, faster decisions, expert knowledge kept when staff leave, continuous improvement. **Challenges:** data quality, semantics across vendors, privacy, skills.

### Q13 (A). Critically evaluate data representation and visualization challenges in large-scale IoT systems. <span class="m">12 Marks</span>

<div class="ref">Write sections 2–3 of <b>CAT-II Q8 (B)</b>. Add the critical evaluation below.</div>

**Representation challenges:**

1. **Volume and velocity** - millions of readings per second; verbose formats (XML) waste bandwidth and storage; binary formats (CBOR) save space but are hard to read and debug.
2. **Heterogeneity** - each vendor uses its own format and units; mapping is costly.
3. **Semantics** - "temp" may be °C or °F, air or water; without metadata and ontologies data cannot be combined reliably, but ontologies are heavy for small devices.
4. **Data quality** - missing, noisy or delayed readings; timestamps from unsynchronised clocks.
5. **Evolution** - formats and device firmware change over 10+ years.

**Visualisation challenges:**

1. **Scale** - plotting millions of points; need aggregation, sampling and drill-down.
2. **Real time** - dashboards must update quickly without overloading servers.
3. **Context** - data must be shown on maps, floor plans or digital twins to be meaningful.
4. **Information overload** - too many alarms; need prioritisation.
5. **Different users** - operators, managers and customers need different views and devices (web, mobile).
6. **Privacy** - views must hide personal data.

**Evaluation:** standards (SenML, JSON-LD, W3C WoT Thing Description) and tools (Grafana, digital twins) help, but no single format suits both tiny devices and analytics; most systems use compact formats at the edge and rich semantic models in the cloud, with gateways translating.

### Q13 (B). Using a real-world example, explain the functional view and deployment view of IoT reference architecture. <span class="m">12 Marks</span>

**Example - smart parking in a city.** Sensors in each parking bay detect a car; drivers see free bays in an app.

**1. Functional view** (functional components grouped by FG):

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="7">
<tr><td colspan="3" bgcolor="#bee3f8">Application: parking app, city dashboard</td></tr>
<tr><td rowspan="5" bgcolor="#fefcbf">Management</td><td bgcolor="#e8f4fd">Process management: billing, enforcement workflow</td><td rowspan="5" bgcolor="#fed7d7">Security<br/>authentication,<br/>keys, trust</td></tr>
<tr><td bgcolor="#e8f4fd">Service organisation: "find a free bay near me"</td></tr>
<tr><td bgcolor="#e8f4fd">Virtual entity: ParkingBay entities, VE resolution</td></tr>
<tr><td bgcolor="#e8f4fd">IoT service: bay-occupancy service, resolution</td></tr>
<tr><td bgcolor="#e8f4fd">Communication: 802.15.4 hop, IPv6, end-to-end</td></tr>
<tr><td colspan="3" bgcolor="#c6f6d5">Device: magnetometer bay sensors</td></tr></table>>];
```

- **Device FG:** magnetic sensors detect a car.
- **Communication FG:** hop-to-hop (802.15.4 mesh), network (6LoWPAN/IPv6), end-to-end (CoAP).
- **IoT service FG:** each sensor's occupancy service; resolution finds services by location.
- **VE FG:** "ParkingBay 17" virtual entity linked to its sensor service; app queries VEs, not devices.
- **Service organisation:** composes "free bays within 500 m".
- **Process management:** billing and enforcement when time expires.
- **Management and security:** device configuration, faults; authentication of drivers and devices.

**2. Deployment and operational view** (where things run):

```dot
rankdir=LR; s[label="Bay sensors"];g[label="Street gateway",fillcolor="#fefcbf",color="#b7791f"];c[label="City cloud\nservices · VE resolution\nDB · billing",shape=cylinder];d[label="Driver app"];e[label="Enforcement tablets"];
s->g[label="802.15.4 mesh"]; g->c[label="3G / 4G"]; c->{d;e};
```

- Sensors: battery powered, report on change, sleep otherwise.
- Gateways on street lamps: protocol translation, caching for sleeping sensors.
- Cloud: IoT services, resolution, data storage, analytics (occupancy prediction), billing.
- Choices made here: link technologies, where resources and data live, redundancy and scaling.

**Summary:** the functional view says *what* components exist; the deployment view says *where* they run and how they are connected.

### Q14 (A). Explain IoT implementation examples in industrial automation. Discuss the need for SOA-based architectures. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b>. Add the examples and the need below.</div>

**Examples:**

1. **Predictive maintenance** - vibration and temperature sensors on motors; analytics raise work orders in ERP.
2. **Production tracking** - RFID and machine counters update MES in real time.
3. **Energy monitoring** - meters per machine; schedule energy-heavy jobs off-peak.
4. **Plug-and-produce** - a new robot cell is discovered and configured automatically.
5. **Remote monitoring** - pipelines, wind farms, oil wells (IMC-AESOP).
6. **Quality control** - camera and sensor data linked to each product.

**Need for SOA-based architectures:**

1. Traditional ISA-95 pyramid is **rigid**: data passes level by level through proprietary interfaces.
2. **Interoperability** - many vendors and protocols must work together.
3. **Flexibility** - production lines change often; services allow reconfiguration without rewiring software.
4. **Vertical integration** - ERP/MES need real-time shop-floor data.
5. **Reuse** - device functions used by many applications.
6. **Scalability** - thousands of devices handled by discovery and eventing.
7. **Lower engineering cost** and faster commissioning.

### Q14 (B). Analyze the SOCRADES architecture and explain how it enables enterprise-level integration. <span class="m">12 Marks</span>

<div class="ref">Write <b>CAT-II Q7 (B)</b>. Add the analysis below.</div>

**SOCRADES Integration Architecture (SIA) - layers:**

| Layer | Services |
|---|---|
| Devices | DPWS / REST devices; legacy devices through **service mediators** |
| Device services | **discovery** (WS-Discovery), device monitoring, **service lifecycle management** (deploy new services to devices) |
| Platform abstraction | uniform interface over different device protocols |
| Middleware / business services | **service catalogue** (types and instances), service composition, **eventing** and buffering, business process monitoring |
| Enterprise integration | web-service connectors to **ERP and MES** (e.g. SAP) |
| Cross-cutting | security (authentication, access control), management |

**How it enables enterprise integration:**

1. A device joins and announces itself → registered in the catalogue.
2. Its services (getStatus, startJob) become web services callable by ERP/MES.
3. Device events (alarms, counts) are pushed to subscribers and can start business processes (BPEL).
4. Enterprise applications query the catalogue and compose device services.
5. Example: machine availability changes → production planning in ERP is updated automatically.

**Analysis:**

- **Strengths:** loose coupling, standard web services, real-time business visibility, plug-and-play devices.
- **Limits:** SOAP/DPWS heavy for very small devices (led to REST/CoAP), performance at large scale, security in safety-critical plants - later addressed by IMC-AESOP and OPC UA.

### Q15 (A). With a suitable architecture diagram, explain the implementation of IoT-based commercial building automation. <span class="m">12 Marks</span>

```stack
# IoT-based commercial building automation architecture
Applications: BMS dashboard, occupant app, energy analytics, fault detection (FDD), digital twin, demand response, maintenance
Cloud / edge IoT platform: device registry, time-series DB, rules, ML models, APIs (REST / MQTT), security, semantic tags (Brick / Haystack)
Building network: converged IP (Ethernet, Wi-Fi, Thread, LoRa) + edge gateways (BACnet / Modbus / KNX / DALI ↔ MQTT)
Field: occupancy, CO₂, temperature and lux sensors, smart meters, VAV boxes, chillers, smart lights, access readers, EV chargers
```

**Implementation steps:**

1. **Survey and plan** - zones, existing BACnet/DALI systems, energy baseline.
2. **Install sensors** - wireless occupancy, CO₂, temperature and sub-meters per zone.
3. **Edge gateways** - connect legacy controllers; translate to MQTT/REST; run local rules.
4. **Converged IP network** with VLANs and security.
5. **Cloud platform** - store data with semantic tags, run analytics and ML.
6. **Applications** - control strategies, dashboards, occupant app, alarms.
7. **Integrate** with access control, room booking and the utility (demand response).
8. **Commission and optimise** continuously.

**Example functions:** empty meeting room → HVAC set back and lights off; fan vibration predicts failure → work order; grid peak → pre-cool and dim lights; floor-use analytics → space consolidation.

**Benefits:** 20–30% energy saving, better comfort, lower maintenance cost, remote management of many buildings.
**Challenges:** cyber-security, occupant privacy, legacy integration, cost and skills.

### Q15 (B). Explain commercial building automation with reference to phase one systems used today. <span class="m">12 Marks</span>

**Commercial building automation:** central, automatic control of a building's services - HVAC, lighting, security and access, fire safety, lifts and energy - by a **building management system (BMS)** to keep occupants comfortable and safe at low cost. Buildings use about 40% of energy, so this matters greatly.

**Typical structure:**

```stack
# BMS levels
Management level: BMS server, operator workstation, trend logs
Automation level: DDC controllers, PLCs (BACnet MS/TP, LonWorks)
Field level: thermostats, valves, dampers, relays, meters
```

**Phase one (systems used today):**

1. **Siloed subsystems** - HVAC, lighting, security and fire installed by different vendors, each with its own controllers and screens.
2. **Protocols** - BACnet, LonWorks, KNX, Modbus, DALI; gateways between them; little IP integration.
3. **Schedule and set-point control** - fixed timetables, not real occupancy.
4. **On-premise BMS** - local server, limited remote access.
5. **Limited sensing** - one thermostat per zone, wired, expensive to add.
6. **Limited data use** - monitoring and alarms only.
7. **Manual operation and reactive maintenance.**

**Example:** an office tower where HVAC (BACnet) runs 8 am–6 pm on every floor, lighting is on relays, and security is a separate system; empty floors are cooled and lit; faults are found by complaints.

**Problems:**

- Energy waste (empty rooms, heating and cooling fighting each other).
- High integration cost and vendor lock-in.
- Poor visibility across buildings; no analytics.
- Occupants have little control.
- Weak cyber-security on old protocols.

**Way forward (phase two):** converged IP networks, dense wireless sensors, cloud analytics, occupant apps and grid interaction.
