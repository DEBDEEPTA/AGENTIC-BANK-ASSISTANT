# AGENTIC BANK ASSISTANT

An AI-powered multi-agent banking assistant built using FastAPI, PydanticAI, Mistral LLM, ChromaDB, and MySQL.

The system classifies banking queries into different access levels and routes them to specialized agents for accurate responses.

---

# Features

- Public Banking Query Agent
- Customer Authenticated Query Agent
- Admin Query Agent
- Query Classification Agent
- Retrieval Augmented Generation (RAG)
- ChromaDB Vector Database
- MySQL Structured Banking Data
- JWT Authentication
- Role Based Access Control
- FastAPI REST APIs
- AWS EC2 Deployment Ready

---

# System Architecture

```
User Query
     │
     ▼
Query API
     │
     ▼
Query Classifier Agent
     │
 ┌───┼──────────────┐
 │   │              │
 ▼   ▼              ▼
Public   Private   Admin
Agent     Agent     Agent
 │          │         │
 │          │         │
 ▼          ▼         ▼
ChromaDB   MySQL    MySQL
     │
     ▼
Mistral LLM
     │
     ▼
Structured Response
```

---

# Tech Stack

| Component | Technology |
|----------|------------|
| API Framework | FastAPI |
| Agent Framework | PydanticAI |
| LLM | Mistral |
| Vector Database | ChromaDB |
| Relational Database | MySQL |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Embeddings | Sentence Transformers |
| Deployment | AWS EC2 |
| Logging | Loguru |

---

# Project Structure

```text
app/
│
├── agents/
│   ├── classifier/
│   ├── public_query/
│   └── authenticated_query/
│
├── api/
│
├── database/
│   ├── models/
│   ├── ingestion/
│   └── mysql.py
│
├── rag/
│   ├── retriever.py
│   ├── collection_router.py
│   └── context_processor.py
│
├── schemas/
│
├── services/
│
├── auth/
│
├── llm_client/
│
└── main.py
```

---

# Query Types

The system classifies queries into three categories.

## 1. Public Queries

Examples:

- FD interest rates
- Branch locations
- Bank products
- IFSC codes
- Banking policies

Handled by:

- Public Query Agent
- ChromaDB Retrieval

---

## 2. Private Queries

Examples:

- Account balance
- Transactions
- Customer details

Requires:

- Customer Login
- JWT Authentication

---

## 3. Admin Queries

Examples:

- Customer lookup
- Account analysis
- Administrative reports

Requires:

- Admin Login

Admins can also perform private-level customer queries.

---

# Multi-Agent Workflow

```text
User Query
      │
      ▼
Classifier Agent
      │
      ▼
Query Type Detection
      │
 ┌────┼─────┐
 │    │     │
 ▼    ▼     ▼
Public Private Admin
```

---

# RAG Pipeline

```text
User Query
     │
     ▼
Collection Router
     │
     ▼
Chroma Retriever
     │
     ▼
Context Processor
     │
     ▼
Mistral LLM
     │
     ▼
Final Response
```

---

# Authentication

The system supports:

- Customer Login
- Admin Login
- JWT Access Tokens
- Role-Based Authorization

Roles:

- customer
- admin

---

# MySQL Database Tables

## active_customers

Stores customer login credentials.

---

## active_admin

Stores admin login credentials.

---

## customer_info

Stores:

- Name
- Email
- Address
- PAN
- Aadhaar
- Branch information

---

## account_info

Stores:

- Net Balance
- Average Balance
- Arrear Balance

---

## transaction_info

Stores:

- Transaction History
- Transaction Amount
- Remarks
- Balance After Transaction

---

# Data Ingestion Pipeline

Excel files are used for data loading.

Supported files:

- active_customer.xlsx
- customer_info.xlsx
- account_info.xlsx
- transaction_info.xlsx

Run ingestion:

```bash
python -m app.database.ingestion.run_ingestion
```

---

# Environment Variables

Create a `.env` file.

```env
MISTRAL_API_KEY= *******************
MISTRAL_MODEL= *********************


MYSQL_HOST= *****************
MYSQL_PORT=*****************
MYSQL_USER=***************
MYSQL_PASSWORD=*********
MYSQL_DATABASE=********

JWT_SECRET_KEY=********
ALGORITHM=********
TOKEN_TIMEOUT= ***

LOG_LEVEL=INFO

CHROMA_DB_PATH=***
```

---

# Installation

Clone repository.

```bash
git clone https://github.com/DEBDEEPTA/AGENTIC-BANK-ASSISTANT.git

cd AGENTIC-BANK-ASSISTANT
```

Create virtual environment.

```bash
python -m venv .venv
```

Activate environment.

### Windows

```bash
.venv\Scripts\activate
```

### Linux

```bash
source .venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# Database Setup

Create database.

```sql
CREATE DATABASE bank_db;
```

Create tables.

```bash
python -m app.database.init_db
```

Load data.

```bash
python -m app.database.ingestion.run_ingestion
```

---

# Running the Application

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Swagger UI:

```
http://localhost:8000/docs
```
---

# API Endpoints

## Authentication

```text
POST /login/customer
POST /login/admin
```

---

## Query API

```text
POST /query
```

Request:

```json
{
    "query": "What is my account balance?"
}
```

---

# Example Queries

### Public

- What is the FD interest rate?
- What are the home loan rates?

### Private

- Show my account balance.
- Show recent transactions.

### Admin

- Show customer details.
- Retrieve account information.
---

# Repository

https://github.com/DEBDEEPTA/AGENTIC-BANK-ASSISTANT
