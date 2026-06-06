from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>DevOps Week 4 Project</h1>
    <h2>Linux + Python + Nginx Deployment Successful</h2>
    <p>This app is running behind Nginx reverse proxy.</p>
    """

@app.route("/health")
def health():
    return {
        "status": "running",
        "message": "Application is healthy",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

@app.route("/about")
def about():
    return """
    <h1>About This Project</h1>
    <p>This is a beginner DevOps deployment project using Linux, Flask and Nginx.</p>
    """

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
