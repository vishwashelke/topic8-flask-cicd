import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    env = os.environ.get("APP_ENV", "development")
    return f"Hello from Topic 8 Docker Container! (env: {env})\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
