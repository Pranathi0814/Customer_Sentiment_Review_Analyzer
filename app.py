from flask import Flask, render_template, request
from utils.predict import predict_sentiment

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    sentiment = None
    confidence = None
    review = ""

    if request.method == "POST":
        review = request.form.get("review")
        sentiment, confidence = predict_sentiment(review)

    return render_template(
        "index.html",
        review=review,
        sentiment=sentiment,
        confidence=confidence
    )

if __name__ == "__main__":
    app.run(debug=True)
