
from flask import Flask, render_template_string
import socket
import os

app = Flask(__name__)

VERSION = os.getenv("APP_VERSION", "2.0")

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DevOps Dashboard</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #020617, #172554, #312e81);
            color: white;
            min-height: 100vh;
            padding: 30px;
        }

        .container {
            max-width: 1000px;
            margin: auto;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 0;
            border-bottom: 1px solid #334155;
        }

        nav h2 {
            color: #38bdf8;
        }

        .online {
            background: #14532d;
            color: #4ade80;
            padding: 10px 18px;
            border-radius: 30px;
        }

        .hero {
            text-align: center;
            padding: 65px 10px;
        }

        .hero h1 {
            font-size: clamp(28px, 5vw, 45px);
            color: #38bdf8;
            margin-bottom: 18px;
        }

        .hero p {
            color: #cbd5e1;
            font-size: 18px;
            margin-bottom: 25px;
        }

        .success {
            display: inline-block;
            background: #064e3b;
            color: #6ee7b7;
            padding: 12px 22px;
            border-radius: 30px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
        }

        .card {
            background: rgba(30, 41, 59, 0.85);
            border: 1px solid #334155;
            padding: 30px;
            border-radius: 16px;
            text-align: center;
            transition: 0.3s;
        }

        .card:hover {
            transform: translateY(-7px);
            border-color: #38bdf8;
            box-shadow: 0 0 25px #38bdf833;
        }

        .icon {
            font-size: 40px;
            margin-bottom: 15px;
        }

        .card h2 {
            margin-bottom: 10px;
        }

        .card p {
            color: #94a3b8;
            font-size: 14px;
        }

        .info {
            margin-top: 30px;
            background: #1e293b;
            padding: 25px;
            border-radius: 15px;
            border: 1px solid #334155;
        }

        .info p {
            margin: 12px 0;
            overflow-wrap: anywhere;
        }

        .green {
            color: #4ade80;
        }

        footer {
            text-align: center;
            margin-top: 40px;
            color: #94a3b8;
            padding: 20px;
        }
    </style>
</head>

<body>
<div class="container">

    <nav>
        <h2>☁ DEVOPS PROJECT</h2>
        <span class="online">● Online</span>
    </nav>

    <section class="hero">
        <h1>Welcome to My DevOps Project</h1>
        <p>Build • Deploy • Scale • Automate</p>
        <span class="success">
            ✓ Application Running Successfully
        </span>
    </section>

    <div class="grid">

        <div class="card">
            <div class="icon">🐍</div>
            <h2 style="color:#facc15">Python</h2>
            <p>Flask Backend Application</p>
        </div>

        <div class="card">
            <div class="icon">🔀</div>
            <h2 style="color:#e2e8f0">GitHub</h2>
            <p>Source Code Management</p>
        </div>

        <div class="card">
            <div class="icon">🐳</div>
            <h2 style="color:#38bdf8">Docker</h2>
            <p>Application Containerization</p>
        </div>

        <div class="card">
            <div class="icon">☁️</div>
            <h2 style="color:#fb923c">AWS ECR</h2>
            <p>Container Image Registry</p>
        </div>

        <div class="card">
            <div class="icon">☸️</div>
            <h2 style="color:#818cf8">Kubernetes</h2>
            <p>Container Orchestration</p>
        </div>

        <div class="card">
            <div class="icon">🏗️</div>
            <h2 style="color:#c084fc">Terraform</h2>
            <p>Infrastructure as Code</p>
        </div>

    </div>

    <div class="info">
        <h2>🚀 Application Information</h2>

        <p>Status:
            <strong class="green">Healthy</strong>
        </p>

        <p>Version: {{ version }}</p>

        <p>Hostname: {{ hostname }}</p>

        <p>Framework: Python Flask</p>
    </div>

    <footer>
        Developed by Santosh Mehta | DevOps Engineer
    </footer>

</div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        version=VERSION,
        hostname=socket.gethostname()
    )

@app.route("/health")
def health():
    return {
        "status": "healthy",
        "version": VERSION,
        "hostname": socket.gethostname()
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
