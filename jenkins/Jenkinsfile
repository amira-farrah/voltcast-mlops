// Jenkinsfile - the same steps as ci.yml, but on our own Jenkins server
pipeline {
    agent any

    options {
        timestamps()                 // shows the time on each line of the log
        disableConcurrentBuilds()    // one build at a time
    }

    stages {
        // 1. install the libraries in a new venv
        stage('Install') {
            steps {
                sh 'python3 -m venv venv'
                sh 'venv/bin/pip install -r requirements.txt -r requirements-dev.txt'
            }
        }

        // 2. train the model, it goes in api/model
        stage('Train') {
            steps {
                sh 'venv/bin/python ci/entrainer_ci.py'
            }
        }

        // 3. the same 5 tests as in GitHub Actions
        stage('Tests') {
            steps {
                sh 'venv/bin/python -m pytest tests/test_ci.py -v --junitxml=report.xml'
            }
            post {
                always {
                    junit 'report.xml'    // shows the results in the Tests tab
                }
            }
        }

        // 4. build the image, BUILD_NUMBER is the number of the build
        stage('Docker image') {
            steps {
                sh 'docker build -f docker/Dockerfile -t voltcast-api:$BUILD_NUMBER .'
            }
        }

        // 5. publish it, only from develop
        stage('Publish to GHCR') {
            when { branch 'develop' }
            steps {
                // the token is saved in Jenkins, never in this file
                withCredentials([usernamePassword(credentialsId: 'github-pat', usernameVariable: 'GH_USER', passwordVariable: 'GH_TOKEN')]) {
                    sh '''
                        echo "$GH_TOKEN" | docker login ghcr.io -u "$GH_USER" --password-stdin
                        IMAGE=ghcr.io/$(echo "$GH_USER" | tr A-Z a-z)/voltcast-api:jenkins-$BUILD_NUMBER
                        docker tag voltcast-api:$BUILD_NUMBER $IMAGE
                        docker push $IMAGE
                    '''
                }
            }
            post {
                always {
                    sh 'docker logout ghcr.io'
                }
            }
        }
    }

    post {
        success { echo 'Pipeline OK' }
        failure { echo 'Pipeline failed, look at the log of the red stage' }
    }
}