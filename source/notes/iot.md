@unit M2M TO IOT - THE GLOBAL CONTEXT
@topic The vision: introduction, from M2M to IoT | c1:Q1; c1:Q8 (B); a1:A-I Q1
**Machine-to-Machine (M2M)** is communication between devices and a back-end server with little or no human involvement. A typical M2M solution is a **vertical silo**: one company builds the devices, the connection (usually cellular or a fixed line) and the application for one purpose. Examples: smart meters reporting to a utility, vending machines reporting stock levels, fleet tracking.

**Internet of Things (IoT)** extends M2M into an open, global network where physical things are connected to the Internet, their data is shared across many applications, and services are built on top of combined data from many sources. The book's vision: a world where the real world is digitised, so that business processes and people can react to events in the physical world in real time.

**The vision in steps.**

1. Devices sense (temperature, location, motion) and act (switch, valve, motor).
2. Data is collected over networks and stored in the cloud.
3. Data from many sources and owners is combined, analysed and turned into knowledge.
4. Knowledge feeds back into business processes and decisions, and into actuators that change the physical world.

**M2M versus IoT.**

| Aspect | M2M | IoT |
|---|---|---|
| Structure | vertical, single-purpose solutions | horizontal platforms serving many applications |
| Connectivity | mostly cellular / proprietary, point-to-point | IP-based (IPv6), many network types |
| Openness | closed, proprietary | open standards and APIs |
| Data | used by one application | shared and reused across applications and owners |
| Devices | relatively few | billions, including very constrained devices |
| Integration | little with enterprise systems | deep integration with business processes, the Web and the cloud |
| Business model | selling connectivity or a single solution | data, services and ecosystems |

**Why it matters.** It enables new services (smart cities, smart grid, connected health, Industry 4.0), more efficient use of resources, and new business models where data itself has value.

**Exam tip.** Define both terms, give the comparison table, and describe the vision as a loop: sense → connect → analyse → act.

@topic M2M towards IoT - the global context | c1:Q5 (A); a1:A-I Q1; e:Q6 (A); e:Q11 (A)
**Why M2M is evolving into IoT now: the drivers.**

*Technology drivers*

- Falling cost and size of sensors, microcontrollers and radios; low-power designs that run for years on a battery.
- Ubiquitous connectivity: cellular (including NB-IoT and LTE-M), Wi-Fi, low-power radios such as Zigbee and BLE, and LPWAN (LoRaWAN, Sigfox).
- **IPv6** gives enough addresses for billions of devices, and **6LoWPAN** brings IP to tiny devices.
- Cloud computing gives cheap, elastic storage and processing; big data and AI tools extract value from huge data sets.
- Web technologies (REST, JSON) make devices easy to integrate.

*Societal and economic drivers (global challenges)*

- **Urbanisation**: cities need efficient transport, water and waste management.
- **Energy and climate**: smart grids, efficient buildings, emissions monitoring.
- **Ageing population and healthcare costs**: remote patient monitoring and assisted living.
- **Resource scarcity and food security**: precision agriculture, supply-chain tracking.
- **Safety and security**: environment monitoring, emergency response.

*Business drivers*

- Companies want better visibility of assets, predictive maintenance, new service-based revenue (product-as-a-service), and lower operating costs.

**The role of standards bodies.** Fragmented vertical solutions are expensive, so the industry moved toward common standards: **ETSI M2M** (Europe, later merged into **oneM2M**), **IETF** (6LoWPAN, RPL, CoAP), **3GPP** (machine-type communication, NB-IoT), **IEEE** (802.15.4), **W3C** (Web of Things), **OMA** (LwM2M), **ITU-T** (Y.2060 IoT overview).

**Remaining challenges.** Interoperability, security and privacy, scalability, device management at scale, data ownership, regulation.

**Diagram.**

```dot
rankdir=LR; a[label="Isolated M2M\n(one application)"];b[label="Connected M2M\n(vertical silo)"];c[label="Internet of Things\n(IP, shared platforms)"];d[label="Web / Cloud of Things\n(web services, AI)"]; a->b->c->d;
```

**Exam tip.** Organise the answer under technology, societal and business drivers, then mention standardisation and challenges.

@topic A use case example and differing characteristics | c1:Q5 (B); c1:Q8 (B)
**Use case: remote patient monitoring** (the example used in the textbook to contrast M2M and IoT).

*The M2M version.* An elderly person living alone wears a panic button or has a monitoring device at home. The device is connected through a gateway (via the phone line or cellular network) to a monitoring centre run by one service provider. When the alarm is pressed or a reading crosses a threshold, staff are alerted. The solution is closed: one provider, one purpose, data not used elsewhere.

*The IoT version.* The home has many sensors (heart rate, blood pressure, glucose, motion, bed and door sensors, smart medication dispenser), plus data from wearables and the environment (temperature, air quality). Data flows to a cloud platform and is shared, with consent, with doctors, hospitals, family members, care providers and insurers. Analytics detects trends (deteriorating health, a fall, missed medication) and triggers actions: alerts, appointment bookings, changes to the care plan. New services can be added by third parties using the same data.

**Differing characteristics of M2M and IoT shown by the example.**

| Characteristic | M2M solution | IoT solution |
|---|---|---|
| Purpose | single application (alarm) | many applications on the same data |
| Architecture | point-to-point, device to one server | layered: devices, gateway, platform, applications |
| Data | owned and used by one provider | shared, combined with other data, reused |
| Integration | standalone | integrated with hospital IT, personal devices, other services |
| Stakeholders | user and service provider | user, family, doctors, hospitals, insurers, app developers |
| Technology | proprietary, hardware-centric | open standards, IP, Web and cloud, software-centric |
| Business model | subscription for one service | ecosystem; value from data and services |
| Scale | limited | many devices and users |

**Benefits of the IoT approach.** Earlier detection of problems, care at home instead of in hospital, lower costs, more independence for the patient. **Concerns**: privacy of health data, security, reliability, regulation of medical devices.

**Diagram.**

*Use case: assisted living at home*

