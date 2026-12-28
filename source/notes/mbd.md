@unit UNDERSTANDING BIG DATA
@topic What is big data and why big data
**Big data** is data that is too large, too fast or too varied to be stored and processed by ordinary databases on one machine.

**The Vs.**

| V | Meaning | Example |
|---|---|---|
| Volume | very large size | terabytes, petabytes |
| Velocity | arrives very fast | UPI payments, sensor readings |
| Variety | many forms | tables, text, video, clicks |
| Veracity | may be wrong or incomplete | false reviews |
| Value | must be useful | better decisions |

**Units.** 1 TB = 1000 GB, 1 PB = 1000 TB, 1 EB = 1000 PB.

**Why big data now?** Smartphones and sensors produce it, storage is cheap, and tools such as Hadoop can process it on ordinary computers.

**Why not one big machine?** Reading 1 TB from one disk at 100 MB/s takes 10 000 s, nearly 2.8 hours. With 100 disks reading together: 100 s. So the idea is: **many cheap machines, each working on its own part**.

```dot
rankdir=LR; a[label="1 TB on 1 disk\n10 000 s",fillcolor="#f8d7da"];b[label="split into 100 parts"];c[label="100 disks together\n100 s",fillcolor="#d4edda"]; a->b->c;
```

**Traditional and big data.**

| Point | Traditional | Big data |
|---|---|---|
| Size | GB to TB | TB to PB |
| Structure | tables | any |
| Growth | bigger machine (scale up) | more machines (scale out) |
| Schema | before writing | when reading |
| Processing | data goes to the program | program goes to the data |

**Benefits.** Better decisions, new products, lower cost, early warning, personal service. **Difficulties.** Privacy, quality, skilled people, security, cost of storage.

**Exam tip.** Define with the Vs in a table, do the 1 TB calculation, and compare with traditional data.

@topic Convergence of key trends and unstructured data
**Convergence of trends.** Big data became possible because several things came together at the same time.

```dot
rankdir=TB; a[label="More data\nphones, sensors, social media"];b[label="Cheap storage\nand cloud"];c[label="Cheap computing\nmany ordinary machines"];d[label="Open source tools\nHadoop, NoSQL"];e[label="Better methods\nmachine learning"];z[label="Big data analytics",fillcolor="#fff3cd"]; a->z;b->z;c->z;d->z;e->z;
```

- Computing (hardware and software) and **analytics** used to be separate worlds. Now business users want answers from all data, quickly.
- Data comes from **inside** the company (sales) and from **outside** (social media, weather, open government data).
- Work has moved from "what happened?" to "what will happen, and what should we do?"

**Four levels of analytics.**

| Level | Question | Example |
|---|---|---|
| Descriptive | what happened? | sales fell by 10% |
| Diagnostic | why? | a rival cut the price |
| Predictive | what will happen? | demand next month |
| Prescriptive | what should we do? | offer 5% discount in Salem |

**Kinds of data by structure.**

| Kind | Form | Example | Share |
|---|---|---|---|
| Structured | rows and columns | bank table | small |
| Semi-structured | tags or labels | XML, JSON, e-mail | some |
| Unstructured | no fixed form | text, photos, audio, video | about 80% or more |

**Unstructured data: why hard?** No fields to search, large files, many languages, meaning hidden in context. *Example*: "The phone is hot" may be praise or a complaint.

**How it is made useful.**

1. Collect the text, image or sound.
2. Find features: words, objects, speech turned to text.
3. Give labels: place names, feeling (positive or negative).
4. Store the result as rows, and analyse.

**Exam tip.** Draw the trends coming together, give the four levels with one example, and the three kinds of data.

@topic Web analytics
**Web analytics** is collecting and studying data on how people use a website, in order to improve it.

**How data is collected.**

| Method | How | Remark |
|---|---|---|
| Server log | the server writes a line for each request | also shows robots; misses pages from the browser cache |
| Page tag | a small JavaScript sends data to an analytics server | most used, as in Google Analytics |
| Cookies | recognise a returning visitor | needs the user's consent |

**A log line.**

```text
103.21.58.4 - - [28/Dec/2026:10:15:32 +0530] "GET /mecse/fees.html HTTP/1.1" 200 5120 "https://google.com" "Chrome"
```

It gives the address, time, page, status, size, where the visitor came from, and the browser.

**Main measures.**

| Measure | Meaning |
|---|---|
| Page views | pages loaded |
| Sessions (visits) | one stay on the site; ends after about 30 idle minutes |
| Users | different people (really, different browsers) |
| Bounce rate | visits that saw only one page / all visits |
| Conversion rate | visits that did the wanted thing / all visits |
| Average time | time spent per visit |

**Worked example.** 5000 visits, 2000 of them saw one page, 150 bought something. Bounce rate = 2000 / 5000 = **40%**. Conversion rate = 150 / 5000 = **3%**.

**Funnel.** 5000 visits → 1200 opened an item → 400 put it in the cart → 150 paid. The largest loss is before opening an item, so improve the first page.

**Clickstream analysis** follows the order of pages of each user. With millions of visitors this is big data: a site with 10 million page views a day and 500 bytes per line makes 5 GB of logs a day.

**A/B testing.** Show page A to half of the visitors and page B to the others, and keep the better one.

**Exam tip.** Explain logs and page tags, work bounce and conversion rates, and draw or list a funnel.

@topic Industry examples: marketing, fraud, risk, credit risk and algorithmic trading
**1. Big data and marketing.** Use purchases, clicks and social media to know each customer.

- *Recommendation*: "people who bought this also bought ...".
- *Customer segments*: groups with like habits get different offers.
- *Sentiment analysis*: are people happy with the new product?
- *Churn prediction*: who is likely to leave? Offer something in time.
- *Location offers*: a coupon when the customer is near the shop.

**2. Fraud and big data.** Old way: check a small sample after some days. New way: check **every** payment in milliseconds.

*Signs*: card used in Chennai and in London within an hour; many small payments and then a big one; new device at night. The system gives a score, and a high score stops the payment or asks for an OTP.

```dot
rankdir=LR; a[label="Payment"];b[label="Compare with the\ncustomer's past",fillcolor="#fff3cd"];c[label="Risk score",shape=diamond];d[label="Allow",fillcolor="#d4edda"];e[label="Ask for OTP"];f[label="Block",fillcolor="#f8d7da"]; a->b->c;c->d[label="low"];c->e[label="medium"];c->f[label="high"];
```

**3. Risk and big data.** Banks and insurers measure how much they may lose.

- *Credit risk*: a borrower does not repay.
- *Market risk*: prices fall.
- *Operational risk*: failures, fraud, mistakes.

With big data they can use all past data and run thousands of "what if" simulations (**Monte Carlo**) overnight or faster.

**4. Credit risk management.** Decide whom to lend to, and how much.

*Data*: income, past loans, bill payments, account movements. *Steps*: collect, clean, build a model, score each person, set limit and interest, watch after lending.

**Expected loss = PD × LGD × EAD** (probability of default × part lost if it happens × amount due). *Example*: 2% × 45% × Rs. 1 000 000 = Rs. 9000.

**5. Algorithmic trading.** Computer programs buy and sell shares by rules, in milliseconds. They read prices, order books and news. *Example rule*: buy when the 50-day average rises above the 200-day average. *Needs*: very low delay, testing on years of past prices (**backtesting**). *Danger*: many programs selling together can cause a flash crash.

**Exam tip.** Give two or three lines and one example for each field, the fraud flow, and the expected loss formula.

@topic Big data in healthcare, medicine and advertising
**1. Big data and healthcare.** Sources: electronic health records, scans, lab results, wearable devices, insurance claims.

| Use | How it helps |
|---|---|
| Early warning | heart rate and oxygen are watched all the time, and nurses are told before a crisis |
| Fewer returns to hospital | find patients likely to come back and call them |
| Epidemic tracking | cases, travel and searches show where a disease is spreading |
| Hospital planning | forecast how many beds and nurses will be needed |
| Cost control | find waste and false claims |

*Size*: one CT study may be 500 MB. A hospital with 100 a day stores about 18 TB a year.

**2. Big data in medicine (research).**

- **Genomics**: one human genome has about 3 billion base pairs, and raw data is 100 GB or more. The cost of reading one has fallen from millions of dollars to a few hundred.
- **Personalised medicine**: choose the drug and the dose by the patient's genes.
- **Drug discovery**: computers test millions of molecules before the laboratory.
- **Clinical trials**: find suitable patients quickly and watch side effects.

**Difficulties.** Privacy of patients, different formats in different hospitals, wrong or missing data, the need for doctors to trust the result. Records must have names removed (**anonymised**) and be used with consent.

**3. Advertising and big data.** From one advertisement for all, to a different one for each person.

*Real-time bidding.* While a page is loading (about 100 ms):

```mermaid
sequenceDiagram
  participant U as User opens a page
  participant X as Ad exchange
  participant A as Advertiser 1
  participant B as Advertiser 2
  U->>X: space to fill, user likes cricket
  X->>A: want to bid?
  X->>B: want to bid?
  A-->>X: Rs. 2
  B-->>X: Rs. 3
  X-->>U: shows advertisement of 2
```

*Measures*: **CTR** (click-through rate) = clicks / times shown. 300 clicks in 60 000 = 0.5%. **CPC** = cost / clicks. **ROI** = (gain - cost) / cost.

**Care.** Too much tracking troubles people, so consent and privacy laws (India's Digital Personal Data Protection Act 2023, Europe's GDPR) must be followed.

**Exam tip.** Separate healthcare (service) from medicine (research), give the uses in a table, and explain real-time bidding.

@topic Big data technologies, introduction to Hadoop, open source technologies
**What a big data system must do.** Collect, store, process, analyse, show.

| Work | Tools |
|---|---|
| Collect | Flume (logs), Sqoop (databases), Kafka (streams) |
| Store | HDFS, HBase, Cassandra, MongoDB, S3 |
| Manage the cluster | YARN, ZooKeeper, Kubernetes |
| Process | MapReduce, Spark, Flink |
| Query | Hive, Pig, Impala, Presto |
| Analyse | Mahout, Spark MLlib, R, Python |
| Workflow | Oozie, Airflow |
| Show | Tableau, Power BI, Superset |

**Hadoop** is an open source framework, written in Java, for storing and processing big data on a **cluster of ordinary computers**.

*History*: Google published papers on GFS (2003) and MapReduce (2004). Doug Cutting and Mike Cafarella built them as open source. The name comes from Cutting's son's toy elephant. It became a separate Apache project in 2006.

**Parts of Hadoop.**

```dot
rankdir=TB; a[label="MapReduce, Spark, Hive, Pig\n(processing)"];b[label="YARN\n(gives CPU and memory)",fillcolor="#fff3cd"];c[label="HDFS\n(stores files in blocks on many machines)"];d[label="Many ordinary computers"]; a->b->c->d;
```

- **Hadoop Common**: shared libraries.
- **HDFS**: file system; each block is kept on 3 machines.
- **YARN**: resource manager.
- **MapReduce**: programming model with *map* and *reduce*.

**Ideas behind it.**

1. Move the program to the data, not the data to the program.
2. Failure is normal: copy the data, and run failed work again.
3. Scale out: add machines when data grows.
4. Read a file from start to end; do not jump around.

**Open source technologies.** The code is free to use and change. *Good*: no licence fee, large community, no dependence on one company. *Care*: you must support it yourself or buy support (Cloudera), and versions change quickly.

**When Hadoop is not suitable.** Quick answers for one record, many tiny files, or data that fits on one machine.

**Exam tip.** Tools in a table by task, the layer diagram of Hadoop, and its four ideas.

@topic Cloud and big data, mobile business intelligence
**1. Cloud and big data.** The cloud rents computers and storage over the Internet. Big data needs many machines, but often only for a few hours, so renting suits it.

| Model | You get | Big data example |
|---|---|---|
| IaaS | machines and disks | EC2 with your own Hadoop |
| PaaS | ready platform | Amazon EMR, Azure HDInsight, Google Dataproc |
| SaaS | ready application | BigQuery, Snowflake, Power BI |

