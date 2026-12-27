<div class="pb"></div>

## IoT - CAT-II Question Paper - Max. Marks 50

<div class="paper">Date: 19-11-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO3: IoT reference model & architecture · CO4: industrial automation</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define the IoT domain model. List its main entities. <span class="m">2 Marks</span>

The **domain model** describes the main concepts of an IoT system and how they relate, independent of technology.
**Entities:** user, physical entity, virtual entity, augmented entity, device (sensor, actuator, tag), resource, service.

### Q2. What is the purpose of the IoT information model? <span class="m">2 Marks</span>

It defines the **structure of IoT information** - virtual entities, their attributes, values with metadata, and links to the services that provide them - so components can **exchange and understand data consistently**.

### Q3. List any two technical design constraints in IoT. <span class="m">2 Marks</span>

1. **Limited energy and computing** on devices (battery for years, kB of RAM).
2. **Constrained, unreliable links** (low bandwidth, loss, 127-byte frames, sleeping nodes).

### Q4. What is SOCRADES? State its objective. <span class="m">2 Marks</span>

**SOCRADES** is a European project that brings **SOA and web services (DPWS) to industrial devices**.
**Objective:** integrate shop-floor devices directly with ERP/MES - the **enterprise-integrated Web of Things**.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the IoT domain model with a neat diagram. <span class="m">6 Marks</span>

```dot
rankdir=TB; u[label="User\n(human or software)"];
s[label="Service"];ve[label="Virtual Entity"];pe[label="Physical Entity"];r[label="Resource"];d[label="Device\n(sensor · actuator · tag)"];
u->s[label="invokes"]; u->pe[label="interacts with"]; s->ve[label="relates to"]; ve->pe[label="represents"]; s->r[label="exposes"]; r->d[label="hosted on"]; d->pe[label="monitors / acts on"];
ae[label="Augmented Entity = VE + PE",shape=note,fillcolor="#fffbea",color="#b7791f"]; {rank=same;ve;pe;ae}
```

- **User:** a person or software agent wanting to interact with a physical entity.
- **Physical entity:** a real object of interest (room, pallet, patient).
- **Virtual entity:** its digital representation (record, model).
- **Augmented entity:** PE plus VE.
- **Device:** sensor (measures), actuator (changes), tag (identifies).
- **Resource:** software giving data or actuation, on the device or in the network.
- **Service:** standard interface (e.g. REST) exposing resources, linked to VEs.

The user reaches the physical entity through services → resources → devices.

### Q5 (B). Explain the IoT information model and the functional model. <span class="m">6 Marks</span>

**Information model:**

```dot
rankdir=LR; node[shape=record];
ve[label="Virtual Entity|identifier, entityType"];at[label="Attribute|name, type"];v[label="Value"];md[label="MetaData|name, type, value"];as[label="Association"];sd[label="Service Description"];
ve->at[label="1 .. *",arrowhead=diamond,dir=back]; at->v[label="1 .. *"]; v->md[label="0 .. *"]; ve->as[label="0 .. *"]; as->sd;
```

- A VE has an id, a type and attributes (room: temperature).
- Values carry metadata (unit, accuracy, time).
- An **association** links an attribute to the service that provides it.

