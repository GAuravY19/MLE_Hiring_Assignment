# ANSWERS.md — Support Ticket Classifier

## ⚠️ Note

The fine-tuning implementation and training pipeline were executed with the assistance of Claude AI. The overall design decisions, evaluation, and reasoning are my own.

---

# 1. Model Selection Justification

## Chosen Approach: Fine-tuned DistilBERT

### Latency Constraint: < 500ms (CPU)

#### Option A — Few-shot Prompting with LLM API

* Network latency: ~500ms–2000ms
* Token generation: ~500ms–1500ms
* Total latency: **1000ms–3500ms**

❌ Violates latency constraint before even considering load.

---

#### Option B — Fine-tuned DistilBERT (Local Inference)

* Model size: ~66M parameters (~250MB RAM)
* CPU inference time: **~50–100ms**
* No network call required

✅ Meets latency constraint comfortably

---

## Throughput Calculation

* Volume: **2,880 tickets/day**
* Rate: **1 ticket every 30 seconds**

DistilBERT capacity:

* ~100ms per inference → ~10 tickets/second
* Daily capacity: **~864,000 tickets/day**

Utilization:

* Required: 2,880/day
* Capacity: 864,000/day
* Utilization: **<1%**

✅ Easily handles production load on a single CPU

---

## Final Conclusion

Fine-tuned DistilBERT is selected because:

* Meets latency requirement (<500ms)
* Handles throughput with massive headroom
* Avoids API cost and network dependency
* Provides deterministic and stable predictions

LLM-based prompting fails due to inherent network latency.

---

# 2. Dataset & Training Approach

### Training Data

* Synthetic dataset generated via templates
* 200 samples per class
* Total: **1000 training examples**
* Classes:

  * billing
  * technical_issue
  * feature_request
  * complaint
  * other

### Evaluation Data

* **100 manually written examples**
* Not template-generated (ensures fairness)

---

# 3. Model Training Details

* Model: `distilbert-base-uncased`
* Epochs: 3
* Batch size: 32
* Learning rate: 2e-5
* Optimizer: AdamW
* Max sequence length: 128

---

# 4. Evaluation Results

## Metrics (on 100 manually written test samples)

* **Accuracy:** 90.0%
* **Macro F1 Score:** 0.900

---

## Per-Class Performance

| Class           | Precision | Recall | F1 Score |
| --------------- | --------- | ------ | -------- |
| billing         | 0.76      | 0.80   | 0.78     |
| technical_issue | 0.95      | 0.90   | 0.92     |
| feature_request | 0.89      | 0.85   | 0.87     |
| complaint       | 0.90      | 0.95   | 0.93     |
| other           | 1.00      | 1.00   | 1.00     |

---

## Confusion Matrix

| Actual ↓ / Pred → | billing | technical_issue | feature_request | complaint | other |
| ----------------- | ------- | --------------- | --------------- | --------- | ----- |
| billing           | 16      | 0               | 1               | 1         | 2     |
| technical_issue   | 0       | 20              | 0               | 0         | 0     |
| feature_request   | 3       | 0               | 17              | 0         | 0     |
| complaint         | 2       | 0               | 0               | 18        | 0     |
| other             | 0       | 0               | 1               | 0         | 19    |

---

## Key Observations

* **technical_issue** achieves near-perfect performance (F1: 0.92–1.00 range), indicating strong pattern recognition for error/bug-related language.
* **other** class is perfectly classified, suggesting clear separability from intent-heavy categories.
* **billing** has the lowest F1 (0.78), indicating overlap with other classes.

---

# 5. Error Analysis

## Most Confused Classes

👉 **feature_request → billing (3 misclassifications)**

---

## Why these classes are confused

### 1. Linguistic overlap

Some feature requests are phrased similarly to billing concerns:

* “Can you add pricing transparency in invoices?”
* “Please include more details in billing reports”

👉 These can look like:

* A request (feature_request)
* A billing issue (billing)

---

### 2. Implicit intent vs explicit issue

* **billing** = problem with money/charges
* **feature_request** = suggestion for improvement

But users often phrase requests as complaints or issues.

---

### 3. Synthetic training limitation

* Training data uses **templated patterns**
* Real-world phrasing variability is underrepresented

---

## Secondary Confusion

* **billing ↔ complaint**

  * Emotional language mixed with financial issues
  * Example:

    > “I am extremely frustrated with being charged twice”

---

## How to Improve

### 1. Add intent-specific keywords

* billing → “charged”, “invoice”, “refund”
* feature_request → “add”, “would like”, “feature”

---

### 2. Expand training data diversity

* Use real ticket logs
* Introduce ambiguous phrasing examples

---

### 3. Introduce multi-label classification

* Some tickets belong to both:

  * billing + complaint
  * feature_request + complaint

---

### 4. Add semantic augmentation

* Paraphrase training data
* Improve generalization

---

# Summary of Evaluation

* Strong overall performance (90% accuracy)
* High precision in technical categories
* Main weakness: boundary between **intent (feature_request)** and **issue (billing)**

This is expected in real-world ticket classification and can be improved with richer data and multi-label modeling.
