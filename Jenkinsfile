pipeline {
  agent any

  environment {
    IMAGE = "flaskapp:${env.BRANCH_NAME}-${env.BUILD_NUMBER}"
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
        echo "Rama: ${env.BRANCH_NAME} | Build: ${env.BUILD_NUMBER}"
      }
    }

    stage('Build') {
      steps { sh 'docker build -t $IMAGE .' }
    }

    stage('Test') {
      steps { sh 'docker run --rm $IMAGE pytest -q' }
    }

    stage('Deploy DESARROLLO') {
      when { branch 'develop' }
      steps {
        sh 'docker rm -f app-dev || true'
        sh 'docker run -d --name app-dev -p 8081:5000 -e APP_ENV=DESARROLLO -e APP_BUILD=$BUILD_NUMBER $IMAGE'
      }
    }

    stage('Deploy QA') {
      when { branch 'qa' }
      steps {
        sh 'docker rm -f app-qa || true'
        sh 'docker run -d --name app-qa -p 8082:5000 -e APP_ENV=QA -e APP_BUILD=$BUILD_NUMBER $IMAGE'
      }
    }

    stage('Aprobación PRODUCCIÓN') {
      when { branch 'main' }
      steps {
        input message: '¿Aprobar despliegue a PRODUCCIÓN?', ok: 'Desplegar'
      }
    }

    stage('Deploy PRODUCCIÓN') {
      when { branch 'main' }
      steps {
        sh 'docker rm -f app-prod || true'
        sh 'docker run -d --name app-prod -p 8083:5000 -e APP_ENV=PRODUCCION -e APP_BUILD=$BUILD_NUMBER $IMAGE'
      }
    }
  }

  post {
    success { echo 'Pipeline OK' }
    failure { echo 'Pipeline FALLÓ: no se despliega' }
  }
}
