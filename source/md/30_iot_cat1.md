
<div class="pb"></div>

# 3. IoT Architecture (45125C09)

## CAT-I Question Paper — Max. Marks 50

<div class="paper">Date: 08-10-2026 · Part A: 4 × 2 = 8 · Part B: 3 × 6 = 18 · Part C: 2 × 12 = 24 · CO1: M2M to IoT, market view · CO2: architecture & technology fundamentals</div>

<div class="part">PART A — Answer ALL (4 × 2 = 8 Marks)</div>

### Q1. Define Machine-to-Machine (M2M) communication. List its key characteristics. <span class="m">2 Marks</span>

**M2M** is communication between devices (machines) and a remote application/server **without human intervention**, usually over cellular or wired networks, to collect data or control the device (e.g., smart meters, fleet tracking).

**Characteristics:** automated, device-initiated communication; **vertical, single-application** solutions; mostly **proprietary/closed** protocols and platforms; low data volumes, often time-tolerant; large number of low-cost, low-power devices; focus on connectivity rather than data sharing.

### Q2. What is an IoT value chain? Mention its main stages. <span class="m">2 Marks</span>

An **IoT value chain** is the sequence of activities and actors through which raw data from physical "things" is turned into information, knowledge and finally business value — and where each actor adds value and earns revenue.

**Stages:** (1) **Inputs** — sensors, devices, open/closed data sources; (2) **Production/processing** — data collection, storage, cleaning and analysis; (3) **Packaging** — combining data from many sources into information products/services (data brokers, platforms); (4) **Distribution & marketing** — delivering applications and insights to end users who act on them.

### Q3. List any four main design principles of an IoT architecture. <span class="m">2 Marks</span>

1. **Interoperability** through open, standard protocols and data formats.
2. **Scalability** to billions of devices and data streams.
3. **Security and privacy by design** (end-to-end).
4. **Modularity / loose coupling** — horizontal layers (devices, gateways, network, platform, applications) that can evolve independently.
(Others: abstraction of heterogeneity, energy efficiency, re-use of data across applications, support for constrained devices and intermittent connectivity.)

### Q4. What is Everything as a Service (XaaS)? Give one example. <span class="m">2 Marks</span>

**XaaS** is the model in which **any capability** — infrastructure, platform, software, data, sensing or even devices — is delivered **on demand over the network as a metered service**, instead of being owned. In IoT, sensors, data and analytics are exposed as services (via APIs) so many applications can reuse them.

**Example:** **Sensing-as-a-Service** — a city sells access to its traffic-camera and air-quality sensor data through cloud APIs; also IoT-PaaS such as AWS IoT Core / Azure IoT Hub.

<div class="part">PART B — Answer ALL (3 × 6 = 18 Marks)</div>

### Q5 (A). Explain the evolution from M2M to IoT in the global context. <span class="m">6 Marks</span>

**Background:** M2M started with telemetry and SCADA (1980s–2000s): devices sent data over SMS/GPRS or wired fieldbuses to one back-end application owned by one company.

**Drivers of change in the global context**

1. **Technology push** — cheap sensors and microcontrollers, low-power radios (BLE, Zigbee, LoRa, NB-IoT), IPv6 with huge address space, cloud computing and big-data analytics, smartphones.
2. **Global challenges / societal pull** — population growth and urbanisation, ageing societies, climate change, energy efficiency, water and food security. Solutions such as smart grids, smart cities, precision agriculture and remote health need many interconnected sensors.
3. **Business pull** — move from selling products to selling services; data as a new asset; reduced operating cost.
4. **Standardisation** — ETSI M2M, oneM2M, IETF (6LoWPAN, CoAP, RPL), IEEE 802.15.4, 3GPP MTC.

**Evolution stages**

<pre>
 Isolated M2M  -->  Connected M2M  -->  Internet of Things  -->  Web/Cloud of Things
 (one device,      (many devices,       (IP everywhere,          (things as web
  one app,          one vertical         horizontal platforms,    services, data
  proprietary)      silo, cellular)      data shared)             marketplaces, AI)
</pre>

