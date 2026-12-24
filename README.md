# DevOps Python Lab

One small Flask service, with a file for every topic in your DevOps roadmap. Each week you
use the files for that topic, break things on purpose, fix them, and explain what happened.

## Quick start (Git Bash or WSL)

```bash
python -m venv .venv
source .venv/Scripts/activate        # Linux or WSL: source .venv/bin/activate
pip install -r app/requirements.txt -r app/requirements-dev.txt
(cd app && pytest -q)                # 6 tests
(cd tools && pytest -q)              # 4 tests
(cd app && python main.py)           # app on http://localhost:8080
python tools/healthcheck.py http://localhost:8080/health --json
```

## Where each roadmap topic lives

| Roadmap week | Topic | Files |
| --- | --- | --- |
| Revision | Python app, tests, health-check tool | `app/`, `tools/` |
| Revision | Docker, Compose | `app/Dockerfile`, `docker-compose.yml` |
| Revision | GitHub Actions, Jenkins | `.github/workflows/ci.yml`, `Jenkinsfile` |
| 1 and 2 | Kubernetes, Helm | `k8s/`, `helm/pyapp/` |
| 3 | Terraform | `terraform/local/` |
| 4 | AWS | `terraform/aws/` |
| 5 | Prometheus, alerts, Argo CD, scanning | `monitoring/`, `argocd/`, the Trivy step in `ci.yml` |
| 6 | Ansible, Python automation | `ansible/`, `tools/healthcheck.py` |

Start with `docs/practice-guide.md`. It has the exercises, the break-and-fix drills and the
interview questions for each week.

## Before you push

- Run `terraform fmt -recursive terraform` and commit the result, or the CI format check fails.
- Check the pinned versions (Trivy action, Docker images) are still current.
- Replace `YOUR-USER` in `argocd/application.yaml`.
- Never commit cloud keys, `.tfvars` files or vault passwords.
