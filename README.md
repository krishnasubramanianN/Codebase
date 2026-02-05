# Flask DevOps App

This repository contains a Python (Flask) web application with a simple HTML/CSS
frontend and a Jenkins pipeline for CI/CD. The app is ready for deployments on
AWS EC2, Azure VM, or local VirtualBox environments.

## Features

- Flask backend with `/` and `/health` endpoints
- Responsive HTML/CSS frontend
- Jenkins pipeline with automated tests
- Hostname display for load-balancing verification

## Project Structure

```
.
├── app.py
├── Jenkinsfile
├── requirements.txt
├── requirements-dev.txt
├── static/
│   └── style.css
├── templates/
│   └── index.html
└── tests/
    └── test_app.py
```

## Local Setup

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
python app.py
```

Visit: `http://localhost:5000`

## Run Tests

```bash
. .venv/bin/activate
pytest -q
```

## Jenkins CI/CD

The `Jenkinsfile` creates a virtual environment, installs dependencies, and runs
pytest. Configure a Jenkins pipeline with this repository and ensure Jenkins has
access to a Python 3 runtime.

## Deployment Notes

### AWS EC2

1. Provision an EC2 instance (Ubuntu recommended).
2. Install Python 3.11+ and git.
3. Clone the repo and install requirements.
4. Run the app with a process manager (systemd or supervisor).
5. Use an Application Load Balancer if you are running multiple instances.

### Azure VM

1. Create a Linux VM and allow inbound traffic on your chosen app port.
2. Install Python 3.11+ and git.
3. Clone the repo and install requirements.
4. Start the app with systemd or a container runtime.
5. Use Azure Load Balancer to distribute traffic across instances.

### Local VM (VirtualBox)

1. Create multiple Ubuntu VMs.
2. Deploy the same app build to each VM.
3. Place a reverse proxy (like Nginx) in front to load balance requests.
4. Verify hostname changes by refreshing the home page.