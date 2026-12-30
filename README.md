<div align="center">
  <a href="https://mostafa-mattar-portfolio.mostafamattar.workers.dev/">
    <img src="./assets/banner.svg" alt="Mostafa Mahmoud Mattar — Data Engineer &amp; Software Engineer" width="100%" />
  </a>
</div>

<p align="center">
  <a href="https://mostafa-mattar-portfolio.mostafamattar.workers.dev/"><strong>Live Portfolio</strong></a>
  &nbsp;·&nbsp;
  <a href="https://linkedin.com/in/mostafa-mattar"><strong>LinkedIn</strong></a>
  &nbsp;·&nbsp;
  <a href="mailto:mostafamattardata@gmail.com"><strong>mostafamattardata@gmail.com</strong></a>
  &nbsp;·&nbsp;
  <a href="https://wa.me/201010537767"><strong>WhatsApp</strong></a>
</p>

---

I'm **Mostafa Mahmoud Mattar** — a **Data Engineer**, **Software Engineer** at Advanced Psychiatry Associates, and third-year **Information Systems** student at Helwan University (Cairo, Egypt). I build streaming & batch pipelines (Kafka, Spark, Airflow, NiFi, SSIS, Azure), star-schema warehouses, and full-stack serving apps (FastAPI, Next.js, PostgreSQL).

<div align="center">

| **385,625** | **100,000+** | **9.3% Filtered** | **7,789 Titles** |
| :---: | :---: | :---: | :---: |
| FDIC branch rows modeled in `DepositDW` (SSIS + SQL Server) | Rows processed in Python, SQL & PySpark ETL/ELT (DEPI) | Bad click events dropped in Apache NiFi before Spark windows | Netflix catalog cleaned & analyzed with Pandas & NumPy |

</div>

---

### Trigger My Live Data Pipeline

Click any action below to send a real event into this profile's **Medallion pipeline** — a **GitHub Actions Python engine** processes your click through **Kafka → NiFi Quality Gate → Bronze → Spark Silver → Gold OHLCV** and updates the live SVG dashboard in ~15 seconds.

<!-- PIPELINE:START -->
<div align="center">

<img src="./assets/pipeline_live.svg?v=15-4-7" alt="Interactive Live Medallion Data Pipeline" width="100%" />

