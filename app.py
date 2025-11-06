from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

# --- Category dictionary ---
category_dict = {
    # Fruits
    "Apple": "Fruits", "Banana": "Fruits", "Mango": "Fruits",
    "Orange": "Fruits", "Strawberry": "Fruits", "Grapes": "Fruits",
    "Pineapple": "Fruits", "Watermelon": "Fruits", "Papaya": "Fruits", "Kiwi": "Fruits",
    # Electronics
    "Phone": "Electronics", "Laptop": "Electronics", "Headphones": "Electronics",
    "Tablet": "Electronics", "Camera": "Electronics", "Smartwatch": "Electronics",
    "Monitor": "Electronics", "Keyboard": "Electronics", "Mouse": "Electronics", "Printer": "Electronics",
    # Groceries
    "Rice": "Groceries", "Wheat": "Groceries", "Oil": "Groceries", "Sugar": "Groceries",
    "Salt": "Groceries", "Milk": "Groceries", "Bread": "Groceries", "Eggs": "Groceries",
    "Flour": "Groceries", "Butter": "Groceries",
    # Accessories
    "Bag": "Accessories", "Watch": "Accessories", "Sunglasses": "Accessories",
    "Belt": "Accessories", "Hat": "Accessories", "Wallet": "Accessories",
    "Scarf": "Accessories", "Necklace": "Accessories", "Bracelet": "Accessories", "Earrings": "Accessories"
}

# --- AI detection function ---
def ai_detect(product_name):
    product_name = product_name.strip().title() # Normalize input
    prediction = category_dict.get(product_name, "Unknown")
    confidence = 90 if prediction != "Unknown" else 50
    reasons = [f"Product matched category: {prediction}"] if prediction != "Unknown" else ["Product not recognized"]
    return {"prediction": prediction, "confidence": confidence, "reasons": reasons}

# --- Serve index.html ---
@app.route("/")
def home():
    return render_template("index.html")

# --- Detect route ---
@app.route("/detect", methods=["POST"])
def detect():
    text = request.form.get("text")
    result = ai_detect(text)
    return jsonify(result)

# --- Feedback route ---
@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json()
    user_feedback = data.get("feedback")
    prediction = data.get("prediction")
    
    conn = sqlite3.connect("feedback.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS feedback
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  prediction TEXT, user_feedback TEXT)''')
    c.execute("INSERT INTO feedback (prediction, user_feedback) VALUES (?, ?)", 
              (prediction, user_feedback))
    conn.commit()
    conn.close()
    
    return jsonify({"status": "Feedback recorded"})

# --- Custom 404 page ---
@app.errorhandler(404)
def page_not_found(e):
    return "<h2>404 Error: Page not found</h2><p>Go to <a href='/'>home</a></p>", 404

# --- Run Flask on port 8000 ---
if __name__ == "__main__":
    print("Flask app is running on port 8000")
    app.run(debug=True, port=8000)