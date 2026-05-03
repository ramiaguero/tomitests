# Activity 1: The Network Detective

Welcome, Detective! In this activity, you will learn the core fundamentals of how computers find and talk to each other across the internet. We will focus on IP Addresses, Ports, DNS, and HTTP/HTTPS.

## Prerequisites
- A terminal
- Tools: `ping`, `curl`, `nc` (netcat), and `dig` (or `nslookup`)
- Python 3 installed (to run the local server)

## The Setup
Before we start, start your target server by running the following command in your terminal from this directory:
```bash
python3 server.py
```
Leave that terminal open and open a **new terminal tab** to do your investigation.

---

## Challenge 1: IPs, Ports, and Connectivity
Computers communicate using **IP Addresses** (Layer 3) and **Ports** (Layer 4).

1. **Ping the server:** The server is running on your local machine. Try pinging it.
   ```bash
   ping -c 4 127.0.0.1
   ```
   *Question: What is `127.0.0.1`? Why is the latency (time=) so low?*

2. **Check the port:** The server is listening on port `8080`. Let's use `nc` (netcat) to see if the port is open and accepting TCP connections.
   ```bash
   nc -zv 127.0.0.1 8080
   ```
   *Question: What happens if you check port `8081`? Why?*

## Challenge 2: The Domain Name System (DNS)
Humans aren't good at remembering IPs like `142.250.190.46`, so we use Domain Names (like `google.com`). DNS acts as the phonebook of the internet.

1. **Lookup a real domain:** Let's see what IP address Google uses.
   ```bash
   dig google.com +short
   ```
   Or using nslookup:
   ```bash
   nslookup google.com
   ```

2. **Modify your local DNS:** Let's pretend we own a domain name. We can trick our computer into resolving a custom domain to our local server by modifying the `/etc/hosts` file.
   - Open your hosts file with root privileges: `sudo nano /etc/hosts`
   - Add the following line at the very bottom:
     `127.0.0.1    api.detective.local`
   - Save and exit.

3. **Test your new domain:**
   ```bash
   ping -c 2 api.detective.local
   ```
   *Notice how it automatically translates to `127.0.0.1`!*

## Challenge 3: HTTP & Headers (Layer 7)
Now that we have connectivity and a domain name, let's talk to the server using HTTP.

1. **Make a basic request:** Let's use `curl` to fetch the webpage.
   ```bash
   curl http://api.detective.local:8080
   ```

2. **Inspect the invisible conversation (Headers):** A lot happens behind the scenes. Add the `-v` (verbose) flag to see the exact HTTP request and response.
   ```bash
   curl -v http://api.detective.local:8080
   ```
   *Task: Look at the output. Find the HTTP Status Code (e.g., `200 OK`). Find the `X-Clue` header in the server's response.*

3. **Solve the mystery:** The clue tells you to access a secret path. Try it:
   ```bash
   curl -v http://api.detective.local:8080/secret
   ```
   *Uh oh, a `403 Forbidden` error! The server requires a specific header.*

4. **Send a custom header:** The error message says you need an `X-Secret-Code` header. Let's send it using `curl -H`.
   ```bash
   curl -H "X-Secret-Code: open-sesame" http://api.detective.local:8080/secret
   ```

If you get a JSON response congratulating you, **you have completed Activity 1!**

---

## Conceptual Review: HTTP vs HTTPS
You just used HTTP. Why do we need HTTPS?
- **HTTP** sends everything in plain text. If someone was listening on your network (like a router at a coffee shop), they could see your `X-Secret-Code`.
- **HTTPS** adds a layer of encryption (TLS/SSL). Before sending the HTTP request, the client and server perform a "handshake" to securely exchange encryption keys and verify the server's identity using a **Certificate**. Once established, the HTTP traffic is wrapped in encryption, appearing as gibberish to anyone listening.
