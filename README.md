# MLE Hiring Assignment

This repository contains solutions for multiple tasks involving RAG systems, LLM pipelines, and classification models.

---

## 📁 Repository Structure

```
MLE_Hiring_Assignment/
│
├── task_1_4/        # Answers for Task 1 and Task 4
├── task_2/          # RAG application + DESIGN.md
├── task_3/          # Classifier code + ANSWERS.md
├── requirements.txt
└── README.md
```

---

## 📌 Task-wise Breakdown

### ✅ Task 1 & Task 4

* Located in: `task_1_4/`
* Contains written answers and explanations

---

### ✅ Task 2 — RAG Application

* Located in: `task_2/`
* Includes:

  * Code for PDF-based QA system
  * `DESIGN.md` (architecture and scaling decisions)

---

### ✅ Task 3 — Ticket Classifier

* Located in: `task_3/`
* Includes:

  * Fine-tuned DistilBERT model code
  * `ANSWERS.md` (model justification, evaluation, analysis)

---

## 🚀 Running the RAG Application (Task 2)

Follow the steps below to run the RAG-based question-answering system:

---

### 1. Clone the Repository

```bash
git clone <your-repo-link>
```

---

### 2. Navigate to Project Directory

```bash
cd MLE_Hiring_Assignment
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Navigate to Task 2

```bash
cd task_2
```

---

### 5. Setup Environment Variables

Create a `.env` file inside the `task_2` directory.

Add your Google Gemini API key:

```env
Google_API_2 = "YOUR_API_KEY"
```

---

### 6. Get API Key

* Go to Google AI Studio
* Generate your Gemini API key
* Paste it into the `.env` file

---

### 7. Run the Application

```bash
python main.py
```

---

## 🧠 Features

* Multi-PDF ingestion and semantic search
* Citation-aware responses
* Structured prompt engineering
* Fine-tuned DistilBERT classifier (Task 3)
* End-to-end RAG pipeline

---

## ⚙️ Requirements

* Python 3.9+
* pip

Install all dependencies via:

```bash
pip install -r requirements.txt
```

---

## 📌 Notes

* Ensure your `.env` file is correctly configured before running the RAG system
* The vector store will be created dynamically during execution
* PDFs should be placed in the `pdfs/` folder inside `task_2`

---

## 🔚 Summary

This project demonstrates:

* End-to-end RAG system design
* Practical LLM integration
* Efficient model selection under constraints
* Scalable architecture considerations

---
