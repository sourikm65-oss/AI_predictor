import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

# ✅ Sample training data
data = {
    'product': [
        'mango', 'apple', 'banana', 'grapes', 'orange',
        'carrot', 'potato', 'tomato', 'onion', 'spinach',
        'mobile', 'iphone 14', 'laptop', 'earphones', 'television',
        'shirt', 'jeans', 'shoes', 'watch', 'handbag',
        'rice', 'wheat', 'oil', 'salt', 'soap'
    ],
    'category': [
        'Fruits', 'Fruits', 'Fruits', 'Fruits', 'Fruits',
        'Vegetables', 'Vegetables', 'Vegetables', 'Vegetables', 'Vegetables',
        'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics',
        'Accessories', 'Accessories', 'Accessories', 'Accessories', 'Accessories',
        'Groceries', 'Groceries', 'Groceries', 'Groceries', 'Groceries'
    ]
}

df = pd.DataFrame(data)

# ✅ Vectorize the product names
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(df['product'])
y = df['category']

# ✅ Train model
model = MultinomialNB()
model.fit(X, y)

# ✅ Save model and vectorizer
with open('product_model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('vectorizer.pkl', 'wb') as f:
    pickle.dump(vectorizer, f)

print("✅ Model trained and saved successfully!")