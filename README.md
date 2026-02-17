# Product Catalog Service

A backend RESTful API for managing products and categories, built using **FastAPI**, **SQLAlchemy**, and **PostgreSQL**.  
This project follows clean architecture principles with Repository and Unit of Work patterns.

---

## 🚀 Features

- Product CRUD operations
- Category CRUD operations
- Advanced product search (keyword, price range, pagination)
- PostgreSQL database integration
- Repository & Unit of Work design pattern
- Unit testing and Integration testing using pytest
- Auto-generated API documentation using Swagger (OpenAPI)

---

## 🛠 Tech Stack

- **Backend:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Testing:** pytest
- **API Docs:** Swagger / OpenAPI
- **Language:** Python 3.14

---

## 📂 Project Structure

product-catalog-service/
│
├── src/
│ ├── api/ # API routes
│ ├── models/ # SQLAlchemy models
│ ├── repositories/ # Repository layer
│ ├── services/ # Business logic layer
│ ├── database.py # DB connection
│ ├── main.py # FastAPI entry point
│
├── tests/
│ ├── unit/ # Unit tests
│ ├── integration/ # Integration tests
│
├── schema.sql # Database schema
├── requirements.txt
├── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository
```bash
git clone <repository-url>
cd product-catalog-service

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

CREATE DATABASE product_catalog;

psql -U user -d product_catalog -f schema.sql

uvicorn src.main:app --reload

http://127.0.0.1:8000/docs
### Run Tests

## Unit Tests
pytest tests/unit

##Integration Tests
pytest tests/integration

### API Documentation
http://127.0.0.1:8000/docs
