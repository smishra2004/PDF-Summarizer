# 📄 AI File Analyzer with Flask & n8n

A simple web application that allows users to upload files through a Flask frontend, sends the file to an **n8n webhook**, processes it using an AI workflow, and displays the generated summary.

## Features

* 📂 Upload any supported file through a web interface
* 🔗 Sends files directly to an n8n webhook
* 🤖 AI-powered document analysis using an n8n workflow
* 📝 Displays the generated summary in the browser
* ⚠️ Error handling for:

  * Missing files
  * Empty uploads
  * Connection failures
  * Invalid JSON responses
  * Empty AI responses

---

## Project Structure

```
project/
│
├── app.py                 # Flask application
├── templates/
│   └── index.html         # Upload page and summary display
├── static/
│   └── style.css          # Optional styling
├── requirements.txt
└── README.md
```

---

## How It Works

1. User uploads a file.
2. Flask receives the file.
3. Flask forwards the file to an n8n webhook.
4. n8n processes the file using an AI workflow.
5. n8n returns a JSON response containing a summary.
6. Flask displays the summary on the webpage.

```
User
  │
  ▼
Flask Web App
  │
  ▼
n8n Webhook
  │
  ▼
AI Processing
  │
  ▼
JSON Response
  │
  ▼
Flask UI
```

---

## Requirements

* Python 3.9+
* Flask
* Requests
* n8n running locally
* AI workflow configured in n8n

Install dependencies:

```bash
pip install -r requirements.txt
```

or

```bash
pip install flask requests
```

---

## Running n8n

Start n8n locally:

```bash
n8n start
```

Ensure the webhook is available at:

```
http://localhost:5678/webhook/analyze_file
```

---

## Running the Flask App

```bash
python app.py
```

The application will be available at:

```
http://localhost:5000
```

---

## API Flow

### Upload Endpoint

**POST** `/upload`

The endpoint accepts multipart form-data containing a file.

Example request:

```http
POST /upload
Content-Type: multipart/form-data

file=<uploaded_file>
```

---

### Expected n8n Response

The webhook should return JSON in the following format:

```json
{
    "summary": "This document discusses..."
}
```

---

## Configuration

The webhook URL is configured in `app.py`:

```python
N8N_WEBHOOK_URL = "http://localhost:5678/webhook/analyze_file"
```

Update this URL if your n8n instance is running on another host or if using a production webhook.

---

## Error Handling

The application handles:

* No file uploaded
* Empty filename
* n8n connection timeout
* Invalid JSON response
* Empty response body
* Missing summary field

---

## Technologies Used

* Python
* Flask
* Requests
* n8n
* HTML
* Jinja2 Templates

---

## Future Improvements

* Drag-and-drop file upload
* Multiple file support
* Progress indicator
* Authentication
* Upload size validation
* File type restrictions
* Downloadable summaries
* PDF and DOCX report generation
* Cloud deployment
* AI model selection

---

## Example Workflow

```
Upload File
      │
      ▼
 Flask Server
      │
      ▼
 n8n Webhook
      │
      ▼
 AI Analysis
      │
      ▼
 JSON Summary
      │
      ▼
 Display Result
```

---

## License

This project is open-source and available under the MIT License.

---

## Author

Developed using **Flask**, **n8n**, and **Python** for AI-powered document analysis.