**Benefits.**

- *Pay for use.* 100 machines for 2 hours cost the same as 2 machines for 100 hours, but the answer comes 50 times sooner.
- *Elastic*: add or remove machines in minutes.
- *Cheap object storage* (S3, Azure Blob) that stays when the cluster is switched off.
- No hardware to buy or repair.

**Difficulties.** Moving large data: 10 TB over a 100 Mbit/s line takes 10 × 10¹² × 8 / 10⁸ = 800 000 s, more than 9 days. Also privacy, laws on where data may be kept, charges for taking data out, and dependence on one provider.

**Public, private, hybrid.** Hybrid keeps private data at home and rents machines for heavy work.

```dot
rankdir=LR; a[label="Own data centre\nprivate data"];b[label="Cloud storage"];c[label="Cluster, only for\na few hours",fillcolor="#fff3cd"];d[label="Report"]; a->b->c->d;
```

**2. Mobile business intelligence (BI).** Reports and dashboards on phones and tablets, so managers can decide wherever they are.

*Example*: a sales manager at a shop sees today's stock and orders more at once.

| Benefits | Difficulties |
|---|---|
| decisions at any place and time | small screen, so show only the main numbers |
| alerts, such as "stock below 10" | lost phones: need PIN and remote wipe |
| uses camera and location | weak network: keep a copy for offline use |
| touch to look deeper | many kinds of phone |

*Three ways to build*: web page that fits the screen, app for one system (native), or a mix (hybrid).

**Exam tip.** Give the cloud models with big data examples, the cost example of 100 × 2 = 2 × 100 hours, then mobile BI benefits and difficulties.

@topic Crowdsourcing analytics, inter- and trans-firewall analytics
**1. Crowdsourcing analytics.** *Crowd + outsourcing*: give a task to a large group of people through the Internet, instead of to a few employees.

| Kind | What the crowd does | Example |
|---|---|---|
| Contest | the best solution wins a prize | Kaggle, the Netflix prize |
| Small tasks | thousands do little pieces | labelling pictures on Mechanical Turk |
| Shared knowledge | add and correct facts | Wikipedia, OpenStreetMap |
| Crowd sensing | phones send data | traffic on Google Maps |
| Funding | many give small money | Kickstarter |

*The Netflix prize*: Netflix gave 100 million film ratings to the public and one million dollars to the team that improved its predictions by 10%. It was won in 2009.

**Benefits**: many ideas, low cost, quick. **Difficulties**: quality differs, private data must be hidden, people may cheat. *Remedy*: give the same task to 3 to 5 people and take the majority.

**2. Firewall and analytics.** A **firewall** is the wall around a company's network. By where the data comes from:

```dot
rankdir=LR; subgraph cluster_a{label="Company A (behind its firewall)";color="#9bb8d3";a[label="Own data"]} subgraph cluster_b{label="Company B (behind its firewall)";color="#9bb8d3";b[label="Partner's data"]} c[label="Public: social media,\nweather, government"]; a->b[dir=both,label="inter-firewall",color="#c2560a"]; c->a[label="trans-firewall",color="#0a7a4b"];
```

| Kind | Data from | Example |
|---|---|---|
| Intra-firewall | only inside | sales reports |
| Inter-firewall | several companies that agree to share | shop and supplier share stock |
| Trans-firewall | anything outside, mixed with own data | sales with weather and tweets |

**Why go outside?** One company sees only its own part. *Example*: insurers together can see that one person claimed for the same accident at three companies. Alone, none of them would know.

**Needs of inter-firewall analytics.** A contract on who may use what, a common format, trust, names removed, secure transfer (API, SFTP), and sometimes a neutral third party to join the data.

**Difficulties.** Law, competition, quality of outside data, and who owns the result.

**Exam tip.** Give the kinds of crowdsourcing with examples, then the three firewall kinds in a table with the insurance example.
@unit NOSQL DATA MANAGEMENT
@topic Introduction to NoSQL
**NoSQL** means "not only SQL": databases that do not use the relational model, built for very large data on many machines.

**Why were they made?**

1. **Impedance mismatch**: programs use nested objects, relational databases use flat rows. One order may be spread over five tables.
2. **Clusters**: relational databases were made for one machine. Joins and transactions over 100 machines are hard.
3. **Changing data**: a new field needs ALTER TABLE on a huge table.
4. **Speed**: some sites need hundreds of thousands of writes per second.

**Common features.** No fixed schema, run on clusters, mostly open source, no joins, simple queries, from the 21st-century web.

**Four families.**

| Family | Data looks like | Good for | Examples |
|---|---|---|---|
| Key-value | key → any value | sessions, carts, cache | Redis, Riak, DynamoDB |
| Document | key → JSON document | catalogues, blogs, profiles | MongoDB, CouchDB |
| Column family | row key → groups of columns | huge logs, time series | Cassandra, HBase |
| Graph | nodes and links | friends, routes, fraud rings | Neo4j |

```dot
rankdir=TB; n[label="NoSQL",fillcolor="#fff3cd"];a[label="Aggregate oriented"];g[label="Graph"];k[label="Key-value"];d[label="Document"];c[label="Column family"]; n->a;n->g;a->k;a->d;a->c;
```

**SQL and NoSQL compared.**

| Point | SQL | NoSQL |
|---|---|---|
| Schema | fixed first | flexible |
| Growth | bigger machine | more machines |
| Joins | yes | usually no |
| Transactions | ACID over many rows | usually for one record |
| Consistency | strong | often eventual |
| Query language | SQL, standard | different for each |

**ACID and BASE.** ACID: atomic, consistent, isolated, durable. **BASE**: **b**asically **a**vailable, **s**oft state, **e**ventual consistency.

**Polyglot persistence.** Use the right store for each need in one application: carts in Redis, orders in MySQL, product pages in MongoDB, friends in Neo4j.

**Exam tip.** Give the reasons, the four families in a table with examples, and compare SQL with NoSQL.

@topic Aggregate data models: key-value, document and column family
An **aggregate** is a group of related data that we treat as **one unit** for reading, writing and moving. Example: an order with its lines, address and payment.

**One order as an aggregate (JSON).**

```json
{ "id": 99, "customer": "Ravi",
  "lines": [ { "item": "NoSQL Distilled", "qty": 1, "price": 650 },
             { "item": "Pen", "qty": 5, "price": 10 } ],
  "ship": { "city": "Salem", "pin": "636308" },
  "pay":  { "card": "ending 4417", "amount": 700 } }
```

In a relational database this needs tables orders, order_line, address and payment, and joins to put it together.

**Why aggregates suit clusters.** The whole aggregate sits on **one machine**, so one read brings everything, and different orders can be on different machines.

**The price.** Good for "show order 99". Poor for "how many pens were sold in all?", since every order must be opened. Drawing the border is a design choice: orders inside the customer, or separate?

**1. Key-value model.** The value is a closed box to the database. You can only get, put and delete by key.

`put("cart:ravi", ...)`, `get("cart:ravi")`.

**2. Document model.** The database can see inside. You can search by fields, read a part, and make indexes.

```javascript
db.orders.find({ "ship.city": "Salem" }, { customer: 1 })
```

**3. Column family model.** Two levels: row key, then column families that hold columns. Each row may have different columns. Columns of one family are stored together.

| Row key | Family *profile* | Family *orders* |
|---|---|---|
| 1234 | name: Ravi, pin: 636308 | OD1: ..., OD2: ... |
| 1235 | name: Priya | OD9: ... |

*Skinny rows*: few, same columns. *Wide rows*: thousands of columns, one per order or per event.

| Point | Key-value | Document | Column family |
|---|---|---|---|
| Can search inside the value | no | yes | by row key and column |
| Read a part | no | yes | yes, a family or column |
| Speed for one key | highest | high | high |
| Best use | cache, session | varied records | heavy writes |

**Transactions.** One aggregate is changed atomically. Many aggregates together are not, usually. So put in one aggregate what must change together.

**Exam tip.** Show one order as JSON, say why aggregates suit clusters, and compare the three models.

@topic Relationships, graph databases, schemaless databases, materialized views
**1. Relationships between aggregates.** Keep the **id** of one inside the other: the order holds customer id 1234. The application then makes a second read. Many such links make aggregate stores awkward.

**2. Graph databases.** Small records with **many links**. Made of **nodes** (with properties) and **edges** (with a name, a direction and properties).

```dot
rankdir=LR; a[label="Anna"];b[label="Ravi"];c[label="Priya"];k[label="NoSQL book",fillcolor="#fff3cd"];s[label="Salem",fillcolor="#d4edda"]; a->b[label="friend"];b->c[label="friend"];a->k[label="likes"];c->k[label="likes"];b->s[label="lives in"];
```

*Question*: which friends of Anna's friends like the same book?

```text
MATCH (a:Person {name:'Anna'})-[:friend]->()-[:friend]->(f)-[:likes]->(b)<-[:likes]-(a)
RETURN f.name, b.title            (Neo4j's Cypher; answer: Priya, NoSQL book)
```

In SQL each step is another join. In a graph the links are stored, so each step is a quick jump. Work is done when inserting, not when asking. *Drawback*: hard to divide over many machines, since links cross them.

**3. Schemaless databases.** No need to declare fields first. Add a new field to new records only.

- *Good*: easy change, different records together, no empty columns.
- *But*: there is still an **implicit schema** in the program. Code that reads *price* fails if some records call it *cost*. If many programs use the data, this becomes a mess.
- *Remedy*: one program or service owns the data, and old records are changed when they are read.

**4. Materialized views.** An answer worked out before and stored, for questions that do not fit the aggregates.

*Example*: orders are the aggregates. The question "sales of each item" would open all orders. So keep a view: item → total.

| Way | When it is updated | Good for |
|---|---|---|
| Eager | together with each write | often read, must be fresh |
| Lazy (batch) | every hour or every night | reports, a little old is fine |

They are often made with map-reduce.

**Exam tip.** Draw a small graph and one question on it, explain the implicit schema, and compare eager with lazy views.

@topic Distribution models: sharding and replication
There are two ways to spread data: **sharding** (different data on different nodes) and **replication** (the same data on several nodes). They can be combined.

**1. Single server.** Simplest. Good if the data fits. Graph databases often use it.

**2. Sharding.** Each node has its own part.

```dot
rankdir=LR; a[label="Client"];r[label="Router\nhash(key) mod 3",fillcolor="#fff3cd"];s1[label="Shard 0\nkeys 3, 6, 9",shape=cylinder];s2[label="Shard 1\nkeys 1, 4, 7",shape=cylinder];s3[label="Shard 2\nkeys 2, 5, 8",shape=cylinder]; a->r;r->s1;r->s2;r->s3;
```

- *Rules for a good division*: keep together what is used together, keep it near its users, and balance the load.
- *Auto-sharding*: the database divides and moves the data itself.
- Improves reads **and** writes. Does **not** improve safety: if a node dies, its part is gone.

**3. Master-slave replication.** One **master** takes all writes and copies them to the **slaves**. Reads go to any node.

- *Good*: many reads, **read resilience** (reads go on if the master dies).
- *Bad*: the master limits the writes; slaves may be a little behind.
- If the master fails, a slave is chosen as the new master.

**4. Peer-to-peer replication.** All nodes are equal, and all take reads and writes.

- *Good*: no single point of failure, scales writes.
- *Bad*: **write-write conflicts**: two people change the same record on two nodes.

```dot
rankdir=LR; subgraph cluster_a{label="Master-slave";color="#9bb8d3";m[label="Master\nreads + writes",fillcolor="#fff3cd"];s[label="Slave\nreads"];t[label="Slave\nreads "];m->s;m->t} subgraph cluster_b{label="Peer-to-peer";color="#9bb8d3";p[label="Node 1"];q[label="Node 2"];o[label="Node 3"];p->q[dir=both];q->o[dir=both];o->p[dir=both]}
```

**5. Sharding with replication.**

