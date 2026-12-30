<div align="center">
  <a href="https://mostafa-mattar-portfolio.mostafamattar.workers.dev/">
    <img src="./assets/banner.svg" alt="Mostafa Mahmoud Mattar — Junior Data Engineer &amp; Data Analyst" width="100%" />
  </a>
</div>

<br />

<div align="center">
  <a href="https://mostafa-mattar-portfolio.mostafamattar.workers.dev/">
    <img src="https://img.shields.io/badge/Live_Portfolio-2596FF?style=for-the-badge&logo=cloudflare&logoColor=white" alt="Live Portfolio" />
  </a>
  <a href="https://linkedin.com/in/mostafa-mattar">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <a href="mailto:mostafamattardata@gmail.com">
    <img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" />
  </a>
  <a href="https://wa.me/201010537767">
    <img src="https://img.shields.io/badge/WhatsApp-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=MostafaMattar1945&label=Profile%20Views&color=0E4B8A&style=for-the-badge" alt="Profile Views" />
</div>

---

## 👋 About Me

Third-year **Information Systems** student at **Helwan University** (Expected 2028), **Software Engineer** at Advanced Psychiatry Associates, and **DEPI Microsoft Data Engineering** trainee based in **Cairo, Egypt**.

I build **streaming and batch data pipelines**, **Medallion lakehouses**, and **star-schema data warehouses** with Python, SQL, Apache Spark, Kafka, Airflow, NiFi, SSIS, and Azure — turning messy raw sources into clean, query-ready tables and serving APIs.

<div align="center">

| **385,625** | **100,000+** | **9.3% Filtered Early** | **7,789 Titles** |
| :---: | :---: | :---: | :---: |
| FDIC bank branch rows modeled in `DepositDW` (SSIS + SQL Server) | Rows processed via incremental Python, SQL & PySpark ETL/ELT | Bad click events dropped in Apache NiFi before Spark aggregation | Netflix catalog cleaned & analyzed in Pandas & NumPy |

</div>

---

## ⚙️ How I Build Data Systems

```mermaid
flowchart LR
    A["Raw Sources<br/>APIs • CSV • Excel • Clicks"] --> B["Ingestion & Quality<br/>Kafka • NiFi • Python • SSIS"]
    B --> C["Bronze / Staging<br/>Azure Data Lake • SQL Server"]
    C --> D["Silver & Gold<br/>PySpark • dbt • Star Schema"]
    D --> E["Serving & Decisions<br/>FastAPI • PostgreSQL • Power BI"]

    style A fill:#0B1B30,stroke:#2596FF,color:#FFFFFF
    style B fill:#0B1B30,stroke:#2596FF,color:#FFFFFF
    style C fill:#0B1B30,stroke:#CD7F32,color:#FFFFFF
    style D fill:#0B1B30,stroke:#56CCFF,color:#FFFFFF
    style E fill:#2A2110,stroke:#C9A35A,color:#FFFFFF
```

| Track | Focus & Deliverables | Core Stack |
| :--- | :--- | :--- |
| **01 · Data Engineering** *(Back End)* | Live & batch ingestion producers, Kafka brokers, Bronze/Silver/Gold Medallion transforms, Airflow & SSIS orchestration, containerized FastAPI + PostgreSQL serving | `Python` `PySpark` `Kafka` `Airflow` `NiFi` `SSIS` `Docker Compose` |
| **02 · Data Analytics** *(Front End)* | Star-schema dimensional modeling, SQL CTEs & window functions, Oracle PL/SQL validation, data quality gates, exploratory notebooks & BI reporting | `SQL` `Star Schema` `Pandas` `NumPy` `dbt` `Power BI` `PostgreSQL` |

---

## 🚀 Featured Projects

### 1. [Crypto Pulse — Real-Time & Batch Crypto Market Data Pipeline](https://github.com/Amr-Walid/Depi-Project)
> *DEPI Microsoft Data Engineering Team Project · Role: Backend & Docker Engineer*

- **Ingestion & Streaming**: Ingests live market tickers from **Binance** and **CoinGecko** APIs via Python producers + historical batch fetchers into **Apache Kafka**.
- **Medallion Architecture**: Processes events with **Apache Spark / PySpark** across **Bronze → Silver → Gold** layers on **Azure Data Lake Gen2**, producing aggregated **OHLCV** summaries and price-change alert models.
- **Orchestration & Serving**: Automated end-to-end with **Apache Airflow DAGs**, served via **FastAPI + PostgreSQL** JSON endpoints, and fully containerized with **Docker Compose**.

### 2. [Deposit Flight Radar — U.S. Bank Branch Deposit Warehouse & ML Forecast](https://github.com/MoaazHF/bi-project)
> *IS 350 Business Intelligence Team Project · Role: SSIS ETL Owner*

- **Warehouse ETL**: Built modular **SSIS** packages (`Load_Staging`, `Load_Dimensions`, `Load_Facts`, `Load_Forecast`, `Master.dtsx`) loading **40 FDIC CSVs (385,625 rows, 2022–2026)** and **5 BLS county unemployment Excel workbooks** into **SQL Server (`DepositDW`)** with rejection routing (`dbo.ETL_Rejects`).
- **Round-Trip ML & BI**: Feeds warehouse views to a Python forecasting notebook to project 2027 branch deposits, reloads predictions via SSIS, and surfaces risk insights in **Power BI**.

### 3. [E-Commerce Real-Time Analytics Pipeline](https://github.com/MostafaMattar1945/e-commerce)
> *Streaming Quality Gate & Windowed Aggregation*

