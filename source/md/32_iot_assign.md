
<div class="pb"></div>

## IoT — Assignment I (Long Answers)

### A-I Q1. Explain the evolution from M2M to IoT. Discuss the vision, global context, use-case example, and the differing characteristics of M2M and IoT. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (A)</b> (evolution & global context) and <b>CAT-I Q8 (B)</b> (vision, use case, differing characteristics), including the table of <b>CAT-I Q5 (B)</b>.</div>

### A-I Q2. Discuss M2M-to-IoT from a market perspective. Explain M2M value chains, IoT value chains, and the emerging industrial structure for IoT. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (A)</b> (value chains with diagrams) and <b>CAT-I Q6 (B)</b> (industrial structure), introduced with the definitions in <b>CAT-I Q8 (A)</b>.</div>

### A-I Q3. Explain the international-driven global value chain in IoT. Discuss the role of global information monopolies in the IoT ecosystem. <span class="m a">Assignment</span>

<div class="ref">Write sections 4 and 5 of <b>CAT-I Q8 (A)</b>. Add the points below.</div>

**International-driven global value chain:** IoT products are designed in one country, chips fabricated in another, devices assembled elsewhere, connectivity provided by local operators, data processed in global clouds and services sold worldwide. Value is captured unequally — design, platforms and data services earn most; assembly earns least ("smile curve"). Countries and firms upgrade by moving toward platform and service activities.

**Information monopolies in the ecosystem:** a few platform owners control app stores, voice assistants, cloud platforms and mobile OS; they set the rules for device makers and developers, collect cross-domain data and capture most value. This raises concerns about competition, privacy, data sovereignty and resilience; policy responses include open standards, data portability, interoperability mandates and open data spaces.

### A-I Q4. Explain the architectural overview of M2M and IoT. Discuss the main design principles, required capabilities, and IoT architecture outline. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q9 (A)</b> sections 1–4 and the diagram of <b>CAT-I Q7 (A)</b>. Add the ETSI M2M overview below.</div>

**ETSI M2M high-level architecture:** *Device & gateway domain* — M2M devices, M2M area network, M2M gateway (runs M2M applications and Service Capabilities); *Network domain* — access network, core network, **M2M Service Capabilities** (common functions exposed via open interfaces), M2M applications, network management and M2M management functions. Reference points **mIa** (application ↔ network SC), **dIa** (device/gateway application ↔ SC), **mId** (device/gateway SC ↔ network SC).

### A-I Q5. Discuss the standards considerations and technology fundamentals of M2M and IoT. Explain their importance in developing interoperable IoT systems. <span class="m a">Assignment</span>

<div class="ref">Write section 5 of <b>CAT-I Q9 (A)</b> (standards table) and <b>CAT-I Q9 (B)</b> (technology fundamentals). Add the interoperability levels below.</div>

**Levels of interoperability:** *technical* (can devices exchange bits — PHY/link/network standards), *syntactic* (common data format — JSON, CBOR, SenML), *semantic* (common meaning — ontologies, units), *organisational* (common processes, business agreements). Standards at every level let devices and platforms from different vendors work together, reduce cost, avoid lock-in and protect long-term investments.

<div class="pb"></div>

## IoT — Assignment II (Long Answers)

### A-II Q1. Explain the introduction and state of the art of IoT. Discuss the evolution, key characteristics and applications of IoT. <span class="m a">Assignment</span>

**Introduction:** the term "Internet of Things" was coined by Kevin Ashton (1999) in the context of RFID supply chains. IoT is a global network of uniquely identified physical objects that can sense, communicate and act, integrated with Internet and information systems to provide services. ITU-T Y.2060 describes it as a global infrastructure for the information society that offers advanced services by interconnecting physical and virtual things using existing and evolving interoperable ICT.

**Evolution:** embedded systems and SCADA → RFID and wireless sensor networks → M2M (cellular telemetry) → IP-based IoT (IPv6, 6LoWPAN) → cloud IoT platforms → Web of Things → edge/AI-driven IoT, digital twins, 5G mMTC (see **CAT-I Q5 (A)**).

**State of the art (current technologies)**

- *Devices:* low-power MCUs (ARM Cortex-M), SoCs with radios (ESP32, nRF), MEMS sensors, energy harvesting.
- *Connectivity:* BLE, Zigbee/Thread/Matter for homes; LoRaWAN, NB-IoT, LTE-M for wide area; 5G for low latency.
- *Protocols:* MQTT, CoAP, HTTP/REST, LwM2M, OPC UA.
- *Platforms:* AWS IoT, Azure IoT Hub, Google Cloud, ThingsBoard, open-source Eclipse IoT.
- *Edge & AI:* TinyML on microcontrollers, fog computing, digital twins.
- *Standards:* oneM2M, W3C WoT, IEEE P2413, IETF CoRE.

