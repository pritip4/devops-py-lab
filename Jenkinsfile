// Works with the Jenkins container from the earlier lab (Docker socket mounted).
// Tests run inside the image's "test" stage, so no volume mounts are needed.
pipeline {
  agent any
  options { timeout(time: 10, unit: 'MINUTES') }
  environment {
    COMPOSE_PROJECT_NAME = 'pylab-jenkins'
    APP_PORT = '8091'
  }
  stages {
    stage('Test') {
      steps {
        sh 'docker build --target test -t pyapp:test app'
        sh 'docker run --rm pyapp:test'
      }
    }
    stage('Build') {
      steps { sh 'docker build -t pyapp:${BUILD_NUMBER} app' }
    }
    stage('Run and wait for healthy') {
      steps { sh 'docker compose up -d --build --wait app' }
    }
    stage('Smoke test') {
      steps {
        sh 'docker compose exec -T app python -c "import urllib.request as u; print(u.urlopen(\'http://localhost:8080/version\').read().decode())"'
      }
    }
  }
  post {
    always {
      sh 'docker compose logs app || true'
      sh 'docker compose down'
    }
  }
}
