pipeline {
    agent any

    tools {
        allure 'Allure'
    }
    
    stages {
        stage('Check Python') {
            steps {
                bat '''
                     echo %PYTHON_HOME%
                    where python
                    python --version
                    python -m pip --version
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Install Playwright Browser') {
            steps {
                bat 'python -m playwright install chromium'
            }
        }

        stage('Run UI Tests') {
            steps {
                bat '''
                    python -m pytest -v --browser chromium --alluredir=allure-results --html=report.html --self-contained-html
                '''
            }
        }
    }

    post {
        always {
           allure([
                includeProperties: false,
                jdk: '',
                results: [[path: 'allure-results']]
            ])
        }
    }
}
