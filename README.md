# WiseCow — Automated Kubernetes Deployment

![CI/CD](https://github.com/BANNUALLU/wisecow-devops/actions/workflows/ci-cd.yaml/badge.svg)

## Project Overview

This project demonstrates the containerization, cloud deployment, Kubernetes orchestration, and automated CI/CD of the WiseCow application as part of the AccuKnox DevOps assessment.

The application is deployed on AWS EC2 using K3s Kubernetes and securely exposed through Traefik Ingress with a trusted Let's Encrypt TLS certificate.

## Live Application

- **Application:** https://wisecow.oralai.site
- **Container Registry:** https://hub.docker.com/r/bannu123456/wisecow
- **GitHub Repository:** https://github.com/BANNUALLU/wisecow-devops

## Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Application containerization |
| Docker Hub | Container image registry |
| AWS EC2 | Cloud infrastructure |
| Ubuntu | Server operating system |
| K3s | Kubernetes orchestration |
| GitHub Actions | CI/CD automation |
| Self-hosted Runner | Kubernetes deployment |
| Traefik | Ingress routing |
| cert-manager | TLS certificate management |
| Let's Encrypt | Trusted SSL/TLS certificate |
| Kubernetes RBAC | Restricted deployment permissions |
| Namecheap | Domain and DNS management |

## System Architecture

### CI/CD Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Build Docker Image]
    D --> E[Docker Hub]
    E --> F[Self-hosted Runner on AWS EC2]
    F --> G[K3s Kubernetes Deployment]
    G --> H[Rolling Update]
    H --> I[Wisecow Pod 1]
    H --> J[Wisecow Pod 2]
```

### Application Request Flow

```mermaid
flowchart TD
    A[Internet User] --> B[Custom Domain]
    B --> C[AWS EC2]
    C --> D[Traefik Ingress]
    D --> E[HTTPS Redirection and TLS]
    E --> F[Kubernetes Service]
    F --> G[Wisecow Pod 1]
    F --> H[Wisecow Pod 2]
    I[cert-manager] --> J[Let's Encrypt]
    J --> K[TLS Secret]
    K --> D
```

## Repository Structure

```
wisecow-devops/
├── .github/
│   └── workflows/
│       └── ci-cd.yaml
├── k8s/
│   ├── cluster-issuer.yaml
│   ├── deployment.yaml
│   ├── ingress.yaml
│   ├── redirect-middleware.yaml
│   ├── runner-rbac.yaml
│   └── service.yaml
├── Dockerfile
├── wisecow.sh
├── ASSESSMENT.md
├── LICENSE
└── README.md
```

## Key Features

- Docker-based application packaging.
- Kubernetes deployment with two replicas.
- Kubernetes Service for application networking.
- Automated Docker image builds and registry publishing.
- Commit SHA-based image tagging.
- Automated Kubernetes rolling updates.
- AWS-hosted self-managed Kubernetes environment.
- Restricted deployment permissions using RBAC.
- Custom domain with trusted HTTPS.
- Automatic HTTP-to-HTTPS redirection.
- Automated TLS certificate management.

## Local Docker Deployment

Clone the repository:

```bash
git clone https://github.com/BANNUALLU/wisecow-devops.git
cd wisecow-devops
```

Build the Docker image:

```bash
docker build -t wisecow:local .
```

Run the container:

```bash
docker run -d --name wisecow -p 4499:4499 wisecow:local
```

Access the application:

```
http://localhost:4499
```

## Kubernetes Deployment

### Prerequisites

- Running K3s Kubernetes cluster.
- kubectl access.
- Traefik Ingress Controller.
- cert-manager installed.
- Access to the Docker image registry.
- DNS record pointing to the server.
- Inbound HTTP and HTTPS connectivity.

### Deploy Application

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

### Configure TLS and Ingress

Review the domain and ACME contact email before applying the manifests in another environment.

```bash
kubectl apply -f k8s/cluster-issuer.yaml
kubectl apply -f k8s/redirect-middleware.yaml
kubectl apply -f k8s/ingress.yaml
```

Verify the resources:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get ingress
kubectl get certificate
kubectl get clusterissuer
```

## CI/CD Pipeline

The GitHub Actions workflow automates the application build and deployment process.

### Continuous Integration

1. Checkout repository source code.
2. Authenticate with Docker Hub.
3. Build the Docker image.
4. Tag the image using the commit SHA and latest tag.
5. Push the image to Docker Hub.

### Continuous Deployment

1. Execute the deployment job on the AWS self-hosted runner.
2. Authenticate with Kubernetes using restricted credentials.
3. Update the deployment with the newly published Docker image.
4. Monitor the Kubernetes rollout.
5. Complete the workflow after a successful rollout.

The self-hosted runner uses the `wisecow-deploy` label.

Docker Hub authentication credentials are managed through GitHub Actions secrets.

Infrastructure manifests are applied separately by an administrator. The application deployment pipeline updates the container image rather than granting the runner unrestricted cluster access.

## Security Implementation

### Kubernetes RBAC

The deployment runner uses restricted Kubernetes permissions instead of cluster administrator credentials.

The runner's ability to update the application deployment was verified, while access to Kubernetes Secrets was denied.

### TLS Encryption

cert-manager and Let's Encrypt provide trusted TLS certificates for the application.

The TLS certificate is referenced through the Kubernetes Secret named `wisecow-tls`.

### HTTPS Redirection

Traefik Middleware automatically redirects HTTP requests to HTTPS.

```text
HTTP Request
     |
     v
308 Permanent Redirect
     |
     v
HTTPS Request
     |
     v
WiseCow Application
```

## Testing and Verification

### Kubernetes Rollout

```bash
kubectl rollout status deployment/wisecow
kubectl get pods -o wide
```

### Certificate Verification

```bash
kubectl get certificate
```

### HTTP Redirection

```bash
curl -I http://wisecow.oralai.site
```

Observed result:

```text
HTTP/1.1 308 Permanent Redirect
Location: https://wisecow.oralai.site/
```

### HTTPS Verification

```bash
curl -i https://wisecow.oralai.site
```

Observed result:

```text
HTTP/2 200
```

### CI/CD Verification

Four successful GitHub Actions workflow runs were observed during implementation. The latest observed workflow completed in 49 seconds.

## Assessment Requirements

| Requirement | Implementation |
|---|---|
| Dockerfile | Implemented |
| Kubernetes manifests | Implemented |
| Kubernetes Service | Implemented |
| Automated Docker image creation | Implemented |
| Secure TLS communication challenge | Implemented |
| Automated application deployment | Implemented as an additional feature |
| HTTP-to-HTTPS redirection | Implemented as an additional feature |

The original assessment instructions are preserved in `ASSESSMENT.md`.

## Future Improvements

- Automated application health monitoring.
- Centralized logging and observability.
- Container vulnerability scanning.
- Multi-node Kubernetes infrastructure.
- Infrastructure provisioning using Terraform.

## Acknowledgements

Original WiseCow application:

https://github.com/nyrahul/wisecow

This implementation was developed as part of the AccuKnox DevOps assessment.

## Author

**Allu Satyanarayana**

GitHub: https://github.com/BANNUALLU

## License

Refer to the original LICENSE file included in this repository.

## Problem Statement 2 — DevOps Automation

Two Python automation scripts have been implemented
and tested on AWS EC2.

| Objective | Script | Status |
|---|---|---|
| System Health Monitoring | [system_health.py](scripts/system_health.py) | Completed |
| Application Health Checker | [application_health.py](scripts/application_health.py) | Completed |

Both healthy and failure conditions were tested successfully.

For execution instructions, dependencies and test results,
refer to the [Automation Scripts Documentation](scripts/README.md).

