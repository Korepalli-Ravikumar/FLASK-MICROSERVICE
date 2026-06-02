# Flask Microservice — Docker & Kubernetes

A Python Flask REST microservice containerised with Docker 
and deployed on a Kubernetes cluster.

## 🛠️ Tech Stack
- Python 3.11 + Flask
- Docker (multi-stage build)
- Kubernetes (Minikube)
- Docker Compose
- AWS EC2

## 📁 Project Structure

## 🚀 API Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| / | GET | Welcome message |
| /health | GET | Health check |
| /info | GET | App info |

## ⚙️ Run with Docker
```bash
docker build -t flask-microservice:v1 .
docker run -d -p 5000:5000 flask-microservice:v1
```

## 🐙 Run with Docker Compose
```bash
docker-compose up -d
```

## ☸️ Deploy on Kubernetes
```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods
minikube service flask-service
```

## 📸 Screenshorts

### 1. Docker Image Built
![Docker Image](screenshorts/01-docker-image-built.png)

### 2. Container Running
![Container](screenshorts/02-container-running.png)

### 3. App Home Endpoint
![Home](screenshorts/03-app-home.png)

### 4. Health Endpoint
![Health](screenshorts/04-app-health.png)

### 5. Info Endpoint
![Info](screenshorts/05-app-info.png)

### 6. Docker Compose Running
![Compose](screenshorts/06-docker-compose-running.png)

### 7. Docker Hub Image
![DockerHub](screenshorts/07-dockerhub-image.png)

### 8. Minikube Cluster Running
![Minikube](screenshorts/08-minikube-running.png)

### 9. Kubernetes Pods Running
![Pods](screenshorts/09-kubernetes-pods-running.png)

### 10. Deployments and Services
![Services](screenshorts/10-k8s-deployments-service.png)

### 11. App Running on Kubernetes
![App K8s](screenshorts/11-app-on-kubernetes.png)

### 12. App Running on Kubernetes
![App K8s](screenshorts/12-app-on-kubernetes.png)

### 13. Final GitHub Repository
![App K8s](screenshorts/13-github-repo-final.png)

## 📚 What I Learned
- Building multi-stage Docker images to reduce image size
- Managing container lifecycle with Docker and Docker Compose
- Pushing images to Docker Hub registry
- Writing Kubernetes Deployment and Service manifests
- Deploying and managing containerised apps on Kubernetes cluster
- Using kubectl to monitor pods, services and deployments