**Key shifts:** from **vertical silos to horizontal platforms**; from **proprietary to open, IP-based** protocols; from **connectivity focus to data/information focus**; from **closed to open data sharing** across companies; from **single to multiple stakeholders** (device makers, network operators, platform providers, data brokers, users).

The IoT vision: an Internet in which physical objects are first-class participants, able to sense, communicate and act, enabling **smart** services across industries worldwide.

### Q5 (B). Differentiate M2M and IoT with respect to their characteristics. <span class="m">6 Marks</span>

| Characteristic | M2M | IoT |
|---|---|---|
| Scope | Device-to-server communication for one task | Global network of things, people, systems and data |
| Architecture | Vertical silo (one application stack) | Horizontal, layered, multi-application platforms |
| Openness | Closed, proprietary solutions | Open standards, APIs, interoperability |
| Protocols | SMS, GPRS, proprietary fieldbus, Modbus | IP (IPv6/6LoWPAN), CoAP, MQTT, HTTP/REST |
| Data use | Used by one application only | Shared, combined with other data sources (big data, AI) |
| Devices | Specialised, few types | Very large number of heterogeneous devices, incl. consumer devices |
| Integration | Point solutions | Integration with enterprise systems, cloud, web |
| Users/stakeholders | Single company (B2B) | Many stakeholders — B2B, B2C, public sector |
| Business model | Sell connectivity/hardware | Sell services, data and insights (XaaS) |
| Scalability | Limited | Designed for billions of things |
| Example | Remote meter reading by a utility | Smart city combining meters, traffic, weather and citizen apps |

**Relation:** M2M is a subset and foundation of IoT — IoT extends M2M with Internet technologies, data sharing and cross-domain applications.

### Q6 (A). Explain the M2M and IoT value chains with diagrams. <span class="m">6 Marks</span>

**M2M value chain** (largely linear, within one company):

<pre>
 Inputs ---> Production ---> Processing ---> Packaging ---> Distribution ---> Marketing
 (devices,   (network:       (M2M data      (applications  (via operators,   (end user /
  sensors,    cellular/       aggregated,    built on the   resellers)        enterprise)
  modules)    fixed)          stored)        data)
</pre>

- **Inputs:** sensors, modules, devices, embedded SIMs.
- **Production:** connectivity (mobile operators), M2M platforms that collect data.
- **Processing:** data is aggregated and made usable — still tied to one solution.
- **Packaging:** the data is packed into an application (e.g., fleet tracking dashboard).
- **Distribution/marketing:** sold to the customer, usually as one bundled product.

**IoT value chain** (information-centric, data flows across companies):