**Functional model - functionality groups:**

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="8">
<tr><td colspan="4" bgcolor="#bee3f8">Application</td></tr>
<tr><td rowspan="4" bgcolor="#fefcbf">Management</td><td colspan="2" bgcolor="#e8f4fd">Process management</td><td rowspan="4" bgcolor="#fed7d7">Security</td></tr>
<tr><td colspan="2" bgcolor="#e8f4fd">Service organisation</td></tr>
<tr><td bgcolor="#e8f4fd">Virtual entity</td><td bgcolor="#e8f4fd">IoT service</td></tr>
<tr><td colspan="2" bgcolor="#e8f4fd">Communication</td></tr>
<tr><td colspan="4" bgcolor="#c6f6d5">Device</td></tr></table>>];
```

- **Device:** sensing, actuation, processing.
- **Communication:** hop-to-hop, network, end-to-end.
- **IoT service:** services and their discovery.
- **Virtual entity:** VE access and resolution.
- **Service organisation:** composition and orchestration.
- **Process management:** link to business processes.
- **Management** and **security:** across all groups.

### Q6 (A). Explain the communication model of the IoT reference model. <span class="m">6 Marks</span>

It describes how entities talk across **mixed networks**, based on the OSI stack adapted for constrained devices.

```stack
# Interoperability stack
End-to-end (application)
Network and ID (routing, identifiers)
Link (802.15.4, BLE, Wi-Fi, 4G)
Physical
```

```dot
rankdir=LR; subgraph cluster_c{label="Constrained network (802.15.4, 6LoWPAN)";style=rounded; d1[label="Device"];d2[label="Device"]}
g[label="Gateway",fillcolor="#fefcbf",color="#b7791f"];
subgraph cluster_u{label="Unconstrained network (Internet)";style=rounded; s[label="Server"]}
d1->d2[label="hop",dir=none]; d2->g[dir=none]; g->s[penwidth=2.5,dir=none];
```

1. **Hop-to-hop:** framing, MAC and local reliability over many link types.
2. **Network and ID:** routing across networks; **identifiers separate from locators** for mobility; IPv6/6LoWPAN; gateways join constrained and normal networks.
3. **End-to-end:** reliable transport, protocol translation at gateways (CoAP ↔ HTTP), caching for sleeping nodes, end-to-end security.
4. **Patterns:** request/response, publish/subscribe, notification.

### Q6 (B). Compare the functional view and the information view of the IoT reference architecture. <span class="m">6 Marks</span>

| Basis | Functional view | Information view |
|---|---|---|
| Concern | what functions and components | what information and how it flows |
| From | functional model | information model |
| Elements | functional components in groups (IoT service, VE resolution…) | VE, service and resource descriptions, values, metadata |
| Shows | components and interfaces | information life cycle; push, request/response, subscribe/notify, publish/subscribe |
| Example | VE resolution finds the service giving room 3's temperature | 23 °C for room 3 is pushed every minute to subscribers |

The functional view says **which component** acts; the information view says **which data** moves between them.

### Q7 (A). Explain service-oriented architecture-based device integration in industrial automation. <span class="m">6 Marks</span>

**Problem:** the ISA-95 pyramid (devices → PLC/SCADA → MES → ERP) uses proprietary fieldbuses and custom gateways, so integration is rigid and costly.

**SOA approach:** each device exposes its functions as **web services**; enterprise applications discover and call them directly - a flat network of services.

```dot
rankdir=TB; e[label="ERP / MES / business processes"];m[label="Middleware: discovery, eventing, device management, security",fillcolor="#fefcbf",color="#b7791f"];
e->m[label="SOAP / REST",dir=both]; m->{p[label="Smart PLC"];r[label="Robot"];s[label="Sensor"];l[label="Legacy device\n+ gateway"]}[label="DPWS / OPC UA / REST",dir=both];
```

**Technologies:** DPWS (WS-Discovery, WS-Eventing on devices), OPC UA, REST/CoAP.

**Benefits:** plug-and-play devices, reuse of device functions, real-time data in ERP, easy reconfiguration, lower cost.
**Challenges:** real-time needs, device limits, security, legacy equipment.

### Q7 (B). Explain how SOCRADES realizes the enterprise-integrated Web of Things. <span class="m">6 Marks</span>

**Aim:** let enterprise applications use devices as easily as web services.

```dot
rankdir=TB; e[label="ERP / MES / dashboards"];m[label="SIA middleware\ndevice management · discovery · service catalogue\nbusiness process monitoring · security",fillcolor="#fefcbf",color="#b7791f"];
d[label="DPWS devices"];l[label="Legacy devices"];
e->m[label="web services",dir=both]; m->d[label="DPWS / REST",dir=both]; m->l[label="service mediator",dir=both];
```

1. **Devices offer services** via DPWS or REST; legacy devices are wrapped by a mediator.
2. **Discovery:** devices announce themselves and are registered in a service catalogue.
3. **Eventing:** devices publish events that the middleware forwards to business processes.
4. **Management:** device life cycle, updates, monitoring.
5. **Process integration:** BPEL processes call device services; ERP sees real-time data.
6. **Security** and **web mashups** (devices as web resources).

Result: devices become first-class parts of enterprise IT.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the IoT reference architecture: functional view, information view, deployment and operational view, and other relevant architectural views. <span class="m">12 Marks</span>

A **reference architecture** is described by **views** (structure) and **perspectives** (qualities).

**1. Functional view:**

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="7">
<tr><td colspan="3" bgcolor="#bee3f8">Application</td></tr>
<tr><td rowspan="5" bgcolor="#fefcbf">Management<br/>configuration, fault,<br/>member, reporting,<br/>state</td><td bgcolor="#e8f4fd">Process management: modelling, execution</td><td rowspan="5" bgcolor="#fed7d7">Security<br/>authentication,<br/>authorisation,<br/>keys, trust,<br/>identity</td></tr>
<tr><td bgcolor="#e8f4fd">Service organisation: orchestration, composition</td></tr>
<tr><td bgcolor="#e8f4fd">Virtual entity: VE resolution, VE monitoring, VE service</td></tr>
<tr><td bgcolor="#e8f4fd">IoT service: IoT service, IoT service resolution</td></tr>
<tr><td bgcolor="#e8f4fd">Communication: hop-to-hop, network, end-to-end</td></tr>
<tr><td colspan="3" bgcolor="#c6f6d5">Device</td></tr></table>>];
```