- *Master-slave + sharding*: each shard has its own master and slaves (MongoDB).
- *Peer-to-peer + sharding*: each piece is kept on 3 nodes of the ring (Cassandra). Replication factor 3 is usual.

| Model | Scales reads | Scales writes | Survives a failure | Conflicts |
|---|---|---|---|---|
| Sharding | yes | yes | no | no |
| Master-slave | yes | no | reads yes | read may be old |
| Peer-to-peer | yes | yes | yes | write-write possible |

**Example.** 12 TB of data, replication factor 3, 6 nodes: 12 × 3 / 6 = **6 TB** on each node.

**Exam tip.** Draw the three pictures, compare them in the table, and do the storage calculation.

@topic Consistency and relaxing consistency
**1. Update consistency (write-write conflict).** Two people change the same phone number at the same time.

- *Pessimistic*: lock first. Safe but slow, and may deadlock.
- *Optimistic*: test before writing. "Change it only if it is still what I read" (**conditional update**).
- Or keep both and merge later, as in version control.

**2. Read consistency (read-write conflict).** Priya reads an order while Ravi is changing it: new line added, but total not yet changed. This is an **inconsistent read**. If all is in one aggregate, it does not happen.

**Replication consistency.** The last room of a hotel is booked in Chennai. The node in Mumbai has not heard yet and shows it as free. After some time all nodes agree: **eventual consistency**. The time before that is the **inconsistency window**.

**Session consistency.** You must at least see your own writes ("read your writes"). Done with *sticky sessions* (always the same node) or version stamps.

**3. The CAP theorem.** Of these three, a distributed system can give only two at the same time:

- **C**onsistency: all see the same data.
- **A**vailability: every working node answers.
- **P**artition tolerance: works even if the network is cut.

```dot
graph G{layout=neato; c[label="Consistency",pos="0,1.7!",shape=ellipse,fillcolor="#fff3cd"];a[label="Availability",pos="-1.9,0!",shape=ellipse,fillcolor="#d4edda"];p[label="Partition\ntolerance",pos="1.9,0!",shape=ellipse]; node[shape=plaintext,style="",fillcolor=none];x[label="CA: one server",pos="-1.75,1.0!"];y[label="CP: HBase, MongoDB",pos="1.95,1.0!"];z[label="AP: Cassandra, Riak",pos="0,-0.25!"];c--a;c--p;a--p}
```

In a cluster the network **will** break sometimes, so P is a must. The real choice is C or A during a break.

*Example*: two nodes for hotel booking, link cut. CP: only the master takes bookings, the other says "try later". AP: both take bookings, and there may be one booking too many, to be solved by a person.

**4. Relaxing durability.** Keep the change in memory and answer at once; write to disk later. Fast, but a crash loses the last moments. Fine for page counters, not for payments.

**5. Quorums.** N copies, W must confirm a write, R are asked in a read.

- **R + W > N**: a read always meets the latest write (strong).
- **W > N / 2**: no two conflicting writes can both succeed.

*Example, N = 3*: W = 2, R = 2: 4 > 3, strong. W = 1, R = 1: 2 < 3, fast, but may read old data. W = 3, R = 1: slow writes, fast reads, strong.

**Exam tip.** Separate write-write from read-write conflicts, explain CAP with the hotel example, and work the quorum rule for N = 3.

@topic Version stamps
A **version stamp** is a field that changes every time the record changes. It shows whether someone else has changed it since you read it.

**Why.** A user reads a page, thinks for ten minutes, then presses *Save*. We cannot hold a lock that long. So: read the record with its stamp, and at saving check that the stamp is the same.

```text
read:   { name: "Ravi", phone: "98...", version: 7 }
save:   UPDATE person SET phone = '97...', version = 8
        WHERE id = 5 AND version = 7
        -- 0 rows changed? someone was faster: read again
```

This is an **optimistic offline lock**, also called compare-and-set (CAS). HTTP does the same with **ETag** and **If-Match**.

**Ways to make a stamp.**

| Way | Good | Bad |
|---|---|---|
| Counter | easy to see which is newer | one place must give the numbers |
| GUID (large random number) | anyone can make it | cannot tell which is newer |
| Hash of the content | same content gives the same stamp everywhere | cannot tell which is newer, long |
| Time of last change | short, easy | clocks must agree; two changes in one tick |

CouchDB joins two of them: counter + hash, for example 2-9ac3.

**On many nodes: vector stamps.** With equal nodes there is no single counter. So each node keeps a counter for every node.

*Example*: nodes blue, green, black. Stamp [blue: 43, green: 54, black: 12].

- A change at green makes it [43, 55, 12].
- **Newer**: every number is ≥, and at least one is larger. [43, 55, 12] is newer than [43, 54, 12].
- **Conflict**: each has some larger number. [43, 55, 12] and [44, 54, 12]: two different changes were made.

```dot
rankdir=LR; a[label="[43, 54, 12]"];b[label="green changes\n[43, 55, 12]"];c[label="blue changes\n[44, 54, 12]"];d[label="Conflict: merge\n[44, 55, 12]",fillcolor="#f8d7da"]; a->b;a->c;b->d;c->d;
```

The stamp only **finds** the conflict. How to solve it is the application's work: the last wins, join both carts, or ask the user.

**Exam tip.** Show the conditional update, compare the four ways, and use vector stamps to tell newer from conflicting.

@topic Map-reduce: partitioning, combining and composing
**Map-reduce** is a way to do a calculation on a cluster, where each node works on its own data and little is sent over the network.

- **Map**: takes one aggregate, gives key-value pairs.
- **Shuffle**: brings all pairs with the same key together.
- **Reduce**: takes one key with all its values, gives one result.

**Example: money earned from each item.**

| Order | Lines |
|---|---|
| 1 | pen 5 × 10, book 1 × 60 |
| 2 | pen 2 × 10 |
| 3 | book 2 × 60, pen 1 × 10 |

```dot
rankdir=LR; o1[label="Order 1"];o2[label="Order 2"];o3[label="Order 3"];m1[label="pen 50\nbook 60"];m2[label="pen 20"];m3[label="book 120\npen 10"];r1[label="pen: 50, 20, 10\n= 80",fillcolor="#d4edda"];r2[label="book: 60, 120\n= 180",fillcolor="#d4edda"]; o1->m1[label="map"];o2->m2;o3->m3;m1->r1[label="reduce"];m1->r2;m2->r1;m3->r1;m3->r2;
```

**1. Partitioning.** With several reducers, the keys are divided, usually by hash(key) mod R. All values of one key go to the same reducer, and the reducers work together at the same time.

**2. Combining.** A **combiner** does part of the reduce on the map's node, so less is sent. If a node has 1000 orders with pens, it sends one pair (pen, total) instead of 1000.

*When is it allowed?* The function must be **combinable**: its output has the same form as its input, and the order does not matter. Sum, count, max and min are fine.

**Average is not.** Average of (2, 4) is 3 and of (9) is 9. The average of 3 and 9 is 6, but the true answer is 15 / 3 = **5**. *Remedy*: send (sum, count): (6, 2) and (9, 1) give (15, 3) = 5.

**Counting different customers** for an item cannot be done by a simple combiner, since a customer may be on two nodes. A combiner may only drop repeats.

**3. Composing map-reduce calculations.** Hard questions are done in **stages**: the output of one job is the input of the next.

*Example*: compare the sales of each item in a month with the same month of last year.

- *Stage 1*: read the orders. Key (item, year, month), value quantity, reduce: sum.
- *Stage 2*: map each result to key (item, month). For this year give (this, q), for last year give (last, q). Reduce joins them and gives the growth.

```dot
rankdir=LR; a[label="Orders"];b[label="Stage 1\nsum per item,\nyear, month",fillcolor="#fff3cd"];c[label="Stored result\n(can be used again)"];d[label="Stage 2\ncompare two years",fillcolor="#fff3cd"];e[label="Growth %"]; a->b->c->d->e;
```

**4. Incremental map-reduce.** When new orders come, do not start again. Map only the changed data, and reduce again only the keys that changed. Easy when the reduce is combinable.

**Exam tip.** Work the small example, explain partitioner and combiner, show why average needs (sum, count), and draw two stages.
@unit BASICS OF HADOOP
@topic Data format and analyzing data with Hadoop
**The usual example: weather records.** Find the highest temperature of each year from old weather files (NCDC, USA). Each line is one reading with fixed positions.

```text
0067011990999991950051507004...9999999N9+00001+99999999999...
0043011990999991950051512004...9999999N9+00221+99999999999...
```

The year is at places 15 to 18 (1950). The temperature is at places 87 to 91: +0022 means 2.2 °C. The next digit is the quality. 9999 means missing. Data is kept in thousands of files, one per station and year.

**Without Hadoop.** A shell or awk script reads every file one after another. For 100 years it took about 42 minutes on one machine. To run parts together we would have to divide the work evenly, join the results, and handle machine failures ourselves. **Hadoop does all that.**

**Map and reduce.**

```dot
rankdir=LR; a[label="Lines of the file\n(offset, line)"];b[label="map\n(1950, 0)\n(1950, 22)\n(1950, -11)\n(1949, 111)\n(1949, 78)",fillcolor="#fff3cd"];c[label="shuffle, sort\n(1949, [111, 78])\n(1950, [0, 22, -11])"];d[label="reduce\n(1949, 111)\n(1950, 22)",fillcolor="#d4edda"]; a->b->c->d;
```

**Mapper.**

```java
public class MaxTemperatureMapper extends Mapper<LongWritable, Text, Text, IntWritable> {
  private static final int MISSING = 9999;
  public void map(LongWritable key, Text value, Context context)
      throws IOException, InterruptedException {
    String line = value.toString();
    String year = line.substring(15, 19);
    int t = Integer.parseInt(line.charAt(87) == '+' ? line.substring(88, 92) : line.substring(87, 92));
    String quality = line.substring(92, 93);
    if (t != MISSING && quality.matches("[01459]"))
      context.write(new Text(year), new IntWritable(t));
  }
}
```

**Reducer.**

```java
public class MaxTemperatureReducer extends Reducer<Text, IntWritable, Text, IntWritable> {
  public void reduce(Text key, Iterable<IntWritable> values, Context context)
      throws IOException, InterruptedException {
    int max = Integer.MIN_VALUE;
    for (IntWritable v : values) max = Math.max(max, v.get());
    context.write(key, new IntWritable(max));
  }
}
```

**Driver.**

```java
public class MaxTemperature {
  public static void main(String[] args) throws Exception {
    Job job = Job.getInstance();
    job.setJarByClass(MaxTemperature.class);
    FileInputFormat.addInputPath(job, new Path(args[0]));
    FileOutputFormat.setOutputPath(job, new Path(args[1]));
    job.setMapperClass(MaxTemperatureMapper.class);
    job.setCombinerClass(MaxTemperatureReducer.class);
    job.setReducerClass(MaxTemperatureReducer.class);
    job.setOutputKeyClass(Text.class);
    job.setOutputValueClass(IntWritable.class);
    System.exit(job.waitForCompletion(true) ? 0 : 1);
  }
}
```

Run: `hadoop jar maxtemp.jar MaxTemperature input output`. Result: 1949 111, 1950 22 (11.1 °C and 2.2 °C). The output folder must not exist before.

**Exam tip.** Draw the data flow with these numbers and write the mapper and the reducer.

@topic Scaling out: splits, data flow and combiner
**Job, tasks and splits.** A **job** = input data + program + settings. Hadoop divides it into **map tasks** and **reduce tasks**. The input is cut into **splits**, and there is one map task for each split.

**Size of a split.** Small splits balance the load better, but too many add overhead. Best: the size of an HDFS **block, 128 MB** (64 MB in Hadoop 1). A split over two blocks would need part of the data from another machine.

*Example*: a 1 GB file (1024 MB) with 128 MB blocks: 1024 / 128 = **8 map tasks**.

**Data locality.** Hadoop tries to run the map task where the block is.

1. *Data-local*: same machine. Best.
2. *Rack-local*: another machine in the same rack.
3. *Off-rack*: another rack. Slowest.

