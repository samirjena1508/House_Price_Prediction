from flask import Flask,render_template,request,jsonify
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")
data = pd.read_csv("house_data.csv")

locations = sorted(data["location"].dropna().unique())

@app.route("/")
def home():
    return render_template("index.html",locations=locations)

@app.route("/predict",methods=["POST"])
def predict():

    area = float(request.form["area"])
    bedrooms = int(request.form["bedrooms"])
    bathrooms = int(request.form["bathrooms"])
    location = request.form["location"]

    X = [[area,bathrooms,bedrooms]]

    prediction = model.predict(X)

    return jsonify({"price":round(prediction[0],2)})

if __name__ == "__main__":
    app.run(debug=True)