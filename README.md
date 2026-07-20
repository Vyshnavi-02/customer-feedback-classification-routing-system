# 📊 Customer Feedback Classification & Intelligent Routing System

An end-to-end Machine Learning application that automates customer feedback analysis by classifying customer messages into predefined categories and intelligently routing them to the appropriate department. The project integrates ETL processing, NLP-based text classification, database storage, and REST API deployment using FastAPI.

---

## 🚀 Features

- 📥 Process raw customer feedback
- 🧹 ETL pipeline for text preprocessing
- 🔤 NLP-based text vectorization using TF-IDF
- 🤖 Feedback classification using Logistic Regression
- ⚡ Automatic priority assignment
- 📌 Intelligent routing to relevant departments
- 🗄️ SQLite database integration
- 🌐 REST API using FastAPI
- 📄 Interactive API testing with Swagger UI

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Machine Learning
- TF-IDF Vectorization
- Logistic Regression

### NLP
- NLTK

### Framework
- FastAPI

### Database
- SQLite

### Libraries
- Pandas
- NumPy
- Scikit-learn
- Joblib

---

## 🏗️ System Architecture

```text
Customer Feedback
        │
        ▼
ETL Pipeline
(Pandas + NLTK)
        │
        ▼
Processed Data
        │
        ▼
SQLite Database
        │
        ▼
TF-IDF Vectorizer
        │
        ▼
Logistic Regression Model
        │
        ▼
Category Prediction
        │
        ▼
Priority Assignment
        │
        ▼
Department Routing
        │
        ▼
FastAPI REST API
        │
        ▼
Swagger UI
```

---

## 📂 Project Structure

```text
customer-feedback-classification/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── src/
│   ├── api/
│   ├── database/
│   ├── etl/
│   ├── models/
│   └── routing/
│
├── tests/
│
├── config.yaml
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/Vyshnavi-02/customer-feedback-classification.git

cd customer-feedback-classification
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the API

```bash
uvicorn src.api.main:app --reload
```

Open your browser:

```
http://127.0.0.1:8000/docs
```

Swagger UI will open for testing the API.

---

## 💡 Project Highlights

- Built an end-to-end NLP pipeline for customer feedback analysis.
- Implemented TF-IDF feature extraction for text vectorization.
- Trained a Logistic Regression model for feedback classification.
- Automated priority assignment and department routing.
- Integrated SQLite database for storing processed data.
- Developed and deployed REST APIs using FastAPI.
- Tested APIs through Swagger UI.

---

## 🔮 Future Improvements

- BERT-based text classification
- Real-time streaming feedback analysis
- Docker deployment
- Cloud deployment on AWS/Azure
- Interactive analytics dashboard
- Multi-language feedback support

---

## 👩‍💻 Developer

**Vyshnavi S Gujjar**

Machine Learning Engineer | Generative AI | NLP | MLOps

GitHub: https://github.com/Vyshnavi-02

LinkedIn: *(Add your LinkedIn profile here)*

---

## 📄 License

This project is intended for learning and portfolio purposes.