# Multi-Stage Pipeline Sample App

Containerized Python Flask application for Demo 020-360 (End-to-End Multi-Stage Pipeline).

## Structure

```
app.py                       - Flask app (/, /health, /api/status)
Dockerfile                   - Python 3.12 slim container
buildspec.yml                - Main build: tests, docker build, artifact generation
buildspec-smoke-tests.yml    - Smoke tests against deployed endpoint
buildspec-integration-tests.yml - Integration tests with secrets
appspec-template.yaml        - ECS Blue/Green AppSpec (<TASK_DEFINITION> placeholder)
taskdef-template.json        - ECS task definition (<IMAGE1_NAME> placeholder)
tests/unit/                  - Unit tests (run during build)
tests/smoke/                 - Smoke tests (run post-deploy)
tests/integration/           - Integration tests
```

## Local Development

```bash
pip install -r requirements.txt
python app.py                # Starts on port 8080
pytest tests/unit/ -v        # Run unit tests
```
