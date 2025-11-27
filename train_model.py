# train_model.py
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
import joblib

# Load MNIST-like digits dataset (8x8 version from sklearn)
digits = load_digits()
X, y = digits.data, digits.target

# Train a simple classifier
model = LogisticRegression(max_iter=10000)
model.fit(X, y)

# Save the model
joblib.dump(model, "app/model.pkl")
print("✅ Model saved to app/model.pkl")