**Map output** goes to the **local disk**, not HDFS, because it is only temporary. **Reduce output** is kept in HDFS with copies.

**Data flow with two reducers.**

```dot
rankdir=LR; s1[label="split 0"];s2[label="split 1"];s3[label="split 2"];m1[label="map",fillcolor="#fff3cd"];m2[label="map",fillcolor="#fff3cd"];m3[label="map",fillcolor="#fff3cd"];r1[label="merge, reduce",fillcolor="#d4edda"];r2[label="merge, reduce",fillcolor="#d4edda"];o1[label="part-r-00000"];o2[label="part-r-00001"]; s1->m1;s2->m2;s3->m3;m1->r1;m1->r2;m2->r1;m2->r2;m3->r1;m3->r2;r1->o1;r2->o2;
```

Each map divides its output into **partitions**, one for each reducer. The arrows between map and reduce are the **shuffle**.

**Number of reducers** is set by you: job.setNumReduceTasks(2). Zero reducers: map output is the final answer.

**Combiner.** Works on the map's output, on the same machine, to send less.

*Example*: map 1 gives (1950, 0), (1950, 20), (1950, 10). Map 2 gives (1950, 25), (1950, 15). Without a combiner, five pairs travel. With *max* as combiner, only (1950, 20) and (1950, 25) travel, and the answer 25 is the same.

max(max(0, 20, 10), max(25, 15)) = max(20, 25) = 25. For the **mean** this is wrong: mean(mean(0,20,10), mean(25,15)) = mean(10, 20) = 15, but the true mean is 14.

Hadoop may run the combiner zero, one or many times, so the answer must not depend on it.

**Exam tip.** Give the split calculation, three levels of locality, the flow with two reducers, and the combiner example with max and mean.

@topic Hadoop Streaming and Hadoop Pipes
**1. Hadoop Streaming** lets you write map and reduce in **any language** that can read standard input and write standard output: Python, Ruby, shell.

- Map gets the lines on *stdin* and prints `key TAB value` on *stdout*.
- Hadoop sorts by key.
- Reduce gets the **sorted lines**, one value per line (not a grouped list). So it must notice when the key changes.

**Word count in Python.**

*mapper.py*

```python
import sys
for line in sys.stdin:
    for word in line.split():
        print(word + "\t1")
```

*reducer.py*

```python
import sys
last, total = None, 0
for line in sys.stdin:
    word, n = line.rstrip("\n").split("\t")
    if word != last:
        if last is not None: print(last + "\t" + str(total))
        last, total = word, 0
    total += int(n)
if last is not None: print(last + "\t" + str(total))
```

**Test it without Hadoop.**

```text
cat input.txt | python3 mapper.py | sort | python3 reducer.py
```

**Run it on the cluster.**

```text
hadoop jar hadoop-streaming.jar \
  -files mapper.py,reducer.py \
  -mapper "python3 mapper.py" -reducer "python3 reducer.py" \
  -input books -output counts
```

**2. Hadoop Pipes** is the C++ interface. It uses **sockets** between Hadoop and the C++ process, not standard input and output.

```cpp
class WcMapper : public HadoopPipes::Mapper {
public:
  WcMapper(HadoopPipes::TaskContext& c) {}
  void map(HadoopPipes::MapContext& c) {
    std::vector<std::string> w = HadoopUtils::splitString(c.getInputValue(), " ");
    for (size_t i = 0; i < w.size(); ++i) c.emit(w[i], "1");
  }
};
int main() { return HadoopPipes::runTask(HadoopPipes::TemplateFactory<WcMapper, WcReducer>()); }
```

```dot
rankdir=LR; subgraph cluster_a{label="Streaming";color="#9bb8d3";t[label="Java task"];p[label="Python process",fillcolor="#fff3cd"];t->p[label="stdin"];p->t[label="stdout"]} subgraph cluster_b{label="Pipes";color="#9bb8d3";t2[label="Java task "];c[label="C++ process",fillcolor="#fff3cd"];t2->c[label="socket",dir=both]}
```

| Point | Java API | Streaming | Pipes |
|---|---|---|---|
| Language | Java | any | C++ |
| Link with Hadoop | same process | stdin, stdout | socket |
| Reduce input | key + list of values | sorted lines | key + values |
| Speed | best | slower, text conversion | good |

**Exam tip.** Write the Python mapper and reducer, explain why the reducer must watch for a change of key, and compare with Pipes.

@topic Design of HDFS and HDFS concepts
**HDFS (Hadoop Distributed File System)** stores very large files on a cluster of ordinary machines.

**Made for**

- **Very large files**: hundreds of MB to TB.
- **Streaming access**: write once, read many times, from start to end.
- **Ordinary hardware**: machines will fail, and the user should not notice.

**Not good for**

- *Quick answers* (milliseconds): use HBase.
- *Many small files*: the namenode keeps all names in memory, about 150 bytes for each file or block. 1 million files with one block each need about 300 MB.
- *Several writers* or changes in the middle of a file.

**Concepts.**

**1. Block.** 128 MB by default. A file is cut into blocks. Why so large? To make the time of **seeking** small against the time of reading. Seek 10 ms, reading 100 MB/s: to keep seeking near 1%, a block should be about 100 MB. A 1 MB file uses only 1 MB on disk, not a full block.

**2. Namenode and datanodes.**

```dot
rankdir=TB; c[label="Client"];n[label="Namenode (master)\nnames, folders, permissions,\nwhich block is where",fillcolor="#fff3cd"];d1[label="Datanode 1\nB1, B2",shape=cylinder];d2[label="Datanode 2\nB1, B3",shape=cylinder];d3[label="Datanode 3\nB1, B2, B3",shape=cylinder];d4[label="Datanode 4\nB2, B3",shape=cylinder]; c->n[label="1. where is the file?"];c->d1[label="2. read, write data"];n->d1[style=dashed];n->d2[style=dashed];n->d3[style=dashed,label="heartbeat"];n->d4[style=dashed];
```

- **Namenode**: keeps the file tree in memory, and on disk as **fsimage** (picture of all) and **edit log** (changes since).
- **Datanode**: keeps blocks, sends a **heartbeat** every 3 seconds and a block report.
- **Secondary namenode**: joins the edit log into the fsimage from time to time. It is **not** a spare namenode.

**3. Replication.** Each block has 3 copies. *Rule*: first on the writer's node, second on a node in **another rack**, third on another node in that second rack. If a datanode dies, new copies are made from the others.

**4. Federation.** Several namenodes, each with a part of the tree (/user, /share), so that memory is not the limit.

**5. High availability.** Two namenodes, **active** and **standby**, share the edit log through journal nodes. ZooKeeper notices a failure and the standby takes over in about a minute.

**Commands.**

```text
hdfs dfs -mkdir /data          hdfs dfs -put a.txt /data
hdfs dfs -ls /data             hdfs dfs -cat /data/a.txt
hdfs dfs -get /data/a.txt .    hdfs dfs -rm /data/a.txt
```

**Exam tip.** Give what HDFS is and is not good for, reason the block size, draw namenode and datanodes, and state the replica rule.

@topic Java interface and data flow of file read and write
**Java interface.** The class **FileSystem** stands for any file system: HDFS, local disk, S3.

**Read a file.**

```java
public class FileCat {
  public static void main(String[] a) throws Exception {
    String uri = a[0];                                   // hdfs://nn/data/a.txt
    FileSystem fs = FileSystem.get(URI.create(uri), new Configuration());
    try (FSDataInputStream in = fs.open(new Path(uri))) {
      IOUtils.copyBytes(in, System.out, 4096, false);
      in.seek(0);                                        // go back to the start
    }
  }
}
```

**Write a file.** `FSDataOutputStream out = fs.create(new Path(uri)); out.writeBytes("hello");` You can only write at the end (*append*). No change in the middle.

**Other methods.** mkdirs(), listStatus(), globStatus("/2026/*"), exists(), delete(path, true).

**How a read works.**

```mermaid
sequenceDiagram
  participant C as Client
  participant N as Namenode
  participant A as Datanode A (nearest)
  participant B as Datanode B
  C->>N: open a.txt: where are the blocks?
  N-->>C: block 1 on A, C, D / block 2 on B, C, E
  C->>A: read block 1
  A-->>C: data
  C->>B: read block 2
  B-->>C: data
  Note over C: if a node fails, use another copy
```

The namenode gives only addresses. Data goes straight from datanodes to the client, so the namenode is not a bottleneck.

**How a write works.**

1. The client asks the namenode to create the file. It checks the name and the permission.
2. The client cuts data into **packets** (64 KB) and puts them in a **data queue**.
3. The namenode chooses 3 datanodes. They form a **pipeline**.
4. Packets go to DN1, which passes them to DN2, which passes them to DN3.
5. **Acknowledgements** come back along the pipeline. Then the packet leaves the *ack queue*.
6. At the end the client closes the file and tells the namenode *complete*.

```dot
rankdir=LR; c[label="Client\ndata queue"];d1[label="DN 1"];d2[label="DN 2"];d3[label="DN 3"]; c->d1[label="packet"];d1->d2[label="packet"];d2->d3[label="packet"];d3->d2[label="ack",color="#0a7a4b"];d2->d1[label="ack",color="#0a7a4b"];d1->c[label="ack",color="#0a7a4b"];
```

*If a datanode fails while writing*: it is taken out of the pipeline, the rest goes on, and the namenode later makes the missing copy.

**Network distance** decides the nearest copy: same node 0, same rack 2, another rack 4, another data centre 6.

**Consistency.** After create(), the name is seen, but the last block may not be, until it is full or *hflush()* is called.

**Exam tip.** Draw the read and the write pipeline with their steps, and write the FileCat program.

@topic Hadoop I/O: data integrity and compression
**1. Data integrity.** Disks and networks sometimes change bits. With petabytes this is certain to happen.

**Checksum**: a small number worked out from the data. If the data changes, the checksum does not match. HDFS uses **CRC-32C**, 4 bytes for every 512 bytes of data. Extra space: 4 / 512 = **0.8%**.

*Where it is checked*

- **When writing**: the last datanode in the pipeline checks.
- **When reading**: the client checks, and tells the namenode if it is bad.
- **In the background**: each datanode runs a **block scanner** that tests all blocks every three weeks.

*Repair*: the namenode marks the bad copy, copies a good one to another node, and deletes the bad one. `hdfs dfs -get -ignoreCrc file` reads a damaged file to save what is left.

*LocalFileSystem* keeps a hidden file *.name.crc* for each file. *RawLocalFileSystem* does not check.

**2. Compression.** Saves disk space and makes transfers faster.

| Format | Tool | Splittable? | Remark |
|---|---|---|---|
| gzip (.gz) | gzip | no | good size, medium speed |
| bzip2 (.bz2) | bzip2 | **yes** | smallest, slow |
| LZO (.lzo) | lzop | with an index | fast |
| LZ4, Snappy | | no | very fast, larger |
| Zstandard | zstd | no | good size and fast |

**Why "splittable" matters.** A 1 GB gzip file has 8 blocks, but reading can start only at the beginning. So **one** map task reads all 8 blocks, and 7 of them from other machines. A bzip2 file can be read by 8 maps together.

**What to use.**

1. Container formats (sequence file, Avro, ORC, Parquet) with Snappy or Zstandard inside: splittable and fast.
2. Or bzip2.
3. Or cut the file into pieces of about one block, and compress each.
4. Large text files: do not use a format that cannot be split.

**Compression in MapReduce.**

```java
FileOutputFormat.setCompressOutput(job, true);
FileOutputFormat.setOutputCompressorClass(job, GzipCodec.class);
conf.setBoolean("mapreduce.map.output.compress", true);   // between map and reduce
```

Map output is a good place for a fast codec such as Snappy, since less data goes over the network.

**Codec**: compressor + decompressor. Hadoop finds the right one by the ending of the file name.

**Exam tip.** Explain CRC with its three checking times, give the compression table, and the gzip example with 8 blocks.

