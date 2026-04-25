#  Smart Diabetes Prediction System (AI/ML Project)

An end-to-end machine learning web application that predicts the likelihood of diabetes based on patient health data. This project demonstrates a complete ML pipeline — from data preprocessing to deployment — with an interactive and user-friendly interface.

---

##  Live Features

*  **Real-time Diabetes Prediction**
*  **Risk Percentage Output (Probability)**
*  **Interactive UI using sliders**
*  **Feature Importance Visualization**
*  **Machine Learning Model (Random Forest)**
* **Instant Predictions via Web App**

---

##  Machine Learning Workflow

1. **Data Collection**

   * Pima Indians Diabetes Dataset

2. **Data Preprocessing**

   * Handled invalid values (replaced zeros with mean)
   * Feature selection and cleaning

3. **Model Training**

   * Algorithm: Random Forest Classifier
   * Train/Test Split: 80/20

4. **Model Evaluation**

   * Accuracy Score used for performance measurement

5. **Deployment**

   * Model saved using Pickle (`model.pkl`)
   * Web application built with Streamlit

---

##  Tech Stack

* **Programming Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn
* **Visualization:** Matplotlib
* **Web Framework:** Streamlit
* **Model Storage:** Pickle

---



---

##  How to Run the Project

###  Clone Repository

```id="k64zwd"
https://github.com/muneebazahir/Smart-Diabetes-Prediction-System-AI-ML-Project-
```

### Install Dependencies

```id="y7h6qe"
pip install pandas numpy scikit-learn streamlit matplotlib
```

###  Train the Model

```id="q0snmh"
python main.py
```

###  Run the Web App

```id="3w1hkg"
streamlit run app.py
```

---

## Application Usage

* Adjust input sliders:

  * Glucose level
  * BMI
  * Age
  * Blood pressure
  * etc.

* Click **Predict**

### Output:

*  Low Risk of Diabetes
*  High Risk of Diabetes
*  Risk Percentage (e.g., 72.45%)
*  Feature Importance Graph

---

##  Contributing

Contributions, issues, and feature requests are welcome!

---

## Contact

**Muneeba Zahir**
📧 muneebazahir20@gmail.com
🔗 https://github.com/muneebazahir

---

## Acknowledgment

* Dataset: Pima Indians Diabetes Dataset
* Libraries: Scikit-learn, Streamlit, Pandas

---

