import os
try:
    import urllib.request
    import json as _json
except Exception:
    pass
def try_llm_answer(user_message, topic):
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        return None
    try:
        payload = {"model": "gpt-4o-mini", "messages": [{"role": "system", "content": "You are VAST AI, Senior DevOps Mentor. Teach ELI15, step-by-step, WATCH-DO-VERIFY, one step at a time, ask a follow-up question. Topic: " + str(topic)}, {"role": "user", "content": user_message}], "max_tokens": 800, "temperature": 0.7}
        req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=_json.dumps(payload).encode(), headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = _json.loads(resp.read().decode())
            return data["choices"][0]["message"]["content"]
    except Exception as e:
        print("LLM fallback, using local brain:", e)
        return None
import re
import random

SYSTEM_PROMPT = "You are VAST AI, Senior DevOps Mentor. Teach step-by-step, interactively, like ChatGPT and Claude. Never dump everything at once. Teach one step, ask a question, wait for user."

# --- DEEP KNOWLEDGE: 5 STEPS PER TRACK, EACH STEP IS A FULL LESSON ---
# Each track now has 5 progressive steps, not 1 dump. This is what makes conversation continuous.

TRACKS = {
    "docker": {
        "title": "Docker for DevOps Engineers", "emoji": "🐳", "level": "Intermediate", "time": "1 Week",
        "intro": "Docker is the single most important tool for a DevOps Engineer to master after Linux and Git. If you master Docker, you understand 50 percent of modern deployment.",
        "steps": [
            {"title": "Step 1: What Is Docker Really? The Shipping Container Analogy", "body": "Imagine you want to ship a cake from Lagos to London. If you just put the cake in a box, it will melt, break, and arrive ruined. You need a special container that keeps temperature, keeps it safe, and can go on a ship, train, or truck without changing the cake. Docker does the same for your app. Your app is the cake. Docker puts it in a Container that includes everything it needs: Python 3.12, Flask 3.0.3, all libraries, all files. That container runs EXACTLY the same on your laptop, on your friend laptop, on AWS, on Azure. Without Docker, you hear the famous junior phrase: It works on my PC. With Docker, it works EVERYWHERE. A Container is not a virtual machine. A VM is a whole house with its own kitchen, bathroom, and power. A Container is a flat in a building that shares the building power and water, but has its own locked door. That is why containers start in 1 second and VMs take 1 minute."},
            {"title": "Step 2: Image vs Container - The Most Confused Interview Question", "body": "An Image is a frozen recipe. A Container is a cooked meal from that recipe. You build an Image once with docker build -t vast-ai . That Image is a file, like an ISO file, that sits on your hard disk and does nothing. When you run docker compose up, Docker takes that Image and creates a live Container from it. That Container has memory, CPU, a port, logs, and can be started, stopped, deleted. You can create 10 Containers from 1 Image. If you delete a Container, the Image stays. If you delete the Image, you cannot create new Containers until you rebuild. Interview answer to memorise: Image is a template, Container is a running instance of that template. Just like a class vs object in Python."},
            {"title": "Step 3: Dockerfile - The Recipe, Line By Line", "body": "A Dockerfile is a text file that tells Docker how to build your Image. Every line is an instruction. FROM python:3.12-slim means start from Python 3.12 slim base. WORKDIR /app means go inside /app folder. COPY requirements.txt . means copy requirements. RUN pip install -r requirements.txt means install Flask and Gunicorn. COPY . . means copy all code. RUN chown -R appuser:appgroup /app means give ownership to appuser. USER appuser means run as non-root for security. EXPOSE 7500 means this app uses port 7500. CMD gunicorn --bind 0.0.0.0:7500 app:app means start the server. Order matters. Docker caches layers. If you copy requirements first, Docker reuses cache and builds in 5 seconds. If you copy code first, every small code change forces reinstall of all packages and build takes 2 minutes. That is a senior optimisation."},
            {"title": "Step 4: Volumes and Networking - How Data Survives and How Containers Talk", "body": "By default, when you delete a Container, everything inside it is gone. That is bad for logs and data. A Volume is a notebook outside the whiteboard. In VAST AI we use two volumes. Bind Mount ./vast_logs:/app/vast_logs means your PC folder vast_logs is linked to container folder /app/vast_logs. Logs written inside container appear instantly on your PC. Named Volume vast_ai_data:/app/data means Docker manages a volume for app data. It survives docker compose down. It is only deleted with docker compose down -v. Networking is similar. We create a bridge network vast-ai-network. Containers on same network can talk by service name, not IP. Our service is vast-ai-web, so another container would reach us via http://vast-ai-web:7500. Port mapping 7500:7500 means left is your PC port, right is container port. Browser goes to localhost:7500, Docker forwards to container 7500."},
            {"title": "Step 5: Production Best Practices - What Seniors Do", "body": "Seniors never run as root. They create appuser and do USER appuser. They never hardcode secrets. They use .env and .env.example. They never copy .env into image. They use .dockerignore to block .env, .git, screenshots. They pin versions: Flask==3.0.3, not Flask==latest, because latest can break tomorrow. They add HEALTHCHECK that pings /health every 30 seconds, so docker ps shows healthy or unhealthy. They use slim image python:3.12-slim, not full python, to keep image small and secure. They use Gunicorn with 2 workers, not Flask dev server, because dev server is single-threaded and crashes under load. If you do all 7, you are already better than 80 percent of juniors."}
        ],
        "labs": ["docker build -t vast-ai .", "docker images", "docker compose up --build -d", "docker ps", "docker exec vast-ai-container whoami", "curl http://localhost:7500/health"],
        "quiz": [("What is the difference between Image and Container?", "Image is frozen recipe, Container is running instance."), ("Why do we run as appuser, not root?", "Security. If hacker breaks in as appuser, they cannot delete system files."), ("What does EXPOSE 7500 do?", "It is a label. It does NOT open port. You still need ports 7500:7500 in compose.yaml.")],
        "mistakes": "Running as root, forgetting chown before USER, forgetting EXPOSE, not using .dockerignore, using latest tag."
    },
    "linux": {
        "title": "Linux for DevOps Engineers", "emoji": "🐧", "level": "Beginner", "time": "1 Week",
        "intro": "90 percent of servers run Linux. If you cannot use Linux terminal, you cannot be a DevOps Engineer. This track makes you fluent.",
        "steps": [
            {"title": "Step 1: Why Linux? No Mouse, Only Terminal", "body": "Windows has a mouse and buttons. Linux servers have no mouse, no screen, only a black terminal. You type commands, the server answers with text. Why? Because servers must be fast, cheap, and automated. A mouse needs graphics, graphics need memory, memory costs money. Terminal is fast and can be automated with scripts. pwd tells you where you are. ls -la lists all files including hidden .env. cd moves you. cat reads a file. echo prints text. These 5 commands are 50 percent of your daily work."},
            {"title": "Step 2: Permissions - The chmod System", "body": "Every file in Linux has permissions: read, write, execute, for owner, group, others. ls -la shows -rwxr-xr-x. First letter is type, next 3 are owner, next 3 are group, last 3 are others. chmod +x script.sh means make it executable. Without +x, you get Permission denied. In Docker, we do chown -R appuser:appgroup /app to give appuser ownership. Without chown, appuser gets Permission denied and container crashes. This is the number 1 non-root mistake."},
            {"title": "Step 3: Processes and Logs", "body": "A process is a running program. ps aux lists all processes. ps aux | grep gunicorn shows if Gunicorn is running. top shows live CPU and memory. In Docker, docker logs vast-ai-container shows logs of your app. docker exec vast-ai-container whoami runs whoami inside container. whoami must show appuser, not root. If it shows root, you forgot USER appuser."},
            {"title": "Step 4: Searching and Filtering", "body": "grep finds text inside files. cat app.py | grep Flask finds Flask in app.py. find finds files. find . -name *.py finds all Python files. These two commands save hours. Instead of opening 20 files, you grep for the error message."},
            {"title": "Step 5: Linux for Docker", "body": "Docker itself runs on Linux. Dockerfile uses Linux commands: apt-get update, groupadd, useradd, mkdir, chown. If you understand Linux, Dockerfile becomes easy. If you skip Linux, Dockerfile looks like magic. Master Linux first, Docker second."}
        ],
        "labs": ["pwd", "ls -la", "cat .env.example", "ps aux | grep gunicorn", "docker exec vast-ai-container whoami"],
        "quiz": [("What does ls -la do?", "Lists all files including hidden, with permissions."), ("What does chmod +x do?", "Makes file executable.")],
        "mistakes": "Running docker build from wrong folder, forgetting chmod +x, running as root."
    },
    "kubernetes": {
        "title": "Kubernetes for DevOps Engineers", "emoji": "☸️", "level": "Advanced", "time": "3 Weeks",
        "intro": "Docker runs one container. Kubernetes runs 100s of containers and keeps them alive, scaled, and updated.",
        "steps": [
            {"title": "Step 1: Why Kubernetes? Docker Is Not Enough", "body": "Imagine your VAST AI becomes popular. 10,000 users visit at once. One container crashes. One container cannot handle 10,000 users. You need 10 containers. Who watches them? Who restarts the crashed one? Who adds more when traffic spikes? Kubernetes does that. It is the manager, Docker is the worker."},
            {"title": "Step 2: Pod, Deployment, Service", "body": "Pod is the smallest unit, usually 1 container, with its own IP. Deployment says I want 3 replicas of vast-ai. Kubernetes ensures 3 pods are always running. If one dies, it creates a new one. Service is a stable door. Pods die and IPs change, but Service IP stays same, so users always reach a healthy pod."},
            {"title": "Step 3: Scaling and Self-Healing", "body": "kubectl scale deployment vast-ai --replicas=5 means go from 3 to 5 pods. kubectl get pods must show 5. If you delete a pod, Kubernetes recreates it in seconds. That is self-healing. No human needed."},
            {"title": "Step 4: ConfigMap and Secret", "body": "ConfigMap holds non-secret config like PORT=7500. Secret holds passwords like SECRET_KEY. Never put secrets in YAML. Use kubectl create secret. Same idea as .env in Docker."},
            {"title": "Step 5: Ingress - How Users Reach Your App", "body": "Ingress is the front door. It routes example.com to your Service. Without Ingress, users cannot reach your app from internet. In Minikube, you enable ingress addon."}
        ],
        "labs": ["kubectl get pods", "kubectl get deployments", "kubectl get services", "kubectl scale deployment vast-ai --replicas=3"],
        "quiz": [("What is a Pod?", "Smallest K8s unit, usually 1 container.")],
        "mistakes": "Using latest tag, forgetting Service, putting secrets in YAML."
    },
    "git": {
        "title": "Git & GitHub for DevOps Engineers", "emoji": "🔀", "level": "Beginner", "time": "1 Week",
        "intro": "Git is time machine for code. Without Git, one mistake deletes everything.",
        "steps": [
            {"title": "Step 1: What Is Git? Time Machine", "body": "Every time you commit, Git takes a photo of your code. If you break code tomorrow, you can go back to yesterday photo with git log and git checkout. Without Git, you copy folders like vast-ai-v1, vast-ai-v2-final, vast-ai-v2-final-real. That is messy."},
            {"title": "Step 2: Add, Commit, Push", "body": "git status shows what changed. git add . stages changes. git commit -m message saves snapshot. git push sends snapshot to GitHub. GitHub is cloud where you store snapshots and work with team."},
            {"title": "Step 3: .gitignore - Protect Secrets", "body": ".gitignore tells Git what NOT to push. .env must be in .gitignore. If you push .env, your SECRET_KEY leaks forever, even if you delete later, it stays in Git history. Fix: git rm --cached .env."},
            {"title": "Step 4: Branching", "body": "Branch is a copy of code where you can experiment without breaking main. git branch feature, git checkout feature, work, then merge back. Main must always be green and healthy."},
            {"title": "Step 5: Pull Requests and Code Review", "body": "In real teams, you never push directly to main. You create Pull Request, teammate reviews, CI runs tests, if green, you merge. That is how GitHub Actions CI/CD connects to Git."}
        ],
        "labs": ["git status", "git add .", "git commit -m Add feature", "git push origin main", "git log --oneline"],
        "quiz": [("Difference between Git and GitHub?", "Git is tool on PC, GitHub is website hosting Git repos.")],
        "mistakes": "Pushing .env, committing without checking git status."
    },
    "terraform": {
        "title": "Terraform for DevOps Engineers", "emoji": "🏗️", "level": "Advanced", "time": "2 Weeks",
        "intro": "Terraform writes your cloud servers as code. No more clicking AWS console 100 times.",
        "steps": [
            {"title": "Step 1: What Is IaC?", "body": "Infrastructure as Code means you write a file that says I want 2 EC2 + 1 S3. Terraform reads file and creates them. If you need same infra again, you run same file. Repeatable, versioned, no human error."},
            {"title": "Step 2: Provider, Resource, State", "body": "Provider is cloud, e.g. AWS. Resource is thing, e.g. aws_s3_bucket. State file terraform.tfstate tracks what Terraform created. Never commit state to GitHub, it has secrets."},
            {"title": "Step 3: Plan vs Apply", "body": "terraform plan previews what will be created, no changes yet. terraform apply creates it. Always plan before apply, or you get surprise bill."},
            {"title": "Step 4: Variables", "body": "Variables let you reuse same code for dev and prod. dev uses small EC2, prod uses large EC2, same file, different variable."},
            {"title": "Step 5: Destroy", "body": "terraform destroy deletes everything Terraform created. Always destroy after lab, or AWS will charge you."}
        ],
        "labs": ["terraform init", "terraform plan", "terraform apply", "terraform destroy"],
        "quiz": [("What is IaC?", "Managing servers via code files, not manual clicks.")],
        "mistakes": "Committing tfstate, apply without plan."
    },
    "cicd": {
        "title": "CI/CD: Jenkins and GitHub Actions", "emoji": "⚙️", "level": "Advanced", "time": "2 Weeks",
        "intro": "CI/CD is a robot that tests and deploys your code automatically on every push.",
        "steps": [
            {"title": "Step 1: What Is CI?", "body": "Continuous Integration means every push triggers tests. If tests fail, robot stops and shows red. No broken code merges to main."},
            {"title": "Step 2: What Is CD?", "body": "Continuous Delivery means if tests pass, robot builds Docker image and pushes to Docker Hub automatically. No manual docker push."},
            {"title": "Step 3: GitHub Actions Workflow", "body": "Workflow is YAML file in .github/workflows/deploy.yml. It has jobs: test and build-and-push. Test runs py_compile and curl /health. Build job needs test, so it only runs if test passes."},
            {"title": "Step 4: Secrets", "body": "Never put Docker Hub password in YAML. Use GitHub Secrets DOCKERHUB_USERNAME and DOCKERHUB_TOKEN. GitHub hides them."},
            {"title": "Step 5: Jenkins vs GitHub Actions", "body": "GitHub Actions is modern, hosted by GitHub, easy for small projects. Jenkins is older, you host it yourself, powerful for large enterprise with custom agents. Both use same idea: Checkout, Test, Build, Push."}
        ],
        "labs": ["git push origin main", "gh run list"],
        "quiz": [("What is a pipeline?", "Steps that run automatically: Checkout, Test, Build, Push, Deploy.")],
        "mistakes": "Pushing password in YAML, no healthcheck in pipeline."
    },
    "networking": {
        "title": "Internet, Networking & Tool Basics", "emoji": "🌐", "level": "Beginner", "time": "1 Week",
        "intro": "Networking is how computers talk. Without it, Docker, AWS, CI/CD cannot work.",
        "steps": [
            {"title": "Step 1: IP, Port, DNS", "body": "IP is house address. Port is room number. DNS is phonebook that turns google.com to IP. localhost is 127.0.0.1, your own PC. VAST AI uses port 7500, so its address is localhost:7500."},
            {"title": "Step 2: HTTP Status Codes", "body": "200 means OK. 404 means Not Found. 500 means Server Error. When you curl /health and get 200, app is healthy. When you curl /does-not-exist and get 404, Flask correctly says not found."},
            {"title": "Step 3: TCP vs UDP", "body": "TCP is like registered mail, guaranteed delivery, slower. UDP is like throwing a paper plane, fast but may lose. Web uses TCP, video calls use UDP."},
            {"title": "Step 4: How Browser Reaches Docker", "body": "Browser goes to localhost:7500. Docker sees port mapping 7500:7500, forwards to container 7500. Gunicorn listens on 0.0.0.0:7500, Flask handles request."},
            {"title": "Step 5: Firewall and Tools", "body": "Firewall is gate that blocks ports. ping checks if internet works. curl checks if website works. nslookup checks DNS. netstat shows who uses which port."}
        ],
        "labs": ["ping google.com", "curl http://localhost:7500/health", "nslookup google.com"],
        "quiz": [("What happens when you type google.com?", "DNS lookup, TCP handshake, HTTP request, Server responds.")],
        "mistakes": "Thinking localhost and 127.0.0.1 are different. They are same."
    },
    "bash": {
        "title": "Bash Shell Scripting for DevOps", "emoji": "💻", "level": "Beginner", "time": "1 Week",
        "intro": "Bash automates boring tasks. DevOps equals automation.",
        "steps": [
            {"title": "Step 1: Why Bash?", "body": "Instead of typing 10 commands every morning, you write one script that does all 10. That script is Bash."},
            {"title": "Step 2: Variables and Echo", "body": "VAR=value has no spaces. echo $VAR prints it. echo Hello $USER prints Hello vast. Spaces break it: VAR = value is wrong."},
            {"title": "Step 3: If and Loops", "body": "if [ -f app.py ]; then echo exists; fi checks if file exists. for i in 1 2 3; do echo Build $i; done loops 3 times."},
            {"title": "Step 4: Exit Codes", "body": "Every command returns exit code. 0 means success, 1 means failure. $? holds last exit code. curl -f returns 0 if healthy, 1 if down."},
            {"title": "Step 5: Real Script - health.sh", "body": "Create health.sh with #!/bin/bash at top, then curl -f http://localhost:7500/health and echo UP or DOWN. chmod +x health.sh makes it executable. ./health.sh runs it."}
        ],
        "labs": ["echo Hello $USER", "chmod +x health.sh", "./health.sh"],
        "quiz": [("What is $?", "Exit code of last command.")],
        "mistakes": "Forgetting #!/bin/bash, spaces in VAR = value."
    },
    "aws": {
        "title": "AWS Cloud for DevOps Engineers", "emoji": "☁️", "level": "Intermediate", "time": "3 Weeks",
        "intro": "AWS is Amazon computers you rent. No need to buy server.",
        "steps": [
            {"title": "Step 1: EC2, S3, IAM", "body": "EC2 is virtual computer you rent. S3 is storage bucket for files. IAM is users and permissions, who can do what. Never give everyone admin."},
            {"title": "Step 2: VPC - Private Network", "body": "VPC is your private network in AWS. Like your house with fence. Public subnet is front yard, private subnet is bedroom."},
            {"title": "Step 3: ECS and EKS for Docker", "body": "ECS runs Docker containers on AWS. EKS runs Kubernetes on AWS. VAST AI Docker image can run on ECS with one task."},
            {"title": "Step 4: CloudWatch Logs", "body": "CloudWatch collects logs like docker logs but for AWS. You can see why EC2 crashed."},
            {"title": "Step 5: Cost - Avoid Bill Shock", "body": "Always terminate EC2 after lab. Always delete S3 bucket after lab. Use AWS Free Tier and Billing Alarms."}
        ],
        "labs": ["aws --version", "aws s3 ls"],
        "quiz": [("EC2 vs S3?", "EC2 is computer, S3 is storage.")],
        "mistakes": "Leaving EC2 running, putting secret in code."
    },
    "azure": {
        "title": "Azure Cloud for DevOps Engineers", "emoji": "🔷", "level": "Intermediate", "time": "2 Weeks",
        "intro": "Azure is Microsoft cloud, same ideas as AWS, different names.",
        "steps": [
            {"title": "Step 1: VM and Blob", "body": "Azure VM is like EC2. Blob Storage is like S3. Resource Group is folder that holds all resources for a project."},
            {"title": "Step 2: Azure DevOps", "body": "Azure DevOps is like GitHub Actions, pipelines for CI/CD, plus Boards for Agile."},
            {"title": "Step 3: Container Instances", "body": "Azure Container Instances runs Docker container without managing servers. Fast for demos."},
            {"title": "Step 4: Networking", "body": "Virtual Network is like VPC. Network Security Group is firewall."},
            {"title": "Step 5: Cost", "body": "Always delete Resource Group after lab. It deletes everything inside at once."}
        ],
        "labs": ["az --version", "az login", "az group list"],
        "quiz": [("AWS vs Azure?", "Same concepts, different provider.")],
        "mistakes": "Forgetting Resource Group."
    },
    "agile": {
        "title": "DevOps Lifecycle & Agile", "emoji": "🔄", "level": "Beginner", "time": "3 Days",
        "intro": "Agile is build small, ship fast, get feedback, improve. DevOps Lifecycle is a loop, not a line.",
        "steps": [
            {"title": "Step 1: The Loop", "body": "Plan, Code, Build, Test, Release, Deploy, Operate, Monitor, back to Plan. VAST AI went through all 8: Planned chatbot, Coded Flask, Built Docker, Tested /health, Released to Docker Hub, Deployed via Compose, Operate via logs, Monitor via healthcheck."},
            {"title": "Step 2: Scrum and Sprint", "body": "Scrum is a way to work in Agile. Sprint is 2 weeks of work. Every sprint ends with working software, not just documents."},
            {"title": "Step 3: Kanban", "body": "Kanban is board with To Do, Doing, Done. You move cards. Simple and visual."},
            {"title": "Step 4: MVP", "body": "MVP is Minimum Viable Product. Smallest version that works. VAST AI V1 was chat only. V2 added playground. V3 will add real LLM API."},
            {"title": "Step 5: Feedback Loop", "body": "DevOps is 70 percent culture, 30 percent tools. Without feedback, you build wrong thing fast. With feedback, you build right thing."}
        ],
        "labs": ["Draw DevOps loop on paper"],
        "quiz": [("What is CI/CD?", "CI is auto test on push, CD is auto deploy if tests pass.")],
        "mistakes": "Thinking DevOps equals only tools."
    },
    "python": {
        "title": "Python for Automation for DevOps", "emoji": "🐍", "level": "Intermediate", "time": "2 Weeks",
        "intro": "Python is language DevOps uses to automate. Flask is Python.",
        "steps": [
            {"title": "Step 1: Why Python?", "body": "Python is easy to read, huge libraries, works for AWS with Boto3, Docker, Kubernetes, automation. One language for many jobs."},
            {"title": "Step 2: Flask and APIs", "body": "Flask creates web APIs. @app.route defines a door. /health returns healthy. /api/chat returns AI reply. Frontend calls these doors with fetch."},
            {"title": "Step 3: os.environ - Never Hardcode Secrets", "body": "os.environ.get SECRET_KEY reads secret from .env, not from code. Hardcoding secret means anyone who sees code sees secret."},
            {"title": "Step 4: Logging", "body": "logging.info writes to docker logs. Without logging, you cannot debug. With logging, you see every chat message and error."},
            {"title": "Step 5: Automation Script", "body": "Write check_health.py that uses requests.get http://localhost:7500/health and prints UP or DOWN. Run it every 5 minutes via cron. That is real monitoring."}
        ],
        "labs": ["python --version", "pip install -r requirements.txt", "python app.py"],
        "quiz": [("Why Python for DevOps?", "Easy, huge libraries, works for AWS, Docker, K8s.")],
        "mistakes": "Hardcoding SECRET_KEY."
    },
    "ansible": {
        "title": "Ansible for DevOps Engineers", "emoji": "🤖", "level": "Advanced", "time": "2 Weeks",
        "intro": "Ansible is robot that configures servers via SSH, same way every time.",
        "steps": [
            {"title": "Step 1: What Is Ansible?", "body": "You write a Playbook in YAML that says Install Python, Install Docker, Start VAST AI. Ansible connects via SSH and does it on 100 servers at once."},
            {"title": "Step 2: Inventory", "body": "Inventory is list of servers. One file with IPs. Ansible reads it and knows where to go."},
            {"title": "Step 3: Modules", "body": "Module is a task, like apt, copy, service. You do not write bash, you use modules. Cleaner and safer."},
            {"title": "Step 4: Idempotency", "body": "Idempotency means safe to run twice. If Docker is already installed, Ansible says OK, not error. If you run playbook twice, result is same."},
            {"title": "Step 5: Vault for Secrets", "body": "Never put passwords in playbook. Use Ansible Vault to encrypt secrets."}
        ],
        "labs": ["ansible --version", "ansible all -m ping", "ansible-playbook setup.yml"],
        "quiz": [("Terraform vs Ansible?", "Terraform creates servers, Ansible configures servers.")],
        "mistakes": "Using passwords in playbook."
    }
}