@topic Serialization, Writable and Avro
**Serialization** turns an object into a line of bytes, to send it or store it. **Deserialization** is the reverse. Hadoop uses it between nodes (RPC) and in files.

**Good serialization is** compact, fast, able to change with time, and usable from several languages.

**1. Writable** is Hadoop's own format: compact and fast, but only for Java.

```java
public interface Writable {
  void write(DataOutput out) throws IOException;
  void readFields(DataInput in) throws IOException;
}
```

| Java | Writable | Bytes |
|---|---|---|
| boolean | BooleanWritable | 1 |
| int | IntWritable | 4 |
| int | VIntWritable | 1 to 5 |
| long | LongWritable | 8 |
| double | DoubleWritable | 8 |
| String | Text | length + UTF-8 |
| nothing | NullWritable | 0 |

Keys must be **WritableComparable**, so that they can be sorted.

**Your own Writable.**

```java
public class Pair implements WritableComparable<Pair> {
  private int year, temp;
  public Pair() {}                                 // needed by Hadoop
  public Pair(int y, int t) { year = y; temp = t; }
  public void write(DataOutput o) throws IOException { o.writeInt(year); o.writeInt(temp); }
  public void readFields(DataInput i) throws IOException { year = i.readInt(); temp = i.readInt(); }
  public int compareTo(Pair p) { int c = Integer.compare(year, p.year);
                                 return c != 0 ? c : Integer.compare(temp, p.temp); }
  public int hashCode() { return year * 163 + temp; }
}
```

*write* and *readFields* must use the same order. A **RawComparator** compares the bytes without making objects, which speeds up sorting.

**2. Avro** (by Doug Cutting) works with many languages. Data is described by a **schema in JSON**.

```json
{ "type": "record", "name": "Student",
  "fields": [ {"name": "regno", "type": "string"},
              {"name": "mark",  "type": "int"},
              {"name": "email", "type": ["null", "string"], "default": null} ] }
```

- *Types*: null, boolean, int, long, float, double, bytes, string; record, enum, array, map, union, fixed.
- Data has no field names or tags, so it is small. The schema is written once at the head of the file.
- **Schema evolution**: the reader may use a different schema from the writer. A new field needs a **default**, so old files can still be read. A removed field is ignored.
- Avro files are **splittable** and can be compressed.

| Point | Writable | Avro | Thrift, Protocol Buffers |
|---|---|---|---|
| Languages | Java | many | many |
| Schema | in Java code | JSON, in the file | separate file, code is generated |
| Change with time | difficult | easy | easy |

**Exam tip.** Define serialization, write a Writable with both methods, then an Avro schema, and explain evolution with a new field.

@topic File-based data structures: SequenceFile and MapFile
Text files are not good for binary data, and many small files trouble the namenode. Hadoop has container files for this.

**1. SequenceFile.** A flat file of binary **key-value pairs**.

*Uses*: logs (time → line), and packing many small files in one (name → content).

```dot
rankdir=LR; h[label="Header\nSEQ, key and value\nclass, sync marker",fillcolor="#fff3cd"];a[label="Record"];b[label="Record"];s[label="Sync",fillcolor="#d4edda"];c[label="Record"];d[label="Record"];e[label="Sync ",fillcolor="#d4edda"]; h->a->b->s->c->d->e[arrowhead=none];
```

- **Record**: record length, key length, key, value.
- **Sync marker**: a special 16-byte mark every few records. A reader that starts in the middle looks for the next one. So the file is **splittable**. It costs less than 1%.

**Compression.** *None*; *record*: each value alone; **block**: many keys and values together, smallest and advised.

```java
SequenceFile.Writer w = SequenceFile.createWriter(conf,
    SequenceFile.Writer.file(path),
    SequenceFile.Writer.keyClass(IntWritable.class),
    SequenceFile.Writer.valueClass(Text.class));
w.append(new IntWritable(1), new Text("one"));
w.close();
```

*Reading*: `while (reader.next(key, value)) { ... }`. Command: `hdfs dfs -text file.seq`.

**2. MapFile.** A **sorted** SequenceFile with an **index**, so one key is found quickly. It is a folder with two files:

- *data*: all pairs, sorted by key.
- *index*: every 128th key with its position. It is kept in memory.

*Finding key 496*: binary search in the index gives the last key ≤ 496, say 385 at position 9000. Jump there and read forward to 496. So one disk seek and at most 128 records.

Keys must be added **in order**, otherwise there is an error.

*Kinds*: SetFile (keys only), ArrayFile (key is a number), BloomMapFile (a quick test that says "surely not here").

**3. Column formats.** ORC and Parquet keep the values of one **column** together. A query that needs 2 of 50 columns reads only those. Same-type values also compress better. Used with Hive and Spark.

| Format | Kept by | Best for |
|---|---|---|
| Text | line | simple exchange |
| SequenceFile | row | between MapReduce jobs |
| MapFile | row, sorted | finding by key |
| Avro | row, with schema | data that changes shape, many languages |
| ORC, Parquet | column | analysis of a few columns |

**Exam tip.** Draw a SequenceFile with sync markers, explain a MapFile lookup with its index, and compare the formats.
@unit MAPREDUCE APPLICATIONS
@topic MapReduce workflows
A real problem seldom fits one map and one reduce. Then it is better to use **several simple jobs** than one complicated job.

**Example.** For each weather station, find the average of the highest temperature for each day of the year (all years together).

1. *Job 1*: highest temperature for each (station, date).
2. *Job 2*: mean of these for each (station, day-month).

```dot
rankdir=LR; a[label="Raw records"];b[label="Job 1\nmax for\n(station, date)",fillcolor="#fff3cd"];c[label="029070, 1 Jan 1901, 0\n029070, 1 Jan 1902, -94\n..."];d[label="Job 2\nmean for\n(station, day)",fillcolor="#fff3cd"];e[label="029070, 1 Jan, -68"]; a->b->c->d->e;
```

**How to divide a problem.** Make each mapper and reducer do one thing. Small ones are easier to test and to use again. Several small steps in one task can be joined with **ChainMapper** and **ChainReducer**.

**Running jobs that depend on each other.**

*Straight line (chain)*

```java
if (job1.waitForCompletion(true)) job2.waitForCompletion(true);
```

*Any graph without cycles (DAG)*: use **JobControl**. You give the jobs and which depends on which, and it starts each when its needs are ready.

**Oozie**: a workflow server for Hadoop. The workflow is an XML file with **actions** (MapReduce, Pig, Hive, shell) and **control nodes** (start, fork, join, decision, kill, end).

```xml
<workflow-app name="max-temp" xmlns="uri:oozie:workflow:0.5">
  <start to="job1"/>
  <action name="job1"> <map-reduce> ... </map-reduce> <ok to="end"/> <error to="fail"/> </action>
  <kill name="fail"><message>Job failed</message></kill>
  <end name="end"/>
</workflow-app>
```

- Failed steps can be run again alone, without repeating the finished ones.
- An **Oozie coordinator** starts a workflow at a time or when data arrives, such as every hour.

| Point | Chain in code | JobControl | Oozie |
|---|---|---|---|
| Runs on | your machine | your machine | a server |
| Shape | line | DAG | DAG with decisions |
| Restart from the middle | no | no | yes |
| By time or data | no | no | yes |

**Exam tip.** Divide the two-job example, then compare the three ways of running dependent jobs.

@topic Unit tests with MRUnit, test data and local tests
Finding a mistake after an hour on a cluster is costly. So test in small steps.

```dot
rankdir=LR; a[label="1. Unit test\nmapper, reducer\n(MRUnit)"];b[label="2. Local run\nsmall data,\none machine"];c[label="3. Cluster\nsmall part of the data"];d[label="4. Cluster\nall data",fillcolor="#d4edda"]; a->b->c->d;
```

**1. MRUnit** is a library that gives a known input to a mapper or reducer and checks the output. It works with JUnit.

```java
@Test
public void processesValidRecord() throws Exception {
  Text value = new Text("0043011990999991950051518004" +
      "+68750+023550FM-12+0382" + "99999V0203201N00261220001CN9999999N9-00111+99999999999");
  new MapDriver<LongWritable, Text, Text, IntWritable>()
      .withMapper(new MaxTemperatureMapper())
      .withInput(new LongWritable(0), value)
      .withOutput(new Text("1950"), new IntWritable(-11))
      .runTest();
}

@Test
public void returnsMaximum() throws Exception {
  new ReduceDriver<Text, IntWritable, Text, IntWritable>()
      .withReducer(new MaxTemperatureReducer())
      .withInput(new Text("1950"), Arrays.asList(new IntWritable(10), new IntWritable(5)))
      .withOutput(new Text("1950"), new IntWritable(10))
      .runTest();
}
```

*MapDriver*, *ReduceDriver*, and *MapReduceDriver* for both together. If no output is expected (a missing value 9999), leave out withOutput. (MRUnit was retired in 2016; today people often use Mockito for the same tests.)

**2. Test data.** Use a small file made of real lines, with the difficult cases in it: missing values, wrong lines, empty lines, very long lines.

**3. Local test.** In the **local job runner**, the whole job runs in one Java process with local files.

```text
hadoop jar maxtemp.jar MaxTemperature -conf conf/hadoop-local.xml input/small output
```

with `fs.defaultFS = file:///` and `mapreduce.framework.name = local`. Good for a debugger. *Limit*: older versions run at most one reducer.

**MiniDFSCluster and MiniMRCluster** start a small real cluster inside the test.

**4. On the cluster.** Problems that appear only now: wrong lines in the data, memory, uneven keys. Tools: the web page of the job, task logs, and **counters**.

```java
if (line.length() < 93) { context.getCounter("Weather", "TOO_SHORT").increment(1); return; }
```

After the job, the counter shows how many lines were bad.

**Exam tip.** Draw the four steps, write one MapDriver and one ReduceDriver test, and explain counters.

@topic Anatomy of a MapReduce job run: classic MapReduce (MapReduce 1)
In Hadoop 1, one **jobtracker** managed everything, and a **tasktracker** ran on each machine.

**Four parts.** Client (submits), **jobtracker** (coordinates), **tasktrackers** (run tasks), HDFS (shares the job files).

```dot
rankdir=TB; c[label="Client\nJob"];h[label="HDFS\njar, settings, splits",shape=cylinder];j[label="Jobtracker",fillcolor="#fff3cd"];t1[label="Tasktracker 1"];t2[label="Tasktracker 2"];v1[label="Child JVM\nmap task"];v2[label="Child JVM\nreduce task"]; c->j[label="2 job id, 4 submit"];c->h[label="3 copy files"];j->h[label="6 read splits"];t1->j[label="7 heartbeat,\ngets a task"];t2->j;t1->v1[label="10 start"];t2->v2;t1->h[label="8 get files"];
```

**Steps.**

1. *Submission*: the client asks the jobtracker for a job id, checks the output folder, works out the splits, copies jar and settings to HDFS, and submits.
2. *Start*: the jobtracker puts the job in a queue, reads the splits, and makes one map task for each split, and the reduce tasks.
3. *Assignment*: each tasktracker sends a **heartbeat** (every 3 s or more). If it has a free **slot**, the reply contains a task. For maps, one near its data is chosen.
4. *Running*: the tasktracker copies the jar, starts a **new JVM** for the task, so that a crash in user code does not harm the tasktracker.
5. *Progress*: tasks report progress and counters, tasktrackers pass them on, the jobtracker joins all. The client asks once a second.
6. *End*: when the last task is done, the state becomes *successful*, counters are printed, temporary files are deleted.

**Slots.** Each tasktracker has a fixed number, such as 2 for maps and 2 for reduces. A map slot cannot run a reduce, even when it is idle.

**Problems of this design.**

- One jobtracker for all: limit about 4000 machines and 40 000 tasks.
- If it dies, all running jobs are lost.
- Fixed slots waste memory.
- Only MapReduce can run, nothing else.

YARN was made to remove these.

**Exam tip.** Draw the four parts with numbered steps, explain slots and heartbeats, and list the problems.