```dot
rankdir=TB; h[label="Home: wearable, bed sensor,\ndoor sensor, smart meter"];g[label="Home gateway",fillcolor="#fefcbf",color="#b7791f"];p[label="IoT platform",shape=cylinder];
h->g[label="BLE / Zigbee"]; g->p[label="4G"]; p->{hs[label="Hospital"];fa[label="Family app"];em[label="Emergency service"]};
```

**Exam tip.** Describe the same use case twice (M2M and IoT), then summarise the differences in a table.

@topic Market perspective: definitions, M2M and IoT value chains | c1:Q2; c1:Q6 (A); c1:Q8 (A); a1:A-I Q2; e:Q6 (B)
**Definitions.**

- **Value chain** (Porter): the series of activities a company performs to create a product or service of value for customers. Each step adds value.
- **Global value chain**: the activities spread across firms and countries.
- **Information value chain**: the stages in which raw data becomes useful information and knowledge.

**M2M value chain** (as described in the textbook), stages:

1. **Inputs**: the raw material, here **sensor data** collected from devices.
2. **Production/processing**: the data is cleaned, stored and processed into a usable form.
3. **Packaging**: the data is combined with other data or put into a form that a specific application or customer can use.
4. **Distribution / marketing**: the information is delivered to customers and sold, often as part of a service.

In M2M, the chain is mostly inside one company (one vertical solution): the provider owns devices, network, data and application.

**IoT value chain.** Builds on the M2M chain, but data is treated as a **commodity that can be traded and reused**:

| Stage | What happens |
|---|---|
| Inputs | sensor data plus other sources: open data, partner data, crowd-sourced data, enterprise data |
| Production | data is cleaned, normalised and stored on platforms |
| Processing | analytics combines and analyses data from many sources |
| Packaging | information products for specific users (dashboards, APIs, reports) |
| Distribution | through **information marketplaces** and APIs to many customers |
| Marketing | sold to end users, businesses or other platforms |

**New actors in the IoT value chain.** Device makers, connectivity providers, platform providers (cloud IoT platforms), **data brokers** and marketplaces, analytics and application providers, system integrators, end users.

**Key difference.** In M2M, value is in the solution; in IoT, value increasingly comes from **data and its reuse** across applications and organisations, which creates the need for marketplaces, open interfaces and trust.

**Diagrams.**

*M2M value chain*

```dot
rankdir=LR; node[shape=cds,fillcolor="#e8f4fd",margin="0.18,0.08"];
a[label="Inputs\n(devices)"];b[label="Production\n(network, platform)"];c[label="Processing\n(data aggregated)"];d[label="Packaging\n(one application)"];e[label="Distribution\n(operators, resellers)"];f[label="Marketing\n(end user)"];
a->b->c->d->e->f[style=invis];
```

*IoT value chain*

```dot
rankdir=LR; node[shape=cds,fillcolor="#e6fffa",color="#2c7a7b",margin="0.18,0.08"];
a[label="Inputs\nsensors, open data,\ncorporate, web data"];b[label="Production / Processing\ncollect, store,\nclean, analyse"];c[label="Packaging\ninformation products\nfrom many sources"];d[label="Distribution & Marketing\napps, APIs,\nmarketplaces"];
a->b->c->d[style=invis];
```

**Exam tip.** Define value chain, list the stages for M2M and for IoT, and explain the shift from closed solutions to data as a product with new actors.

@topic Emerging industrial structure for IoT | c1:Q6 (B); a1:A-I Q2; e:Q11 (B)
**From vertical to horizontal.** Early M2M markets were **vertically integrated**: each solution provider did everything (devices, network, application) for one sector. As IoT grows, the industry is reorganising into **horizontal layers**, each served by specialists, much as the computer industry changed from integrated mainframes to separate chip, PC, operating system and software markets.

**Typical horizontal layers.**

| Layer | Examples of players |
|---|---|
| Devices and sensors | chip makers, module and sensor makers |
| Connectivity | mobile operators, LPWAN operators, ISPs |
| Platforms (device management, data storage) | cloud IoT platforms, oneM2M-based platforms |
| Data and analytics | analytics firms, data brokers |
| Applications and services | vertical app providers, start-ups, system integrators |

**Features of the emerging structure.**

- **Ecosystems**: companies cooperate around a platform (developers build apps on a common platform), and network effects make strong platforms more attractive.
- **Information marketplaces**: data and services from many owners are traded; the platform takes a share.
- **Open standards and APIs** lower the cost of entry for new players.
- Traditional companies (manufacturing, utilities) move toward **service-based models** (selling uptime or outcomes rather than products).
- **Business model innovation**: subscription, pay-per-use, revenue sharing, data monetisation.

**Implications.** Lower costs and faster innovation, but also risks: dependence on platform owners, data ownership questions, and the need for trust and security across many parties.

**Diagram.**

```stack
# Emerging IoT industrial structure
Applications and services (energy, health, city)
Data, analytics, marketplaces, data brokers
Horizontal IoT platforms / cloud (XaaS)
Connectivity: cellular, LPWAN, fixed
Devices, sensors, modules, gateways
```

**Exam tip.** Draw vertical silos becoming horizontal layers, name the players in each layer, and explain ecosystems and marketplaces.

@topic International global value chain and global information monopolies | c1:Q8 (A); a1:A-I Q3; e:Q1
**Global value chains (GVCs).** In a globalised economy, the activities that create a product are spread across many countries: design in one, components in another, assembly elsewhere, services and data processing in yet another. The IoT is a strong example: chips may be designed in the US, made in Taiwan, modules assembled in China, deployed in Europe, with data stored in cloud data centres anywhere.

**How value is distributed.** The "smile curve" idea: most value lies at the two ends of the chain, research and design on one side and services, brands and data on the other, while manufacturing and assembly in the middle earn less. In IoT, the biggest share of value tends to go to whoever controls the **platform and the data**.

**Global information monopolies.**

- Platforms benefit from **network effects**: more users attract more developers and services, which attract more users.
- **Economies of scale and scope** in data: more data improves analytics and AI, making the service better than rivals'.
- **Lock-in**: proprietary formats and high switching costs keep customers on one platform.
- The result can be a few global firms controlling key information platforms (search, social media, cloud, app stores), with the power to set terms for everyone else in the value chain.