- Streams **20,000** e-commerce click events through **Apache Kafka**, filters and reshapes payloads in **Apache NiFi** — removing the **9.3% (1,860 events)** with empty or non-positive prices early — then computes **1-minute watermarked tumbling windows** in **Spark Structured Streaming** persisted to **SQLite**.

### 4. [Netflix Content Analysis](https://github.com/MostafaMattar1945/Netflix-Data-Analysis)
> *Exploratory Data Cleaning & Visual Analytics*

- Cleaned and analyzed **7,789 Netflix titles** using **Python, Pandas, NumPy, Matplotlib, and Seaborn** — parsing dates, splitting mixed duration strings into typed fields, and uncovering the **2019 addition peak** and **TV-MA** as the dominant content rating.

<details>
<summary><strong>📂 Additional Engineering Builds (Java, PySpark, Oracle PL/SQL, Streamlit)</strong></summary>
<br />

| Project | Highlights | Stack | Repo |
| :--- | :--- | :--- | :---: |
| **Information Retrieval System** | Term statistics (TF, DF, IDF), Boolean & phrase queries in Java; final **PySpark positional index** with TF-IDF ranking | `Java` `PySpark` `TF-IDF` | [Code](https://github.com/MoaazHF/ir-project-business) |
| **Cinema Ticketing Database** | Authored **Oracle PL/SQL** stored functions and structured verification test scripts for relational ticketing integrity | `Oracle PL/SQL` `SQL` | [Code](https://github.com/MoaazHF/cinema-ticketing-system) |
| **Graph Colouring Solver** | Structured repository and built an interactive **Streamlit** UI comparing backtracking, genetic, and memetic algorithms | `Python` `Streamlit` `Algorithms` | [Code](https://github.com/MostafaMattar1945/graph-colouring) |

</details>

---

## 🛠️ Tech Stack

| Category | Technologies |
| :--- | :--- |
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-0E4B8A?style=for-the-badge&logo=postgresql&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white) ![C](https://img.shields.io/badge/C-00599C?style=for-the-badge&logo=c&logoColor=white) |
| **Data Engineering & Analytics** | ![Apache Spark](https://img.shields.io/badge/Apache_Spark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white) ![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white) ![Apache Airflow](https://img.shields.io/badge/Apache_Airflow-017CEE?style=for-the-badge&logo=apacheairflow&logoColor=white) ![Apache NiFi](https://img.shields.io/badge/Apache_NiFi-728E9B?style=for-the-badge&logo=apachenifi&logoColor=white) ![dbt](https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white) ![SSIS](https://img.shields.io/badge/SSIS-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white) |
| **Databases, Cloud & BI** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white) ![SQL Server](https://img.shields.io/badge/SQL_Server-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white) ![Oracle PL/SQL](https://img.shields.io/badge/Oracle_PL/SQL-F80000?style=for-the-badge&logo=oracle&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white) ![Azure Data Lake](https://img.shields.io/badge/Azure_Data_Lake_Gen2-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white) ![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) |
| **Backend, Web & DevOps** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white) ![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white) ![Prisma](https://img.shields.io/badge/Prisma-2D3748?style=for-the-badge&logo=prisma&logoColor=white) ![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white) ![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white) ![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white) |

---

## 💼 Experience & Education

| Period | Role & Organization | Key Highlights |
| :--- | :--- | :--- |
| **Jul 2026 – Present** | **Software Engineer** · *Advanced Psychiatry Associates* | Night-shift software & technical support for a U.S.-based office; built a **Next.js, TypeScript, PostgreSQL & Prisma** patient intake prototype replacing spreadsheets with RBAC, validation, Excel/CSV import-export, and an audit log. |
| **Summer 2026** | **Summer Intern, Generative AI** · *CIB* | Explored retail banking, KYC & AML, customer analytics, and applied Generative AI workflows. |
| **Nov 2025 – 2026** | **Trainee Data Engineer** · *DEPI (Microsoft Data Engineering Track)* | Built incremental ETL/ELT pipelines, star-schema models, and Python/SQL/PySpark transformations across **100,000+ rows** of CSV, JSON, and API data. |
| **Expected 2028** | **B.Sc. in Information Systems** · *Helwan University (FCAI)* | Coursework: Database Systems, Business Intelligence & Data Analytics, Data Mining, Big Data Technology, Information Retrieval. |

**Certification:** Python Programming Basics — *ITI via Mahara-Tech (Aug 2025)*  
**Languages:** Arabic *(Native)* · English *(Professional Working Proficiency)* · German *(Beginner)*

---

## 📊 GitHub Activity

<div align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=MostafaMattar1945&show_icons=true&count_private=true&include_all_commits=true&bg_color=01041B&title_color=56CCFF&icon_color=2596FF&text_color=F0F6FF&border_color=163A66&border_radius=10" alt="Mostafa Mattar GitHub Stats" />
  <img height="170" src="https://github-readme-streak-stats.herokuapp.com/?user=MostafaMattar1945&background=01041B&ring=2596FF&fire=C9A35A&currStreakLabel=56CCFF&sideLabels=56CCFF&currStreakNum=FFFFFF&sideNums=FFFFFF&dates=9B9B9B&border=163A66&border_radius=10" alt="Mostafa Mattar GitHub Streak" />
</div>

<div align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=MostafaMattar1945&layout=compact&langs_count=8&bg_color=01041B&title_color=56CCFF&text_color=F0F6FF&border_color=163A66&border_radius=10" alt="Mostafa Mattar Top Languages" />
</div>

<br />

<div align="center">
  <sub>Explore interactive pipeline walkthroughs &amp; download my CV at <a href="https://mostafa-mattar-portfolio.mostafamattar.workers.dev/"><strong>mostafa-mattar-portfolio.mostafamattar.workers.dev</strong></a></sub>
</div>