@topic YARN (MapReduce 2)
**YARN (Yet Another Resource Negotiator)** came with Hadoop 2. It divides the two jobs of the old jobtracker:

- giving out resources → **resource manager** (one for the cluster)
- watching one job → **application master** (one for each job)

**Parts.**

| Part | Where | Work |
|---|---|---|
| Resource manager (RM) | one master | shares CPU and memory; has a scheduler |
| Node manager (NM) | each machine | starts and watches containers |
| Container | on a node | a right to use, say, 2 GB and 1 core |
| Application master (AM) | in a container | runs one job, asks for containers |

**How a job runs.**

```mermaid
sequenceDiagram
  participant C as Client
  participant R as Resource manager
  participant N1 as Node manager 1
  participant A as Application master
  participant N2 as Node manager 2
  C->>R: 1 submit the job
  R->>N1: 2 start a container
  N1->>A: 3 start the application master
  A->>R: 4 ask containers for maps and reduces
  R-->>A: 5 containers on node 2
  A->>N2: 6 start tasks
  N2-->>A: 7 progress and result
  A-->>C: 8 progress
  A->>R: 9 finished, give back containers
```

**Small jobs.** If a job has fewer than 10 maps and one reduce and little data, the application master runs it in its own JVM: an **uber task**. No extra containers are needed.

**Memory is asked for, not fixed.** Map 1 GB, reduce 2 GB, for example. A node with 16 GB for YARN can hold 16 containers of 1 GB, or 8 of 2 GB, or a mix. So there are no idle slots.

**MapReduce 1 and YARN.**

| Point | MapReduce 1 | YARN |
|---|---|---|
| Managers | one jobtracker | resource manager + one AM per job |
| Unit | fixed slot | container of any size |
| Largest cluster | about 4000 nodes | about 10 000 nodes |
| Master fails | jobs are lost | standby RM takes over |
| Programs | only MapReduce | MapReduce, Spark, Tez, Flink, ... |
| Node program | tasktracker | node manager |

**Exam tip.** Give the four parts, draw the run with steps 1 to 9, and compare with MapReduce 1.

@topic Failures in classic MapReduce and YARN
Failures are normal in a large cluster. Hadoop goes on in most cases.

**1. Classic MapReduce.**

| What fails | How it is noticed | What is done |
|---|---|---|
| Task: error in user code | the child JVM reports it | run again on another node, at most 4 tries |
| Task: JVM dies | the tasktracker sees it | the same |
| Task: hangs | no progress for 10 minutes | killed and run again |
| Tasktracker | no heartbeat for 10 minutes | its tasks run elsewhere; **finished maps also**, if the job is not over |
| Jobtracker | | the most serious: all jobs fail |

*Why run finished maps again?* Their output was on the local disk of the dead machine, and reducers cannot reach it. Finished reduces are safe in HDFS.

**Blacklisting**: a tasktracker with too many failures (more than 3 tasks of one job) gets no more work from that job.

**Some failures can be allowed**: mapreduce.map.failures.maxpercent = 5 means that the job may succeed although up to 5% of the maps failed.

**2. YARN.**

| What fails | How it is noticed | What is done |
|---|---|---|
| Task | error, or silent for 10 minutes | the AM runs it again, at most 4 tries |
| Application master | its heartbeat to the RM stops | the RM starts a new one, at most 2 tries; it reads the **job history** and keeps finished tasks |
| Node manager | silent for 10 minutes | the RM removes the node; finished maps of running jobs are done again |
| Resource manager | | without a standby everything stops; with **high availability** (active + standby, ZooKeeper) the standby takes over |

**Where does the client find a new application master?** It asks the resource manager for the address again.

**3. Slow tasks: speculative execution.** A slow machine delays the whole job. So Hadoop starts a **second copy** of a very slow task on another machine. The first to finish wins and the other is killed. It is not a second try for a failed task. Switch it off when tasks write to outside systems, and when the cluster is busy.

*Example*: 99 maps end in 5 minutes and one, on a bad disk, needs 30. Its copy starts at minute 6 and ends at 11. The job is 19 minutes faster.

**Exam tip.** Give both tables, say why finished maps are repeated but reduces are not, and explain speculative execution.

@topic Job scheduling
The **scheduler** decides which job gets the free resources.

**1. FIFO scheduler.** Jobs in the order they came. *Simple*, but a large job makes all small ones wait. With **priorities** a high one is chosen first, but it cannot take back what is running (no preemption).

**2. Capacity scheduler** (made by Yahoo). Several **queues**, each with a promised share. Inside a queue: FIFO. A queue may use the idle share of another (**queue elasticity**), up to a maximum.

*Example*:

| Queue | Share | Maximum |
|---|---|---|
| prod | 40% | 100% |
| dev | 60% | 75% |
| dev.eng | half of dev = 30% | |
| dev.science | half of dev = 30% | |

**3. Fair scheduler** (made by Facebook). All running jobs get an equal share over time. One job alone gets everything. When a second starts, it gets half.

```plot
ax.fill_between([0,4,4,10],[0,0,0,0],[100,100,50,50],step=None,color='#9ec5e8');ax.text(2,50,'job 1\n(large)',ha='center',va='center',fontsize=10);ax.text(5.5,75,'job 2\n(small)',ha='center',va='center',fontsize=10);ax.text(5.5,25,'job 1',ha='center',va='center',fontsize=10);ax.text(8.5,50,'job 1',ha='center',va='center',fontsize=10)
ax.fill_between([4,7],[50,50],[100,100],color='#f3b27a')
ax.fill_between([7,10],[50,50],[100,100],color='#9ec5e8')
ax.set_xlabel('Time');ax.set_ylabel('% of the cluster');ax.set_xticks([4,7]);ax.set_xticklabels(['job 2\nstarts','job 2\nends'])
```

- *Pools (queues)* with a **minimum share** and a **weight**.
- **Preemption**: if a queue has waited too long for its share, containers of others are killed.

**Comparison: small job after a large one.**

| Scheduler | Small job | Whole cluster used? |
|---|---|---|
| FIFO | waits for the large one | yes |
| Capacity | starts at once in its own queue | no, that queue is kept free for small jobs |
| Fair | starts soon with half | yes |

**Delay scheduling.** If the node with the data is busy, wait a few seconds instead of using another node at once. Usually a place becomes free, and the task runs next to its data.

**Dominant resource fairness.** When jobs need different things (much CPU or much memory), compare each by its **largest** share. *Example*: 100 CPUs and 10 TB. A asks 2 CPUs and 300 GB for a container: 2% and 3%, so 3% (memory). B asks 6 CPUs and 100 GB: 6% and 1%, so 6% (CPU). B's containers count double, so it gets half as many.

**Exam tip.** Compare the three schedulers on a large and a small job, with a figure for fair sharing and the queue table for capacity.

@topic Shuffle and sort
**Shuffle**: the way from the output of the maps to the input of the reduces. MapReduce promises that each reducer gets its keys **sorted**. This is called the heart of MapReduce.

```dot
rankdir=LR; subgraph cluster_a{label="Map side";color="#9bb8d3";a[label="map"];b[label="Buffer in\nmemory 100 MB",fillcolor="#fff3cd"];c[label="Spills:\npartitioned,\nsorted"];d[label="Merged into\none file"];a->b;b->c[label="80% full"];c->d} subgraph cluster_b{label="Reduce side";color="#8fbf9f";e[label="Copy from\nall maps"];f[label="Merge\n(sort phase)"];g[label="reduce",fillcolor="#d4edda"];h[label="HDFS",shape=cylinder];e->f->g->h} d->e[label="HTTP"];
```

**Map side.**

1. The map writes to a **circular buffer** in memory (100 MB).
2. At **80%** a background thread starts to **spill** to the local disk.
3. Before writing, it **partitions** the data (one part for each reducer) and **sorts** each part by key. The **combiner**, if any, runs here.
4. Each time it fills, a new spill file. At the end all are **merged** into one partitioned, sorted file (10 streams at a time).
5. Output can be compressed.

**Reduce side.**

1. *Copy phase*: the reducer copies its partition from each map as soon as that map ends, with 5 threads.
2. *Merge (sort) phase*: small outputs stay in memory and larger go to disk; they are merged in rounds, keeping the order.
3. *Reduce phase*: the last round goes directly into reduce(). Output is written to HDFS.

**Example of merge rounds.** 50 map outputs and a merge factor of 10: 5 rounds of 10 give 5 files, and these 5 go directly into the reduce. (Hadoop chooses the first rounds a little differently, to write less.)

**Tuning.**

| Side | Setting | Idea |
|---|---|---|
| Map | mapreduce.task.io.sort.mb (100) | larger buffer, fewer spills; best is one |
| Map | mapreduce.map.output.compress | less to send |
| Map | combiner | less to write and send |
| Reduce | mapreduce.reduce.shuffle.parallelcopies (5) | more for large clusters |
| Reduce | mapreduce.reduce.input.buffer.percent | keep data in memory if reduce needs little |

*Rule*: give the shuffle as much memory as possible.

**How many spills?** A map with 250 MB of output and spills at 80 MB: 250 / 80 = 3.1, so **4 spills**. With a buffer of 350 MB (80% = 280): only one.

**Secondary sort.** Values for a key are not sorted. To have them in order, put the value into the key (year, temperature), partition and group only by year, and sort by both.

**Exam tip.** Draw both sides, describe each step with its default number, and compute the number of spills.

@topic Task execution
What a running task knows and what can be adjusted.

**1. Task environment.** A task can read its own settings:

| Property | Example |
|---|---|
| mapreduce.job.id | job_202612281015_0004 |
| mapreduce.task.id | task_202612281015_0004_m_000003 |
| mapreduce.task.attempt.id | attempt_..._m_000003_0 (first try) |
| mapreduce.task.partition | 3 |
| mapreduce.task.ismap | true |

In Streaming they come as environment variables, with dots changed to underscores: os.environ["mapreduce_job_id"].

**2. Speculative execution.** A second copy of a slow task (see the topic on failures). On by default for maps and reduces.

**3. Output committers.** They make sure that a task is either completely done or not at all.

- Each attempt writes to its own temporary folder `_temporary/attempt_...`.
- On success, the files are **moved** to the output folder. A failed or killed attempt's folder is deleted.
- When the whole job is done, an empty file **_SUCCESS** is written.

```dot
rankdir=LR; a[label="Attempt 0\n_temporary/a0"];b[label="Attempt 1 (copy)\n_temporary/a1"];c[label="Output folder\npart-r-00000",fillcolor="#d4edda"];d[label="deleted",fillcolor="#f8d7da"]; a->c[label="finishes first: commit"];b->d[label="killed: abort"];
```

**4. JVM reuse.** In MapReduce 1, one JVM could run several tasks of the same job one after another, which saves about 1 second each. *Example*: 1000 tasks of 2 seconds: starting a JVM each time adds 50%. In YARN the **uber task** does something similar for small jobs.

**5. Skipping bad records.** With very large data some records are broken. Best: test in the mapper, count and skip. If a library crashes on them and you cannot change it, **skipping mode** (old API) finds the bad record after two failures and leaves it out.

**6. Side data: distributed cache.** Small files needed by every task, such as a list of station names. `-files stations.txt` copies the file once to each node, and tasks read it as a local file.

```java
protected void setup(Context c) throws IOException {
  try (BufferedReader r = new BufferedReader(new FileReader("stations.txt"))) {
    String l; while ((l = r.readLine()) != null) names.put(l.substring(0, 12), l.substring(13));
  }
}
```

**setup()** runs once before the first record, **cleanup()** once after the last.

**Exam tip.** Explain task settings, the output committer with two attempts, JVM reuse, skipping and the distributed cache.

@topic MapReduce types, input formats and output formats
**1. Types.**

```text
map:     (K1, V1)        -> list(K2, V2)
combine: (K2, list(V2))  -> list(K2, V2)
reduce:  (K2, list(V2))  -> list(K3, V3)
```

