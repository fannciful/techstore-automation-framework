// Потрібні плагіни Jenkins: Docker Pipeline, Allure Jenkins Plugin
pipeline {
    agent any

    environment {
        IMAGE_NAME = "techstore-autotests:${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker image') {
            steps {
                sh 'docker build -t $IMAGE_NAME .'
            }
        }

        stage('Run tests') {
            steps {
                sh '''
                    mkdir -p reports
                    docker run --rm --shm-size=2g \
                        -v "$WORKSPACE/reports:/app/reports" \
                        $IMAGE_NAME pytest
                '''
            }
        }
    }

    post {
        always {
            allure includeProperties: false,
                   jdk: '',
                   results: [[path: 'reports/allure-results']]
            sh 'docker rmi $IMAGE_NAME || true'
        }
    }
}