**Key characteristics:** interconnectivity, things-related services, heterogeneity, dynamic changes (devices join/leave, sleep), enormous scale, unique identity, sensing and actuation, autonomy/intelligence, safety and security, connectivity "anytime, anywhere".

**Applications**

| Domain | Examples |
|---|---|
| Smart home & building | Lighting, HVAC, security, energy management |
| Smart city | Smart parking, street lighting, traffic, waste, air quality |
| Energy | Smart grid, smart meters, demand response |
| Industry (IIoT) | Predictive maintenance, asset tracking, process monitoring |
| Health | Remote patient monitoring, wearables, elderly care |
| Transport & logistics | Fleet tracking, cold chain, connected vehicles |
| Agriculture | Soil moisture, precision irrigation, livestock tracking |
| Retail | Smart shelves, inventory, cashier-less stores |

**Challenges:** security and privacy, interoperability, scalability, energy, data management, standards and regulation.

### A-II Q2. Explain the IoT Architecture Reference Model in detail. Discuss the IoT Domain Model, Information Model, Functional Model, and Communication Model with suitable diagrams. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (A)</b> (domain model), <b>CAT-II Q5 (B)</b> (information + functional model) and <b>CAT-II Q6 (A)</b> (communication model). Add the introduction below.</div>

**Reference model:** a model that captures the essential concepts and relationships of a domain, independent of standards or technologies. The **IoT-A Architectural Reference Model (ARM)** consists of the **IoT reference model** (domain, information, functional, communication, trust/security/privacy models) and the **IoT reference architecture** (views and perspectives). It guides the design of concrete architectures and enables interoperability between them.

**Security model (brief):** trust (trust model for interactions), security (communication security, service security), privacy (identity management, pseudonyms, access policies) — applied through the Security FG.

### A-II Q3. Describe the IoT Reference Architecture. Explain the Functional View, Information View, Deployment and Operational View, and other relevant architectural views. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (A)</b> in full, followed by the comparison table of <b>CAT-II Q6 (B)</b>.</div>

### A-II Q4. Discuss the real-world design constraints in IoT systems. Explain the technical design constraints, data representation, and data visualisation techniques with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (B)</b> in full.</div>

### A-II Q5. Explain IoT implementation examples in industrial automation. Discuss SOA-based device integration and its role in industrial IoT applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> (SOA-based device integration) and <b>CAT-II Q7 (B)</b> (SOCRADES). Add the industrial IoT roles below.</div>

**Role in industrial IoT applications:** predictive maintenance (machine vibration services feed analytics), real-time production tracking in ERP, energy monitoring, flexible reconfiguration of lines (plug-and-produce), quality control with automatic data capture, and remote monitoring of distributed assets (pipelines, wind farms).

<div class="pb"></div>

## IoT — Assignment III (Long Answers)

### A-III Q1. Explain the concept of the Enterprise-Integrated Web of Things with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (B)</b> (SOCRADES realisation). Add the concept and examples below.</div>

**Concept:** the Web of Things uses web standards (HTTP, REST, URIs, JSON) to make devices accessible like web pages. The **Enterprise-Integrated** WoT goes further: device services become part of enterprise IT, so **business processes consume real-world data directly** and can command devices — with enterprise qualities (security, reliability, management).

**Examples:** (1) Energy-aware production — ERP checks real-time energy consumption of machines and schedules energy-heavy jobs at off-peak tariff. (2) A smart welding robot reports each completed weld as an event; MES updates the work order automatically. (3) Asset tracking — RFID readers on gates update inventory in SAP without manual entry. (4) Maintenance — vibration sensor service triggers a maintenance order in the enterprise system when a threshold is exceeded.

### A-III Q2. Explain IMC-AESOP and its role in transforming the Web of Things into the Cloud of Things. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (A)</b> in full; end with the comparison table of <b>CAT-II Q9 (B)</b>.</div>

### A-III Q3. Give an introduction to Commercial Building Automation and explain its importance and applications. <span class="m a">Assignment</span>

**Commercial building automation (BA)** is the automatic, centralised control of a building's **HVAC, lighting, security, access control, fire safety, elevators and energy systems** through a **Building Management System (BMS / BAS)**, using sensors, controllers and networks (BACnet, LonWorks, KNX, Modbus, DALI, and increasingly IP/IoT).

