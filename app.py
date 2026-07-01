from flask import Flask, render_template, request
import joblib

# Load model and vectorizer

model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Create flask app

app = Flask(__name__)

# Home page

@app.route("/")
def home():
    return render_template("index.html")

# prediction route

@app.route("/predict", methods = ["POST"])
def predict():

    #Get user text
    news = request.form["news"]

    # convert into vector
    news_vector = vectorizer.transform([news])

    #predict
    prediction = model.predict(news_vector)

    #Result
    if prediction[0] == 0:
        result = "Fake News"
    else:
        result = "Real News"

    return render_template(
        "index.html",
        prediction_text = result
    )

# Run app
if __name__ == "__main__":
    app.run(debug = True, port= 7000)