<pre>
 Inputs                Production/Processing     Packaging               Distribution & Marketing
 +-----------------+   +--------------------+   +--------------------+   +-----------------------+
 | Sensors/devices |   | Data collection,   |   | Information        |   | Information products  |
 | Open data       |-->| storage, cleaning, |-->| products combining |-->| for end users, apps,  |
 | Corporate data  |   | analytics          |   | many data sources  |   | decision makers       |
 | Web/social data |   | (data platforms)   |   | (data brokers, APIs|   | (B2B, B2C, government)|
 +-----------------+   +--------------------+   +--------------------+   +-----------------------+
</pre>

**Differences:** M2M value chain creates value mainly from connectivity and one application; IoT value chain treats **data as the product**, combines inputs from many sources (open, private, sensor, web), and has new actors — **data brokers, platform providers, application developers** — so value is created at each step and the same data is reused by many applications.

### Q6 (B). Describe the emerging industrial structure for IoT. <span class="m">6 Marks</span>

The IoT market is moving from **vertical integration** (one company provides device, network, platform and application) to a **horizontal, layered industrial structure** in which different companies specialise in one layer and cooperate through standards and APIs.

<pre>
  +-------------------------------------------------------------+
  | Applications & services (vertical industries: energy, health,|
  |   transport, city, retail)  -- application developers, SIs   |
  +-------------------------------------------------------------+
  | Data & analytics, information marketplaces, data brokers     |
  +-------------------------------------------------------------+
  | Horizontal IoT platforms / middleware / cloud (XaaS)         |
  +-------------------------------------------------------------+
  | Connectivity: mobile operators, LPWAN, fixed, satellite      |
  +-------------------------------------------------------------+
  | Devices, sensors, modules, gateways, chipsets                |
  +-------------------------------------------------------------+
</pre>

**Features of the emerging structure**

1. **Horizontalisation** — common platforms serve many industries; lower cost per application.
2. **New actors:** platform providers (AWS, Azure, Google, Siemens MindSphere), data brokers, analytics firms, app stores for things.
3. **Ecosystems and partnerships** instead of single suppliers; open-source communities (Eclipse IoT).
4. **Information marketplaces** where data from different owners is traded or shared.
5. **Role of governments** — open data initiatives, smart-city programmes, regulation of privacy and spectrum.
6. **Network operators** move up the stack (platforms, managed services) as connectivity margins fall.
7. **Competition based on data and platforms**, with network effects that can create dominant global players (information monopolies).

### Q7 (A). Explain the IoT architecture outline and its needed capabilities. <span class="m">6 Marks</span>

**Architecture outline (layered/domain view — Holler et al.)**

<pre>
 +------------------------------------------------------------------+
 | APPLICATION DOMAIN: business apps, analytics, dashboards, ERP     |
 +------------------------------------------------------------------+
 | NETWORK DOMAIN: access network, core network, M2M/IoT service     |
 |   capabilities (registration, data mgmt, security), management    |
 +------------------------------------------------------------------+
 | DEVICE & GATEWAY DOMAIN: sensors/actuators, M2M area network       |
 |   (Zigbee, BLE, 802.15.4), gateways (protocol translation)        |
 +------------------------------------------------------------------+
</pre>

**Needed capabilities**

1. **Device management** — provisioning, configuration, firmware updates, monitoring of millions of devices.
2. **Connectivity & communication** — support for many link technologies; IP end-to-end; store-and-forward for sleepy devices.
3. **Data management** — collection, storage, time-series and event streams, metadata, data quality.
4. **Abstraction & virtualisation** — devices represented as resources/services (virtual entities) so applications do not depend on hardware.
5. **Discovery & lookup** — find devices, resources and services by type, location or attributes.
6. **Security, privacy & trust** — authentication, encryption, access control, data ownership.
7. **Analytics & business process integration** — rules, complex event processing, ML, links to enterprise systems.
8. **Scalability, reliability and self-management** — handle growth, failures and changing topologies automatically.
9. **Semantic interoperability** — common information models/ontologies.

### Q7 (B). Explain the role of devices and gateways in M2M and IoT. <span class="m">6 Marks</span>

**Devices** are the physical end-points: **sensors** (measure temperature, motion, energy), **actuators** (switches, valves, motors), **tags** (RFID, barcodes), embedded with a microcontroller, memory, power source and communication interface.

*Basic device functions:* sensing/actuation, local processing (filtering, aggregation), communication, power management (sleep modes), identification, and security (keys, secure boot).
*Constraints:* limited CPU (MHz), RAM (kB), energy (battery for years), bandwidth.

**Gateways** connect the local device network (M2M area network: Zigbee, BLE, Z-Wave, Modbus, 802.15.4) to the wide-area network/Internet.

<pre>
  [sensor]--\  Zigbee/BLE            +---------+   cellular/   +-----------+
  [sensor]---+-------------------->  | GATEWAY |------------->  | IoT cloud |
  [actuator]/  (non-IP or 6LoWPAN)   +---------+   Ethernet    | platform  |
                                     translate, aggregate,      +-----------+
                                     filter, secure, manage
</pre>

**Gateway functions**

1. **Protocol translation** — e.g., Zigbee/Modbus to IP/MQTT/CoAP.
2. **Data aggregation and filtering** — reduce traffic; edge analytics.
3. **Local intelligence** — act even when cloud connectivity is lost (edge/fog computing).
4. **Security** — firewall, VPN termination, authentication of devices.
5. **Device management proxy** — firmware update, configuration of devices behind it.
6. **Address translation / IPv4–IPv6**, caching for sleeping devices.

**M2M vs IoT view:** in M2M, devices often have a direct cellular link to a single server, or a simple gateway in a closed system; in IoT, many devices speak IP directly (6LoWPAN), and gateways become **smart edge nodes** hosting containers/apps, supporting multiple applications and open APIs.

<div class="part">PART C — Answer ALL (2 × 12 = 24 Marks)</div>

### Q8 (A). Explain the M2M to IoT market perspective: definitions, M2M and IoT value chains and global information monopolies. <span class="m">12 Marks</span>

**1. Definitions (market view)**

- **Value chain:** a series of activities that a firm performs to deliver a product or service — each step adds value (Porter).
- **Global value chain (GVC):** the value chain is spread across firms and countries — inputs, production, packaging and marketing happen in different places by different actors.
- **M2M market:** connectivity-centred; revenue from modules, SIMs, connectivity, and a specific application.
- **IoT market:** information-centred; revenue from data, platforms, analytics and services across many sectors.

**2. M2M value chain** (linear, within one company):

<pre>
 Inputs ---> Production ---> Processing ---> Packaging ---> Distribution ---> Marketing
 (devices,   (connectivity,  (data           (application   (operators,       (end user /
  sensors)    M2M platform)   aggregated)     built on it)   resellers)        enterprise)
</pre>

Inputs are sensors, modules and SIMs; production is the network and platform that collect data; processing makes the data usable; packaging builds one application (e.g., fleet tracking); distribution and marketing sell it as a bundled product. The chain is **vertically integrated** and the data serves one purpose.

**3. IoT value chain** (information-centric):

<pre>
 Inputs                 Production/Processing     Packaging               Distribution & Marketing
 sensors, open data,--> collection, storage,  --> information products --> apps, APIs, data
 corporate & web data   cleaning, analytics       from many sources        marketplaces, end users
</pre>


- **Inputs:** devices/sensors; **open data** (government: maps, transport, weather); **corporate data** (CRM, ERP); **web and social data**.
- **Production/processing:** data collected in platforms, cleaned, stored, analysed.
- **Packaging:** information products combining several sources (e.g., a traffic app using road sensors, GPS from phones and weather).
- **Distribution & marketing:** to end users through apps, dashboards, APIs, data marketplaces.

**4. Information-driven global value chain** — five types of actors:

1. **Inputs to devices** — chipset and sensor makers (global supply chains).
2. **Devices** — module and device manufacturers.
3. **Gateways and networks** — network operators.
4. **Data factories / platforms** — cloud and data-processing companies.
5. **Information service providers** — create value-added services and sell them globally.
6. **End users** — consume information and also provide data (prosumers).

**5. Global information monopolies**

- Companies that control **huge volumes of data and the platforms through which it flows** (search, social networks, cloud, mobile OS, e-commerce) can extend into IoT (smart homes, cars, health wearables).
- **Network effects:** more users → more data → better services → more users; data from one domain improves services in another.
- **Consequences:** lock-in to proprietary ecosystems, high entry barriers for new firms, concentration of value in a few global firms, privacy and data-sovereignty concerns, dependence of local industries on foreign platforms.
- **Responses:** open standards and interoperable platforms, open data policies, data-portability regulation (e.g., GDPR, EU Data Act), competition law, regional data spaces (e.g., GAIA-X), encouraging local platforms and SMEs.

**6. Market perspective summary:** M2M → selling connections and devices; IoT → selling information and services; the value moves from the bottom (devices) to the top (data and services), where global platforms compete.

### Q8 (B). Describe the M2M to IoT vision with a use-case example and the differing characteristics. <span class="m">12 Marks</span>

**Vision:** IoT extends today's Internet into the physical world: billions of uniquely identified objects that **sense, communicate, compute and act**, are integrated with information systems, and can be discovered and used by many applications — turning raw data into **smart services** that improve efficiency, sustainability and quality of life.

Key elements of the vision:

1. Everything connected through **IP** and **web technologies**.
2. **Horizontal platforms** shared across applications instead of silos.
3. **Data and services reusable** across organisations (open APIs, marketplaces).
4. **Real-time integration** of physical events with business processes.
5. **Context awareness and autonomy** — systems that adapt automatically.

**Use-case example — Remote patient/elderly monitoring (or smart metering)**

*Scenario:* an elderly person living alone; a hospital wants to monitor health and a family wants alerts.

<pre>
 Home: wearable (heart rate, fall) + bed sensor + door sensor + smart meter
        |  BLE / Zigbee
     [Home gateway] -- 4G/Broadband --> [IoT platform (cloud)]
                                          |         |          |
                                   Hospital app  Family app  Emergency service
</pre>

**M2M-style solution:** a single vendor supplies a panic-button device that calls one monitoring centre over a dedicated line or SMS. Data is used for one purpose only; adding a new sensor or partner is hard.

**IoT-style solution:** many sensors from different vendors connect via a gateway to a horizontal platform. Data is combined (activity patterns + vital signs + energy use) and analysed to detect anomalies (e.g., no kitchen activity in the morning). The same data feeds the hospital's records, the family's phone app, an insurance service and research — each through controlled APIs with consent. New services (medication reminders, video calls) are added easily.

**Differing characteristics**

| Characteristic | M2M | IoT |
|---|---|---|
| Architecture | Vertical silo, one application | Horizontal, multi-application platforms |
| Openness | Proprietary protocols | Open standards, IP, web APIs |
| Data | Used by one application | Shared and combined across sources |
| Devices | Few specialised types | Billions of heterogeneous devices |
| Business | Sell connectivity/hardware | Sell services, data, insights (XaaS) |

Key points:

- *Hardware and protocols:* specialised hardware & proprietary protocols (M2M) → general-purpose devices, IP, web standards (IoT).
- *Data collection & analytics:* single-purpose, stored in silos → shared, combined, big-data and AI analytics.
- *Applications:* point solutions → multi-application, cross-domain.
- *Deployment & integration:* standalone → integrated with enterprise, cloud and social systems.
- *Stakeholders and business:* one company → ecosystem of partners and new business models (pay-per-use, XaaS).

**Challenges:** security and privacy, interoperability, scalability, energy, regulation, and trust among stakeholders.

### Q9 (A). Explain how an IoT architecture is built: design principles, capabilities, outline and standards. <span class="m">12 Marks</span>

**1. Building an architecture — approach**

An IoT architecture is built from **requirements** (functional: what the system must do; non-functional: scalability, security, availability, energy), using a **reference model** (common concepts: domain, information, functional, communication models) and a **reference architecture** (views and perspectives) that is then instantiated for the concrete system.

**2. Design principles:**

1. Interoperability through standards and open interfaces.
2. Scalability (devices, data, users) — horizontal scaling, distributed processing.
3. Security and privacy by design.
4. Loose coupling and modular, layered design.
5. Abstraction of heterogeneity — devices as resources/services.
6. Energy and resource awareness for constrained devices.
7. Reuse of data and functions across applications (horizontal platform).
8. Support for evolution and long device lifetimes (remote updates).

**3. Needed capabilities**

- **Device management** — provisioning, configuration, firmware updates for millions of devices.
- **Connectivity** — many link technologies, IP end to end, support for sleeping devices.
- **Data management** — collection, time-series storage, metadata, data quality.
- **Abstraction** — devices exposed as resources/services (virtual entities).
- **Discovery and lookup** — find devices and services by type, location, attributes.
- **Security, privacy, trust** — authentication, encryption, access control.
- **Analytics and business integration** — rules, event processing, ML, ERP links.
- **Self-management and scalability** — automatic recovery and growth.
- **Semantic interoperability** — shared information models.

**4. Architecture outline** — three domains:

<pre>
 +---------------------------------------------------------------+
 | APPLICATION DOMAIN: business apps, analytics, dashboards, ERP  |
 +---------------------------------------------------------------+
 | NETWORK DOMAIN: access & core networks, IoT service capabilities|
 +---------------------------------------------------------------+
 | DEVICE & GATEWAY DOMAIN: sensors, actuators, area network, GW  |
 +---------------------------------------------------------------+
</pre>

and the functional layers:

<pre>
  Applications / business processes
  Service & data management (platform, analytics, XaaS APIs)
  Communication (IP, CoAP/MQTT/HTTP, core & access networks)
  Devices & gateways (sensing, actuation, edge processing)
  + cross-cutting: Security | Management
</pre>

**5. Standards considerations**

| Area | Standards / bodies |
|---|---|
| M2M service layer | **ETSI M2M** (TC M2M), **oneM2M** (common service layer, CSEs) |
| Network & IP | **IETF**: IPv6, **6LoWPAN**, **RPL** routing, **CoAP**; MQTT (OASIS) |
| Link/PHY | IEEE 802.15.4, 802.11 (Wi-Fi/HaLow), Bluetooth LE, LoRaWAN, 3GPP NB-IoT/LTE-M |
| Web of Things | W3C WoT, semantic sensor ontology (SSN), JSON-LD |
| Device management | OMA LwM2M, TR-069 |
| Architecture | IoT-A ARM, ITU-T Y.2060, IEEE P2413, ISO/IEC 30141 |
| Industrial | OPC UA, IEC 61499, Industrie 4.0 RAMI |

**Why standards matter:** interoperability among vendors, economies of scale, lower risk of lock-in, long-term support, security best practices. Challenges: too many competing standards, slow standardisation, fragmentation.

### Q9 (B). Discuss M2M and IoT technology fundamentals: networking, data management, business processes, XaaS and analytics. <span class="m">12 Marks</span>

**1. Devices and gateways** — sensors, actuators, microcontrollers; gateways for protocol translation (e.g., Zigbee → MQTT/IP), data aggregation and filtering, local (edge) intelligence, security (firewall, VPN) and acting as a management proxy for devices behind them.

**2. Local and wide-area networking**

- **Local (PAN/LAN):** IEEE 802.15.4 (Zigbee, Thread, 6LoWPAN), BLE, Wi-Fi, Z-Wave, wired fieldbuses (Modbus, KNX, BACnet). Mesh topologies, low power, short range.
- **Wide-area:** cellular (2G/3G/4G, LTE-M, NB-IoT, 5G mMTC), **LPWAN** (LoRaWAN, Sigfox), fixed broadband, satellite.
- **IP everywhere:** IPv6 for addressing, 6LoWPAN header compression, RPL routing; application protocols CoAP (REST over UDP), MQTT (publish/subscribe over TCP), HTTP.

**3. Data management**

- *Characteristics of IoT data:* high volume, velocity and variety; time-series; noisy; location-tagged.
- *Data life cycle:* generation → collection → aggregation/filtering → storage → processing/analytics → archiving/deletion.
- *Technologies:* time-series DBs, NoSQL stores, data lakes, stream processing, edge/fog storage.
- *Issues:* data quality, metadata and semantics, data ownership, retention and privacy.

**4. Business processes in IoT**

- Business process = set of activities that achieve a business goal (e.g., order-to-delivery).
- IoT brings **real-world events directly into processes**: e.g., a temperature sensor in a cold chain triggers re-routing of a shipment; RFID updates inventory in ERP automatically.
- Requires integration middleware (ESB, SOA, REST APIs) linking devices to ERP/MES/CRM; event-driven architectures.

**5. Everything as a Service (XaaS)**

- IaaS, PaaS, SaaS from cloud computing, extended to **Sensing-as-a-Service**, **Device-as-a-Service**, **Data-as-a-Service**, **Analytics-as-a-Service**.
- Benefits: pay-per-use, quick deployment, sharing of infrastructure among many applications, focus on core business.

**6. M2M and IoT analytics**

- **Types:** descriptive (what happened — dashboards), diagnostic (why), predictive (what will happen — e.g., predictive maintenance), prescriptive (what to do).
- **Where:** at the edge (low latency, less bandwidth), in the cloud (big data, ML training).
- **Techniques:** stream processing, complex event processing (CEP), machine learning, anomaly detection, digital twins.
- **Purpose:** convert data into actionable knowledge and value.

**7. Knowledge management and security** — linking data to context and domain knowledge (ontologies); security across all layers (device identity, secure communication, access control, privacy).

<pre>
  Devices --> Networks --> Data mgmt --> Analytics --> Business processes --> Value
                \___________ offered as XaaS through IoT platforms ___________/
</pre>