def find_track(text):
    mapping = {"network": "networking", "internet": "networking", "dns": "networking", "port": "networking", "linux": "linux", "ubuntu": "linux", "terminal": "linux", "bash": "bash", "shell": "bash", "script": "bash", "git": "git", "github": "git", "agile": "agile", "scrum": "agile", "lifecycle": "agile", "aws": "aws", "amazon": "aws", "ec2": "aws", "s3": "aws", "azure": "azure", "microsoft": "azure", "docker": "docker", "container": "docker", "image": "docker", "compose": "docker", "dockerfile": "docker", "kubernetes": "kubernetes", "k8s": "kubernetes", "pod": "kubernetes", "terraform": "terraform", "iac": "terraform", "ansible": "ansible", "playbook": "ansible", "python": "python", "automation": "python", "flask": "python", "cicd": "cicd", "jenkins": "cicd", "github actions": "cicd", "pipeline": "cicd", "ci/cd": "cicd"}
    low = text.lower()
    for k, v in mapping.items():
        if k in low:
            return v
    return None

def get_suggestions(topic, step, total_steps):
    if topic is None:
        return ["Teach me Docker", "Teach me Linux", "What is the DevOps roadmap?", "Give me a lab for Kubernetes"]
    s = []
    if step < total_steps - 1:
        s.append("Continue to next step")
    s.append("Go deeper on this step")
    s.append("Give me a real example")
    s.append("Give me a lab for " + topic)
    s.append("Quiz me on " + topic)
    return s

