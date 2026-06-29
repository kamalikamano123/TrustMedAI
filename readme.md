# 🩺 TrustMedAI

> **An AI-powered Disease Prediction System with Explainable AI, Counterfactual Analysis, JWT Authentication, and Prediction History.**

---

## 📌 Overview

TrustMedAI is an end-to-end AI healthcare application that predicts diseases from patient symptoms using a fine-tuned **BioBERT** model. Unlike traditional disease prediction systems, TrustMedAI also explains **why** a prediction was made by generating **counterfactual analyses**, robustness evaluations, and AI-generated summaries.

The project includes a secure **FastAPI backend**, **JWT authentication**, **MySQL database integration**, and stores each user's prediction history for future reference.

---

# ✨ Features

### 🤖 AI Disease Prediction

* Fine-tuned BioBERT model for disease classification
* Predicts diseases from natural language symptom descriptions
* Returns prediction confidence scores

### 🧠 Explainable AI (XAI)

* Counterfactual generation
* Robustness analysis
* AI-generated explanation of prediction stability

### 🔐 Authentication

* User Registration
* User Login
* JWT Authentication
* Password Hashing (bcrypt)
* Protected API Routes

### 📊 Prediction History

* Saves every prediction
* User-specific history
* View complete previous analyses

### 💾 Database

* SQLAlchemy ORM
* MySQL Database
* Secure relational schema
* JSON storage for AI analysis

---

# 🏗️ Project Architecture

```
User
   │
   ▼
React Frontend (Coming Soon)
   │
   ▼
FastAPI Backend
   │
   ├── Authentication
   ├── Prediction API
   ├── History API
   └── Explainable AI
   │
   ▼
BioBERT Model
   │
   ▼
MySQL Database
```

---

# 🛠️ Tech Stack

## Backend

* FastAPI
* Python
* SQLAlchemy
* MySQL
* Passlib (bcrypt)
* JWT Authentication
* Pydantic

## AI / Machine Learning

* BioBERT
* Transformers
* PyTorch
* Pandas
* NumPy
* Scikit-learn

## Explainable AI

* Counterfactual Analysis
* Robustness Evaluation
* AI Summary Generation

---

# 📂 Project Structure

```
TrustMedAI
│
├── backend/
│   ├── app/
│   │   ├── ai/
│   │   ├── auth/
│   │   ├── database/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── init_db.py
│   └── requirements.txt
│
├── data/
│
├── models/
│
├── notebooks/
│
├── counterfactuals/
│
└── README.md
```

---

# 🚀 API Endpoints

## Authentication

| Method | Endpoint         | Description                |
| ------ | ---------------- | -------------------------- |
| POST   | `/auth/register` | Register a new user        |
| POST   | `/auth/login`    | Login and receive JWT      |
| GET    | `/auth/me`       | Get current logged-in user |

---

## Prediction

| Method | Endpoint   | Description                                         |
| ------ | ---------- | --------------------------------------------------- |
| POST   | `/predict` | Predict disease and generate explainable AI results |

---

## History

| Method | Endpoint        | Description                    |
| ------ | --------------- | ------------------------------ |
| GET    | `/history`      | Retrieve prediction history    |
| GET    | `/history/{id}` | Retrieve a specific prediction |

---

# 🔒 Security Features

* JWT Authentication
* Password Hashing using bcrypt
* Protected Endpoints
* User-specific Prediction History
* Secure Database Access

---

# 📈 Future Enhancements

* React Frontend
* Azure SQL Deployment
* Docker Support
* CI/CD Pipeline
* Admin Dashboard
* Medical Report Export
* Cloud Deployment (Azure & Render)

---



# ⭐ If you found this project useful, consider giving it a star!
