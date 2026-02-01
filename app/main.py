from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <body style="background-color:black; color:lime; font-family:monospace;">
        <h1>🚀 GKE DevOps Project</h1>
        <h2 style="color:cyan;">GitHub Actions CI/CD</h2>
        <p style="color:yellow;">Deployed on Google Kubernetes Engine</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
