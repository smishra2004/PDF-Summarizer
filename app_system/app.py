import requests
from flask import Flask, render_template, request

app = Flask(__name__)

# n8n webhook (test mode)
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/analyze_file"

@app.route('/')
def index():
    return render_template('index.html', summary=None, filename=None)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "❌ No file provided", 400

    file = request.files['file']

    if file.filename == '':
        return "❌ Empty filename", 400

    files_payload = {
        'data': (file.filename, file.stream, file.content_type)
    }

    try:
        print(f"🚀 Sending file to n8n: {file.filename}")
        response = requests.post(N8N_WEBHOOK_URL, files=files_payload, timeout=300)
        print("Response status:", response.status_code)
        print("Response text:", response.text)

        if response.status_code != 200:
            return f"❌ n8n error: {response.text}", 500

        # ✅ Safe JSON decoding
        if not response.text.strip():
            return "❌ n8n returned empty response body", 500

        try:
            data = response.json()
        except ValueError as ve:
            return f"❌ Failed to parse JSON from n8n: {ve}\nResponse text: {response.text}", 500

        summary = data.get("summary")
        if not summary or not summary.strip():
            summary = "⚠️ No summary was generated."

        return render_template(
            "index.html",
            summary=summary,
            filename=file.filename
        )

    except requests.exceptions.RequestException as e:
        return f"❌ Connection error: {str(e)}", 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
