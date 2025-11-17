<h3><b>Student Performance Predictor</b></h3><br>
A machine learning application built with Gradient Boosting Classifier to predict whether a student will pass or fail based on academic, behavioral, and family-related factors.

---

<h4> 🚀 Overview</h4><br>
This project predicts student academic outcomes using a refined ML pipeline. After experimenting with Logistic Regression, Random Forest, class-weighted models, and SMOTE-based balancing, the final model—  Gradient Boosting Classifier with sample weighting was selected, achieving an accuracy of 91%.<br>

The application is deployed using Streamlit, providing an interactive UI to input student data and receive predictions, risk factors, and recommended interventions.

---


<h4>📊 Dataset Details</h4><br>

* Rows: 649
* Columns: 33 original features
* Target: `passed` (1 = pass, 0 = fail) created from G3 score (>=10)
* Missing Values: None

<h4>Key Features Used</h4><br>
* Academic: G1, G2, studytime, failures, absences
* Behavioral: goout, freetime, health
* Family: famrel, support indicators
* Engineered Feature: home_support (0–4 composite score)
---
<h4>🧠 Model Development</h4><br>

 **1. Logistic Regression — Rejected**<br>
Accuracy was 91%, but precision (58%) and recall (73%) for failing students were worst among all models.
The model missed too many at-risk students, making it unsuitable for early risk detection.  

---

**2. Random Forest — Rejected**<br>
Accuracy reached 93% but the model was slightly biased towards majority classes. 
Even with class weights, accuracy dropped to 92% and the F1 score dropped from 71% to 67%, which wasn't acceptable for identifying at-risk students.

---

**3. SMOTE + Random Forest — Rejected**<br>
SMOTE generated synthetic minority samples, but this caused precision for failing students to drop to 53% and overall accuracy of the model dropped to 89%. The synthetic samples didn't reflect the real patterns well enough.

---

**4. Gradient Boosting Classifier — Final Model**<br>
The model handled imbalance better when combined with sample weights.
Delivered consistent performance with:  
- Accuracy: 91%  
- Fail Recall: 80%  
- Pass Recall: 92%  
Gradient Boosting offered the best balance between accuracy, recall, and generalization, making it the most reliable model for predicting at‑risk students.<br>

---

<h4>🔍 Feature Importance (Top Contributors)</h4><br>

1. Grade Period 2 (G2)
2. Grade Period 1 (G1)
3. Past Failures
4. Absences
5. Family Relations
6. Free Time
7. Going Out
8. Health
9. Parental Education (Medu, Fedu)
10. Home Support

---

<h4>🖥️ Application (Streamlit)</h4><br>

The Streamlit app lets users:

* Input academic, behavioral, and support-related data
* Get pass/fail prediction + probability
* See attendance rate, grade averages, home support level
* Receive risk factor analysis
* Get recommended interventions

---
<h4>⚙️ How to Run</h4><br>

```bash
pip install -r requirements.txt
streamlit run app.py
```