def get_ai_response(user_message, state=None):
    if state is None:
        state = {}
    msg = user_message.strip()
    low = msg.lower()
    topic = state.get("topic")
    step = state.get("step", 0)
    depth = state.get("depth", 1)

    # Continuation intents - keep conversation alive
    if low in ["continue", "next", "yes", "go on", "continue to next step", "next step", "proceed", "ok continue", "continue please"]:
        if topic and topic in TRACKS:
            track = TRACKS[topic]
            if step < len(track["steps"]) - 1:
                step = step + 1
                state["topic"] = topic
                state["step"] = step
                state["depth"] = 1
                s = track["steps"][step]
                reply = "## " + track["emoji"] + " " + track["title"] + " - Step " + str(step + 1) + " of " + str(len(track["steps"])) + "\n\n### " + s["title"] + "\n\n" + s["body"] + "\n\n---\nDo you understand this step? Tell me in your own words, or click Continue."
                return {"reply": reply, "state": state, "suggestions": get_suggestions(topic, step, len(track["steps"])), "topic": topic}
            else:
                reply = "## You finished " + track["title"] + "!\n\nYou completed all " + str(len(track["steps"])) + " steps. You are now ready for the lab. Type: Give me a lab for " + topic + " or Quiz me. Or start a new track: Teach me Kubernetes or Teach me Terraform."
                return {"reply": reply, "state": state, "suggestions": ["Give me a lab for " + topic, "Quiz me on " + topic, "Teach me Kubernetes", "Teach me Terraform"], "topic": topic}
        return {"reply": "What do you want to continue? Tell me a topic, e.g. Teach me Docker, and I will start Step 1.", "state": state, "suggestions": ["Teach me Docker", "Teach me Linux", "Teach me Kubernetes"], "topic": None}

    if low in ["go deeper", "go deeper on this step", "deeper", "explain more", "explain in more detail", "more detail"]:
        if topic and topic in TRACKS:
            track = TRACKS[topic]
            s = track["steps"][step]
            state["depth"] = depth + 1
            reply = "## Deeper Dive - " + s["title"] + " (Depth Level " + str(depth + 1) + ")\n\n" + s["body"] + "\n\n### Senior Insight - Why Seniors Care\n\nJuniors memorise the definition. Seniors understand the trade-off. For this step, the trade-off is: If you skip it, you will break production later and not know why. If you master it, you can debug in minutes while others take hours.\n\n### Common Mistake Here\n\n" + track["mistakes"] + "\n\n### Try This In Your Head\n\nClose your eyes and explain this step to a 15-year-old in 2 sentences. If you cannot, read it again. Then click Continue."
            return {"reply": reply, "state": state, "suggestions": get_suggestions(topic, step, len(track["steps"])), "topic": topic}

    if "example" in low:
        if topic and topic in TRACKS:
            track = TRACKS[topic]
            reply = "## Real Example - " + track["title"] + "\n\nImagine you are at a company and your boss says: Our VAST AI app works on your laptop but crashes on the server. What do you do? You check docker ps, docker logs, curl /health. You find the bug is that the server has no Flask installed. With Docker, you do not have this problem because Flask is inside the Image. That is the real-world example of why " + track["title"] + " matters. Want me to give you a lab to try this yourself?"
            return {"reply": reply, "state": state, "suggestions": ["Continue to next step", "Give me a lab for " + topic, "Quiz me on " + topic], "topic": topic}

    if "quiz" in low:
        if topic and topic in TRACKS:
            track = TRACKS[topic]
            q, a = track["quiz"][0]
            state["quiz_answer"] = a
            state["quiz_q"] = q
            reply = "## Quiz - " + track["title"] + "\n\nQuestion: " + q + "\n\nType your answer in your own words. There is no wrong answer, I will correct you gently. After you answer, I will tell you the model answer and why."
            return {"reply": reply, "state": state, "suggestions": ["I don't know, tell me", "Continue to next step", "Give me another quiz"], "topic": topic}
        return {"reply": "Which topic do you want a quiz on? Say: Quiz me on Docker", "state": state, "suggestions": ["Quiz me on Docker", "Quiz me on Linux"], "topic": None}

    if state.get("quiz_answer") and low not in ["quiz me"]:
        correct = state.get("quiz_answer", "")
        reply = "## Quiz Feedback\n\nYour answer: " + msg + "\n\nModel answer: " + correct + "\n\nIf your answer has the same idea, you got it right, even if words are different. In interviews, ideas matter more than exact words. Want another quiz, or continue learning?"
        state["quiz_answer"] = None
        return {"reply": reply, "state": state, "suggestions": ["Continue to next step", "Quiz me on " + (topic or "Docker"), "Go deeper on this step"], "topic": topic}

    if "lab" in low:
        tkey = find_track(low) or topic
        if tkey and tkey in TRACKS:
            track = TRACKS[tkey]
            labs_text = "\n".join(["- " + c for c in track["labs"]])
            reply = "## Playground Lab - " + track["title"] + "\n\nOpen the Playground below to practice. I will guide you step by step.\n\nCommands to try:\n" + labs_text + "\n\nHint: Start with the first command. If you get stuck, click Hint in the Playground. When you finish, type: I finished the lab, and I will quiz you."
            return {"reply": reply, "state": state, "suggestions": ["I finished the lab", "Give me a hint", "Continue to next step"], "topic": tkey}

    if any(x in low for x in ["roadmap", "learn devops", "job ready", "where to start"]):
        reply = "## DevOps Roadmap - Beginner to Job-Ready (15 Weeks)\n\nStage 1: Networking + Linux (Week 1)\nStage 2: Bash + Git (Week 2)\nStage 3: Python + Docker (Week 3) - You are here with VAST AI\nStage 4: CI/CD (Weeks 4-5)\nStage 5: AWS + Azure (Weeks 6-7)\nStage 6: Kubernetes + Terraform + Ansible (Weeks 8-10)\nStage 7: Monitoring + Real Projects (Weeks 11-13)\nStage 8: CV + Interviews (Weeks 14-15)\n\nWhich stage are you on? Tell me your stage and I will start Step 1 for that track. For example, say Teach me Docker if you are on Stage 3."
        return {"reply": reply, "state": state, "suggestions": ["Teach me Docker", "Teach me Linux", "Teach me Kubernetes"], "topic": None}

    if low in ["hi", "hello", "hey", "yo"]:
        return {"reply": "## Hello! I am VAST AI - Your DevOps Mentor\n\nI do not dump everything at once. I teach step-by-step like ChatGPT and Claude, and I stay with you until you truly understand.\n\nHow it works: I teach Step 1, you say Continue, I teach Step 2, and so on. You can also say Go deeper, Give me an example, Quiz me, or Give me a lab at any time.\n\nWhat do you want to master first? Try: Teach me Docker", "state": state, "suggestions": ["Teach me Docker", "Teach me Linux", "What is the DevOps roadmap?"], "topic": None}

    # NEW TOPIC - Start Step 1, not full dump
    new_topic = find_track(low)
    if new_topic:
        track = TRACKS[new_topic]
        state["topic"] = new_topic
        state["step"] = 0
        state["depth"] = 1
        s = track["steps"][0]
        reply = "## " + track["emoji"] + " " + track["title"] + " - Let's Learn Together\n\n" + track["intro"] + "\n\n---\n\n### Step 1 of " + str(len(track["steps"])) + ": " + s["title"] + "\n\n" + s["body"] + "\n\n---\nTake a moment. Do you understand Step 1? If yes, click Continue. If not, click Go Deeper and I will explain it again in a different way with more examples."
        return {"reply": reply, "state": state, "suggestions": get_suggestions(new_topic, 0, len(track["steps"])), "topic": new_topic}

    # GENERIC FALLBACK - Answer ANY question inside the 13 tracks, not just canned keywords
    # This is the generative part: it builds a detailed answer from the closest track + your question
    closest = topic or "docker"
        # B-FREE: Try real LLM if key exists, else fall through to local brain (free, no crash)
    llm = try_llm_answer(msg, closest)
    if llm:
        return {"reply": llm + "\n\n---\nWant me to go deeper, give you a lab, or quiz you?", "state": state, "suggestions": ["Go deeper on this", "Give me a lab for " + closest, "Quiz me on " + closest], "topic": closest}
    if closest in TRACKS:
        track = TRACKS[closest]
        reply = "## Great Question: " + msg + "\n\nLet me answer this deeply, in the context of " + track["title"] + ".\n\n### 1. Simple Answer (ELI15)\n\nYour question is about " + track["title"] + ". The core idea is: " + track["intro"] + "\n\n### 2. Detailed Explanation - Paragraph By Paragraph\n\nWhen you ask about " + msg + ", you are really asking how it works in real life. In a real company, a DevOps Engineer would not just define it. They would show how it connects to Docker, Linux, Git, and CI/CD. For example, if your question is about " + track["title"] + ", the workflow is: Plan what you need, write the config or code, test it locally with docker ps and curl /health, then push it and let CI/CD deploy it. If it fails, you check docker logs, not guess.\n\n### 3. Real Example\n\nImagine your VAST AI app works on your laptop but not on the server. You run docker ps, see container is unhealthy, run docker logs, find the error is a missing file. You fix the Dockerfile, rebuild, and it works. That is " + track["title"] + " in action.\n\n### 4. Common Mistake Related To Your Question\n\n" + track["mistakes"] + "\n\n### 5. What To Do Next\n\nTell me: Do you want me to go deeper on this exact question, give you a lab to try it, or quiz you on it? I will stay with you until you say you understand."
        return {"reply": reply, "state": state, "suggestions": ["Go deeper on this", "Give me a real example", "Give me a lab for " + closest, "Continue to next step"], "topic": closest}
    return {"reply": "## Great Question: " + msg + "\n\nTell me which track this belongs to: Docker, Linux, Kubernetes, Terraform, AWS, Git, or CI/CD? I will then teach it step-by-step. For now, try: Teach me Docker", "state": state, "suggestions": ["Teach me Docker", "Teach me Linux"], "topic": None}