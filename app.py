from flask import Flask, jsonify
import os

app = Flask(__name__)


@app.route("/")
def home():
    version = os.environ.get("APP_VERSION", "1.0.0")
    return f"""
    <html>
      <head><title>DevOps Pipeline App</title></head>
      <body style="font-family: Arial; text-align: center; margin-top: 50px; background-color: #1a1a2e; color: #eaeaea;">
        <h1>Hello DevOps! 😊</h1>
        <p>Version: {version}</p>
        <p>This app was deployed automatically via CI/CD pipeline.</p>
        <p>Running on AWS ECS Fargate.</p>
      </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)