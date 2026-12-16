@unit M2M TO IOT - THE GLOBAL CONTEXT
@topic The vision: introduction, from M2M to IoT | c1:Q1; c1:Q8 (B); a1:A-I Q1
- M2M: device-to-server automation in vertical silos. IoT: open, IP-based, horizontal, data shared across applications.

@topic M2M towards IoT - the global context | c1:Q5 (A); a1:A-I Q1
- Drivers: cheap sensors and radios, IPv6, cloud and analytics; societal challenges (urbanisation, energy, ageing, climate); standards (ETSI, oneM2M, IETF, 3GPP).

@topic A use case example and differing characteristics | c1:Q5 (B); c1:Q8 (B)
- Remote patient monitoring: M2M panic button vs IoT platform combining many sensors and services. Differences in architecture, openness, data use, stakeholders, business models.

@topic Market perspective: definitions, M2M and IoT value chains | c1:Q2; c1:Q6 (A); c1:Q8 (A); a1:A-I Q2
- Value chain stages: inputs, production, processing, packaging, distribution, marketing. IoT value chain treats data as the product; new actors such as data brokers and platforms.

@topic Emerging industrial structure for IoT | c1:Q6 (B); a1:A-I Q2
- From vertical integration to horizontal layers (devices, connectivity, platforms, data, applications) with ecosystems and information marketplaces.

@topic International global value chain and global information monopolies | c1:Q8 (A); a1:A-I Q3
- Value is spread across countries; platform owners gain network effects and lock-in; responses: open standards, data portability, competition law.

@unit M2M TO IOT - AN ARCHITECTURAL OVERVIEW
@topic Building an architecture; design principles and needed capabilities | c1:Q3; c1:Q7 (A); c1:Q9 (A); a1:A-I Q4
- Principles: interoperability, scalability, security by design, loose coupling, abstraction, energy awareness, reuse. Capabilities: device and data management, discovery, security, analytics, semantics.

@topic IoT architecture outline and standards considerations | c1:Q7 (A); c1:Q9 (A); a1:A-I Q4; a1:A-I Q5
- Device & gateway domain, network domain, application domain; ETSI M2M reference points mIa, dIa, mId. Standards: oneM2M, IETF (6LoWPAN, RPL, CoAP), IEEE 802.15.4, 3GPP, W3C WoT, OMA LwM2M.

@topic Technology fundamentals: devices, gateways, local and wide-area networking | c1:Q7 (B); c1:Q9 (B); a1:A-I Q5
- Constrained devices; gateways translate protocols, aggregate, secure, act at the edge. Local: Zigbee, BLE, Wi-Fi; wide area: cellular, NB-IoT, LTE-M, LoRaWAN.

@topic Data management, business processes, XaaS, analytics, knowledge management | c1:Q4; c1:Q9 (B)
- Data life cycle; real-world events driving ERP processes; Sensing/Data/Analytics-as-a-Service; descriptive to prescriptive analytics; ontologies for knowledge.

@unit IOT ARCHITECTURE - STATE OF THE ART
@topic Introduction and state of the art | a2:A-II Q1
- IoT-A ARM, ITU-T Y.2060, oneM2M; current platforms, protocols, edge/AI.

@topic Reference model: domain, information, functional, communication models | c2:Q1; c2:Q2; c2:Q5 (A); c2:Q5 (B); c2:Q6 (A); a2:A-II Q2
- Domain: user, PE, VE, device, resource, service. Information: VE, attributes, values, metadata, associations. Functional: FGs (device, communication, IoT service, VE, service organisation, process management, management, security). Communication: interoperability stack, identifier/locator separation.

@topic Reference architecture: functional, information, deployment & operational views | c2:Q6 (B); c2:Q8 (A); a2:A-II Q3
- Functional view = components; information view = data and flow patterns; deployment view = mapping onto devices, gateways, cloud; perspectives for evolution, availability, security, performance.

@topic Real-world design constraints; data representation and visualisation | c2:Q3; c2:Q8 (B); a2:A-II Q4
- Energy, memory, bandwidth, lossy links, security, cost, environment. Formats JSON, CBOR, SenML, EXI; semantics; dashboards, heat maps, maps, digital twins.

@unit IOT IMPLEMENTATION EXAMPLES
@topic Industrial automation: SOA-based device integration | c2:Q7 (A); a2:A-II Q5
- Flatten the ISA-95 pyramid; devices expose DPWS/OPC UA/REST services; middleware for discovery, eventing and management.

@topic SOCRADES: the enterprise-integrated Web of Things | c2:Q4; c2:Q7 (B); a3:A-III Q1
- SOCRADES Integration Architecture connects DPWS/REST devices to ERP/MES via discovery, service catalogue and business process monitoring.

@topic IMC-AESOP: from the Web of Things to the Cloud of Things | c2:Q9 (A); c2:Q9 (B); a3:A-III Q2
- Cloud-based SCADA/DCS service groups (alarms, historian, control, HMI, simulation…), in-network and in-cloud services, migration of legacy systems.

@unit CASE STUDY
@topic Commercial building automation: introduction | a3:A-III Q3
- BMS for HVAC, lighting, security, fire, energy; BACnet, KNX, LonWorks, Modbus; energy and comfort benefits.

@topic Phase one: commercial building automation today | a3:A-III Q4
- Siloed subsystems, schedule-based control, on-premise BMS, limited data and integration.

@topic Phase two: commercial building automation in the future | a3:A-III Q5
- Converged IP/IoT, dense wireless sensing, cloud analytics, occupant apps, grid interaction, digital twins.
