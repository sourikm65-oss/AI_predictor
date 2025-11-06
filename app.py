from flask import Flask, render_template, request
import pickle
import re

app = Flask(__name__)

# Load model and vectorizer
model = pickle.load(open("product_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text.strip()

@app.route("/", methods=["GET", "POST"])
def home():
    category = ""
    if request.method == "POST":
        product_name = request.form["product_name"]
        clean_name = clean_text(product_name)
        vec = vectorizer.transform([clean_name])
        prediction = model.predict(vec)[0]
        category = prediction if prediction else "Miscellaneous"
    return render_template("index.html", category=category)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8000))  # default 8000 rakha gaya
    app.run(host="0.0.0.0", port=port, debug=True)
