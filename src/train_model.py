import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

# Load dataset (precomputed features)
df = pd.read_csv(os.path.join('data','phishing_dataset_synthetic.csv'))

# select feature columns produced by feature_extraction
feature_cols = ['url_length','num_digits','num_special','has_https','num_subdomains','domain_length','contains_ip']

X = df[feature_cols]
y = df['label']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

preds = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, preds))
print(classification_report(y_test, preds))

joblib.dump(model, os.path.join('models','phishing_model.pkl'))
print("Model saved to models/phishing_model.pkl")
