# 🩺 Diabetes Prediction Project

This project is a **Flask-based web application** that predicts whether a person is likely to have diabetes based on their health details.  
The model is trained on healthcare data and provides quick predictions with an easy-to-use interface.  

---

## 🚀 Features
- Simple and user-friendly web interface 🌐  
- Machine Learning model for diabetes prediction 🤖  
- Form input for health parameters like **Smoking, Gender, BMI, Age,Alcohol_Intake etc.**  
- Prediction result displayed as **Low / Medium / High**  
- History page to track previous predictions 📊  

---

## 🛠️ Tech Stack
- **Frontend**: HTML, CSS (with embedded styling)  
- **Backend**: Flask (Python)  
- **ML Model**: Scikit-learn, Joblib  
- **Dataset**: PIMA Indians Diabetes Dataset  

---

## 📂 Project Structure

```bash
Diabetes-Prediction/
│── app.py                 # Flask backend
│── Healthcare_model.lb    # Trained ML model (joblib file)
│── templates/
│   ├── index.html         # Home page with form
│   ├── project.html       # Prediction result page
│   └── history.html       # History of predictions
│── README.md              # Project documentation
```

---

## ⚙️ Installation & Usage

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/Diabetes-Prediction.git
   cd Diabetes-Prediction


2.Install dependencies:
```bash
pip install -r requirements.txt
```

3.Run the Flask app:
```bash
python app.py
```

4.Open your browser and go to:
```bash
http://127.0.0.1:5000/
```

---

🧪 Example Inputs

- **Age**: 21  
- **Gender**: Male  
- **BMI**: 26.0  
- **Smoking**: No  
- **Alcohol Intake**: High  
- **Exercise Level**: Moderate  
- **Family History**: No  
- **Cholesterol**: Normal  
- **Blood Pressure**: Hypertension  


👉 Output: "Low"

---

📊 Output Screenshots

- 🏠 Home Page

- 📋 Result Page

- 📜 Prediction History

---

🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

📜 License

This project is licensed under the MIT License.
