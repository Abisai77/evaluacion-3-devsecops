pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo '--- ETAPA 1: CONSTRUCCION (Preparando entorno Python) ---'
                sh 'python3 --version'
                sh 'python3 -m pip install --break-system-packages -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                echo '--- ETAPA 2: PRUEBAS (Ejecutando pruebas unitarias) ---'
                sh 'python3 -c "import vulnerable_xss_flask as app; client = app.app.test_client(); assert client.get(\'/?input=Prueba\').status_code == 200; print(\'PRUEBAS UNITARIAS OK\')"'
            }
        }
        stage('Security Scan - SAST') {
            steps {
                echo '--- ETAPA 3: REVISION DE SEGURIDAD CONTINUA (SonarQube SAST) ---'
                script {
                    def scannerHome = tool 'SonarScanner'
                    withSonarQubeEnv('SonarQube') {
                        sh """
                            ${scannerHome}/bin/sonar-scanner \
                            -Dsonar.projectKey=evaluacion-3-devsecops \
                            -Dsonar.projectName="Evaluacion 3 - vulnerable_xss_flask" \
                            -Dsonar.sources=. \
                            -Dsonar.python.version=3.11
                        """
                    }
                }
            }
        }
        stage('Deploy') {
            steps {
                echo '--- ETAPA 4: DESPLIEGUE (Desplegando aplicacion en puerto 5000) ---'
                sh 'pkill -9 -f "vulnerable_xss_flask.py" || true'
                sh 'JENKINS_NODE_COOKIE=dontKillMe nohup python3 vulnerable_xss_flask.py > app.log 2>&1 &'
                sh 'sleep 3'
                sh 'curl -s "http://127.0.0.1:5000/?input=HolaSecureDev"'
            }
        }
        stage('DAST - OWASP ZAP') {
            steps {
                echo '--- ETAPA 5: PRUEBAS AUTOMATIZADAS DE SEGURIDAD (OWASP ZAP) ---'
                sh 'mkdir -p "${WORKSPACE}/zap-reports" && chmod -R 777 "${WORKSPACE}/zap-reports"'
                sh '''
                    docker run --rm -u root --network="container:jenkins-322" \
                    --volumes-from jenkins-322 \
                    -w "${WORKSPACE}/zap-reports" \
                    ghcr.io/zaproxy/zaproxy:stable zap-baseline.py \
                    -t "http://127.0.0.1:5000/?input=test" \
                    -r "${WORKSPACE}/zap-reports/zap_report_vulnerable.html" || true
                '''
                sh 'ls -lh "${WORKSPACE}/zap-reports/zap_report_vulnerable.html"'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'zap-reports/*.html', allowEmptyArchive: true
        }
    }
}
