import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    return """
    <!doctype html>
    <html lang="en">
      <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>CI/CD Demo</title>
        <style>
          body {
            margin: 0;
            min-height: 100vh;
            display: grid;
            place-items: center;
            font-family: Arial, sans-serif;
            background: #f4f7fb;
            color: #1f2937;
          }

          main {
            max-width: 680px;
            padding: 40px;
            text-align: center;
          }

          h1 {
            margin: 0 0 12px;
            font-size: 42px;
          }

          p {
            margin: 0 0 24px;
            font-size: 18px;
            line-height: 1.6;
          }

          a {
            color: #2563eb;
            font-weight: 700;
          }
        </style>
      </head>
      <body>
        <main>
          <h1>CI/CD Demo is running</h1>
          <p>The Flask application started successfully. Use <a href="/health">/health</a> to check service status.</p>
        </main>
      </body>
    </html>
    """


@app.route("/health")
def health():
    return {"app": "ci-cd-demo", "status": "healthy"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5001"))
    app.run(host="0.0.0.0", port=port)