[**⚡ Ingest Live Tick**](https://github.com/MostafaMattar1945/MostafaMattar1945/issues/new?title=pipeline%7Ctick&body=Just+click+%27Submit+new+issue%27+without+editing+the+title.+The+GitHub+Action+will+execute+the+pipeline+step+and+update+the+live+dashboard+in+~15+seconds%21) &nbsp;|&nbsp; [**🧪 Inject Bad Record**](https://github.com/MostafaMattar1945/MostafaMattar1945/issues/new?title=pipeline%7Cbad&body=Just+click+%27Submit+new+issue%27+without+editing+the+title.+The+GitHub+Action+will+execute+the+pipeline+step+and+update+the+live+dashboard+in+~15+seconds%21) &nbsp;|&nbsp; [**⚙️ Run Airflow DAG**](https://github.com/MostafaMattar1945/MostafaMattar1945/issues/new?title=pipeline%7Crun_dag&body=Just+click+%27Submit+new+issue%27+without+editing+the+title.+The+GitHub+Action+will+execute+the+pipeline+step+and+update+the+live+dashboard+in+~15+seconds%21) &nbsp;|&nbsp; [**✨ Sign Pipeline Log**](https://github.com/MostafaMattar1945/MostafaMattar1945/issues/new?title=pipeline%7Cping&body=Just+click+%27Submit+new+issue%27+without+editing+the+title.+The+GitHub+Action+will+execute+the+pipeline+step+and+update+the+live+dashboard+in+~15+seconds%21)

</div>

<details>
<summary><strong>Live Pipeline Audit Log & Top Triggers</strong></summary>

- ✨ `[SIGNED]` **@MostafaMattar1945** — @MostafaMattar1945 signed the live pipeline audit log *(2026-12-30 14:02 UTC)*
- 🛡️ `[DROPPED]` **@MostafaMattar1945** — NiFi quarantined bad event (price: null) *(2026-12-30 14:01 UTC)*
- ✨ `[SIGNED]` **@MostafaMattar1945** — @MostafaMattar1945 signed the live pipeline audit log *(2026-12-30 14:00 UTC)*
- ⚙️ `[OK]` **@MostafaMattar1945** — Airflow DAG #4 promoted 1 row(s) -> Gold OHLCV *(2026-12-30 13:59 UTC)*
- ⚡ `[QUEUED]` **@MostafaMattar1945** — Ingested BTCUSDT @ $94,218.50 -> Bronze queue *(2026-12-30 15:56 UTC)*
- ⚙️ `[OK]` **@MostafaMattar1945** — Airflow DAG #3 promoted 4 Silver rows -> Gold OHLCV *(2026-12-30 15:55 UTC)*

**Top Pipeline Contributors:** **@MostafaMattar1945** (7)
</details>
<!-- PIPELINE:END -->

---

### What I've Built

- **[Crypto Pulse](https://github.com/Amr-Walid/Depi-Project)** *(DEPI Team Project · Backend & Docker Engineer)* — Real-time & batch crypto pipeline ingesting live Binance & CoinGecko tickers through **Kafka → PySpark Medallion (Bronze/Silver/Gold on Azure Data Lake Gen2) → Airflow DAGs → FastAPI + PostgreSQL**, containerized with Docker Compose.
- **[Deposit Flight Radar](https://github.com/MoaazHF/bi-project)** *(IS 350 BI Project · SSIS ETL Owner)* — Modular **SSIS** warehouse (`DepositDW`) ingesting 40 FDIC CSVs (385,625 rows, 2022–2026) + 5 BLS county unemployment workbooks into **SQL Server**, paired with a Python 2027 forecast notebook and **Power BI** dashboard.
- **[E-Commerce Real-Time Pipeline](https://github.com/MostafaMattar1945/e-commerce)** — Streams 20,000 click events through **Kafka → Apache NiFi** (filtering out the 9.3% with empty/non-positive prices early) → **Spark Structured Streaming** (1-min watermarked windows) → SQLite.
- **[Netflix Content Analysis](https://github.com/MostafaMattar1945/Netflix-Data-Analysis)** — Cleaned and analyzed 7,789 titles in **Pandas, NumPy, Matplotlib & Seaborn**, surfacing the 2019 addition peak and TV-MA top rating.

<details>
<summary><strong>More builds (Java, PySpark, Oracle PL/SQL, Streamlit)</strong></summary>
<br />

- **[Information Retrieval System](https://github.com/MoaazHF/ir-project-business)** — Term statistics (TF, DF, IDF) & Boolean/phrase queries in Java + final **PySpark positional index** with TF-IDF ranking.
- **[Cinema Ticketing Database](https://github.com/MoaazHF/cinema-ticketing-system)** — **Oracle PL/SQL** stored functions and relational verification test scripts.
- **[Graph Colouring Solver](https://github.com/MostafaMattar1945/graph-colouring)** — **Python + Streamlit** app comparing backtracking, genetic, and memetic algorithms side by side.

</details>

---

### Core Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,postgres,ts,java,c,kafka,docker,fastapi,nextjs,prisma,azure,git" alt="Core Stack" />
</p>

`Python (Pandas, NumPy)` · `SQL (CTEs, Window Functions)` · `Apache Spark / PySpark` · `Apache Kafka` · `Apache Airflow` · `Apache NiFi` · `dbt` · `SSIS` · `PostgreSQL` · `SQL Server` · `Oracle PL/SQL` · `Azure Data Lake Gen2` · `Power BI` · `FastAPI` · `Next.js` · `Docker Compose`

---

### Experience & Education

| Period | Role | Details |
| :--- | :--- | :--- |
| **Jul 2026 – Present** | **Software Engineer**, Advanced Psychiatry Associates | Night-shift support for a U.S. office; built a **Next.js, TypeScript, PostgreSQL & Prisma** patient intake prototype with RBAC, validation, Excel/CSV import-export & audit log. |
| **Summer 2026** | **Summer Intern, Generative AI**, CIB | Retail banking, KYC/AML, customer analytics, and applied Generative AI workflows. |
| **Nov 2025 – 2026** | **Trainee Data Engineer**, DEPI *(Microsoft Track)* | Incremental ETL/ELT pipelines, multi-fact star schemas, and 100,000+ row Python/SQL/PySpark transforms. |
| **Expected 2028** | **B.Sc. Information Systems**, Helwan University (FCAI) | Database Systems, BI & Data Analytics, Data Mining, Big Data Technology, Information Retrieval. · *Cert:* Python Programming Basics (ITI, Aug 2025). |

---

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MostafaMattar1945/MostafaMattar1945/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/MostafaMattar1945/MostafaMattar1945/output/github-contribution-grid-snake.svg" />
    <img alt="Mostafa Mattar Contribution Snake" src="https://raw.githubusercontent.com/MostafaMattar1945/MostafaMattar1945/output/github-contribution-grid-snake-dark.svg" />
  </picture>
</div>
