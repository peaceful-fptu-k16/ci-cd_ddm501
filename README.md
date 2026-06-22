# ci-cd-demo

Flask demo app for a simple CI/CD and Docker workflow.

GitHub repository: https://github.com/peaceful-fptu-k16/ci-cd_ddm501.git

## Run locally

```powershell
pip install -r requirements.txt
python app.py
```

Open http://localhost:5001 to view the app.

## Health check

```powershell
curl http://localhost:5001/health
```

Expected response:

```json
{"app":"ci-cd-demo","status":"healthy"}
```

## Run tests

```powershell
python -m pytest
```

## Build and run with Docker

```powershell
docker build -t ci-cd-demo:latest .
docker run -d --name python-app -p 5001:5001 ci-cd-demo:latest
curl http://localhost:5001/health
```

Stop the container:

```powershell
docker rm -f python-app
```

## Run with Docker Compose

```powershell
docker compose up --build -d
curl http://localhost:5001/health
docker compose down
```

## Push to GitHub

The remote repository is currently empty. Use these commands after reviewing the files:

```powershell
git init
git branch -M main
git remote add origin https://github.com/peaceful-fptu-k16/ci-cd_ddm501.git
git add .
git commit -m "Complete Flask Docker CI/CD demo"
git push -u origin main
```
