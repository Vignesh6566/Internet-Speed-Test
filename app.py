"""
NetPulse Pro — Flask Server
Only serves the HTML page. All speed measurement happens client-side
against Cloudflare CDN endpoints (like Fast.com uses Netflix CDN).
"""
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
