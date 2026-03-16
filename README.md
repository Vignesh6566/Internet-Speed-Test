# Internet Speed Test

A sleek, simple, Python-based web app that measures Ping, Download Speed, and Upload Speed via Server-side tests. It provides a visual, clean frontend built with modern design principles.

## Features
- **Modern UI**: Uses CSS grid, flexbox, glassmorphism, and smooth animations.
- **Accurate Backend Tests**: Powered by `requests` reaching out to real testing endpoints (Cloudflare for Ping, Hetzner for Download, Httpbin for Upload).
- **Lightweight**: Minimal dependencies, easy to run and extend.

## Project Structure

```
internet_speed_test/
├── static/
│   └── style.css
├── src/
│   └── speed_test.py
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
└── README.md
```

## How to Run Locally

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Setup environment
Navigate to the project root and automatically install requirements.
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the development server
```bash
python app.py
```

### 5. Access the app
Open your browser and navigate to:
`http://127.0.0.1:5000`

Hit **"Start Test"** and the metrics will populate within 5-10 seconds!
