pipeline {
  agent any
  options { timestamps() }

  environment {
    PYTHONUNBUFFERED = '1'
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Set up Python') {
      steps {
        sh 'python --version'
        sh 'python -m venv .venv'
        sh '. .venv/bin/activate && python -m pip install --upgrade pip'
        sh '. .venv/bin/activate && python -m pip install -r requirements.txt -r requirements-dev.txt'
      }
    }

    stage('Tests') {
      steps {
        sh '. .venv/bin/activate && pytest -q --junitxml=pytest-report.xml'
      }
    }
  }

  post {
    always {
      junit 'pytest-report.xml'
    }
  }
}