- IoT service FG: IoT service and service resolution (discovery, lookup).
- VE FG: VE resolution, VE and service monitoring, VE service.
- Communication FG: hop-to-hop, network, end-to-end.

**2. Information view:**

- Information described: VE, service and resource descriptions, associations.
- Handling: collect, store, filter, aggregate, delete.
- Flow patterns: push, request/response, subscribe/notify, publish/subscribe.

```mermaid
sequenceDiagram
  participant A as Application
  participant V as VE service
  participant R as VE resolution
  participant S as IoT service
  participant D as Device
  A->>V: subscribe(temperature of Room 3)
  V->>R: find services for Room 3
  R-->>V: temperature service
  V->>S: subscribe
  S->>D: read sensor
  D-->>S: 23.4 °C
  S-->>A: notify(23.4 °C, 10:05)
```

**3. Deployment and operational view:** maps components to devices, gateways, edge servers and cloud; decides link technologies, where resources and data live, and where resolution and analytics run.

```dot
rankdir=LR; s[label="Parking sensors"];g[label="Gateway",fillcolor="#fefcbf",color="#b7791f"];c[label="Cloud: services,\nresolution, DB",shape=cylinder];a[label="App"];
s->g[label="802.15.4"]; g->c[label="3G"]; c->a;
```

**4. Other views and perspectives:**

- **Physical entity view** - which objects matter and where sensors sit.
- **Context view** - stakeholders and external systems.
- **Perspectives:** evolution and interoperability; availability and resilience; trust, security and privacy; performance and scalability.

**Summary:** functional = what components; information = which data; deployment = where; perspectives = how well.

### Q8 (B). Discuss the real-world design constraints of IoT: technical design constraints, and data representation and visualisation. <span class="m">12 Marks</span>

**1. Technical design constraints:**

| Constraint | Design response |
|---|---|
| Small MCUs, kB RAM | light OS (Contiki, RIOT), compact protocols (CoAP, MQTT-SN) |
| Energy (battery for years) | duty cycling, sleep, low-power radio, send less |
| Lossy, low-bandwidth links | 6LoWPAN compression, retries, mesh routing (RPL) |
| Accuracy, latency, reliability needs | suitable sensors and networks, redundancy |
| Security with weak hardware | light crypto, secure boot, key management |
| Scale and many vendors | standards, gateways, device management |
| Harsh, remote sites | rugged hardware, over-the-air updates |
| Low unit cost | simple devices, intelligence in gateway/cloud |
| Real-time control | edge processing, time-synchronised networks |

**2. Data representation:**

- Data must be compact yet self-describing.
- Formats: CSV, **XML** (EXI compressed), **JSON**, **CBOR** (binary JSON), **SenML** (name, unit, value, time).
- *SenML:* `[{"bn":"urn:dev:mac:0024befffe804ff1/","n":"temp","u":"Cel","v":23.1}]`
- Semantics: units, metadata, ontologies (SSN/SOSA), linked data (JSON-LD).
- Handling: aggregation, compression, edge filtering, time-stamping.

**3. Visualisation:**

