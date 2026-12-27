<div class="pb"></div>

# 3. IoT Architecture (45125C09)

## CAT-I Question Paper - Max. Marks 50

<div class="paper">Date: 08-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: M2M to IoT, market view · CO2: architecture & technology fundamentals</div>

<div class="part">PART A - Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define Machine-to-Machine (M2M) communication. List its key characteristics. <span class="m">2 Marks</span>

**M2M** is communication between devices and a remote server **without human help**, e.g. smart meters.
**Characteristics:** automatic; one application per solution (vertical); proprietary protocols; small data volumes; many low-cost, low-power devices.

### Q2. What is an IoT value chain? Mention its main stages. <span class="m">2 Marks</span>

The **IoT value chain** is the series of steps by which data from things becomes business value, each actor adding value.
**Stages:** inputs (sensors, data) → production/processing → packaging (information products) → distribution and marketing.

### Q3. List any four main design principles of an IoT architecture. <span class="m">2 Marks</span>

1. Interoperability (open standards).
2. Scalability.
3. Security and privacy by design.
4. Modular, loosely coupled layers.

### Q4. What is Everything as a Service (XaaS)? Give one example. <span class="m">2 Marks</span>

**XaaS** delivers any capability - infrastructure, platform, software, data or sensing - **on demand over the network as a paid service**.
**Example:** Sensing-as-a-Service - a city sells its traffic and air-quality sensor data through APIs.

<div class="part">PART B - Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the evolution from M2M to IoT in the global context. <span class="m">6 Marks</span>

**Background:** M2M began with telemetry and SCADA: devices sent data by SMS/GPRS or fieldbus to one company's server.

**Drivers:**

1. **Technology:** cheap sensors, low-power radios (BLE, LoRa, NB-IoT), IPv6, cloud and big data.
2. **Global challenges:** urbanisation, ageing, climate, energy and food security need smart grids, cities and health care.
3. **Business:** selling services instead of products; data as an asset.
4. **Standards:** ETSI M2M, oneM2M, IETF (6LoWPAN, CoAP), 3GPP.

```dot
rankdir=LR; a[label="Isolated M2M\n(one application)"];b[label="Connected M2M\n(vertical silo)"];c[label="Internet of Things\n(IP, shared platforms)"];d[label="Web / Cloud of Things\n(web services, AI)"]; a->b->c->d;
```

**Key shifts:** vertical silos → horizontal platforms; proprietary → open IP; connectivity → data; one stakeholder → many.

### Q5 (B). Differentiate M2M and IoT with respect to their characteristics. <span class="m">6 Marks</span>

| Characteristic | M2M | IoT |
|---|---|---|
| Scope | device-to-server for one task | global network of things, people and data |
| Architecture | vertical silo | horizontal layered platforms |
| Openness | proprietary | open standards, APIs |
| Protocols | SMS, GPRS, Modbus | IPv6, 6LoWPAN, CoAP, MQTT |
| Data | one application | shared and combined |
| Devices | few types | billions, varied |
| Business | sell connectivity | sell services and data |
| Example | utility meter reading | smart city |

M2M is the foundation of IoT; IoT adds Internet technologies and data sharing.

### Q6 (A). Explain the M2M and IoT value chains with diagrams. <span class="m">6 Marks</span>

**M2M value chain** (inside one company):

```dot
rankdir=LR; node[shape=cds,fillcolor="#e8f4fd",margin="0.18,0.08"];
a[label="Inputs\n(devices)"];b[label="Production\n(network, platform)"];c[label="Processing\n(data aggregated)"];d[label="Packaging\n(one application)"];e[label="Distribution\n(operators, resellers)"];f[label="Marketing\n(end user)"];
a->b->c->d->e->f[style=invis];
```

Value comes from connectivity and one application.

**IoT value chain** (data-centred, across companies):

```dot
rankdir=LR; node[shape=cds,fillcolor="#e6fffa",color="#2c7a7b",margin="0.18,0.08"];
a[label="Inputs\nsensors, open data,\ncorporate, web data"];b[label="Production / Processing\ncollect, store,\nclean, analyse"];c[label="Packaging\ninformation products\nfrom many sources"];d[label="Distribution & Marketing\napps, APIs,\nmarketplaces"];
a->b->c->d[style=invis];
```

**Difference:** in IoT, **data is the product**; inputs come from many sources; new actors (data brokers, platforms, app developers) add value, and the same data serves many applications.

### Q6 (B). Describe the emerging industrial structure for IoT. <span class="m">6 Marks</span>

The market is moving from **vertical integration** to **horizontal layers**, each served by specialists working through standards and APIs.

