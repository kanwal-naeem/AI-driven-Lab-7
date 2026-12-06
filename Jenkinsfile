
pipeline {
    agent any

    options {
        timestamps()
    }

    stages {
        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Prepare Reports') {
            steps {
                sh '''
                    git fetch origin +refs/heads/develop:refs/remotes/origin/develop

                    CHANGED_FILES=$(git diff --name-only origin/develop...HEAD || true)

                    if [ -z "$CHANGED_FILES" ]; then
                        CHANGED_FILES=$(git diff --name-only HEAD~1 HEAD || true)
                    fi

                    if [ -n "$CHANGED_FILES" ]; then
                        .venv/bin/python ml/select_tests.py $CHANGED_FILES > selected-tests.txt
                    else
                        echo "python -m pytest" > selected-tests.txt
                    fi

                    echo "Selected tests:"
                    cat selected-tests.txt

                    DIFF_STATS=$(git diff --numstat origin/develop...HEAD)

                    FILES=$(echo "$DIFF_STATS" | awk 'NF {count++} END {print count+0}')
                    LINES=$(echo "$DIFF_STATS" | awk '{added+=$1; deleted+=$2} END {print added+deleted}')

                    DEPS=$(git diff --name-only origin/develop...HEAD | grep -Ec '(^|/)(requirements.*\\.txt|pyproject\\.toml|Pipfile|poetry\\.lock)$' || true)

                    COMMITS=$(git rev-list --count origin/develop..HEAD)

                    .venv/bin/python ml/predict_risk.py \
                        --files "$FILES" \
                        --lines "$LINES" \
                        --deps "$DEPS" \
                        --duration 0 \
                        --author "$COMMITS" > risk_comment.md

                    echo "No quarantined tests recorded." > quarantine.txt
                '''
            }
        }

        stage('Checks') {
            parallel {
                stage('Lint') {
                    steps {
                        sh '''
                            .venv/bin/python -m flake8 app tests ml perf
                        '''
                    }
                }

                stage('Run Tests') {
                    steps {
                        script {
                            def testCommand = readFile('selected-tests.txt')
                                .trim()
                                .replaceFirst(/^python /, '.venv/bin/python ')

                            sh testCommand
                        }
                    }
                }

                stage('Security Audit') {
                    steps {
                        sh '''
                            .venv/bin/python -m pip_audit -r requirements.txt
                        '''
                    }
                }
            }
        }

        stage('Performance Gate') {
            when {
                expression {
                    return env.CHANGE_ID != null &&
                           env.CHANGE_ID.trim() != ''
                }
            }

            steps {
                sh '''
                    git fetch origin \
                        "+refs/heads/$CHANGE_TARGET:refs/remotes/origin/$CHANGE_TARGET"

                    rm -rf baseline
                    mkdir baseline

                    git archive "origin/$CHANGE_TARGET" | tar -x -C baseline

                    .venv/bin/python baseline/perf/measure.py \
                        --output perf/baseline-jenkins.json

                    .venv/bin/python perf/measure.py \
                        --output perf/current-jenkins.json

                    .venv/bin/python perf/perf_gate.py \
                        perf/current-jenkins.json \
                        perf/baseline-jenkins.json
                '''
            }
        }
    }

    post {
        always {
            sh '''
                [ -f quarantine.txt ] || \
                    echo "No quarantined tests recorded." > quarantine.txt

                [ -f risk_comment.md ] || \
                    echo "Risk report unavailable." > risk_comment.md
            '''

            archiveArtifacts artifacts: 'quarantine.txt,risk_comment.md',
                             allowEmptyArchive: true
        }

        failure {
            echo 'BUILD FAILED: ML RISK REPORT'
            sh 'cat risk_comment.md || true'

            echo 'QUARANTINE LIST'
            sh 'cat quarantine.txt || true'
        }
    }
}
