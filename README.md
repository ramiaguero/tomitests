# Networking Basics for Beginners

Welcome to the Networking Basics practice repository! 

We've packaged an interactive, hands-on networking course into a beautiful static website that you can host locally using Kubernetes (Minikube). 

This course will teach you about IPs, Ports, DNS, HTTP, Routing, and Firewalls through real, zero-cost terminal challenges.

## Prerequisites
Before you begin, ensure you have the following installed on your machine:
*   **Minikube** and **kubectl** (for hosting the course website)
*   **Docker** & **Docker Compose** (for the Local VPC challenge)
*   **Python 3** (for the Network Detective challenge)

## Deployment Instructions

To start your journey, you need to deploy the interactive course website locally. Follow these steps:

1.  **Start your local Kubernetes cluster:**
    ```bash
    minikube start
    ```

2.  **Deploy the interactive website:**
    This repository contains Kubernetes manifests in the `k8s/` directory. They will mount the course content into an Nginx pod and expose it.
    ```bash
    kubectl apply -f k8s/
    ```

3.  **Access the Course Website:**
    Wait a few seconds for the pod to start, then let Minikube automatically open the website in your default browser:
    ```bash
    minikube service networking-website-service
    ```

## Start Learning!
Once the website opens, it will guide you through the theory and the two hands-on challenges:
1.  **Activity 1: The Network Detective** (IPs, Ports, DNS, HTTP)
2.  **Activity 2: The Local VPC** (Routing, Subnets, Firewalls)

You will use your terminal and the folders in this repository to complete the challenges as instructed on the website.

Happy Learning!