<div class="pb"></div>

## IoT - Assignment I (Long Answers)

### A-I Q1. Explain the evolution from M2M to IoT. Discuss the vision, global context, use-case example, and the differing characteristics of M2M and IoT. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q5 (A)</b> and <b>CAT-I Q8 (B)</b>, with the table of <b>CAT-I Q5 (B)</b>.</div>

### A-I Q2. Discuss M2M-to-IoT from a market perspective. Explain M2M value chains, IoT value chains, and the emerging industrial structure for IoT. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-I Q6 (A)</b> and <b>CAT-I Q6 (B)</b>, starting with the definitions in <b>CAT-I Q8 (A)</b>.</div>

### A-I Q3. Explain the international-driven global value chain in IoT. Discuss the role of global information monopolies in the IoT ecosystem. <span class="m a">Assignment</span>

<div class="ref">Write sections 4 and 5 of <b>CAT-I Q8 (A)</b>. Add the points below.</div>

- **Global value chain:** design in one country, chips in another, assembly elsewhere, local connectivity, global cloud processing, services sold worldwide. Design, platforms and data earn most; assembly least ("smile curve").
- **Information monopolies:** a few owners of app stores, assistants, clouds and mobile OS set the rules and capture most value; concerns are competition, privacy and data sovereignty; remedies are open standards, data portability and open data spaces.

### A-I Q4. Explain the architectural overview of M2M and IoT. Discuss the main design principles, required capabilities, and IoT architecture outline. <span class="m a">Assignment</span>

<div class="ref">Write sections 1–4 of <b>CAT-I Q9 (A)</b> and the diagram of <b>CAT-I Q7 (A)</b>. Add the ETSI note below.</div>

**ETSI M2M architecture:** device and gateway domain (devices, area network, gateway) and network domain (access and core networks, **M2M service capabilities**, applications, management). Reference points: **mIa** (application ↔ network SC), **dIa** (device application ↔ SC), **mId** (device SC ↔ network SC).

### A-I Q5. Discuss the standards considerations and technology fundamentals of M2M and IoT. Explain their importance in developing interoperable IoT systems. <span class="m a">Assignment</span>

<div class="ref">Write section 5 of <b>CAT-I Q9 (A)</b> and <b>CAT-I Q9 (B)</b>. Add the levels below.</div>

**Interoperability levels:** technical (bits - link and network standards), syntactic (format - JSON, SenML), semantic (meaning - ontologies, units), organisational (processes, agreements). Standards at each level let vendors' products work together and avoid lock-in.

<div class="pb"></div>

## IoT - Assignment II (Long Answers)

### A-II Q1. Explain the introduction and state of the art of IoT. Discuss the evolution, key characteristics and applications of IoT. <span class="m a">Assignment</span>

**Introduction:** the term was coined by Kevin Ashton (1999) for RFID supply chains. IoT is a global network of identified objects that sense, communicate and act, linked to information systems (ITU-T Y.2060).

**Evolution:** embedded/SCADA → RFID and sensor networks → M2M → IP-based IoT → cloud platforms → Web of Things → edge AI, digital twins, 5G.

**State of the art:** low-power MCUs (Cortex-M, ESP32); BLE, Zigbee/Thread/Matter, LoRaWAN, NB-IoT, 5G; MQTT, CoAP, LwM2M, OPC UA; AWS IoT, Azure IoT Hub; TinyML and fog computing.

**Characteristics:** interconnectivity, heterogeneity, dynamic changes, huge scale, unique identity, sensing and actuation, autonomy, security.

| Domain | Examples |
|---|---|
| Home / building | lighting, HVAC, security |
| City | parking, street lights, traffic, waste |
| Energy | smart grid, smart meters |
| Industry | predictive maintenance, asset tracking |
| Health | remote monitoring, wearables |
| Logistics | fleet tracking, cold chain |
| Agriculture | soil moisture, irrigation |

**Challenges:** security, interoperability, scale, energy, regulation.

### A-II Q2. Explain the IoT Architecture Reference Model in detail. Discuss the IoT Domain Model, Information Model, Functional Model, and Communication Model with suitable diagrams. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q5 (A)</b>, <b>CAT-II Q5 (B)</b> and <b>CAT-II Q6 (A)</b>. Add the introduction below.</div>

**Reference model:** captures the key concepts of a domain independent of technology. The **IoT-A ARM** has a reference model (domain, information, functional, communication, security models) and a reference architecture (views and perspectives). **Security model:** trust, communication and service security, and privacy (identity management, pseudonyms).

### A-II Q3. Describe the IoT Reference Architecture. Explain the Functional View, Information View, Deployment and Operational View, and other relevant architectural views. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (A)</b>, then the table of <b>CAT-II Q6 (B)</b>.</div>

