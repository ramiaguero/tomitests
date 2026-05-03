# Activity 2: The Local VPC (Routing, Subnets & Firewalls)

In this activity, you will learn how networks are isolated, how routing between them works, and how to control access. We will use Docker to simulate a real-world network architecture locally.

## The Architecture
We are simulating a classic web architecture with:
*   **Frontend Web Server:** Needs to be accessible from your browser, and needs to talk to the database.
*   **Database (Redis):** Should be strictly private. It must NEVER be accessible directly from your host machine (or the internet).

To achieve this, we have two isolated networks (like subnets in a cloud provider):
1.  `public_net`
2.  `private_net`

## Challenge 1: The Invisible Server
Right now, the infrastructure code (`docker-compose.yml`) is broken. Let's find out why.

1.  **Start the infrastructure:** Run the following command to create the networks and start the containers.
    ```bash
    docker-compose up -d
    ```
2.  **Try to access the frontend:** Open your web browser and go to `http://localhost:8080` (or try `curl http://localhost:8080`).
    *Notice that it fails to connect!*
3.  **The Fix:** Open `docker-compose.yml`. The `frontend` container is missing its port mappings! It is running, but completely isolated from your host machine.
    *   Find `BUG 1` in the file.
    *   Uncomment the `ports` section to map port `8080` on your host to port `80` in the container.
    *   Run `docker-compose up -d` again to apply the changes.
    *   Try accessing `http://localhost:8080` again. If you see the welcome page, you completed Challenge 1!

## Challenge 2: The Disconnected Database
Now that the frontend is accessible, let's see if it can talk to the database.

1.  **Enter the frontend container:** Let's "SSH" into the frontend container so we can test the network from its perspective.
    ```bash
    docker exec -it local_vpc_frontend /bin/sh
    ```
2.  **Try to ping the database:** From inside the frontend container, try to reach the database (its hostname is `database`).
    ```bash
    ping -c 3 database
    ```
    *Notice that it says "bad address" or 100% packet loss! Why?*
3.  **The Reason:** Look at the `docker-compose.yml`. The `database` is on the `private_net`. But the `frontend` is ONLY on the `public_net`. Because these networks are isolated, they cannot route traffic to each other.
4.  **The Fix:**
    *   Exit the container by typing `exit`.
    *   Find `BUG 2` in the `docker-compose.yml`.
    *   Connect the `frontend` container to the `private_net` as well, so it has a "foot" in both networks.
    *   Run `docker-compose up -d` to apply changes.
5.  **Verify:**
    *   Enter the container again: `docker exec -it local_vpc_frontend /bin/sh`
    *   Run `ping -c 3 database`
    *   If you see replies, **you have successfully routed traffic between isolated subnets!** (Type `exit` when done).

## Cleanup
To stop the servers and destroy the networks, run:
```bash
docker-compose down
```

---

## AWS Conceptual Tie-In
You just performed locally what Cloud Engineers do in AWS every day! Here is the translation:

| Docker Concept | AWS Equivalent | Explanation |
| :--- | :--- | :--- |
| **Docker Networks** (`public_net`, `private_net`) | **VPC & Subnets** | A Virtual Private Cloud (VPC) is your private network. You divide it into public subnets (can reach internet) and private subnets (isolated). |
| **Port Mapping** (`8080:80`) | **Internet Gateway (IGW) & Public IP** | Exposing a port allows external traffic in, just like attaching an IGW and assigning a Public IP to an EC2 instance. |
| **Network Isolation** | **Security Groups / NACLs** | Just like the frontend couldn't reach the database initially, AWS Security Groups act as firewalls to block/allow specific traffic between instances. |
| **Database no ports exposed** | **Database in a Private Subnet** | Your Redis database didn't have a `ports` section. In AWS, you place RDS databases in private subnets without Public IPs so they cannot be hacked from the internet. |