- The output of map must be the same types as the input of reduce.
- The combiner has the same input and output types.
- *For word count*: K1 LongWritable, V1 Text, K2 Text, V2 IntWritable, K3 Text, V3 IntWritable.

**Partitioner.** partition = (hash(K2) & Integer.MAX_VALUE) % number of reducers.

**Defaults**, if you set nothing: TextInputFormat, Mapper (identity), HashPartitioner, 1 reducer, Reducer (identity), TextOutputFormat. The result is the input lines with their offsets.

**2. Input formats.** An **InputFormat** does two things: divides the input into **splits**, and gives a **RecordReader** that turns a split into key-value pairs.

split size = max(minimum, min(maximum, block size)). By default it is the block size.

| Input format | Key | Value |
|---|---|---|
| TextInputFormat (default) | offset of the line | the line |
| KeyValueTextInputFormat | part before the tab | part after it |
| NLineInputFormat | offset | the line, with N lines to each map |
| SequenceFileInputFormat | stored key | stored value |
| CombineFileInputFormat | | packs many small files in a split |
| DBInputFormat | row number | row of a database |
| MultipleInputs | | a different format and mapper for each path |

*Lines over a block border*: a line may begin in one block and end in the next. The first reader reads on to the end of the line, and the next one skips its first broken line. Nothing is lost or read twice.

*Many small files*: 10 000 files of 100 KB make 10 000 maps with TextInputFormat. With CombineFileInputFormat and 128 MB splits: 1 GB / 128 MB = 8 maps.

**3. Output formats.**

| Output format | Writes |
|---|---|
| TextOutputFormat (default) | key TAB value, one line each |
| SequenceFileOutputFormat | binary, good for the next job |
| MapFileOutputFormat | sorted with index |
| DBOutputFormat | rows to a database |
| NullOutputFormat | nothing |
| LazyOutputFormat | makes the file only when there is a first record |
| MultipleOutputs | several files with names you choose |

Files are named part-r-00000 (reduce) or part-m-00000 (map only).

**Exam tip.** Write the three general forms with the word count types, then the input format table, and explain lines over a block border.
@unit HADOOP RELATED TOOLS
@topic HBase: data model and implementation
**HBase** is a distributed, column-oriented database on top of HDFS, made after Google's **Bigtable**. It gives **quick random reads and writes** on tables with billions of rows, which HDFS alone cannot do.

**Data model.**

- **Row key**: bytes; rows are kept **sorted** by it. The only index.
- **Column family**: a group of columns, fixed when the table is made. Kept together on disk.
- **Column qualifier**: any name, added at any time: *family:qualifier*.
- **Cell**: (row, family:qualifier, **timestamp**) → value. Several versions are kept, newest first.

| Row key | info:name | info:city | obs:temp |
|---|---|---|---|
| 011990 | t3: SIHCCAJAVRI | t3: Salem, t1: Erode | t9: 22, t8: 11 |
| 012650 | t4: TYNSET | | t7: 111 |

Empty cells take no space.

**Regions.** A table is cut by row key into **regions** (10 GB or so). Each is served by one **region server**. When a region grows too large, it splits in two.

```dot
rankdir=TB; c[label="Client"];z[label="ZooKeeper\nwhere is hbase:meta?\nwho is the master?",fillcolor="#fff3cd"];m[label="HMaster\ngives regions to servers"];r1[label="Region server 1\nregions A-F"];r2[label="Region server 2\nregions G-Z"];h[label="HDFS: HFiles and write-ahead log",shape=cylinder]; c->z[label="1"];c->r1[label="2 read, write"];c->r2;m->z;m->r1[style=dashed];m->r2[style=dashed];r1->h;r2->h;
```

**Write path.** (1) Append to the **write-ahead log (WAL)**, (2) put in the **memstore** (memory), (3) answer the client, (4) when the memstore is full, **flush** it to a new **HFile**. **Compaction** joins small HFiles later.

**Read path.** Look in the memstore, then the block cache, then the HFiles, newest first. **Bloom filters** say which HFiles surely do not have the row.

**HBase and RDBMS.**

| Point | HBase | RDBMS |
|---|---|---|
| Layout | column families, sparse | fixed rows |
| Joins, SQL | no (Hive, Phoenix can add) | yes |
| Transactions | one row | many rows |
| Index | row key only | many |
| Growth | add machines | bigger machine |

**Exam tip.** Explain the four coordinates of a cell with a table, draw the architecture, and write the write path.

@topic HBase clients, examples and praxis
**1. The shell.**

```text
create 'student', 'info', 'mark'
put 'student', '23CS01', 'info:name', 'Ravi'
put 'student', '23CS01', 'mark:cnm', '78'
get 'student', '23CS01'
scan 'student', {COLUMNS => ['info:name'], LIMIT => 10}
delete 'student', '23CS01', 'mark:cnm'
disable 'student'
drop 'student'
```

**2. Java client.**

```java
Configuration conf = HBaseConfiguration.create();
try (Connection con = ConnectionFactory.createConnection(conf);
     Table t = con.getTable(TableName.valueOf("student"))) {
  Put p = new Put(Bytes.toBytes("23CS01"));
  p.addColumn(Bytes.toBytes("info"), Bytes.toBytes("name"), Bytes.toBytes("Ravi"));
  t.put(p);

  Result r = t.get(new Get(Bytes.toBytes("23CS01")));
  System.out.println(Bytes.toString(r.getValue(Bytes.toBytes("info"), Bytes.toBytes("name"))));

  Scan s = new Scan().withStartRow(Bytes.toBytes("23CS")).withStopRow(Bytes.toBytes("23CT"));
  try (ResultScanner rs = t.getScanner(s)) { for (Result x : rs) System.out.println(x); }
}
```

*Put, Get, Scan, Delete, Increment* are the main classes. *checkAndMutate* changes a row only if a value is as expected.

**3. Other clients.** **MapReduce** (TableInputFormat: one map for each region; TableOutputFormat), **REST** and **Thrift** servers for other languages, Hive and Phoenix for SQL.

**Example: weather queries.** Two tables: *stations* (key: station id; info:name, info:location) and *observations* (key: station id + **reverse time**; data:airtemp).

*Reverse time* = Long.MAX_VALUE - time. So the **newest** reading comes first, and "last 10 readings of station 011990" is a short scan from the start of its rows.

**Praxis: what to watch in practice.**

| Matter | Advice |
|---|---|
| Hot spot: keys that rise (dates) all go to one region | add a prefix by hash (salt), or turn the key round |
| Number of families | 1 to 3; all of a region are flushed together |
| Large loads | write HFiles with MapReduce and **bulk load** them |
| HDFS open files | raise the limit (10 000 or more) |
| Memory | large heap for block cache and memstore |
| Counters | use *increment*, which is atomic |
| Joins | do them when writing: keep the joined data in the row |

*Example of salt*: 4 buckets, key = hash(id) mod 4 + "-" + date. Writes go to 4 regions, and a scan by date needs 4 small scans.

**Exam tip.** Write the shell commands, a Put and a Get in Java, and explain reverse time and hot spots.

@topic Cassandra: data model, architecture, examples, clients and Hadoop integration
**Cassandra** is a distributed column-family database, first made at Facebook. It joins the **ring** of Amazon's Dynamo with the data model of Bigtable. **All nodes are equal**, so there is no single point of failure.

**Ring.** Each node owns a range of hash values (**tokens**). hash(partition key) shows the node, and copies go to the next nodes on the ring.

```dot
digraph{layout=circo; a[label="Node A\n0-24",fillcolor="#d4edda"];b[label="Node B\n25-49",fillcolor="#d4edda"];c[label="Node C\n50-74",fillcolor="#d4edda"];d[label="Node D\n75-99"]; a->b->c->d->a}
```

*Example*: hash = 13, replication factor 3: kept on A, B and C.

- **Gossip**: each second, nodes tell each other who is alive.
- **Hinted handoff**: if a node is down, another keeps its writes and gives them later.
- **Read repair**: if copies differ in a read, the old ones are corrected.
- **Tunable consistency** for each request: ONE, QUORUM, ALL. With N = 3, QUORUM for writing and reading: 2 + 2 > 3, strong.

**Write path**: commit log → memtable → SSTable on disk. No reading is needed, so writes are very fast.

**Data model.**

| Relational | Cassandra |
|---|---|
| database | keyspace |
| table | table (column family) |
| primary key | **partition key** (which node) + **clustering columns** (order inside) |

**CQL (Cassandra Query Language).**

```sql
CREATE KEYSPACE college WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 3};
CREATE TABLE college.reading (
  station text, day date, at timestamp, temp int,
  PRIMARY KEY ((station, day), at)
) WITH CLUSTERING ORDER BY (at DESC);

INSERT INTO college.reading (station, day, at, temp)
VALUES ('S1', '2026-12-28', '2026-12-28 10:00:00', 31);

SELECT at, temp FROM college.reading
WHERE station = 'S1' AND day = '2026-12-28' LIMIT 10;
```

**Rule of design**: start from the **questions**, and make one table for each. No joins, repeat the data. *Example: a hotel application* has tables hotels_by_city, rooms_by_hotel_and_date, reservations_by_guest.

**Clients.** Drivers for Java, Python, C#, Node.js; the *cqlsh* shell. Old clients: Thrift, Hector, Pelops.

```python
from cassandra.cluster import Cluster
s = Cluster(['10.0.0.1']).connect('college')
for r in s.execute("SELECT at, temp FROM reading WHERE station=%s AND day=%s", ('S1', '2026-12-28')):
    print(r.at, r.temp)
```

**Hadoop integration.** Input and output formats let MapReduce, Pig, Hive and Spark read and write Cassandra. Run a task on each Cassandra node, so data is read locally. Often one group of nodes serves users and another, with its own copies, does the analysis.

| Point | Cassandra | HBase |
|---|---|---|
| Masters | none | HMaster |
| CAP | AP, tunable | CP |
| Stores on | own disks | HDFS |
| Best for | always-on writes | strong reads, scans, Hadoop |

**Exam tip.** Draw the ring with replicas, write a CQL table with partition and clustering keys, and compare with HBase.

@topic Pig: Grunt and the Pig data model
**Pig** is a tool for working on large data with a simple step-by-step language, **Pig Latin**. Pig turns the script into MapReduce jobs (or Tez or Spark). Made at Yahoo. 10 lines of Pig can replace 200 lines of Java.

**Pig, SQL and MapReduce.**

| Point | Pig | SQL (Hive) | MapReduce |
|---|---|---|---|
| Style | steps, one after another | one statement for the result | Java code |
| Schema | optional, given when reading | needed | in code |
| Nested data | yes | little | in code |
| Work to write | small | small | large |

**Ways to run.** `pig -x local` (one machine, local files) and `pig` (cluster). As a **script file** (pig a.pig), in the **Grunt** shell, or inside Java (PigServer).

**Grunt** is the interactive shell.

```text
$ pig -x local
grunt> A = LOAD 'marks.txt' AS (name:chararray, sub:chararray, mark:int);
grunt> DUMP A;
(Ravi,CNM,78)
(Priya,CNM,91)
(Ravi,DSA,85)
grunt> DESCRIBE A;
A: {name: chararray,sub: chararray,mark: int}
grunt> fs -ls /data          (HDFS commands)
grunt> exec run.pig          (run a script)
grunt> quit
```

It has history, line editing and completion with the Tab key.

**Data model.**