**Concerns.** Reduced competition and innovation, unfair terms for smaller companies, privacy and surveillance, data sovereignty (data about a country's citizens and infrastructure held abroad), security dependence.

**Responses.**

- **Open standards** and interoperable platforms, so no single firm controls the interfaces.
- **Data portability** and rights over one's own data (for example GDPR in the EU).
- **Competition law** and regulation of dominant platforms.
- National or regional strategies (data localisation, public digital infrastructure).

**Exam tip.** Explain GVCs with an IoT example, then how network effects and lock-in lead to information monopolies, the risks, and the remedies.

@unit M2M TO IOT - AN ARCHITECTURAL OVERVIEW
@topic Building an architecture; design principles and needed capabilities | c1:Q3; c1:Q7 (A); c1:Q9 (A); a1:A-I Q4
**Why an architecture.** IoT systems combine very different parts (sensors, networks, gateways, cloud, enterprise systems) from many vendors. An architecture gives a common structure so parts can interoperate, the system can grow, and requirements such as security are designed in from the start. The architecture describes the main building blocks, their relationships, and the principles guiding design.

**Design principles.**

| Principle | Meaning |
|---|---|
| Interoperability | devices and systems from different vendors work together through standard protocols and data formats |
| Scalability | the system handles growth from a few to millions of devices and huge data volumes |
| Security and privacy by design | authentication, encryption, access control and privacy built in at every layer |
| Loose coupling / modularity | components interact through well-defined interfaces so they can change independently |
| Abstraction and virtualisation | applications use virtual representations of things, hiding device details |
| Heterogeneity | support many device types, networks and protocols |
| Energy efficiency | constrained devices must save power (sleep modes, efficient protocols) |
| Reuse and horizontal design | one platform serves many applications |
| Openness | open standards and APIs to allow ecosystems |
| Reliability and robustness | cope with failures and lossy networks |

**Needed capabilities** (functions the architecture must provide):

- **Device management**: registration, configuration, firmware updates, monitoring, decommissioning.
- **Connectivity and communication**: support for local and wide-area networks, addressing, protocol translation.
- **Data management**: collection, storage, filtering, aggregation, life-cycle handling.
- **Discovery and lookup**: finding devices, resources and services.
- **Security**: identity, authentication, authorisation, encryption, trust and privacy.
- **Analytics and processing**: real-time stream processing, batch analytics, events.
- **Semantics and knowledge management**: describing data meaning so it can be combined and reused.
- **Integration with business processes** and enterprise systems (ERP, CRM).
- **Application enablement**: APIs and tools for developers.

**Exam tip.** List the principles with a one-line meaning each, then the capabilities grouped as device, communication, data, security, and application functions.

@topic IoT architecture outline and standards considerations | c1:Q7 (A); c1:Q9 (A); a1:A-I Q4; a1:A-I Q5; e:Q7 (A)
**High-level architecture outline (ETSI M2M).** Three domains:

1. **Device and gateway domain**
   - **M2M devices** with sensors and actuators; may connect directly to the network or through a gateway.
   - **M2M area network**: local network connecting devices to the gateway (Zigbee, Bluetooth, Wi-Fi, PLC, 6LoWPAN).
   - **M2M gateway**: connects the area network to the wide-area network, translates protocols, and can run local applications.
2. **Network domain**
   - **Access network** (cellular, xDSL, satellite, fibre) and **core network** (IP connectivity, roaming).
   - **M2M service capabilities** in the network: common functions shared by applications (registration, data storage, security, device management).
   - **Management functions**: network management and M2M management.
3. **Application domain**
   - **M2M applications** using the service capabilities through open interfaces; business and back-end systems.

**ETSI reference points (interfaces).**

| Interface | Between |
|---|---|
| **mIa** | network applications and network service capabilities |
| **dIa** | device/gateway applications and device/gateway service capabilities |
| **mId** | device/gateway service capabilities and network service capabilities |

**A simpler layered view** often used: perception (device) layer → network layer → middleware/platform layer → application layer → business layer.

**Standards considerations.** Many bodies contribute, each covering parts of the stack:

| Body | Contribution |
|---|---|
| **ETSI / oneM2M** | horizontal service layer architecture and common service functions |
| **IETF** | 6LoWPAN (IPv6 over 802.15.4), RPL (routing for lossy networks), CoAP (web transfer for constrained devices) |
| **IEEE** | 802.15.4 (low-power radio), 802.11 (Wi-Fi), 802.15.1 (Bluetooth basis) |
| **3GPP** | machine-type communication, NB-IoT, LTE-M, 5G massive IoT |
| **W3C** | Web of Things (Thing Description), semantic web (RDF, OWL) |
| **OMA** | LwM2M device management |
| **ITU-T** | Y.2060 IoT reference model |
| **Industry alliances** | Zigbee Alliance (now CSA, Matter), OPC Foundation (OPC UA), LoRa Alliance |

**Considerations when choosing standards.** Maturity and adoption, openness and licensing, fit for constrained devices, interoperability, security features, long product life cycles, and the risk of fragmentation from too many competing standards.

**Diagram.**

```stack
# IoT architecture outline (ETSI M2M)
Application domain: business applications, analytics, ERP
Network domain: access and core network, M2M service capabilities, management
Device and gateway domain: sensors, M2M area network, gateways
```

**Exam tip.** Draw the ETSI three-domain diagram with mIa, dIa and mId marked, then give the standards table.

@topic Technology fundamentals: devices, gateways, local and wide-area networking | c1:Q7 (B); c1:Q9 (B); a1:A-I Q5; e:Q2; e:Q12 (A)
**Devices.** An IoT device typically has:

- **Microcontroller** (MCU) with small memory (kilobytes of RAM, tens to hundreds of KB of flash).
- **Sensors** (temperature, humidity, light, accelerometer, GPS) and/or **actuators** (relays, motors, valves).
- **Communication module** (radio).
- **Power source**: battery, mains or energy harvesting (solar, vibration).
- Sometimes a small operating system (Contiki, RIOT, FreeRTOS, Zephyr).

**Constrained devices** (RFC 7228 classes): Class 0 (< 10 KB RAM; cannot run an IP stack securely, needs a gateway), Class 1 (about 10 KB RAM, 100 KB flash; can run CoAP over UDP), Class 2 (about 50 KB RAM, 250 KB flash; can run most standard protocols).

**Gateways.** Sit between local device networks and the Internet/cloud. Functions:

- **Protocol translation** (e.g. Zigbee or Modbus to IP/MQTT).
- **Aggregation and filtering** of data to reduce traffic.
- **Local processing and decisions** (edge computing) for low latency and when the cloud is unreachable.
- **Security**: authentication of devices, encryption, firewall.
- **Device management** proxy and local storage/buffering.

**Local area networking (short range).**

| Technology | Range | Rate | Notes |
|---|---|---|---|
| IEEE 802.15.4 / Zigbee / Thread | 10–100 m | 250 kbps | low power, mesh; Thread uses 6LoWPAN |
| Bluetooth Low Energy | about 10–50 m | 1–2 Mbps | phones and wearables |
| Wi-Fi | about 50 m | high | more power; good for mains-powered devices |
| Z-Wave | about 30 m | low | home automation |
| Wired: Ethernet, PLC, RS-485/Modbus | varies | varies | industrial and building systems |

**Wide area networking.**

| Technology | Range | Rate | Notes |
|---|---|---|---|
| Cellular 2G/3G/4G/5G | km | high | mobility, wide coverage, higher power and cost |
| NB-IoT, LTE-M | km, deep indoor | low (tens to hundreds kbps) | licensed spectrum, low power, years of battery |
| LoRaWAN | 2–15 km | 0.3–50 kbps | unlicensed spectrum, star of stars, private or public networks |
| Sigfox | up to tens of km | 100 bps | very small messages, limited messages per day |
| Satellite | global | low | remote areas |

**IP for constrained devices.** **6LoWPAN** compresses IPv6 headers to fit 802.15.4 frames; **RPL** routes in lossy mesh networks; **CoAP** gives REST over UDP. Application protocols: **MQTT** (publish/subscribe via a broker over TCP), CoAP, HTTP, AMQP, LwM2M for management.

**Diagram.**

*Devices, gateway and cloud*

```dot
rankdir=LR; s[label="Sensors /\nactuators"];g[label="Gateway\ntranslate · filter · secure",fillcolor="#fefcbf",color="#b7791f"];c[label="IoT cloud",shape=cylinder];
s->g[label="Zigbee / BLE"]; g->c[label="Cellular / Ethernet"];
```

**Exam tip.** Describe a device and a gateway's functions, then compare local and wide-area options in tables, and mention 6LoWPAN, CoAP and MQTT.

@topic Data management, business processes, XaaS, analytics, knowledge management | c1:Q4; c1:Q9 (B); e:Q7 (B); e:Q12 (B)
**Data management.** IoT data is high-volume, high-velocity, varied, time-stamped and often noisy. The **data life cycle**:

1. **Generation/collection** at devices.
2. **Communication** to gateways and the cloud.
3. **Filtering, pre-processing and aggregation** (at the edge or in the network) to remove noise and reduce volume.
4. **Storage**: time-series databases, data lakes, data warehouses.
5. **Processing and analytics**: real-time stream processing (complex event processing) and batch analytics.
6. **Presentation and use** in applications and business processes.
7. **Archiving and deletion** under retention policies.

Also important: data quality, metadata (time, location, units, accuracy), and privacy and security throughout.

**Business processes in IoT.** A business process is a set of activities that produces a business result (order to delivery, maintenance). IoT links processes to **real-world events**:

- Sensors detect an event (machine vibration exceeds a limit).
- The event is passed to enterprise systems (ERP, MES, CRM).
- A process starts automatically (a maintenance order is created, spare parts reserved, a technician scheduled).

This gives **real-time visibility** and **automation**, moving processes from periodic manual updates to event-driven operation.

**Everything as a Service (XaaS).** IoT capabilities offered as cloud services:

- **IaaS, PaaS, SaaS** (infrastructure, platform, software).
- **Sensing as a Service**: sensor data offered to many users.
- **Data as a Service**, **Analytics as a Service**, **Device management as a Service**.
- Benefits: pay-per-use, no upfront infrastructure, faster development; risks: dependence on providers, data control.

**Analytics** (increasing value and difficulty):

| Type | Question | Example |
|---|---|---|
| Descriptive | what happened? | dashboard of energy use |
| Diagnostic | why did it happen? | root cause of a machine failure |
| Predictive | what will happen? | predicting failure from vibration trends |
| Prescriptive | what should we do? | automatically scheduling maintenance at the best time |

Analytics can run at the **edge** (fast, local), in the **fog**, or in the **cloud** (large-scale, historical).

**Knowledge management.** Turning data into information and knowledge (the DIKW pyramid: data → information → knowledge → wisdom). Uses **semantics and ontologies** (e.g. W3C SSN/SOSA for sensors) so data from different sources can be understood and combined automatically; knowledge bases and rules support decisions.

**Diagram.**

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

**Exam tip.** Give the data life cycle steps, an example of an event-driven business process, XaaS types, the four analytics levels in a table, and the DIKW idea.

@unit IOT ARCHITECTURE - STATE OF THE ART
@topic Introduction and state of the art | a2:A-II Q1
**Why reference architectures.** Many IoT platforms and standards emerged in parallel, each with its own terms. A **reference model** and **reference architecture** give a common vocabulary and structure so that concrete architectures can be designed, compared and made interoperable.

**Main state-of-the-art efforts.**

| Effort | Summary |
|---|---|
| **ETSI M2M / oneM2M** | a horizontal service layer between applications and networks; Common Service Entities (CSEs) offering Common Service Functions (registration, discovery, data management, subscription/notification, security, device management) |
| **IoT-A** (EU project) | the **Architectural Reference Model (ARM)**: reference model (domain, information, functional, communication, trust/security/privacy models) and reference architecture (views and perspectives); the basis of Unit III |
| **ITU-T Y.2060** | four layers (device, network, service and application support, application) plus management and security capabilities across all layers |
| **IEEE P2413** | an architectural framework for IoT across domains |
| **Industrial Internet Reference Architecture (IIRA)** and **RAMI 4.0** | industrial IoT and Industry 4.0 |
| **W3C Web of Things** | Thing Description describing device interfaces in a web-friendly way |

**Current trends.**

- Cloud IoT platforms (device registries, rules engines, digital twins).
- **Edge and fog computing**: processing near devices for latency, bandwidth and privacy.
- AI at the edge (TinyML) and in the cloud.
- **Digital twins**: virtual models of physical assets kept in sync with sensor data.
- Low-power wide-area networks and 5G massive machine-type communication.
- Stronger security requirements and regulation (secure boot, over-the-air updates, device identity).
- Interoperability initiatives (Matter for smart homes, OPC UA for industry).

**Exam tip.** Explain the need for reference models, list the main efforts in a table, and add current trends.

@topic Reference model: domain, information, functional, communication models | c2:Q1; c2:Q2; c2:Q5 (A); c2:Q5 (B); c2:Q6 (A); a2:A-II Q2; e:Q3; e:Q8 (A)
The IoT-A **reference model** has several sub-models.

**1. Domain model.** Defines the main concepts and their relationships:

| Concept | Meaning |
|---|---|
| **User** | a human or software that interacts with a physical entity, through services |
| **Physical Entity (PE)** | the thing of interest in the real world (a room, a car, a pallet, a person) |
| **Virtual Entity (VE)** | the digital representation of a PE (e.g. a database record or software object) |
| **Augmented Entity** | the combination of a PE and its VE |
| **Device** | hardware that monitors or acts on the PE: **sensors**, **actuators**, **tags** (RFID, barcodes) |
| **Resource** | software component that provides data from or control of a device: **on-device resources** (on the device) and **network resources** (in the network, e.g. a database) |
| **Service** | a standardised interface exposing resources, used by users; services can be resource-level, VE-level, or composed (integrated) |

Relationships: a device monitors/acts on a PE; a resource is hosted by a device or the network; a service exposes resources; a VE is associated with services relevant to its PE.

**2. Information model.** Describes the structure of information about VEs:

- Each **VE** has an identifier, an entity type, and **attributes** (e.g. temperature of a room).
- Each attribute has a name, type and one or more **values**, each with **metadata** (timestamp, units, accuracy, location).
- **Associations** link a VE attribute to the **service** that provides or changes it (e.g. room temperature ↔ temperature sensor service).
- Also service descriptions and resource descriptions.

**3. Functional model.** Groups functions into **Functional Groups (FGs)**:

| FG | Role |
|---|---|
| Application | the user applications |
| **Process management** | integrating IoT with business processes |
| **Service organisation** | composition and orchestration of services |
| **Virtual entity** | functions for VEs: lookup, associations, VE services |
| **IoT service** | resource and service discovery, resolution, IoT services |
| **Communication** | end-to-end communication, network and hop-to-hop functions |
| **Device** | the device-level functions (sensing, actuation, processing) |
| **Management** (transversal) | configuration, fault, reporting, membership, state |
| **Security** (transversal) | authentication, authorisation, identity management, key exchange, trust and reputation |

**4. Communication model.** Explains how entities communicate across heterogeneous networks:

- Based on an **interoperability stack** similar to the OSI layers: physical, link, network, transport, application, with gateways bridging different technologies.
- Considers communication between users, services and devices in different network types (constrained and unconstrained).
- Supports **identifier/locator separation**: a thing's identity is separate from its current network address, so mobile devices keep their identity when their address changes.

**5. Trust, security and privacy model** (also part of IoT-A): trust between entities, security of communication, privacy of personal data.

**Diagrams.**

*IoT domain model*

```dot
rankdir=TB; u[label="User\n(human or software)"];
s[label="Service"];ve[label="Virtual Entity"];pe[label="Physical Entity"];r[label="Resource"];d[label="Device\n(sensor · actuator · tag)"];
u->s[label="invokes"]; u->pe[label="interacts with"]; s->ve[label="relates to"]; ve->pe[label="represents"]; s->r[label="exposes"]; r->d[label="hosted on"]; d->pe[label="monitors / acts on"];
ae[label="Augmented Entity = VE + PE",shape=note,fillcolor="#fffbea",color="#b7791f"]; {rank=same;ve;pe;ae}
```

*Information model*

```dot
rankdir=LR; node[shape=record];
ve[label="Virtual Entity|identifier, entityType"];at[label="Attribute|name, type"];v[label="Value"];md[label="MetaData|name, type, value"];as[label="Association"];sd[label="Service Description"];
ve->at[label="1 .. *",arrowhead=diamond,dir=back]; at->v[label="1 .. *"]; v->md[label="0 .. *"]; ve->as[label="0 .. *"]; as->sd;
```

*Functional model*

```dot
n[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="8">
<tr><td colspan="4" bgcolor="#bee3f8">Application</td></tr>
<tr><td rowspan="4" bgcolor="#fefcbf">Management</td><td colspan="2" bgcolor="#e8f4fd">Process management</td><td rowspan="4" bgcolor="#fed7d7">Security</td></tr>
<tr><td colspan="2" bgcolor="#e8f4fd">Service organisation</td></tr>
<tr><td bgcolor="#e8f4fd">Virtual entity</td><td bgcolor="#e8f4fd">IoT service</td></tr>
<tr><td colspan="2" bgcolor="#e8f4fd">Communication</td></tr>
<tr><td colspan="4" bgcolor="#c6f6d5">Device</td></tr></table>>];
```

*Communication model*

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

**Exam tip.** Draw the domain model diagram (user, service, resource, device, PE, VE), then explain the information model with an example, list the FGs, and describe the communication model.

@topic Reference architecture: functional, information, deployment & operational views | c2:Q6 (B); c2:Q8 (A); a2:A-II Q3; e:Q13 (B)
**Views and perspectives.** A **reference architecture** describes the system from several **views** (each showing one aspect of the structure) and **perspectives** (quality properties that cut across views).

**1. Functional view.** Describes the functional components (FCs) within each Functional Group and their interactions:

- **Device FG**: sensing, actuation, local processing and storage.
- **Communication FG**: hop-to-hop, network and end-to-end communication FCs.
- **IoT service FG**: IoT service FC and **IoT service resolution** FC (discovery, lookup, name resolution).
- **Virtual entity FG**: VE resolution, VE and IoT service monitoring (maintaining associations), VE service.
- **Service organisation FG**: service composition, orchestration, choreography.
- **Process management FG**: process modelling and execution.
- **Management FG**: configuration, fault, member, reporting, state.
- **Security FG**: authorisation, authentication, identity management, key exchange and management, trust and reputation.

**2. Information view.** Describes the information handled and how it flows:

- Information types: VE descriptions, service descriptions, associations, resource descriptions.
- **Information flow / interaction patterns**: **push** (data sent to the consumer), **request/response** (pull), **subscribe/notify** (consumer subscribes and is notified on change), **publish/subscribe** (through a broker).
- **Information life cycle**: creation, storage, update, deletion; and the handling of metadata.

**3. Deployment and operational view.** Shows how components are mapped onto real hardware and networks:

- Devices: sensors, actuators, tags with constrained capabilities.
- Gateways: local integration and protocol translation.
- Network: local and wide-area choices.
- Servers and cloud: services, resolution, data storage.
- Decisions include where to place functions (device, gateway, edge, cloud), what communication technologies to use, and how to store and process information.

**Perspectives (quality properties).**

| Perspective | Concern |
|---|---|
| Evolution and interoperability | the system can change and work with other systems |
| Availability and resilience | keeps working despite failures |
| Trust, security and privacy | protects data, users and devices |
| Performance and scalability | meets response times and handles growth |

**Diagrams.**

*Functional view*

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

*Information view: publish and subscribe*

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

*Deployment view*

```dot
rankdir=LR; s[label="Parking sensors"];g[label="Gateway",fillcolor="#fefcbf",color="#b7791f"];c[label="Cloud: services,\nresolution, DB",shape=cylinder];a[label="App"];
s->g[label="802.15.4"]; g->c[label="3G"]; c->a;
```

**Exam tip.** Explain the difference between views and perspectives, then describe each view (functional components by FG, interaction patterns, deployment choices) and list the four perspectives.

@topic Real-world design constraints; data representation and visualisation | c2:Q3; c2:Q8 (B); a2:A-II Q4; e:Q8 (B); e:Q13 (A)
**Real-world design constraints.** Architectures must cope with real limits:

| Constraint | Effect on design |
|---|---|
| **Energy** | battery devices must sleep most of the time, use low-power radios, send little data; affects protocol choice and duty cycles |
| **Processing and memory** | small MCUs cannot run heavy software; need lightweight protocols (CoAP, MQTT-SN) and compact data |
| **Bandwidth and lossy links** | low data rates, packet loss, variable latency; need retransmission, compression, local caching |
| **Reliability and availability** | devices fail or go offline; need redundancy and graceful degradation |
| **Security and privacy** | constrained devices find strong crypto expensive; physical access risks; need secure updates |
| **Cost** | low device prices limit hardware; total cost of ownership includes installation and maintenance |
| **Environment** | temperature, moisture, vibration, interference, physical placement |
| **Scale and heterogeneity** | many device types and versions in the field for 10+ years |
| **Regulation and safety** | radio spectrum rules, data protection laws, safety certification |
| **Technical and functional requirements** | real-time demands, accuracy, data volume |

The textbook also notes **technical design constraints**: devices are physically distributed and hard to reach; deployments last for years; data must be timely and accurate.

**Data representation.** How data is encoded for exchange and storage:

- **Text formats**: XML (verbose, rich), **JSON** (lighter, widely used with REST).
- **Binary formats** for constrained devices: **CBOR** (binary JSON), **EXI** (efficient XML interchange), Protocol Buffers.
- **SenML** (Sensor Measurement Lists): a standard way to represent sensor readings with name, value, unit and time, in JSON, CBOR or XML.
- **Semantic representations**: RDF and ontologies (SSN/SOSA) to add meaning for machine reasoning.
- Trade-offs: readability versus size and processing cost.

**Visualisation.** Making data understandable to humans:

- **Dashboards** with gauges and KPIs, **time-series charts**, **maps** with device locations (GIS), **heat maps** (e.g. temperature across a building), **alarms and event lists**, **floor plans** and 3D models, **digital twins**.
- Good visualisation supports real-time monitoring, trend analysis and decision-making; it should match the user's role (operator, manager) and avoid overload.

**Exam tip.** Give the constraints table, then compare data formats (JSON, CBOR, SenML) with their trade-offs, and list visualisation techniques with examples.

@unit IOT IMPLEMENTATION EXAMPLES
@topic Industrial automation: SOA-based device integration | c2:Q7 (A); a2:A-II Q5; e:Q4; e:Q9 (A); e:Q14 (A)
**Traditional industrial automation (ISA-95 pyramid).** Factories are organised in levels:

| Level | Systems |
|---|---|
| 4 Business planning | ERP |
| 3 Manufacturing operations | MES |
| 2 Supervisory control | SCADA, HMI |
| 1 Control | PLCs, DCS |
| 0 Field | sensors and actuators |

Communication is mostly **hierarchical**: information passes level by level through proprietary fieldbuses (Profibus, Modbus) and custom gateways. Integration is costly, slow and inflexible.

**SOA-based device integration.** Apply **Service-Oriented Architecture** down to the device level:

- Each device (or PLC) **exposes its functions as services** with standard interfaces: e.g. "read temperature", "start conveyor", "report alarm".
- Technologies: **DPWS** (Devices Profile for Web Services: discovery with WS-Discovery, eventing with WS-Eventing, SOAP messaging, security), **OPC UA** (service-based, information modelling, secure), and **REST** (HTTP/CoAP).
- Higher systems (MES, ERP) can call device services directly, **flattening the pyramid**: information flows across levels without custom point-to-point integration.

**Middleware services** needed:

- **Discovery** of devices and services when they join the network.
- **Eventing**: devices publish events; subscribers are notified.
- **Service registry/catalogue** and **composition/orchestration** of device services into processes.
- **Device management**, monitoring, security.

**Benefits.** Plug-and-play reconfiguration; easier integration with enterprise IT; reuse of services; real-time visibility for business; reduced engineering cost. **Challenges**: real-time and determinism requirements, resource-constrained devices, legacy equipment, security in safety-critical environments.

**Diagram.**

*SOA-based device integration*

```dot
rankdir=TB; e[label="ERP / MES / business processes"];m[label="Middleware: discovery, eventing, device management, security",fillcolor="#fefcbf",color="#b7791f"];
e->m[label="SOAP / REST",dir=both]; m->{p[label="Smart PLC"];r[label="Robot"];s[label="Sensor"];l[label="Legacy device\n+ gateway"]}[label="DPWS / OPC UA / REST",dir=both];
```

**Exam tip.** Draw the ISA-95 pyramid, explain how SOA exposes device functions as services (DPWS/OPC UA), and list the middleware functions and benefits.

@topic SOCRADES: the enterprise-integrated Web of Things | c2:Q4; c2:Q7 (B); a3:A-III Q1; e:Q14 (B)
**SOCRADES** (Service-Oriented Cross-layer infRAstructure for Distributed smart Embedded devices) was an EU project (2006–2009) that showed how smart industrial devices could be integrated directly with enterprise systems using web services.

**SOCRADES Integration Architecture (SIA).** Middleware that sits between devices and enterprise applications. Main layers and services:

| Layer / service | Role |
|---|---|
| **Devices** | smart devices exposing services through **DPWS** or REST (e.g. a robot, conveyor, sensor) |
| **Device layer services** | **device discovery** (WS-Discovery), **device monitoring**, **service lifecycle management** (deploying new services to devices remotely) |
| **Platform abstraction** | hides the differences between device protocols, giving a uniform interface |
| **Middle layer / business services** | **service catalogue** (types and instances), **service composition**, event handling and buffering |
| **Enterprise integration** | connects to ERP and MES (for example SAP) through web services; **business process monitoring** |
| **Cross-cutting** | security (authentication, access control) and management |

**How it works.**

1. A new device joins the network and announces itself (WS-Discovery); SIA registers it in the service catalogue.
2. Its services (e.g. "get status", "start job") become available as web services to enterprise applications.
3. Events from devices (alarms, production counts) are pushed to subscribers, and can trigger business processes in the ERP.
4. Enterprise applications can query the catalogue and invoke device services directly, or compose them.

**Enterprise-integrated Web of Things.** Devices become first-class participants in enterprise IT, like any other web service, which enables real-time business decisions based on the shop-floor status (production planning reacting to machine availability, automatic maintenance orders).

**Results and lessons.** Demonstrated feasibility of web services on devices; showed benefits of loose coupling; highlighted the need for lightweight protocols for very constrained devices (leading to interest in REST/CoAP), and for security and performance at scale.

**Diagram.**

*SOCRADES integration architecture*

```dot
rankdir=TB; e[label="ERP / MES / dashboards"];m[label="SIA middleware\ndevice management · discovery · service catalogue\nbusiness process monitoring · security",fillcolor="#fefcbf",color="#b7791f"];
d[label="DPWS devices"];l[label="Legacy devices"];
e->m[label="web services",dir=both]; m->d[label="DPWS / REST",dir=both]; m->l[label="service mediator",dir=both];
```

**Exam tip.** Expand the acronym, draw the SIA layers from devices to ERP, and explain discovery, catalogue, eventing and business process integration with an example.

@topic IMC-AESOP: from the Web of Things to the Cloud of Things | c2:Q9 (A); c2:Q9 (B); a3:A-III Q2; e:Q9 (B)
**IMC-AESOP** (ArchitecturE for Service-Oriented Process monitoring and control) was an EU project (2010–2013) that followed SOCRADES. It applied SOA and **cloud** ideas to large-scale **process control systems** (SCADA and DCS) in industries such as oil and gas, mining and district heating, with thousands to tens of thousands of devices.

**Idea: Cloud of Things.** Instead of monolithic SCADA/DCS systems, the functions are offered as **services** that can run on devices, in the network, or in the cloud. The **cyber-physical cloud** combines physical devices and cloud services.

**Service groups in the IMC-AESOP architecture.**

| Service group | Role |
|---|---|
| Alarms | alarm configuration and processing |
| Configuration and deployment | setting up and deploying system components |
| Control | control execution |
| Data management | storage and access to process data |
| Data processing | filtering, aggregation, analytics |
| Discovery | finding devices and services |
| HMI | human–machine interface for operators |
| Integration | connections to business systems |
| Lifecycle management | managing services and devices over time |
| Migration | moving legacy systems to the new architecture |
| Model | system and process models |
| Process monitoring | real-time monitoring |
| Security | across all services |
| Simulation | simulating processes for testing and optimisation |
| Topology | the network/system structure |

(The historian function, which records process data over time, is part of data management.)

**In-network and in-cloud services.** Time-critical control stays close to devices (in-network); less time-critical services (analytics, historian, simulation, business integration) run in the cloud. This balances real-time needs with scalability.

**Migration of legacy systems.** Existing plants cannot be replaced at once, so IMC-AESOP defines a **migration** approach: wrap legacy devices with service interfaces through mediators/gateways, migrate step by step, and keep the plant running during the change.

**Benefits.** Scalability, flexibility, integration across enterprise levels, easier maintenance and upgrades, better use of data. **Challenges**: real-time guarantees, security of cloud-based control, network reliability.

**Diagram.**

*IMC-AESOP cloud of things*

```dot
rankdir=TB; e[label="Enterprise (ERP, BI)"];
c[shape=plaintext,style="",label=<<table border="0" cellborder="1" cellspacing="2" cellpadding="6"><tr><td colspan="5" bgcolor="#bee3f8"><b>Cloud services</b></td></tr><tr><td bgcolor="#e8f4fd">Historian</td><td bgcolor="#e8f4fd">Alarms</td><td bgcolor="#e8f4fd">Configuration</td><td bgcolor="#e8f4fd">HMI</td><td bgcolor="#e8f4fd">Simulation</td></tr><tr><td bgcolor="#e8f4fd">Topology</td><td bgcolor="#e8f4fd">Model</td><td bgcolor="#e8f4fd">Lifecycle</td><td bgcolor="#e8f4fd">Discovery</td><td bgcolor="#e8f4fd">Migration</td></tr></table>>];
n[label="In-network cloud: smart PLCs, sensors (DPWS / OPC UA)",fillcolor="#fefcbf",color="#b7791f"];p[label="Physical plant",shape=box3d,fillcolor="#edf2f7",color="#4a5568"];
e->c[dir=both]; c->n[label="service / event bus",dir=both]; n->p[dir=both];
```

**Exam tip.** Explain the move from Web of Things (SOCRADES) to Cloud of Things, list the service groups, explain the in-network/in-cloud split, and the migration approach.

@unit CASE STUDY
@topic Commercial building automation: introduction | a3:A-III Q3
**What it is.** A **building management system (BMS)** or building automation system (BAS) monitors and controls a building's services to keep occupants comfortable and safe while reducing energy use and costs.

**Building subsystems controlled.**

- **HVAC**: heating, ventilation and air conditioning (the biggest energy user).
- **Lighting**: schedules, occupancy and daylight control.
- **Security and access control**: card readers, CCTV, intrusion detection.
- **Fire and life safety**: detectors, alarms, smoke control.
- **Energy management**: metering of electricity, gas, water.
- Others: lifts, blinds, parking.

**Typical structure.** Field devices (sensors, actuators, controllers) → local controllers → supervisory BMS server and operator workstation.

**Protocols.**

| Protocol | Notes |
|---|---|
| **BACnet** | open standard (ASHRAE, ISO 16484-5) for building automation; widely used for HVAC |
| **KNX** | European standard for home and building control |
| **LonWorks** | control networking platform |
| **Modbus** | simple industrial protocol, common for meters |
| **DALI** | digital lighting control |

**Benefits.** Energy savings (buildings use about 40% of energy in many developed countries), better comfort and air quality, lower maintenance costs, improved safety, centralised monitoring.

**Stakeholders.** Building owners, facility managers, tenants and occupants, energy suppliers, maintenance companies, system integrators.

**Diagram.**

```stack
# Building automation levels
Management level: BMS server, workstations, analytics
Automation level: DDC controllers, PLCs (BACnet/IP)
Field level: sensors (temperature, CO₂, occupancy), actuators, meters
```

**Exam tip.** Define BMS, list the subsystems and protocols, and give the benefits and stakeholders.

@topic Phase one: commercial building automation today | a3:A-III Q4; e:Q5; e:Q10 (B); e:Q15 (B)
**How it works today** (the textbook's phase one):

- **Siloed subsystems**: HVAC, lighting, security and fire systems are often installed by different vendors with separate controllers and interfaces; they share little data.
- **Proprietary and fieldbus protocols** (BACnet, LonWorks, KNX, Modbus) with gateways between them; little IP integration.
- **Schedule-based and setpoint control**: heating and lighting follow fixed timetables rather than actual occupancy.
- **On-premise BMS**: a local server and workstation; limited remote access.
- **Limited sensing**: few sensors (perhaps one thermostat per zone), mostly wired, so adding sensors is costly.
- **Limited data use**: data is used for basic monitoring and alarms; little analysis or historical optimisation.
- **Manual operation and maintenance**: problems often found through complaints or periodic inspection.

**Problems with this approach.**

- Energy waste: heating or cooling empty rooms; systems working against each other (heating and cooling at once).
- High integration and installation cost; vendor lock-in.
- Poor visibility for owners managing several buildings.
- Occupants have little control or feedback.
- Difficult to adapt when building use changes.

**Diagram.**

*Phase one: separate systems*

```dot
rankdir=TB; b[label="On-premise BMS server and console",fillcolor="#fefcbf",color="#b7791f"];
{h[label="HVAC\n(BACnet)"];l[label="Lighting\n(DALI)"];s[label="Security\n(proprietary)"];f[label="Fire\n(proprietary)"]}->b[dir=none];
```

**Exam tip.** Describe today's state in points (silos, protocols, schedules, on-premise, limited data) and then the resulting problems.

@topic Phase two: commercial building automation in the future | a3:A-III Q5; e:Q10 (A); e:Q15 (A)
**Future building automation with IoT** (the textbook's phase two):

- **Converged IP-based networks**: all subsystems connect over IP (wired and wireless), using open standards (BACnet/IP, IPv6/6LoWPAN, CoAP, MQTT), so data can be shared across systems.
- **Dense wireless sensing**: many cheap wireless sensors (occupancy, temperature, CO₂, light, humidity) per room or desk, battery powered or energy harvesting, easy to add or move.
- **Integration of subsystems**: lighting, HVAC, access and room booking work together (e.g. a meeting room heats only when booked and occupied; lights and HVAC respond to badge access).
- **Cloud-based platforms and analytics**: data from many buildings stored and analysed in the cloud; fault detection and diagnostics, predictive maintenance, energy benchmarking.
- **Occupant engagement**: mobile apps let occupants set comfort preferences, book desks, report problems and see energy use.
- **Grid interaction**: the building responds to electricity prices and grid signals (**demand response**), uses on-site solar and batteries, and charges electric vehicles smartly.
- **Digital twins and BIM**: a virtual model of the building linked with live data for operation and planning.
- **New business models**: energy services, remote management of building portfolios, services sold to tenants.

**Benefits.** Large energy savings, better comfort and productivity, lower costs, flexibility and new services.

**Challenges.** Security of connected buildings (cyber attacks on building systems), privacy of occupant data, interoperability between vendors, integrating legacy equipment, and skills of facility staff.

**Diagram.**

*Phase two: one IP platform*

```dot
rankdir=BT; c[label="Cloud / edge platform\nanalytics · digital twin · ML · apps · grid link",shape=cylinder];
{o[label="Occupancy\nsensors"];l[label="Smart\nlights"];h[label="HVAC\ncontrollers"];m[label="Sub-meters"];e[label="EV chargers"]}->c[label="IP + MQTT / REST",fontsize=9];
```

**Exam tip.** Contrast phase one and phase two in a table (network, sensing, control, data, users, grid), then list the benefits and challenges.
