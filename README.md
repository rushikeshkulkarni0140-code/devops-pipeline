# 🚀 Deploy a Docker Application to AWS ECS Fargate Using CI/CD

**Project Name:** Deploy a Docker Application to AWS ECS Fargate Using CI/CD
**Author:** Rushikesh Kulkarni  
**Project Type:** Cloud Computing | DevOps | CI/CD  
**Cloud Provider:** Amazon Web Services (AWS)  
**AWS Region:** Asia Pacific (Sydney) – `ap-southeast-2`


## Project Links

- **Project Report:** [View PDF Report](https://github.com/rushikeshkulkarni0140-code/devops-pipeline/blob/main/project-documentation/aws-ecs-fargate-cicd-project.pdf.pdf)
- **GitHub Repository:** [View Source Code](https://github.com/rushikeshkulkarni0140-code/devops-pipeline)

---

## 📌 Project Overview

In this hands-on project, I built an automated CI/CD pipeline to deploy a containerized Flask web application to Amazon ECS Fargate using GitHub Actions.

The project demonstrates how to containerize a Python Flask application using Docker, store Docker images in Amazon Elastic Container Registry (ECR), and automate application deployments to Amazon Elastic Container Service (ECS) Fargate.

Whenever new code is pushed to the `main` branch of the GitHub repository, GitHub Actions automatically triggers the deployment workflow.

The pipeline builds a new Docker image, pushes it to Amazon ECR, updates the ECS task definition, and deploys the updated application to the ECS service.

### 🎯 Project Objectives

- Develop and containerize a Flask application using Docker.
- Build and test Docker containers locally using Docker Desktop.
- Store Docker images in Amazon ECR.
- Deploy containerized applications using Amazon ECS Fargate.
- Automate Docker image builds and deployments using GitHub Actions.
- Configure GitHub Secrets for AWS authentication.
- Configure ECS task definitions and ECS services.
- Monitor container logs using Amazon CloudWatch.
- Understand automated deployments and container management in AWS.

---

## 🛠️ Tools and Technologies

- **Amazon Web Services (AWS)**
- **Amazon Elastic Container Registry (ECR)**
- **Amazon Elastic Container Service (ECS)**
- **AWS Fargate**
- **Amazon CloudWatch**
- **AWS IAM**
- **Docker**
- **Docker Desktop**
- **Python**
- **Flask**
- **Git and GitHub**
- **GitHub Actions**
- **YAML**
- **JSON**

---

## 🏗️ AWS Architecture Diagram

The following architecture illustrates the complete CI/CD workflow, from local application development to automated deployment on AWS ECS Fargate.

### Architecture Flowchart

```mermaid
flowchart TB

    subgraph LOCAL["1. LOCAL MACHINE - DEVELOPER ENVIRONMENT"]
        DEV["Developer"]
        CODE["Flask Application<br/>app.py<br/>Dockerfile"]
        DOCKER["Docker Desktop<br/>Build & Test Container<br/>localhost:5000"]
        DEV --> CODE
        CODE --> DOCKER
    end

    subgraph GITHUB["2. GITHUB - CI/CD ORCHESTRATION"]
        REPO["GitHub Repository<br/>Source Code<br/>.github/workflows/deploy.yml"]
        MAIN["Push to main branch"]
        SECRETS["GitHub Secrets<br/>AWS_ACCESS_KEY_ID<br/>AWS_SECRET_ACCESS_KEY"]
        RUNNER["GitHub Actions Runner<br/>Checkout Source Code<br/>Build & Tag Image"]
        REPO --> MAIN
        MAIN --> RUNNER
        SECRETS -.-> RUNNER
    end

    subgraph AWS["3. AWS CLOUD - ap-southeast-2"]

        IAMUSER["IAM User<br/>github-actions-deployer"]
        EXECROLE["IAM Task Execution Role<br/>ecsTaskExecutionRole"]

        subgraph ECR["Amazon Elastic Container Registry"]
            IMAGE["Private ECR Repository<br/>devops-app:latest"]
        end

        subgraph ECS["Amazon Elastic Container Service"]
            CLUSTER["ECS Cluster<br/>devops-cluster"]
            TD["Task Definition<br/>task-definition.json<br/>CPU: 256 | Memory: 512<br/>Network: awsvpc<br/>Port: 5000"]
            SERVICE["ECS Service<br/>Maintains Desired Tasks"]

            subgraph FARGATE["AWS FARGATE"]
                TASK["Running ECS Task"]
                CONTAINER["Docker Container<br/>Flask Application<br/>0.0.0.0:5000"]
            end
        end

        CW["Amazon CloudWatch<br/>Container Logs"]
    end

    subgraph USERS["4. APPLICATION ACCESS"]
        PUBLICIP["ECS Task Public IP<br/>Port 5000"]
        BROWSER["End User / Web Browser"]
        LIVE["Live Flask Web Application"]
    end

    DOCKER --> REPO
    RUNNER -->|"AWS credentials"| IAMUSER
    RUNNER -->|"Build & Push Docker Image"| IMAGE
    IAMUSER -.->|"ECR & ECS permissions"| RUNNER
    RUNNER -->|"Update Image URI<br/>Register Task Definition"| TD
    IMAGE -->|"Pull Docker Image"| TASK
    EXECROLE -.->|"ECR image pull & logs permissions"| TASK
    TD --> SERVICE
    CLUSTER --> SERVICE
    SERVICE --> TASK
    TASK --> CONTAINER
    CONTAINER --> CW
    CONTAINER --> PUBLICIP
    PUBLICIP --> BROWSER
    BROWSER --> LIVE

    classDef local fill:#e8f0fe,stroke:#4285f4,color:#174ea6
    classDef github fill:#f1eaff,stroke:#805ad5,color:#493080
    classDef aws fill:#fff0df,stroke:#e58b26,color:#754000
    classDef runtime fill:#e4f5e9,stroke:#259653,color:#145b35

    class DEV,CODE,DOCKER local
    class REPO,MAIN,SECRETS,RUNNER github
    class IAMUSER,EXECROLE,IMAGE,CLUSTER,TD,SERVICE,CW aws
    class TASK,CONTAINER,PUBLICIP,BROWSER,LIVE runtime
```

### Architecture Components

| Component | Description |
|---|---|
| Local Machine | Development and Docker testing environment |
| GitHub Repository | Stores application source code and workflow files |
| GitHub Actions | Automates the CI/CD deployment process |
| GitHub Secrets | Securely stores AWS access credentials |
| IAM User | Provides AWS permissions to GitHub Actions |
| Amazon ECR | Stores Docker container images |
| Amazon ECS | Manages clusters, task definitions, and services |
| ECS Task Definition | Defines container configuration |
| ECS Service | Maintains the desired number of running tasks |
| AWS Fargate | Runs containers without managing EC2 instances |
| ECS Task Execution Role | Allows ECS to pull images and send logs |
| Amazon CloudWatch | Collects container logs |
| Public IP | Provides direct access to the deployed application |

---

## 💻 1. Local Development Environment

The first step was to create a Flask web application and containerize it using Docker.

### Application Files

- `app.py` – Contains the Python Flask application.
- `Dockerfile` – Defines the instructions for building the Docker image.
- `requirements.txt` – Contains the Python dependencies required by the application.

### Docker Configuration

I used Docker Desktop to build and test the application locally.

The Flask application listens on:

`0.0.0.0:5000`

Docker port mapping:

```bash
docker run -p 5000:5000 devops-app
```

This maps port 5000 on the local machine to port 5000 inside the container.

---

## 🐙 2. GitHub Repository Setup

I created a GitHub repository to store the Flask application source code and CI/CD workflow configuration.

### Repository Structure

```text
aws-ecs-fargate-cicd/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── app.py
├── Dockerfile
├── requirements.txt
├── task-definition.json
│
└── README.md
```

### GitHub Actions Workflow

I created a GitHub Actions workflow file:

`.github/workflows/deploy.yml`

This workflow automates the following operations:

- Checks out the application source code.
- Authenticates with AWS using GitHub Secrets.
- Logs in to Amazon ECR.
- Builds and tags the Docker image.
- Pushes the image to Amazon ECR.
- Updates the ECS task definition with the new image URI.
- Registers the updated task definition.
- Deploys the new task definition to the ECS service.

### Workflow Trigger

The pipeline automatically starts whenever code is pushed to the `main` branch.

---

## 🔐 3. AWS Authentication and Permissions

I configured AWS authentication to allow GitHub Actions to interact with AWS services.

### IAM Deployment User

**IAM User:** `github-actions-deployer`

Attached policies:

- `AmazonEC2ContainerRegistryFullAccess`
- `AmazonECS_FullAccess`

These permissions allow the GitHub Actions workflow to push Docker images to Amazon ECR and update ECS deployment resources.

### GitHub Secrets

I configured the following repository secrets:

| Secret Name | Purpose |
|---|---|
| `AWS_ACCESS_KEY_ID` | AWS access key |
| `AWS_SECRET_ACCESS_KEY` | AWS secret access key |

These credentials are stored in GitHub Secrets rather than directly in the workflow source code.

**Security note:** Never commit AWS access keys or secret credentials to your GitHub repository.

---

## 📦 4. Amazon ECR Configuration

Amazon Elastic Container Registry (ECR) is used to store Docker images securely in a private container repository.

### ECR Configuration

- Created a private ECR repository.
- Repository name: `devops-app`
- Image tag: `latest`
- AWS Region: `ap-southeast-2`

### Docker Image Deployment

GitHub Actions builds the Docker image and pushes it to Amazon ECR.

The image is then available for Amazon ECS to pull and run inside the Fargate environment.

---

## ⚙️ 5. Amazon ECS Configuration

Amazon Elastic Container Service (ECS) manages the deployment and operation of the containerized application.

### ECS Cluster

**Cluster Name:** `devops-cluster`

The ECS cluster provides a logical grouping for the application tasks and services.

### ECS Task Definition

The task definition describes how the container should run.

| Configuration | Value |
|---|---|
| Task Definition File | `task-definition.json` |
| CPU | 256 |
| Memory | 512 MiB |
| Network Mode | `awsvpc` |
| Container Name | `devops-app` |
| Container Port | 5000 |
| Host Port | 5000 |
| Launch Type | AWS Fargate |

The task definition is updated with the latest ECR image URI during each automated deployment.

### ECS Service

The ECS service manages the running tasks and maintains the desired number of application containers.

When a new task definition revision is deployed, the ECS service updates the application using the new container image.

---

## 🚀 6. Deploying the Application on AWS Fargate

AWS Fargate provides serverless compute for running Docker containers without managing EC2 instances.

### Deployment Process

- ECS receives the updated task definition.
- The ECS service starts the deployment.
- Fargate launches the new ECS task.
- ECS pulls the Docker image from Amazon ECR.
- The Flask application starts inside the container.
- The application becomes accessible through the ECS task's public IP address.

### ECS Task Execution Role

**Role Name:** `ecsTaskExecutionRole`

The task execution role provides permissions required by ECS to:

- Pull container images from Amazon ECR.
- Send container logs to Amazon CloudWatch.

---

## 🔄 7. Automated CI/CD Pipeline

The CI/CD pipeline connects GitHub Actions with Amazon ECR and Amazon ECS.

### Complete Deployment Workflow

1. Developer makes changes to the Flask application.
2. Updated code is pushed to the GitHub `main` branch.
3. GitHub Actions automatically triggers the deployment workflow.
4. GitHub Actions Runner checks out the source code.
5. The runner authenticates with AWS using GitHub Secrets.
6. GitHub Actions logs in to Amazon ECR.
7. A new Docker image is built and tagged.
8. The Docker image is pushed to the private ECR repository.
9. The workflow updates the image URI in `task-definition.json`.
10. The updated task definition is registered with Amazon ECS.
11. The ECS service deploys the updated task definition.
12. AWS Fargate runs the updated Flask application.
13. Users can access the application through the ECS task's public IP.

### CI/CD Pipeline Summary

```text
Developer
    |
    v
GitHub Repository
    |
    v
Push to main
    |
    v
GitHub Actions
    |
    v
Build Docker Image
    |
    v
Amazon ECR
    |
    v
Update ECS Task Definition
    |
    v
Amazon ECS Service
    |
    v
AWS Fargate
    |
    v
Running Flask Container
    |
    v
Public IP : 5000
    |
    v
Live Web Application
```

---

## 🌐 8. Accessing the Live Application

After successful deployment, I accessed the Flask application directly using the public IP address assigned to the ECS Fargate task.

### Application Configuration

- **Hosting Service:** Amazon ECS Fargate
- **Container Port:** 5000
- **Application:** Python Flask
- **Access Method:** ECS Task Public IP

The application can be accessed through:

```text
http://<ECS-TASK-PUBLIC-IP>:5000
```

The public IP belongs to the running task and may change if the task is replaced.

---

## 📊 9. Monitoring and Container Logs

Amazon CloudWatch is used to collect and view container logs.

The ECS task execution role provides the permissions required for log delivery.

CloudWatch helps monitor application output and troubleshoot container-related issues.

---

## 🔄 10. Automated Deployment Verification

To verify the CI/CD pipeline, I made a change to the application and pushed the updated code to the GitHub `main` branch.

I then verified that:

- GitHub Actions automatically started the workflow.
- The Docker image was successfully built.
- The updated image was pushed to Amazon ECR.
- A new ECS task definition revision was registered.
- The ECS service deployed the updated application.
- The application was accessible through the running task's public IP.

This demonstrated the automated deployment process from GitHub to AWS ECS Fargate.

---

## 🔒 11. Application Health and Recovery

Amazon ECS monitors the health of running tasks based on the configured health-check mechanism.

When a task is detected as unhealthy, the ECS service can replace it to maintain the desired task count.

This helps maintain application availability without manually launching replacement containers.

---

## 📚 12. Key Learnings

Through this project, I gained practical experience with:

- Containerizing Python applications using Docker.
- Building and testing Docker images locally.
- Understanding Docker port mapping.
- Automating deployments with GitHub Actions.
- Managing Docker images using Amazon ECR.
- Deploying containerized applications using Amazon ECS Fargate.
- Configuring ECS clusters, task definitions, and services.
- Understanding AWS IAM permissions and task execution roles.
- Managing AWS credentials using GitHub Secrets.
- Understanding container logging with Amazon CloudWatch.
- Implementing automated CI/CD workflows.
- Understanding ECS task health and replacement.

---

## 🚀 13. Future Improvements

Some improvements I would like to explore in future projects:

- Implement Infrastructure as Code using Terraform.
- Introduce automated application testing in the CI pipeline.
- Use immutable Docker image tags instead of relying only on `latest`.
- Implement more advanced monitoring and alerting.
- Explore secure AWS authentication using GitHub OIDC.
- Explore Application Load Balancer integration for production deployments.

---

## 🏁 Conclusion

This project helped me understand how to build an automated CI/CD pipeline for deploying Docker-based applications to AWS ECS Fargate.

By integrating GitHub Actions, Docker, Amazon ECR, and Amazon ECS, I successfully established an automated deployment workflow that builds and publishes container images and deploys updated application versions to AWS.

This hands-on experience strengthened my understanding of Docker containerization, AWS container services, CI/CD automation, and cloud deployment workflows.

**Technologies Used:** Python | Flask | Docker | GitHub Actions | Amazon ECR | Amazon ECS | AWS Fargate | CloudWatch

---

**Project by Rushikesh Kulkarni**
