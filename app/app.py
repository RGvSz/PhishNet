from flask import Flask, render_template, request
import os
import sys

# Add project root to Python path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(BASE_DIR, "src")
sys.path.append(SRC_DIR)

from predict import predict_url   # importing from src/predict.py

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    confidence = None
    url = ""

    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        if url:
            try:
                p, conf = predict_url(url)
                result = "Phishing" if p == 1 else "Legitimate"
                confidence = round(conf, 3)
            except Exception as e:
                result = f"Error: {e}"

    return render_template('index.html', result=result, confidence=confidence, url=url)

if __name__ == '__main__':
    app.run(debug=True)