- Purpose: make large, fast data understandable for monitoring and decisions.
- Techniques: time-series charts, gauges and KPIs, **heat maps**, **GIS maps**, dashboards with alarms, digital-twin views.
- Needs: real-time updates, drill-down, clear alarms, web and mobile access.
- Tools: Grafana, Kibana, ThingSpeak, Node-RED.
- *Example:* a building dashboard with a temperature heat map, hourly energy chart and CO₂ alerts.

### Q9 (A). Explain IMC-AESOP: from the Web of Things to the Cloud of Things, with its architecture. <span class="m">12 Marks</span>

**IMC-AESOP** (2010–2013) applied SOA and cloud ideas to **large process plants** (oil and gas, mining, district heating) to build next-generation **SCADA/DCS**.

**Web of Things → Cloud of Things:** SOCRADES made devices web services; IMC-AESOP treats thousands of devices and their services as a **cloud of services** - partly in the devices ("in-network cloud") and partly in data centres ("in-cloud") - that can be composed and scaled.

```dot
rankdir=TB; e[label="Enterprise (ERP, BI)"];
c[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="6"><tr><td colspan="5" bgcolor="#bee3f8"><b>Cloud services</b></td></tr><tr><td bgcolor="#e8f4fd">Historian</td><td bgcolor="#e8f4fd">Alarms</td><td bgcolor="#e8f4fd">Configuration</td><td bgcolor="#e8f4fd">HMI</td><td bgcolor="#e8f4fd">Simulation</td></tr><tr><td bgcolor="#e8f4fd">Topology</td><td bgcolor="#e8f4fd">Model</td><td bgcolor="#e8f4fd">Lifecycle</td><td bgcolor="#e8f4fd">Discovery</td><td bgcolor="#e8f4fd">Migration</td></tr></table>>];
n[label="In-network cloud: smart PLCs, sensors (DPWS / OPC UA)",fillcolor="#fefcbf",color="#b7791f"];p[label="Physical plant",shape=box3d,fillcolor="#edf2f7",color="#4a5568"];
e->c[dir=both]; c->n[label="service / event bus",dir=both]; n->p[dir=both];
```

**Service groups:** alarms; configuration and deployment; control; data management (historian, event processing); discovery; lifecycle; HMI; model and topology; migration of legacy systems; simulation; security.

**Features:**

- Event-driven SOA at very large scale (millions of events).
- Time-critical control near the process; heavy analytics in the cloud.
- DPWS and OPC UA; gateways for legacy systems.
- Integration with ERP; real-time KPIs.
- A migration path from old DCS/SCADA.

**Use cases:** district heating (Finland), mining lubrication (LKAB), energy optimisation.
**Benefits:** flexible, scalable, faster engineering, lower cost, better decisions.

### Q9 (B). Compare the SOCRADES and IMC-AESOP architectures for industrial automation. <span class="m">12 Marks</span>

```dot
rankdir=TB;
subgraph cluster_s{label="SOCRADES";style=rounded; s1[label="ERP / MES"];s2[label="SIA middleware"];s3[label="DPWS devices + gateways"]; s1->s2[label="web services",dir=both]; s2->s3[label="DPWS / REST",dir=both]}
subgraph cluster_i{label="IMC-AESOP";style=rounded; i1[label="Enterprise"];i2[label="Cloud services\n(historian, alarms, HMI)"];i3[label="In-network cloud devices\n(DPWS, OPC UA)"]; i1->i2[dir=both]; i2->i3[label="event bus",dir=both]}
```

| Basis | SOCRADES | IMC-AESOP |
|---|---|---|
| Paradigm | enterprise-integrated Web of Things | Cloud of Things |
| Goal | connect shop-floor devices to enterprise apps | next-generation SCADA/DCS |
| Domain | discrete manufacturing | process industry |
| Scale | hundreds of devices | tens of thousands |
| Technology | DPWS, REST, SIA middleware | DPWS, OPC UA, event bus, cloud |
| Services located | devices + middleware | in-network + in-cloud |
| Control | stays in PLCs | monitoring and control as services |
| Events | WS-Eventing | large-scale CEP |
| Legacy | service mediators | mediators + migration strategy |
| Analytics | process monitoring | historian, simulation, prediction |

**Similarities:** SOA down to devices; integration from field to ERP; plug-and-play discovery; gateways for legacy devices; security.

**Conclusion:** SOCRADES showed how to connect devices to the enterprise; IMC-AESOP showed plant-wide monitoring and control at large scale using cloud services.
