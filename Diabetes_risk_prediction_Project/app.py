from flask import Flask ,render_template, request
import joblib

app = Flask(__name__)
model = joblib.load('Healthcare_model.lb')

history=[]

gender_map = {0: "Female", 1: "Male"}
smoking_map = {0: "No", 1: "Yes"}
alcohol_map = {0: "High", 1: "Low", 2:"Medium"}
exercise_map = {0: "Active", 1: "Moderate", 2: "Sedentary"}
family_map = {0: "No", 1: "Yes"}
cholesterol_map = {0: "Borderline", 1: "High", 2:"Normal"}
bp_map = {0: "Hypertension", 1: "Normal", 2:"Prehypertension"}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/project',  methods= ['GET','POST'])
def predict():
    if request.method =='POST':
        Age = int(request.form["Age"])
        Gender = int(request.form["Gender"])
        BMI = float(request.form["BMI"])
        Smoking = int(request.form["Smoking"])
        Alcohol_Intake = int(request.form["Alcohol_Intake"])
        Exercise_Level = int(request.form["Exercise_Level"])
        Family_History = int(request.form["Family_History"])
        Cholesterol = int(request.form["Cholesterol"])
        Blood_Pressure = int(request.form["Blood_Pressure"])

        print('output>>>>', Age,Gender,BMI,Smoking,Alcohol_Intake,Exercise_Level,Family_History,Cholesterol,Blood_Pressure)
        
        input_data= [[Age,Gender,BMI,Smoking,Alcohol_Intake,Exercise_Level,Family_History,Cholesterol,Blood_Pressure]]
        
        prediction = model.predict(input_data)[0]
 
        risk_mapping = {1: "Low", 2: "Medium", 0: "High"}
        prediction = risk_mapping.get(prediction, "Unknown")

        history.append({
                "Age": Age,
                "Gender": Gender,
                "BMI": BMI,
                "Blood_Pressure": bp_map.get(Blood_Pressure,Blood_Pressure),
                "Cholesterol": cholesterol_map.get(Cholesterol,Cholesterol),
                "Smoking": smoking_map.get(Smoking,Smoking),
                "Exercise_Level": exercise_map.get(Exercise_Level,Exercise_Level),
                "Alcohol_Intake": alcohol_map.get(Alcohol_Intake,Alcohol_Intake),
                "Family_History": family_map.get(Family_History,Family_History),
                "result": prediction
        })

        print("Prediction from model:", prediction)

        return render_template('/project.html', prediction=prediction)

    return render_template('/project.html')

@app.route('/history')
def show_history():
    return render_template('history.html', history=history)

if __name__ == "__main__":
    app.run(debug=True)
  