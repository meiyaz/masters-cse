"""Adds the full form in brackets at the first use of each abbreviation in a topic or answer,
and lists the abbreviations of a unit. Tables' short cells, diagrams, code and formulas are left alone."""
import re,html
def D(s):
    o={}
    for ln in s.strip().split('\n'):
        for e in ln.split(';'):
            if '=' in e: k,v=e.split('=',1);o[k.strip()]=v.strip()
    return o
COM=D('''CPU=central processing unit;OS=operating system;API=application programming interface;GUI=graphical user interface;IEEE=Institute of Electrical and Electronics Engineers
ISO=International Organization for Standardization;FIFO=first in, first out;LIFO=last in, first out;SQL=structured query language;GIS=geographic information system''')
NET=D('''TCP=Transmission Control Protocol;UDP=User Datagram Protocol;IP=Internet Protocol;TCP/IP=Transmission Control Protocol / Internet Protocol;HTTP=Hypertext Transfer Protocol
FTP=File Transfer Protocol;SMTP=Simple Mail Transfer Protocol;DNS=Domain Name System;ICMP=Internet Control Message Protocol;IETF=Internet Engineering Task Force;RFC=Request for Comments
OSI=Open Systems Interconnection;LAN=local area network;WAN=wide area network;MAN=metropolitan area network;PAN=personal area network;MAC=medium access control;QoS=quality of service
VPN=virtual private network;TLS=Transport Layer Security;ISP=Internet service provider;IPv4=Internet Protocol version 4;IPv6=Internet Protocol version 6;ACK=acknowledgement;VoIP=voice over IP
OSPF=Open Shortest Path First;IS-IS=Intermediate System to Intermediate System;CBR=constant bit rate;RED=Random Early Detection;AES=Advanced Encryption Standard''')
S={}
S['cnm']=COM|NET|D('''ATM=Asynchronous Transfer Mode;ABR=available bit rate;UBR=unspecified bit rate;VBR=variable bit rate;GFR=guaranteed frame rate;AAL=ATM adaptation layer
RTO=retransmission timeout;RTT=round-trip time;SRTT=smoothed round-trip time;MCR=minimum cell rate;PCR=peak cell rate;SCR=sustainable cell rate;ACR=allowed cell rate;ICR=initial cell rate;CCR=current cell rate;MBS=maximum burst size;CDVT=cell delay variation tolerance;CDV=cell delay variation;CLR=cell loss ratio;MFS=maximum frame size
RM=resource management;FRM=forward resource management;BRM=backward resource management;ER=explicit rate;CI=congestion indication;NI=no increase;RIF=rate increase factor;RDF=rate decrease factor;EFCI=explicit forward congestion indication
RSVP=Resource Reservation Protocol;RTP=Real-time Transport Protocol;RTCP=RTP Control Protocol;MPLS=Multiprotocol Label Switching;LDP=Label Distribution Protocol;LSP=label switched path;LSR=label switching router;LER=label edge router;FEC=forwarding equivalence class;TTL=time to live;SSRC=synchronisation source;CSRC=contributing source;CNAME=canonical name;SDES=source description
WFQ=weighted fair queuing;FQ=fair queuing;PS=processor sharing;BRFQ=bit-round fair queuing;GPS=generalised processor sharing;WRED=weighted random early detection;EPD=early packet discard;PPD=partial packet discard
IntServ=Integrated Services;DiffServ=Differentiated Services;DSCP=Differentiated Services Code Point;DS=Differentiated Services;PHB=per-hop behaviour;EF=expedited forwarding;AF=assured forwarding;SLA=service level agreement;TSpec=traffic specification;RSpec=reservation specification;WF=wildcard filter;FF=fixed filter;SE=shared explicit
DE=discard eligibility;CLP=cell loss priority;GCRA=generic cell rate algorithm;TAT=theoretical arrival time;CIR=committed information rate;DLCI=data link connection identifier;FECN=forward explicit congestion notification;BECN=backward explicit congestion notification;ECN=explicit congestion notification;LAPF=Link Access Procedure for Frame Mode Bearer Services;FCS=frame check sequence;PVC=permanent virtual circuit;SVC=switched virtual circuit;EA=extended address
UNI=user-network interface;NNI=network-network interface;VPC=virtual path connection;VCC=virtual channel connection;VPI=virtual path identifier;VCI=virtual channel identifier;VP=virtual path;VC=virtual channel;GFC=generic flow control;PT=payload type;HEC=header error control;CS=convergence sublayer;SAR=segmentation and reassembly;CAC=connection admission control;UPC=usage parameter control;PDU=protocol data unit;CRC=cyclic redundancy check;TC=transmission convergence;PMD=physical medium dependent
WLAN=wireless local area network;AP=access point;STA=station;BSS=basic service set;ESS=extended service set;IBSS=independent basic service set;DIFS=distributed inter-frame space;SIFS=short inter-frame space;PIFS=point coordination inter-frame space;DCF=distributed coordination function;PCF=point coordination function;NAV=network allocation vector;WEP=Wired Equivalent Privacy;WPA=Wi-Fi Protected Access;SSID=service set identifier;BSSID=basic service set identifier;OFDM=orthogonal frequency division multiplexing;OFDMA=orthogonal frequency division multiple access;MIMO=multiple input, multiple output;ISM=industrial, scientific and medical;MSDU=MAC service data unit;PHY=physical layer
CSMA/CD=carrier sense multiple access with collision detection;CSMA/CA=carrier sense multiple access with collision avoidance;RTS/CTS=request to send / clear to send;UTP=unshielded twisted pair;SCSI=Small Computer System Interface;SAN=storage area network;ISDN=Integrated Services Digital Network;ANSI=American National Standards Institute;HDLC=High-level Data Link Control;PPP=Point-to-Point Protocol;RPC=remote procedure call;SSH=Secure Shell
SACK=selective acknowledgement;MSS=maximum segment size;MTU=maximum transmission unit;MSL=maximum segment lifetime;AIMD=additive increase, multiplicative decrease;BBR=bottleneck bandwidth and round-trip propagation time;ERICA=Explicit Rate Indication for Congestion Avoidance;EPRCA=Enhanced Proportional Rate Control Algorithm;CoDel=controlled delay;TOS=type of service;IGMP=Internet Group Management Protocol;BGP=Border Gateway Protocol;NTP=Network Time Protocol''')
S['cnm']|=D('W3C=World Wide Web Consortium;SONET/SDH=Synchronous Optical Network / Synchronous Digital Hierarchy;TCA=traffic conditioning agreement;GbE=Gigabit Ethernet;WiMAX=Worldwide Interoperability for Microwave Access;LIB=label information base;LFIB=label forwarding information base')
S['dsa']=COM|D('''CDS=Campbell, Dudek and Smith;NEH=Nawaz, Enscore and Ham;BST=binary search tree;AVL=Adelson-Velsky and Landis;BF=balance factor;LL=left-left;RR=right-right;LR=left-right;RL=right-left;MRT=mean retrieval time;ADT=abstract data type;DP=dynamic programming;MST=minimum spanning tree;BFS=breadth-first search;HBLT=height-biased leftist tree;WBLT=weight-biased leftist tree;CFS=Completely Fair Scheduler;TVSP=tree vertex splitting problem;NP=nondeterministic polynomial time;IP=Internet Protocol;NTFS=New Technology File System''')
S['iot']=COM|NET|D('''IoT=Internet of Things;M2M=machine-to-machine;IoT-A=Internet of Things Architecture project;VE=virtual entity;PE=physical entity;FG=functionality group;FC=functional component;ERP=enterprise resource planning;MES=manufacturing execution system;CRM=customer relationship management;BPEL=Business Process Execution Language
CoAP=Constrained Application Protocol;MQTT=Message Queuing Telemetry Transport;MQTT-SN=MQTT for Sensor Networks;REST=Representational State Transfer;SOAP=Simple Object Access Protocol;AMQP=Advanced Message Queuing Protocol;DPWS=Devices Profile for Web Services;OPC UA=Open Platform Communications Unified Architecture;RPL=Routing Protocol for Low-power and lossy networks;LwM2M=Lightweight Machine-to-Machine
SOA=service-oriented architecture;SOCRADES=Service-Oriented Cross-layer Infrastructure for Distributed smart Embedded devices;IMC-AESOP=ArchitecturE for Service-Oriented Process monitoring and control;SIA=SOCRADES Integration Architecture;WoT=Web of Things
JSON=JavaScript Object Notation;XML=Extensible Markup Language;CBOR=Concise Binary Object Representation;EXI=Efficient XML Interchange;SenML=Sensor Measurement Lists;CSV=comma-separated values;RDF=Resource Description Framework;OWL=Web Ontology Language;JSON-LD=JSON for Linked Data;SSN/SOSA=Semantic Sensor Network / Sensor, Observation, Sample and Actuator ontologies
XaaS=everything as a service;IaaS=infrastructure as a service;PaaS=platform as a service;SaaS=software as a service;AWS=Amazon Web Services;DIKW=data, information, knowledge, wisdom;CEP=complex event processing;KPI=key performance indicator;OEE=overall equipment effectiveness;AI=artificial intelligence;ML=machine learning;TinyML=machine learning on microcontrollers
BLE=Bluetooth Low Energy;LPWAN=low-power wide area network;LoRaWAN=Long Range Wide Area Network;LoRa=long range radio;LTE-M=LTE for machines;NB-IoT=Narrowband Internet of Things;RFID=radio-frequency identification;SMS=short message service;GPRS=General Packet Radio Service;GPS=Global Positioning System;SIM=subscriber identity module;MCU=microcontroller unit;RAM=random access memory
ETSI=European Telecommunications Standards Institute;ITU-T=International Telecommunication Union, Telecommunication sector;OMA=Open Mobile Alliance;GDPR=General Data Protection Regulation;EU=European Union;GVC=global value chain;IIRA=Industrial Internet Reference Architecture;RAMI=Reference Architectural Model Industrie
PLC=programmable logic controller;SCADA=supervisory control and data acquisition;DCS=distributed control system;HMI=human-machine interface;ISA-95=International Society of Automation standard 95
HVAC=heating, ventilation and air conditioning;BMS=building management system;BAS=building automation system;BA=building automation;BACnet=Building Automation and Control networks;DALI=Digital Addressable Lighting Interface;LonWorks=Local Operating Network;PIR=passive infrared;LED=light-emitting diode;EV=electric vehicle;CCTV=closed-circuit television;BIM=building information modelling;ECG=electrocardiogram;BP=blood pressure;VAV=variable air volume;VLAN=virtual local area network;IT=information technology''')
S['iot'].pop('CBR',0);S['iot'].pop('RED',0);S['iot']|=D('W3C=World Wide Web Consortium')
S['pca']=COM|D('''FIT=failures in time;ACC=accumulator;IF=instruction fetch;ID=instruction decode;EX=execute;MEM=memory access;WB=write back;FP=floating point;ALU=arithmetic logic unit;PC=program counter;NPC=next program counter;IR=instruction register;NOP=no operation
ILP=instruction-level parallelism;TLP=thread-level parallelism;DLP=data-level parallelism;SISD=single instruction, single data;SIMD=single instruction, multiple data;MISD=multiple instruction, single data;MIMD=multiple instruction, multiple data;CPI=clock cycles per instruction;IPC=instructions per clock cycle;IC=instruction count;AMAT=average memory access time;MR=miss rate
ISA=instruction set architecture;RISC=reduced instruction set computer;GPR=general-purpose register;VLIW=very long instruction word;EPIC=explicitly parallel instruction computing;IA-64=Intel Architecture 64-bit
RAW=read after write;WAR=write after read;WAW=write after write;RAR=read after read;ROB=reorder buffer;RS=reservation station;CDB=common data bus;BTB=branch target buffer;BHT=branch history table;TAGE=tagged geometric history length;ALAT=advanced load address table;GCD=greatest common divisor
SMT=simultaneous multithreading;CMP=chip multiprocessor;SMP=symmetric multiprocessor;DSM=distributed shared memory;UMA=uniform memory access;NUMA=non-uniform memory access;MSI=Modified, Shared, Invalid;MESI=Modified, Exclusive, Shared, Invalid;MOESI=Modified, Owned, Exclusive, Shared, Invalid;TSO=total store order;PSO=partial store order;DRF=data-race-free;LL/SC=load linked / store conditional
SRAM=static random access memory;DRAM=dynamic random access memory;SDRAM=synchronous dynamic random access memory;DDR=double data rate;GDDR=graphics double data rate;HBM=high bandwidth memory;RAS=row address strobe;CAS=column address strobe;ECC=error-correcting code;TLB=translation lookaside buffer;VIPT=virtually indexed, physically tagged
RAID=redundant array of independent disks;MTTF=mean time to failure;MTTR=mean time to repair;MTBF=mean time between failures;IOPS=I/O operations per second;SSD=solid-state drive;HDD=hard disk drive;DMA=direct memory access;PCIe=Peripheral Component Interconnect Express;USB=Universal Serial Bus;SATA=Serial ATA;NVMe=Non-Volatile Memory Express;RPM=revolutions per minute;OLTP=online transaction processing
SPEC=Standard Performance Evaluation Corporation;TPC=Transaction Processing Performance Council;EEMBC=Embedded Microprocessor Benchmark Consortium;DVFS=dynamic voltage and frequency scaling;DSP=digital signal processor;GPU=graphics processing unit;JVM=Java virtual machine;AI=artificial intelligence;ICOUNT=instruction count fetch policy''')
S['oose']=COM|D('''OOAD=object-oriented analysis and design;OOA=object-oriented analysis;OOD=object-oriented design;OOP=object-oriented programming;OO=object-oriented;UML=Unified Modeling Language;UP=Unified Process;RUP=Rational Unified Process;UI=user interface;POS=point of sale;MVC=Model-View-Controller;OMG=Object Management Group;MDA=model-driven architecture
GRASP=General Responsibility Assignment Software Patterns;GoF=Gang of Four;RDD=responsibility-driven design;FURPS=functionality, usability, reliability, performance, supportability;SSD=system sequence diagram;DCD=design class diagram;EBP=elementary business process;DAO=data access object;EEN=execution environment node;JVM=Java virtual machine;RMI=remote method invocation;JMS=Java Message Service;UPC=Universal Product Code;EAN=European Article Number;SMS=short message service;UPI=Unified Payments Interface;GST=Goods and Services Tax;HP=Hewlett-Packard;HR=human resources''')
S['or']=COM|D('''LP=linear programming;LPP=linear programming problem;RHS=right-hand side;VAM=Vogel's approximation method;NWCR=north-west corner rule;LCM=least cost method;MODI=modified distribution;IBFS=initial basic feasible solution;MST=minimal spanning tree;PCB=printed circuit board
PERT=Program Evaluation and Review Technique;CPM=Critical Path Method;ES=earliest start;EF=earliest finish;LS=latest start;LF=latest finish;TF=total float;FF=free float;IF=independent float;DP=dynamic programming;CDS=Campbell, Dudek and Smith;NEH=Nawaz, Enscore and Ham''')
S['adslab']=S['dsa']|D('DFS=depth-first search')
S['nplab']=COM|NET|D('''NS-2=Network Simulator 2;NS-3=Network Simulator 3;GBN=Go-Back-N;SR=Selective Repeat;DV=distance vector;LS=link state;RIP=Routing Information Protocol;SNMP=Simple Network Management Protocol;MIB=management information base;OID=object identifier;IMAP=Internet Message Access Protocol;POP3=Post Office Protocol version 3;NAM=Network Animator;OTcl=object-oriented Tcl;BSD=Berkeley Software Distribution;SYN=synchronise;HTTPS=Hypertext Transfer Protocol Secure;IDE=integrated development environment;TLD=top-level domain;NIO=non-blocking input/output;MX=mail exchanger;CNAME=canonical name''')
WEB=D('''HTTP=Hypertext Transfer Protocol;HTTPS=Hypertext Transfer Protocol Secure;HTML=Hypertext Markup Language;XHTML=Extensible Hypertext Markup Language;CSS=Cascading Style Sheets;XML=Extensible Markup Language;JSON=JavaScript Object Notation;DTD=document type definition;XSD=XML Schema Definition;DOM=Document Object Model;SAX=Simple API for XML
JSP=JavaServer Pages;ASP=Active Server Pages;PHP=PHP: Hypertext Preprocessor;CGI=Common Gateway Interface;URL=uniform resource locator;JDBC=Java Database Connectivity;ODBC=Open Database Connectivity;ADO=ActiveX Data Objects;XSS=cross-site scripting;CSRF=cross-site request forgery;PDO=PHP Data Objects;CDN=content delivery network
AJAX=Asynchronous JavaScript and XML;REST=representational state transfer;SOAP=Simple Object Access Protocol;W3C=World Wide Web Consortium;DAO=data access object;MVC=Model-View-Controller;IIS=Internet Information Services;LAMP=Linux, Apache, MySQL, PHP;StAX=Streaming API for XML''')
DBX=D('''DBMS=database management system;ACID=atomicity, consistency, isolation, durability;WAL=write-ahead logging;MVCC=multiversion concurrency control;JVM=Java virtual machine;ETL=extract, transform, load;OLAP=online analytical processing;OLTP=online transaction processing;CAP=consistency, availability, partition tolerance''')
S['rmi']=D('''IPR=intellectual property rights;GI=geographical indication;PCT=Patent Cooperation Treaty;WIPO=World Intellectual Property Organization;TRIPS=Trade-Related Aspects of Intellectual Property Rights;WTO=World Trade Organization;CSIR=Council of Scientific and Industrial Research;DST=Department of Science and Technology;SERB=Science and Engineering Research Board;ANRF=Anusandhan National Research Foundation
AICTE=All India Council for Technical Education;UGC=University Grants Commission;TRL=technology readiness level;NDA=non-disclosure agreement;TKDL=Traditional Knowledge Digital Library;TK=traditional knowledge;FFP=fabrication, falsification, plagiarism;APA=American Psychological Association;ANOVA=analysis of variance;DRDO=Defence Research and Development Organisation;ICMR=Indian Council of Medical Research
MeitY=Ministry of Electronics and Information Technology;TNSCST=Tamil Nadu State Council for Science and Technology;IPAB=Intellectual Property Appellate Board;NRDC=National Research Development Corporation;CPC=Cooperative Patent Classification;IPC=International Patent Classification;GPL=General Public License;IEEE=Institute of Electrical and Electronics Engineers;ACM=Association for Computing Machinery;USPTO=United States Patent and Trademark Office
IMRaD=Introduction, Methods, Results and Discussion;NIRF=National Institutional Ranking Framework;DBT=Department of Biotechnology;LoRa=long range radio;AI=artificial intelligence''')
S['dbt']=COM|DBX|WEB|D('''DDBMS=distributed database management system;DDB=distributed database;OODB=object-oriented database;OODBMS=object-oriented database management system;ORDBMS=object-relational database management system;ORM=object-relational mapping;OQL=object query language;ODL=object definition language;ODMG=Object Data Management Group;OID=object identifier;DSN=data source name;ECA=event-condition-action
BCNF=Boyce-Codd normal form;FD=functional dependency;EER=enhanced entity-relationship;ER=entity-relationship;KDD=knowledge discovery in databases;DAC=discretionary access control;MAC=mandatory access control;RBAC=role-based access control;TF=term frequency;IDF=inverse document frequency;IR=information retrieval;MBR=minimum bounding rectangle;GPS=Global Positioning System
EDB=extensional database;IDB=intensional database;CBIR=content-based image retrieval;BLOB=binary large object;OWL=Web Ontology Language;SIX=shared with intention exclusive;IX=intention exclusive;SSD=solid-state drive;RAID=redundant array of independent disks;JPA=Java Persistence API;TC=transaction coordinator;TM=transaction manager''')
S['dbt'].pop('LAMP',0)
S['aos']=COM|D('''CS=critical section;PCB=process control block;RPC=remote procedure call;DSM=distributed shared memory;DFS=distributed file system;NFS=Network File System;AFS=Andrew File System;HDFS=Hadoop Distributed File System;GFS=Google File System;VFS=virtual file system;WFG=wait-for graph;CSP=Communicating Sequential Processes;RAID=redundant array of independent disks;ACK=acknowledgement
UMA=uniform memory access;NUMA=non-uniform memory access;NORMA=no remote memory access;CAS=compare and swap;TLB=translation lookaside buffer;WAL=write-ahead logging;DDBS=distributed database system;TM=transaction manager;DM=data manager;VN=version number;RU=replicas updated;DS=distinguished site;GCPN=global checkpoint number;LCPN=local checkpoint number;BCPT=before-checkpoint transaction;ACPT=after-checkpoint transaction
PBFT=Practical Byzantine Fault Tolerance;ACID=atomicity, consistency, isolation, durability;SC=sequential consistency;BSS=Birman, Schiper and Stephenson''')
S['cot']=COM|D('''ILP=instruction-level parallelism;VLIW=very long instruction word;RISC=reduced instruction set computer;DAG=directed acyclic graph;DFA=deterministic finite automaton;NFA=nondeterministic finite automaton;LALR=look-ahead left-to-right;JIT=just-in-time;SIMD=single instruction, multiple data;SPMD=single program, multiple data;SMP=symmetric multiprocessor;NUMA=non-uniform memory access
GCD=greatest common divisor;SCC=strongly connected component;PDG=program dependence graph;BDD=binary decision diagram;ROBDD=reduced ordered binary decision diagram;OBDD=ordered binary decision diagram;SOR=successive over-relaxation;EDB=extensional database;IDB=intensional database;ALU=arithmetic logic unit;GPU=graphics processing unit;NP=nondeterministic polynomial time;IF=instruction fetch;ID=instruction decode;EX=execute;MEM=memory access;WB=write back''')
S['wpd']=COM|DBX|WEB|D('''TCP/IP=Transmission Control Protocol / Internet Protocol;TCP=Transmission Control Protocol;UDP=User Datagram Protocol;IP=Internet Protocol;DNS=Domain Name System;TLS=Transport Layer Security;WWW=World Wide Web;SGML=Standard Generalized Markup Language;BOM=Browser Object Model;JSTL=Jakarta Standard Tag Library;XSLT=Extensible Stylesheet Language Transformations
RSS=Really Simple Syndication;SVG=Scalable Vector Graphics;CRUD=create, read, update, delete;FLWOR=for, let, where, order by, return;WAMP=Windows, Apache, MySQL, PHP;GPL=General Public License;SMS=short message service''')
S['mbd']=COM|DBX|D('''HDFS=Hadoop Distributed File System;GFS=Google File System;YARN=Yet Another Resource Negotiator;TB=terabyte;PB=petabyte;EB=exabyte;BI=business intelligence;UPI=Unified Payments Interface;OTP=one-time password;PD=probability of default;LGD=loss given default;EAD=exposure at default;CTR=click-through rate;ROI=return on investment;GDPR=General Data Protection Regulation
IaaS=infrastructure as a service;PaaS=platform as a service;SaaS=software as a service;NoSQL=not only SQL;BASE=basically available, soft state, eventually consistent;CAS=compare and set;ETag=entity tag;GUID=globally unique identifier;NCDC=National Climatic Data Center;CRC=cyclic redundancy check;RPC=remote procedure call;DAG=directed acyclic graph;RDBMS=relational database management system;CQL=Cassandra Query Language
UDF=user-defined function;UDAF=user-defined aggregate function;UDTF=user-defined table-generating function;DDL=data definition language;DML=data manipulation language;ORC=Optimized Row Columnar;SerDe=serializer and deserializer;CSV=comma-separated values;JSON=JavaScript Object Notation;XML=Extensible Markup Language;REST=representational state transfer;HTTP=Hypertext Transfer Protocol;EMR=Elastic MapReduce;SFTP=SSH File Transfer Protocol;LZO=Lempel-Ziv-Oberhumer''')
S['aoslab']=COM|DBX|D('''LAN=local area network;WAN=wide area network;TCP/IP=Transmission Control Protocol / Internet Protocol;MAC=medium access control;IP=Internet Protocol;DNS=Domain Name System;DHCP=Dynamic Host Configuration Protocol;UTP=unshielded twisted pair;NIC=network interface card;APIPA=Automatic Private IP Addressing;RMI=Remote Method Invocation;RPC=remote procedure call;POSIX=Portable Operating System Interface''')
S['wplab']=COM|DBX|WEB
S['erw']=D('''IMRaD=Introduction, Methods, Results and Discussion;IEEE=Institute of Electrical and Electronics Engineers;APA=American Psychological Association;MLA=Modern Language Association;UGC=University Grants Commission;CARS=Create a Research Space;CNN=convolutional neural network;SVM=support vector machine;LNCS=Lecture Notes in Computer Science;TCP=Transmission Control Protocol''')
S['pdl']=D('''SWOT=strengths, weaknesses, opportunities, threats;CAT=continuous assessment test;CNM=Computer Networks and Management''')
S['rps']=D('''USB=Universal Serial Bus;PDF=Portable Document Format;AI=artificial intelligence''')
for _k in ('rmi','dbt','aos','cot','wpd','mbd','aoslab','wplab'): S[_k].pop('OS',0)
def rx(sid):
    ks=sorted(S[sid],key=len,reverse=True)
    return re.compile(r"(?<![\w/\-+.&#])("+'|'.join(map(re.escape,ks))+r")(s?)(?![\w/\-+])")