```stack
# Emerging IoT industrial structure
Applications and services (energy, health, city)
Data, analytics, marketplaces, data brokers
Horizontal IoT platforms / cloud (XaaS)
Connectivity: cellular, LPWAN, fixed
Devices, sensors, modules, gateways
```

**Features:**

1. Shared horizontal platforms lower the cost per application.
2. New actors: platform providers (AWS, Azure), data brokers, analytics firms.
3. Ecosystems and open-source communities instead of single suppliers.
4. Information marketplaces for trading data.
5. Governments: open data, smart-city programmes, privacy rules.
6. Operators move up to platforms and managed services.
7. Network effects can create dominant global players.

### Q7 (A). Explain the IoT architecture outline and its needed capabilities. <span class="m">6 Marks</span>

```stack
# IoT architecture outline (ETSI M2M)
Application domain: business applications, analytics, ERP
Network domain: access and core network, M2M service capabilities, management
Device and gateway domain: sensors, M2M area network, gateways
```

**Needed capabilities:**

1. Device management (provisioning, firmware updates).
2. Connectivity over many link types, IP end to end.
3. Data management (collection, storage, metadata).
4. Abstraction - devices as resources/services.
5. Discovery and lookup.
6. Security, privacy and trust.
7. Analytics and business integration.
8. Scalability and self-management.
9. Semantic interoperability.

### Q7 (B). Explain the role of devices and gateways in M2M and IoT. <span class="m">6 Marks</span>

**Devices:** sensors, actuators and tags with a microcontroller, memory, power and radio. They sense or act, do simple processing, communicate, save power and hold security keys. Limits: small CPU, kB of RAM, battery for years.

**Gateways** link the local device network (Zigbee, BLE, Modbus) to the Internet.

```dot
rankdir=LR; s[label="Sensors /\nactuators"];g[label="Gateway\ntranslate · filter · secure",fillcolor="#fefcbf",color="#b7791f"];c[label="IoT cloud",shape=cylinder];
s->g[label="Zigbee / BLE"]; g->c[label="Cellular / Ethernet"];
```

**Gateway functions:**

1. Protocol translation (Zigbee → MQTT/IP).
2. Aggregation and filtering of data.
3. Local decisions when the cloud is unreachable (edge computing).
4. Security (firewall, VPN).
5. Device management proxy.

In M2M, devices often talk directly to one server; in IoT, devices speak IP and gateways become smart edge nodes serving many applications.

<div class="part">PART C - Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the M2M to IoT market perspective: definitions, M2M and IoT value chains and global information monopolies. <span class="m">12 Marks</span>

**1. Definitions:**

- **Value chain:** activities a firm performs to deliver a product, each adding value (Porter).
- **Global value chain:** the activities spread across firms and countries.
- **M2M market:** revenue from modules, SIMs, connectivity and one application.
- **IoT market:** revenue from data, platforms, analytics and services.

**2. M2M value chain** (vertical, one purpose):

```dot
rankdir=LR; node[shape=cds,fillcolor="#e8f4fd",margin="0.18,0.08"];
a[label="Inputs"];b[label="Production"];c[label="Processing"];d[label="Packaging"];e[label="Distribution"];f[label="Marketing"]; a->b->c->d->e->f[style=invis];
```

Sensors and SIMs → network and platform → usable data → one application → sold as a bundle.

**3. IoT value chain** (information-centred):

```dot
rankdir=LR; node[shape=cds,fillcolor="#e6fffa",color="#2c7a7b",margin="0.18,0.08"];
a[label="Inputs"];b[label="Production / Processing"];c[label="Packaging"];d[label="Distribution & Marketing"]; a->b->c->d[style=invis];
```

- **Inputs:** sensors, open government data, corporate data, web/social data.
- **Processing:** collect, clean, store and analyse in platforms.
- **Packaging:** information products combining many sources (traffic app = road sensors + phone GPS + weather).
- **Distribution:** apps, dashboards, APIs, data marketplaces.

**4. Actors in the information-driven global chain:** chip and sensor makers → device makers → network operators → data platforms → information service providers → end users (who also supply data).

**5. Global information monopolies:**

- Firms that control huge data and platforms (search, social, cloud, mobile OS) extend into IoT.
- **Network effects:** more users → more data → better services → more users.
- **Effects:** lock-in, entry barriers, value concentrated in few firms, privacy and data-sovereignty worries.
- **Responses:** open standards, open data, data portability (GDPR, EU Data Act), competition law, regional data spaces.

**Summary:** value moves from selling devices and connections to selling information and services.

### Q8 (B). Describe the M2M to IoT vision with a use-case example and the differing characteristics. <span class="m">12 Marks</span>

**Vision:** billions of identified objects that **sense, communicate, compute and act**, linked to information systems and reusable by many applications to give smart services.

Key elements:

1. Everything connected by IP and web technologies.
2. Horizontal platforms instead of silos.
3. Data and services shared across organisations.
4. Physical events feeding business processes in real time.
5. Context-aware, autonomous systems.

**Use case - remote elderly care:**

```dot
rankdir=TB; h[label="Home: wearable, bed sensor,\ndoor sensor, smart meter"];g[label="Home gateway",fillcolor="#fefcbf",color="#b7791f"];p[label="IoT platform",shape=cylinder];
h->g[label="BLE / Zigbee"]; g->p[label="4G"]; p->{hs[label="Hospital"];fa[label="Family app"];em[label="Emergency service"]};
```

- **M2M style:** one vendor's panic button calls one monitoring centre; data used once; hard to extend.
- **IoT style:** sensors from many vendors feed a shared platform; combined data detects anomalies (no kitchen activity in the morning); the same data serves the hospital, family and emergency services through APIs with consent; new services are easy to add.

**Differing characteristics:**

| | M2M | IoT |
|---|---|---|
| Hardware, protocols | specialised, proprietary | general devices, IP, web |
| Data | single purpose, silos | shared, big-data and AI analytics |
| Applications | point solutions | multi-application, cross-domain |
| Integration | standalone | enterprise, cloud, social |
| Business | one company | ecosystem, XaaS models |

**Challenges:** security, privacy, interoperability, scale, energy, regulation.

### Q9 (A). Explain how an IoT architecture is built: design principles, capabilities, outline and standards. <span class="m">12 Marks</span>

**1. Approach:** start from requirements (functional and non-functional), use a **reference model** (domain, information, functional, communication models) and a **reference architecture** (views and perspectives), then build the concrete system.

**2. Design principles:** interoperability; scalability; security and privacy by design; loose coupling; abstraction of heterogeneity; energy awareness; reuse of data across applications; support for long device lifetimes.

**3. Capabilities:** device management; connectivity; data management; abstraction; discovery; security and trust; analytics and business integration; self-management; semantic interoperability.

**4. Outline:**

```stack
# IoT architecture outline
Application domain: applications, analytics, ERP
Network domain: networks, IoT service capabilities
Device and gateway domain: sensors, area network, gateway
```

Layers: devices and gateways → communication (IP, CoAP/MQTT) → service and data management → applications, with security and management across all.

**5. Standards:**

| Area | Standards |
|---|---|
| Service layer | ETSI M2M, oneM2M |
| Network | IETF IPv6, 6LoWPAN, RPL, CoAP; MQTT |
| Link | IEEE 802.15.4, Wi-Fi, BLE, LoRaWAN, NB-IoT |
| Web of Things | W3C WoT, SSN ontology |
| Device management | OMA LwM2M |
| Architecture | IoT-A, ITU-T Y.2060, ISO/IEC 30141 |
| Industrial | OPC UA, RAMI 4.0 |

**Why standards:** interoperability, lower cost, less lock-in. Problem: too many competing standards.

### Q9 (B). Discuss M2M and IoT technology fundamentals: networking, data management, business processes, XaaS and analytics. <span class="m">12 Marks</span>

**1. Devices and gateways:** sensors and actuators with microcontrollers; gateways translate protocols, filter data, decide locally and secure the link.

**2. Networking:**

- **Local:** 802.15.4 (Zigbee, Thread, 6LoWPAN), BLE, Wi-Fi, Modbus, BACnet.
- **Wide area:** cellular (LTE-M, NB-IoT, 5G), LPWAN (LoRaWAN, Sigfox), broadband, satellite.
- **IP:** IPv6, 6LoWPAN, RPL; CoAP, MQTT, HTTP.

**3. Data management:** IoT data is large, fast, varied, time-stamped and noisy. Life cycle: generate → collect → filter → store → analyse → archive. Tools: time-series and NoSQL databases, data lakes, stream processing.

**4. Business processes:** real-world events enter processes directly - a cold-chain sensor re-routes a shipment; RFID updates ERP stock. Needs integration middleware (SOA, REST APIs).

**5. XaaS:** IaaS, PaaS, SaaS plus sensing, device, data and analytics as a service; pay per use and shared infrastructure.

**6. Analytics:** descriptive (what happened), diagnostic (why), predictive (what will happen - predictive maintenance), prescriptive (what to do); run at the edge or in the cloud; methods: stream processing, CEP, machine learning, digital twins.

**7. Knowledge and security:** ontologies give data meaning; security covers device identity, secure links and access control.

```dot
rankdir=LR; a[label="Devices"];b[label="Networks"];c[label="Data"];d[label="Analytics"];e[label="Business\nprocesses"];f[label="Value",fillcolor="#c6f6d5",color="#2f855a"]; a->b->c->d->e->f;
```
