# Kubernetes Deployment Guide

This document explains how to deploy the Marketing Campaign Analyzer to Docker Desktop Kubernetes (with containerd image store).

## Prerequisites

- Docker Desktop with Kubernetes enabled
- `kubectl` configured (`kubectl config current-context` should show `docker-desktop`)
- The `marketing_campaign_dataset.csv` file in the `data` folder

## 1. Build the Docker Image

```powershell
docker buildx build --load -t marketing-analyzer:latest .
```

## 2. Load Image into Kubernetes

Docker Desktop with containerd uses separate image namespaces. Kubernetes (kubelet) reads from the `k8s.io` namespace, not Docker's default namespace. You must explicitly load the image:

```powershell
cmd /c "docker save marketing-analyzer:latest | docker exec -i desktop-control-plane ctr --namespace k8s.io images import -"
```

Verify the image is available to Kubernetes:

```powershell
docker exec desktop-control-plane ctr --namespace k8s.io images ls | findstr marketing-analyzer
```

## 3. Deploy to Kubernetes

Apply all manifests:

```powershell
kubectl apply -f k8s/
```

## 4. Verify the Deployment

**Check Pods:** Ensure PostgreSQL and Streamlit are `Running`, and ETL is `Completed`.
```powershell
kubectl get pods
```

Expected output:
```
NAME                                    READY   STATUS      RESTARTS   AGE
postgres-deployment-xxxxx-xxxxx         1/1     Running     0          60s
campaign-etl-job-xxxxx                  0/1     Completed   0          45s
streamlit-deployment-xxxxx-xxxxx        1/1     Running     0          60s
```

**Check Jobs:**
```powershell
kubectl get jobs
```

**Check Services:**
```powershell
kubectl get svc
```

**View Logs:**
```powershell
kubectl logs deployment/streamlit-deployment
kubectl logs job.batch/campaign-etl-job
```

## 5. Access the Dashboard

The Streamlit service is exposed using a `NodePort` on port `30001`.

Open: **http://localhost:30001**

## 6. Redeploying After Code Changes

```powershell
# Rebuild
docker buildx build --load -t marketing-analyzer:latest .

# Reload into k8s.io namespace
docker save marketing-analyzer:latest | docker exec -i desktop-control-plane ctr --namespace k8s.io images import -

# Delete old ETL job (Jobs are immutable)
kubectl delete job campaign-etl-job --ignore-not-found

# Restart deployments to pick up new image
kubectl rollout restart deployment/streamlit-deployment

# Re-apply (creates new ETL job)
kubectl apply -f k8s/
```

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `ErrImageNeverPull` | Image not in k8s.io namespace | Run the `docker save \| ctr import` command |
| ETL fails with "File not found" | CSV excluded by .dockerignore | Ensure `*.csv` is NOT in `.dockerignore` |
| Postgres CrashLoopBackOff | `lost+found` in data dir | Ensure `PGDATA` env var uses a subdirectory |
| Streamlit can't connect to DB | Postgres not ready yet | Init containers handle this; check `kubectl logs` |
| Job stuck in `Pending` | No resources available | Check `kubectl describe pod <pod-name>` |
| Can't access localhost:30001 | Service not created | Run `kubectl get svc streamlit-service` |