### A-II Q4. Discuss the real-world design constraints in IoT systems. Explain the technical design constraints, data representation, and data visualisation techniques with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q8 (B)</b>.</div>

### A-II Q5. Explain IoT implementation examples in industrial automation. Discuss SOA-based device integration and its role in industrial IoT applications. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (A)</b> and <b>CAT-II Q7 (B)</b>. Add the roles below.</div>

**Roles in industrial IoT:** predictive maintenance, real-time production tracking in ERP, energy monitoring, plug-and-produce reconfiguration, automatic quality data, remote monitoring of pipelines and wind farms.

<div class="pb"></div>

## IoT - Assignment III (Long Answers)

### A-III Q1. Explain the concept of the Enterprise-Integrated Web of Things with suitable examples. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q7 (B)</b>. Add the concept and examples below.</div>

**Concept:** the Web of Things uses web standards (HTTP, REST, JSON) to reach devices; the enterprise-integrated version makes device services part of enterprise IT, so **business processes use real-world data directly** with enterprise-grade security and management.

**Examples:**

1. ERP schedules energy-heavy jobs at off-peak tariff using live machine energy data.
2. A welding robot reports each weld; MES updates the work order.
3. RFID gates update SAP inventory automatically.
4. A vibration sensor triggers a maintenance order.

### A-III Q2. Explain IMC-AESOP and its role in transforming the Web of Things into the Cloud of Things. <span class="m a">Assignment</span>

<div class="ref">Write <b>CAT-II Q9 (A)</b>; end with the table of <b>CAT-II Q9 (B)</b>.</div>

### A-III Q3. Give an introduction to Commercial Building Automation and explain its importance and applications. <span class="m a">Assignment</span>

**Building automation:** central automatic control of HVAC, lighting, security, access, fire safety, lifts and energy through a **building management system (BMS)** using sensors, controllers and networks (BACnet, KNX, Modbus, DALI, IP).

```stack
# Building automation levels
Management level: BMS server, workstations, analytics
Automation level: DDC controllers, PLCs (BACnet/IP)
Field level: sensors (temperature, CO₂, occupancy), actuators, meters
```

**Importance:** buildings use about **40% of energy** and BA saves 20–30%; better comfort; safety and security; lower running costs; regulatory and green-building compliance.

**Applications:** occupancy-based HVAC and lighting, demand-controlled ventilation, sub-metering, demand response, integrated security, smart parking, lift management, space analytics, leak detection.

### A-III Q4. Explain the Phase One case study of Commercial Building Automation (Present Scenario). <span class="m a">Assignment</span>

```dot
rankdir=TB; b[label="On-premise BMS server and console",fillcolor="#fefcbf",color="#b7791f"];
{h[label="HVAC\n(BACnet)"];l[label="Lighting\n(DALI)"];s[label="Security\n(proprietary)"];f[label="Fire\n(proprietary)"]}->b[dir=none];
```

**Characteristics of today's buildings:**

1. **Separate subsystems** from different vendors and protocols.
2. **On-premise BMS** with limited integration; data used only for operation.
3. **Schedule-based control** (HVAC 8 am–6 pm), few sensors.
4. **Reactive maintenance** after failures or complaints.
5. **Little energy visibility** (main meter, monthly bills).
6. **Wired installation**, costly to change.

**Example:** an office with BACnet HVAC and relay lighting; empty meeting rooms are cooled and lights stay on; faults found by complaints.

**Limitations:** energy waste, poor comfort, high integration cost, vendor lock-in, weak security, no remote access.

### A-III Q5. Explain the Phase Two case study of Commercial Building Automation (Future Scenario) with suitable examples. <span class="m a">Assignment</span>

```dot
rankdir=BT; c[label="Cloud / edge platform\nanalytics · digital twin · ML · apps · grid link",shape=cylinder];
{o[label="Occupancy\nsensors"];l[label="Smart\nlights"];h[label="HVAC\ncontrollers"];m[label="Sub-meters"];e[label="EV chargers"]}->c[label="IP + MQTT / REST",fontsize=9];
```

**Characteristics of IoT-enabled buildings:**

1. One **converged IP network** with open APIs and semantic tagging.
2. **Dense wireless sensing** per room or desk.
3. **Cloud and edge analytics** - fault detection, predictive maintenance, ML control.
4. **Occupant apps** - book rooms, set comfort.
5. **Grid interaction** - demand response, solar, batteries, EV charging.
6. **Digital twin** for planning and visualisation.
7. **Security by design.**

**Examples:**

- Empty meeting room → HVAC set back and lights off (20–30% savings).
- Fan vibration predicts bearing failure → work order before breakdown.
- Utility peak signal → building pre-cools and dims lights.
- Analytics show 40% floor use → space consolidated.

**Challenges:** legacy integration, security, occupant privacy, cost and skills.
