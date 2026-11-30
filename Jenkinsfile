pipeline {
    agent any

    options {
        timeout(time: 10, unit: 'MINUTES')
    }

    stages {
        stage('Install') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Lint') {
            steps {
                sh '''
                    .venv/bin/ruff check .
                    .venv/bin/ruff format --check .
                '''
            }
        }

        stage('Unit tests') {
            steps {
                sh '.venv/bin/python -m pytest -m unit -q'
            }
        }
    }
}