RX={k:rx(k) for k in S}
def rxl(sid):
    ks=sorted(S[sid],key=len,reverse=True)
    return re.compile(r"(?<![\w\-+.&#])("+'|'.join(map(re.escape,ks))+r")(s?)(?![\w\-+])")
RXL={k:rxl(k) for k in S}
norm=lambda t:re.sub(r'[^a-z0-9]+',' ',html.unescape(t).lower().replace('isation','ization').replace('ised','ized').replace('queueing','queuing').replace('time out','timeout').replace('behavior','behaviour')).strip()
MATH=set('=×+−*≤≥<>·^|÷≈∑Σ←→⇒√')
SKIPTAG={'pre','code','h1','h2','h4','a','sub','sup','svg'}
TOK=re.compile(r'(<[^>]+>)')
def plural(w): return w if w.endswith('s') and not w.endswith(('class','access')) else w[:-1]+'ies' if re.search('[^aeiou]y$',w) else w+('es' if w.endswith(('ss','x','ch')) else 's')
def expand(sid,h):
    if sid not in S or not h: return h
    d=dict(S[sid]);hold=[]
    # same letters, different meaning in this topic
    if sid=='cnm' and re.search(r'802\.11|\bBSS\b',h): d['DS']='distribution system'
    if sid=='cnm' and 'MPLS' in h: d['TC']='traffic class'
    if sid=='iot' and re.search(r'(Wi-Fi|Ethernet),?\s*PLC\b',re.sub(r'<[^>]+>','',h)): d['PLC']='power line communication'
    def keep(m): hold.append(m[0]);return f'<hold {len(hold)-1}>'
    x=re.sub(r'<svg.*?</svg>|<div class="stk">.*?</div>\s*</div>\s*</div>|<pre.*?</pre>',keep,h,flags=re.S)
    toks=TOK.split(x);seen=set();out=[];stack=[];flat=''
    grid=False
    for i,t in enumerate(toks):
        if i%2:
            m=re.match(r'<(/?)(\w+)([^>]*)>',t)
            if m and m[2] not in('hold','br','hr','img','input','col'):
                if m[1]:
                    while stack:
                        a=stack.pop()
                        if a[0]==m[2]: break
                elif not t.endswith('/>'):
                    cls=m[3];bad=m[2] in SKIPTAG or bool(re.search(r'class=["\'](paper|m|ref|stt|part|prac|small syl|syl|small)\b',cls))
                    if m[2]=='tr':
                        c=re.match(r'.*?</tr>',''.join(toks[i:i+400]),re.S);grid=bool(c) and len(re.findall(r'<t[dh]\b',c[0]))>5
                    if m[2] in('td','th'):
                        c=re.match(r'.*?</t[dh]>',''.join(toks[i:i+60]),re.S);bad=bad or grid and (not c or len(re.sub(r'<[^>]+>','',c[0]))<14)
                    stack.append((m[2],bad))
            out.append(t);flat+=' ' if not re.match(r'</?(strong|em|b|i|span|sub|sup)\b',t) else '';continue
        if any(b for _,b in stack) or not t.strip(): out.append(t);flat+=t;continue
        after=''.join(re.sub(r'<[^>]+>','',y) for y in toks[i+1:i+14])
        res='';last=0
        for m in RX[sid].finditer(t):
            k=m[1]
            if k in seen: continue
            pre=flat+t[:m.start()];post=t[m.end():]+after
            full=norm(d[k]);ctx=norm(post[:len(d[k])+45])
            before=norm(pre)
            if full in before or full in ctx: seen.add(k);continue
            p1=pre.rstrip()[-1:];n1=post.lstrip()[:1]
            if re.match(r'\s*\w+\s*=',post) or re.search(r'\w\((?:[^()]*,\s*)?$',pre[-40:]): continue   # formula or function call
            if post[:1].isalnum() or (k in('PC','IT') and m[2]): continue
            q=re.match(r'\s*\(([^)]*)',post)
            if q and not re.fullmatch(r'[ivx]+|\w',q[1].strip()):
                fw=full.split();gw=norm(q[1]).split()
                if sum(w in gw for w in fw)*2>len(fw): seen.add(k);continue
                g=re.match(r'\s*\(',t[m.end():])
                if g:   # join with the bracket that is already there
                    res+=t[last:m.end()]+' (<span class="ab">'+html.escape(plural(d[k]) if m[2] else d[k],quote=False)+'; </span>';last=m.end()+g.end();seen.add(k);continue
            if p1 in MATH or n1 in MATH or html.unescape(post.lstrip()[:5])[:1] in '<>' : continue
            if p1=='(' and n1==')':
                # "(ABC)" straight after its own words
                w=before.split()[-len(full.split())-2:];ini=k.replace('-','').replace('/','').lower()
                if sum(z in w for z in full.split())*2>len(full.split()) or ''.join(a[0] for a in w).endswith(ini): seen.add(k);continue
            depth=n=0
            for ch in reversed(re.sub(r'(?:^|(?<=\s))\w{1,2}\)','',pre[-200:])):
                if ch==')': n+=1
                elif ch=='(':
                    if n: n-=1
                    else: depth=1;break
            o,c=('[',']') if depth>0 else ('(',')')
            res+=t[last:m.end()]+f'<span class="ab"> {o}{html.escape(plural(d[k]) if m[2] else d[k],quote=False)}{c}</span>';last=m.end();seen.add(k)
        out.append(res+t[last:]);flat+=t
    y=''.join(out)
    unh=lambda z:re.sub(r'<hold (\d+)>',lambda m:hold[int(m[1])],z)
    done=set(seen)
    def note(txt,cls):
        txt=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(style|pre|code)\b.*?</\1>','',txt,flags=re.S)))
        ks=[]
        for m in RXL[sid].finditer(txt):
            k=m[1]
            if k in done or k in('IT','PC') and m[2]: continue
            done.add(k);ks.append(k)
        if not ks: return ''
        s=', '.join(f'{k} ({html.escape(d[k],quote=False)})' for k in ks)
        return f'<p class="abk">{s}</p>' if cls=='p' else f'<span class="ab"> [{s}]</span>'
    WORD=re.compile(r"(?<![\w\-+.&#/])[A-Za-z0-9]+(?:[-/][A-Za-z0-9]+)*(?![\w/+])")
    tk=TOK.split(y);st=[];o2=[]
    BAD=SKIPTAG|{'table','style','title'};acc=''
    for i,x2 in enumerate(tk):
        if i%2:
            m=re.match(r'<(/?)(\w+)([^>]*)>',x2)
            if m and m[2] not in('hold','br','hr','img','input','col') and not x2.endswith('/>'):
                if m[1]:
                    while st:
                        if st.pop()[0]==m[2]: break
                else: st.append((m[2],m[2] in BAD or bool(re.search(r'class=["\'](paper|m|ref|stt|part|prac|small syl|syl|small|ab|abk)\b',m[3]))))
                if m[2] in('p','li','h3','h4','div'): acc=''
            o2.append(x2);continue
        if any(z for _,z in st) or not x2.strip(): o2.append(x2);acc+=x2;continue
        nxt=''.join(re.sub(r'<[^>]+>','',q) for q in tk[i+1:i+6])
        r='';l=0
        for m in WORD.finditer(x2):
            w=m[0];parts=[w] if w in d else [w[:-1]] if w[-1:]=='s' and w[:-1] in d else w.split('/') if '/' in w else []
            parts=[q if q in d else q[:-1] if q[-1:]=='s' and q[:-1] in d else q for q in parts]
            new=[q for q in parts if q in d and q not in done]
            pre=acc+x2[:m.start()];post=x2[m.end():]+nxt
            if not new or post[:1]=='-' or re.search(r'\w\((?:[^()]*,\s*)?$',pre[-40:]) or w in('PCs','ITs'): continue
            done.update(new)
            full=' / '.join(d[q] for q in parts) if all(q in d for q in parts) else ', '.join(f'{q}: {d[q]}' for q in new)
            dep=len(re.sub(r'\([^()]*\)','',re.sub(r'\([^()]*\)','',pre)).split('('))>1
            op,cl=('[',']') if dep else ('(',')')
            r+=x2[l:m.end()]+f'<span class="ab"> {op}{html.escape(full,quote=False)}{cl}</span>';l=m.end()
        o2.append(r+x2[l:]);acc+=x2
    y=''.join(o2)
    # under a diagram or table only when the text never explains it
    y=re.sub(r'<hold (\d+)>(\s*</div>)?',lambda m:m[0]+('' if hold[int(m[1])].startswith('<pre') else note(hold[int(m[1])],'p')),y)
    y=re.sub(r'<table\b.*?</table>',lambda m:m[0]+note(m[0],'p'),y,flags=re.S)
    y=re.sub(r'<h3\b.*?</h3>',lambda m:re.sub(r'<span class="ab">(.*?)</span>',r'\1',m[0]),y,flags=re.S)   # headings: plain text
    return unh(y)