| Type | Meaning | Example |
|---|---|---|
| Atom | one value: int, long, float, double, chararray, bytearray | 'Ravi', 78 |
| Tuple | ordered fields | (Ravi, CNM, 78) |
| Bag | collection of tuples, may repeat | {(CNM,78), (DSA,85)} |
| Map | key and value pairs | ['city'#'Salem'] |

A **relation** is the outer bag. A bag may be inside a tuple: this is what GROUP makes.

```dot
rankdir=LR; r[label="Relation (outer bag)",fillcolor="#fff3cd"];t1[label="tuple: (Ravi, {(CNM,78), (DSA,85)})"];t2[label="tuple: (Priya, {(CNM,91)})"]; r->t1;r->t2;
```

**Reaching fields.** By name (mark), by place ($0, $2), inside a tuple (t.name), map value (m#'city').

**Null** means unknown. If a value cannot be changed to the given type, Pig puts null and goes on with a warning, instead of stopping.

**Exam tip.** Compare Pig with SQL and MapReduce, show a Grunt session, and give the four data types with examples.

@topic Pig Latin: operators, developing and testing scripts
**Lazy running.** Nothing runs until **DUMP** or **STORE**. Pig first plans all the steps and improves the plan.

**Word count.**

```text
lines  = LOAD 'input.txt' AS (line:chararray);
words  = FOREACH lines GENERATE FLATTEN(TOKENIZE(line)) AS word;
grp    = GROUP words BY word;
cnt    = FOREACH grp GENERATE group, COUNT(words) AS n;
sorted = ORDER cnt BY n DESC;
STORE sorted INTO 'out';
```

**Operators.**

| Operator | Use | Example |
|---|---|---|
| LOAD, STORE, DUMP | read, write, show | LOAD 'f' USING PigStorage(',') |
| FILTER | keep some rows | FILTER A BY mark >= 50 |
| FOREACH ... GENERATE | make new columns | FOREACH A GENERATE name, mark * 2 |
| GROUP, COGROUP | collect by key | GROUP A BY name |
| JOIN | match two relations | JOIN A BY id, B BY id |
| ORDER, LIMIT, DISTINCT | sort, take n, no repeats | LIMIT S 3 |
| UNION, SPLIT | join together, divide | SPLIT A INTO P IF mark>=50, F IF mark<50 |

**Example: average mark of each student, joined with the department.**

```text
M = LOAD 'marks.txt' AS (name:chararray, sub:chararray, mark:int);
D = LOAD 'dept.txt'  AS (name:chararray, dept:chararray);
G = GROUP M BY name;
A = FOREACH G GENERATE group AS name, AVG(M.mark) AS avg;
J = JOIN A BY name, D BY name;
R = FOREACH J GENERATE A::name, dept, avg;
DUMP R;       -- (Priya,CSE,91.0) (Ravi,CSE,81.5)
```

After GROUP, each row is (Ravi, {(Ravi,CNM,78), (Ravi,DSA,85)}).

**Join types.** Normal; **replicated** (USING 'replicated': the small table fits in memory, no reduce needed); **skewed**; **merge** (both sorted).

**User defined functions (UDF).** In Java (extend EvalFunc), Python or others: REGISTER 'my.jar'; then use it like a built-in.

**Developing and testing.**

| Command | Shows |
|---|---|
| DESCRIBE R | the schema |
| EXPLAIN R | logical, physical and MapReduce plan |
| ILLUSTRATE R | a few sample rows going through each step |
| DUMP with LIMIT | first rows only |

- Start with **local mode and a small file**. *SAMPLE A 0.01* takes 1% of the rows.
- **PigUnit** tests a script with JUnit: give input lines, compare the output.
- **Parameters**: `LOAD '$input'`, run with pig -param input=/data/dec a.pig.
- *To be faster*: filter early, drop unused columns early, put the largest table last in a join, set PARALLEL.

**Exam tip.** Write word count, a script with GROUP, AVG and JOIN, and explain DESCRIBE, EXPLAIN and ILLUSTRATE.

@topic Hive: data types and file formats
**Hive** is a data warehouse on Hadoop. You write **HiveQL**, very near to SQL, and Hive turns it into MapReduce, Tez or Spark jobs. Made at Facebook, so that people who know SQL could use Hadoop.

```dot
rankdir=TB; u[label="Command line, JDBC, web"];d[label="Driver\nparse, plan, optimise, run",fillcolor="#fff3cd"];m[label="Metastore\ntable names, columns,\nplace of files",shape=cylinder];e[label="MapReduce / Tez / Spark on YARN"];h[label="HDFS files",shape=cylinder]; u->d;d->m[dir=both];d->e->h;
```

**Metastore**: a small relational database (Derby, MySQL) with the description of the tables. The data itself stays as files in HDFS.

**Schema on read.** A database checks data when it is **loaded** (schema on write). Hive only copies the file and checks when a **query reads** it. Loading is very fast, and wrong values appear as NULL.

**Primitive types.** TINYINT (1 byte), SMALLINT (2), INT (4), BIGINT (8), FLOAT, DOUBLE, DECIMAL(p,s), BOOLEAN, STRING, VARCHAR, DATE, TIMESTAMP, BINARY.

**Collection types.**

| Type | Example | Reading |
|---|---|---|
| ARRAY | ['CNM', 'DSA'] | subs[0] |
| MAP | {'CNM': 78, 'DSA': 85} | mark['CNM'] |
| STRUCT | {city: 'Salem', pin: 636308} | addr.city |

They keep related data in one row, so there are fewer joins.

**A table with all three.**

```sql
CREATE TABLE student (
  name  STRING,
  subs  ARRAY<STRING>,
  mark  MAP<STRING, INT>,
  addr  STRUCT<city:STRING, pin:INT>
)
ROW FORMAT DELIMITED
  FIELDS TERMINATED BY ','
  COLLECTION ITEMS TERMINATED BY '|'
  MAP KEYS TERMINATED BY ':'
STORED AS TEXTFILE;
```

A line of the file: `Ravi,CNM|DSA,CNM:78|DSA:85,Salem|636308`

Default separators are Ctrl-A, Ctrl-B and Ctrl-C, which hardly ever occur in text.

**File formats.**

| Format | Layout | Remark |
|---|---|---|
| TEXTFILE | rows, text | default, easy to share, large |
| SEQUENCEFILE | rows, binary | splittable |
| AVRO | rows with schema | many languages |
| ORC | columns | best with Hive; small, skips blocks by min and max |
| PARQUET | columns | best with Spark and Impala |

A **SerDe** (serializer and deserializer) tells Hive how to turn a line into columns; there are ones for CSV, JSON and regular expressions.

**Hive is not** for quick single-row work: each query starts jobs, and takes seconds or minutes.

**Exam tip.** Draw the parts with the metastore, explain schema on read, and write the table with ARRAY, MAP and STRUCT.

@topic HiveQL: data definition and data manipulation
**1. Data definition (DDL).**

```sql
CREATE DATABASE IF NOT EXISTS college;
USE college;
CREATE TABLE marks (regno STRING, sub STRING, mark INT)
ROW FORMAT DELIMITED FIELDS TERMINATED BY ',';
SHOW TABLES;
DESCRIBE FORMATTED marks;
ALTER TABLE marks ADD COLUMNS (grade STRING);
ALTER TABLE marks RENAME TO result;
DROP TABLE result;
```

**Managed and external tables.**

| Point | Managed | External |
|---|---|---|
| Files are kept in | Hive's warehouse folder | a folder you name |
| DROP TABLE removes | description **and data** | only the description |
| Use | data used only by Hive | data shared with other tools |

```sql
CREATE EXTERNAL TABLE logs (ip STRING, url STRING)
ROW FORMAT DELIMITED FIELDS TERMINATED BY '\t'
LOCATION '/data/logs';
```

**Partitions.** One folder for each value, so a query reads only what it needs.

```sql
CREATE TABLE sales (item STRING, amount INT)
PARTITIONED BY (yr INT, mon INT);
```

Folders: /sales/yr=2026/mon=11/, /sales/yr=2026/mon=12/. The query `WHERE yr = 2026 AND mon = 12` opens only one folder. With 10 years, that is 1 of 120.

**Buckets.** Divide by hash of a column into a fixed number of files: `CLUSTERED BY (item) INTO 8 BUCKETS`. Good for joins and samples.

```dot
rankdir=TB; s[label="sales"];a[label="yr=2026/mon=11"];b[label="yr=2026/mon=12",fillcolor="#d4edda"];f1[label="bucket 0"];f2[label="bucket 1"]; s->a;s->b;b->f1;b->f2;
```

**2. Data manipulation (DML).**

*Load files*

```sql
LOAD DATA LOCAL INPATH '/home/ravi/dec.csv'
OVERWRITE INTO TABLE sales PARTITION (yr = 2026, mon = 12);
```

LOCAL: copied from your machine. Without it: **moved** inside HDFS. OVERWRITE: the old data is replaced.

*Insert from a query*

```sql
INSERT OVERWRITE TABLE sales PARTITION (yr = 2026, mon = 12)
SELECT item, amount FROM raw_sales WHERE y = 2026 AND m = 12;
```

*Dynamic partitions*: Hive finds the partition from the last columns.

```sql
SET hive.exec.dynamic.partition.mode = nonstrict;
INSERT INTO TABLE sales PARTITION (yr, mon) SELECT item, amount, y, m FROM raw_sales;
```

*Create from a query*: `CREATE TABLE top AS SELECT ...;`

*Export*: `INSERT OVERWRITE LOCAL DIRECTORY '/tmp/out' SELECT * FROM sales;`

*UPDATE and DELETE* work only on transactional (ACID) ORC tables.

**Exam tip.** Compare managed with external tables, explain partitions with folders, and write LOAD and INSERT statements.

@topic HiveQL queries
**Tables for the examples.**

| marks: regno | sub | mark |
|---|---|---|
| 1 | CNM | 78 |
| 1 | DSA | 85 |
| 2 | CNM | 91 |
| 3 | CNM | 45 |

| student: regno | name | dept |
|---|---|---|
| 1 | Ravi | CSE |
| 2 | Priya | CSE |
| 4 | Kavin | ECE |

**1. Select, where, order.**

```sql
SELECT regno, mark, IF(mark >= 50, 'Pass', 'Fail') AS result
FROM marks WHERE sub = 'CNM' ORDER BY mark DESC LIMIT 2;
```

Result: (2, 91, Pass), (1, 78, Pass).

**2. Group and having.**

```sql
SELECT sub, COUNT(*) AS n, AVG(mark) AS avg_mark
FROM marks GROUP BY sub HAVING AVG(mark) > 60;
```

Result: CNM, 3, 71.33 and DSA, 1, 85.0.

**3. Joins.**

```sql
SELECT s.name, m.sub, m.mark FROM student s JOIN marks m ON (s.regno = m.regno);
SELECT s.name, m.mark FROM student s LEFT OUTER JOIN marks m ON (s.regno = m.regno);
SELECT name FROM student s LEFT SEMI JOIN marks m ON (s.regno = m.regno);
```

The first gives Ravi twice and Priya once. The second also gives (Kavin, NULL). The third gives each student who has marks, once: Ravi, Priya.

**Map join**: if one table is small, it is kept in memory on each map, and no reduce is needed. Hive does this by itself for small tables.

**4. Sorting: four forms.**

| Clause | Meaning |
|---|---|
| ORDER BY | total order, only **one** reducer, slow for large data |
| SORT BY | each reducer's output is sorted |
| DISTRIBUTE BY | which rows go to the same reducer |
| CLUSTER BY x | DISTRIBUTE BY x and SORT BY x |

**5. Subqueries and views.**

```sql
SELECT sub, m FROM (SELECT sub, MAX(mark) AS m FROM marks GROUP BY sub) t WHERE m > 80;
CREATE VIEW passed AS SELECT * FROM marks WHERE mark >= 50;
```

**6. Collections.**

```sql
SELECT name, sub FROM stu LATERAL VIEW explode(subs) t AS sub;
```

explode makes one row for each item of an array.

**7. Functions.** Built-in: upper(), concat(), year(), round(), count(DISTINCT x). **UDF** (one row in, one out), **UDAF** (many in, one out, like sum), **UDTF** (one in, many out, like explode).

**8. Word count in HiveQL.**

```sql
SELECT word, COUNT(*) AS n
FROM (SELECT explode(split(line, ' ')) AS word FROM docs) w
GROUP BY word ORDER BY n DESC;
```

**EXPLAIN** before a query shows the stages.

**Exam tip.** Write one query each for group, join and subquery with its result, and separate ORDER, SORT, DISTRIBUTE and CLUSTER BY.
