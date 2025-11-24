import joblib, os
from feature_extraction import extract_features

MODEL_PATH = os.path.join('models','phishing_model.pkl')

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("Model not found. Please run src/train_model.py first.")

model = joblib.load(MODEL_PATH)

def predict_url(url):
    features = extract_features(url)
    pred = model.predict(features)[0]
    prob = model.predict_proba(features).max()
    return int(pred), float(prob)
    
if __name__ == "__main__":
    url = input("Enter URL to check: ").strip()
    p, prob = predict_url(url)
    print("Prediction:", "Phishing" if p==1 else "Legitimate", "| Confidence:", round(prob,3))