<pre>
 Management level :  BMS server, operator workstations, energy analytics
 Automation level :  DDC controllers, PLCs (BACnet/IP)
 Field level      :  sensors (temp, CO2, occupancy), actuators (valves, dampers), meters
</pre>

**Importance**

- Buildings use about **40% of global energy**; BA can cut energy use by 20–30%.
- Comfort and productivity of occupants (temperature, air quality, lighting).
- Safety and security (fire detection, access control, emergency response).
- Lower operating and maintenance costs (predictive maintenance, remote monitoring).
- Compliance with regulations and green-building certification (LEED, IGBC).
- Asset life extension and better space utilisation.

**Applications:** occupancy-based HVAC and lighting, demand-controlled ventilation, energy metering and sub-metering, peak-load management and demand response with the smart grid, integrated security (CCTV, access cards), smart parking, elevator management, room booking and space utilisation analytics, water leak detection.

### A-III Q4. Explain the Phase One case study of Commercial Building Automation (Present Scenario). <span class="m a">Assignment</span>

**Present scenario (Phase One — today's typical commercial building):**

<pre>
  +---------+  +----------+  +----------+  +---------+
  |  HVAC   |  | Lighting |  | Security |  | Fire    |   separate subsystems,
  | BACnet  |  | DALI/KNX |  | propri.  |  | propri. |   separate vendors
  +----+----+  +----+-----+  +----+-----+  +----+----+
       |            |             |             |
  +----v------------v-------------v-------------v----+
  |      BMS (on-premise server, operator console)   |
  +--------------------------------------------------+
</pre>

**Characteristics**

1. **Siloed subsystems** — HVAC, lighting, access control, fire alarm each from different vendors with their own protocols (BACnet, LonWorks, KNX, Modbus, proprietary).
2. **Centralised, on-premise BMS** with limited integration through gateways; data mostly used for operations, not analytics.
3. **Schedule-based control** — fixed timetables (HVAC on 8 am–6 pm) rather than actual occupancy; limited sensors (one thermostat per zone).
4. **Manual maintenance** — periodic or after failure; alarms handled by on-site staff.
5. **Limited energy visibility** — main meter only; monthly bills.
6. **Wired installation** — costly retrofits, inflexible when spaces change.

**Case example:** an office building with a BACnet HVAC system and separate lighting relay panels. The facility manager sets HVAC schedules weekly. Meeting rooms are cooled even when empty; lights stay on in unoccupied areas. Fault detection relies on occupant complaints.

**Limitations:** energy wastage, poor occupant comfort feedback, high integration cost, vendor lock-in, little data for optimisation, no remote or cloud access, security of old protocols weak.

### A-III Q5. Explain the Phase Two case study of Commercial Building Automation (Future Scenario) with suitable examples. <span class="m a">Assignment</span>

**Future scenario (Phase Two — IoT-enabled smart building):**

<pre>
  Cloud / edge platform: analytics, digital twin, ML, apps, smart-grid link
        ^          ^            ^              ^
        |   IP (Wi-Fi, Ethernet, Thread, LoRa, 5G), open APIs (REST, MQTT)
  [wireless occupancy]  [smart lights]  [HVAC IoT controllers]  [sub-meters]
  [air-quality sensors] [smart locks]   [elevators]            [EV chargers]
</pre>

**Characteristics**

1. **Converged IP network** — all subsystems on one IP/IoT infrastructure with open APIs (BACnet/IP, MQTT, REST, Project Haystack/Brick semantic tagging).
2. **Dense, wireless, battery-free sensing** — occupancy, CO₂, light, temperature per desk/room.
3. **Cloud and edge analytics** — fault detection and diagnostics, predictive maintenance, ML-based optimal control.
4. **Occupant-centric services** — smartphone app to book rooms, set comfort, navigate; personalised lighting.
5. **Grid interaction** — demand response, on-site solar and battery storage, EV charging management.
6. **Digital twin** of the building for planning, simulation and visualisation.
7. **Cyber-security by design** — authenticated devices, encrypted communication, segmentation.

**Examples**

- **Occupancy-driven HVAC:** sensors detect an empty meeting room → HVAC set-back and lights off automatically; saves 20–30% energy.
- **Predictive maintenance:** vibration and current sensors on AHU fans predict bearing failure; a work order is created before breakdown.
- **Demand response:** utility sends a peak-price signal; the building pre-cools and dims non-critical lighting for one hour.
- **Space optimisation:** analytics show floors used only 40%; company consolidates space and reduces lease cost.

**Benefits over Phase One:** major energy savings, better comfort, lower maintenance cost, flexible reconfiguration, data-driven decisions, new services; **challenges:** integration of legacy systems, security, privacy of occupant data, initial investment and skills.
