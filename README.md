# 💼 AccountingTgBotAPI

### Enterprise-grade REST API for Telegram Accounting Bot

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red?style=for-the-badge)
![Pydantic](https://img.shields.io/badge/Pydantic-v2-E92063?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

Backend powering a complete Telegram accounting ecosystem.
:::

------------------------------------------------------------------------

# ✨ Overview

AccountingTgBotAPI is a production-oriented FastAPI backend that powers
a multi-user accounting Telegram bot.



It exposes REST endpoints for:

-   👥 Users & Workers
-   🏢 Telegram Groups
-   💰 Currency Management
-   💸 Transactions
-   🧾 Checks
-   💳 Payment Details
-   📊 Accounting Snapshots
-   📈 Excel Reports
-   🔐 Subscriptions
-   🌍 Multi-language support

------------------------------------------------------------------------

# 🏗 Architecture

``` text
Telegram Client
        │
Telegram Bot (Aiogram)
        │
 REST API
        │
 FastAPI
        │
 Service Layer
        │
 Repository Layer
        │
 SQLAlchemy Async
        │
SQLite / PostgreSQL
```

------------------------------------------------------------------------

# 🚀 Features

## User Management

-   Create users
-   Subscription management
-   Language settings
-   Worker slots

## Workers

-   Admin workers
-   Standard workers
-   Permissions
-   Owner hierarchy

## Groups

-   Telegram group registration
-   Currency configuration
-   Transaction history
-   Accounting state

## Transactions

-   Add income
-   Add expenses
-   USDT operations
-   Shift closing

## Checks

-   Manual creation
-   OCR-ready architecture
-   Status management
-   Reference editing
-   Team filtering

## Accounting

-   Start of day
-   End of day
-   Weekly snapshots
-   Daily snapshots
-   Excel export

## Payment Details

-   IBAN
-   BIC
-   Recipient
-   Address
-   Bank
-   Multiple payment profiles

------------------------------------------------------------------------

# ⚙ Tech Stack

  Component    Technology
  ------------ ------------------
  Framework    FastAPI
  ORM          SQLAlchemy Async
  Validation   Pydantic v2
  Database     SQLite
  Migrations   Alembic
  Telegram     Aiogram
  Docs         Swagger/OpenAPI

------------------------------------------------------------------------

# 📂 Project Structure

``` text
database/
repository/
routes/
schemas/
services/
utils/
main.py
```

------------------------------------------------------------------------

# 📖 API Modules

-   Users
-   Workers
-   Groups
-   Transactions
-   Currencies
-   Checks
-   Accounts
-   Shifts
-   Payment Details

------------------------------------------------------------------------

# 📈 Workflow

``` text
User
 ↓
Telegram Bot
 ↓
FastAPI
 ↓
Business Logic
 ↓
Repositories
 ↓
Database
```

------------------------------------------------------------------------

# 🚀 Installation

``` bash
git clone https://github.com/MarkpentX/AccountingTgBotAPI.git

cd AccountingTgBotAPI

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

Run:

``` bash
uvicorn main:app --reload
```

Swagger:

    http://127.0.0.1:8000/docs

------------------------------------------------------------------------

# 🧪 Main API Capabilities

✅ User API

✅ Worker API

✅ Group API

✅ Currency API

✅ Transaction API

✅ Check API

✅ Payment Details API

✅ Accounting API

✅ Shift API

------------------------------------------------------------------------

# 🔐 Design Principles

-   Layered Architecture
-   Repository Pattern
-   Service Layer
-   Dependency Injection
-   Async Database
-   Type-safe Validation
-   Versioned API

------------------------------------------------------------------------

# 🛣 Roadmap

-   Docker
-   PostgreSQL
-   Redis
-   JWT Authentication
-   Webhooks
-   Monitoring
-   CI/CD
-   Unit Tests
-   Integration Tests

------------------------------------------------------------------------

# 🤝 Contributing

Contributions are welcome.

1.  Fork
2.  Create feature branch
3.  Commit
4.  Push
5.  Open Pull Request

------------------------------------------------------------------------

Made with ❤️ using FastAPI & SQLAlchemy
