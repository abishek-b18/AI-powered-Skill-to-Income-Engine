from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

recommend_model = pickle.load(open('models/recommendation_model.pkl','rb'))
income_model = pickle.load(open('models/income_prediction.pkl','rb'))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():

    skill = request.form['skill']
    demand = int(request.form['demand'])

    income = income_model.predict([[demand]])[0]

    recommendation = recommend_model.predict([[demand]])[0]

    return render_template(
        "dashboard.html",
        skill=skill,
        income=round(income),
        recommendation=recommendation
    )


if __name__=="__main__":
    app.run(debug=True)