# Practice guide

Each section lists what to do, then break-and-fix drills. A drill means: break something on
purpose, read the symptom, find the cause with the right command, fix it, and say in one
sentence what you learned. That is what interviewers ask about.

## Revision: container, CI and Jenkins (an evening)

1. `docker build -t pyapp:1.0 app`, then `docker run -d -p 8080:8080 pyapp:1.0`.
2. `docker build --target test -t pyapp:test app && docker run --rm pyapp:test` runs the tests inside the image.
3. `docker compose up -d --build --wait app`, then `curl localhost:8080/version`.
4. Push to GitHub and read the three jobs in `ci.yml`: `test`, `image`, `terraform`.
5. Point your Jenkins at the repo and run the `Jenkinsfile`.

Drills
- Change `requirements.txt`, rebuild, and watch which layers rerun. Then change only `main.py`.
- Make a test fail and find the report in the Actions artifacts.
- Break the `Dockerfile` `HEALTHCHECK` path and watch `docker ps` show `unhealthy`.

## Weeks 1 and 2: Kubernetes and Helm

Setup: `minikube start`, then `docker build -t pyapp:1.0 app` and `minikube image load pyapp:1.0`.

1. `kubectl apply -f k8s/app.yaml`, then `kubectl get pods`, `kubectl port-forward svc/pyapp 8080:80`.
2. Change `APP_VERSION` in the ConfigMap, then restart: `kubectl rollout restart deploy/pyapp`. Call `/version`.
3. Build `pyapp:1.1`, load it, set the new image, watch `kubectl rollout status deploy/pyapp`, then `kubectl rollout undo deploy/pyapp`.
4. `kubectl apply -f k8s/ingress.yaml` after enabling the ingress addon.
5. `kubectl apply -f k8s/hpa.yaml`, then create load against `/slow?seconds=1`.
6. `kubectl apply -f k8s/rbac.yaml`, then use `kubectl auth can-i` as the service account.
7. Install the chart: `helm lint helm/pyapp`, `helm install demo helm/pyapp`, then `helm upgrade demo helm/pyapp --set replicaCount=3`, then `helm rollback demo 1`.

Drills (fix each with `describe`, `logs` and `get events`)
- `ImagePullBackOff`: set the image to `pyapp:9.9`.
- `CrashLoopBackOff`: set the container command to `["false"]`.
- `Pending`: request `memory: 64Gi`.
- Not ready: change the readiness path to `/nope`; explain why traffic stops but the pod lives.
- Restarting: change the liveness path to `/nope`; explain why this one restarts the pod.
- `OOMKilled`: set the memory limit to `16Mi`.

## Weeks 3 and 4: Terraform and AWS

Local first (free): `cd terraform/local`, then `terraform init`, `plan`, `apply`, `destroy`.

1. Change `external_port` and read the plan before applying.
2. Run `terraform state list`, then `terraform show`.
3. Delete the container with `docker rm -f pyapp-tf`, run `plan`, and explain what Terraform wants to do and why (drift).
4. Add `for_each` to create three containers on different ports.
5. Move the container into `terraform/modules/app` and call it twice.
6. Add a workspace: `terraform workspace new dev`.

AWS (after a billing alert exists)
1. `cd terraform/aws`, then `terraform init`, `plan`, `apply` creates an ECR repository.
2. Log in and push: `aws ecr get-login-password | docker login --username AWS --password-stdin <repository_url host>`, then tag and push `pyapp:1.0`.
3. Add a VPC, then an ECS Fargate service or an EKS cluster (EKS has an hourly cost: destroy it the same day).
4. Replace stored keys in GitHub Actions with an OIDC role.
5. `terraform destroy` at the end of every session, then check the AWS console is empty.

Drills
- Change a resource by hand in the console and find it in `plan`.
- Apply from two terminals at once after adding a lock, and read the error.
- Remove a variable's default and see how Terraform asks for it.

## Week 5: Observability, GitOps, security

1. `docker compose --profile monitoring up -d --build`.
2. Open Prometheus on port 9090 and query `rate(app_requests_total[1m])`. Open Grafana on 3001 (admin / admin), add the Prometheus data source `http://prometheus:9090` and graph it.
3. Open the Alerts page in Prometheus. Generate errors with `curl localhost:8080/fail` in a loop and watch `HighErrorRate` go from pending to firing. Stop the app and watch `AppDown`.
4. Install Argo CD on minikube, edit `argocd/application.yaml`, apply it, and watch the sync.
5. Add `--set replicaCount=5` by hand with kubectl and watch Argo CD revert it (self-heal).
6. Read the Trivy step in `ci.yml`. Pin an old base image and watch the scan fail.

Drills
- Write a new alert for restarts or memory and prove it fires.
- Commit a fake secret in a test branch and describe how you would find and rotate it.

## Week 6: Ansible and Python automation

1. In WSL or Linux: `pip install ansible docker` and `ansible-galaxy collection install community.docker`.
2. `cd ansible && ansible-playbook playbook.yml`, then run it again and compare `changed=`.
3. Change `app_version` and run again. Explain why the handler restarts the container.
4. `ansible-vault create group_vars/all/vault.yml` and move a value into it.
5. Extend `tools/healthcheck.py`: add a `--expect-json key=value` option with a test, or a `--timeout` per attempt in the log.

Drills
- Write a Python tool that lists Kubernetes pods that are not ready, using `subprocess` and `kubectl -o json`.
- Write a Python script that checks pipeline status through the GitHub API (use a read-only token from an environment variable).

## Interview use

For every topic, finish with three sentences: what it does, what you broke and fixed, and the
trade-off you would raise in a design discussion. Keep your commit history tidy; it is evidence.
