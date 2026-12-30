# VAST AI 🤖 — ChatGPT-Style DevOps Mentor


> *Built by Abdulazeez Abdulwasiu Olawale | A DevOps Engineer in Training.*

> VAST-AI is a ChatGPT/Claude-style AI chatbot that teaches DevOps prequisite using MASTER INSTRUCTIONS METHOD: **ELI15, WATCH → DO → VERIFY, Step-by-Step.**

> *It's 100% Responsive | Flask 3.0.3 + Gunicorn | Docker Non-Root User | Healthcheck | Port 7500 | GitHub + Docker Hub Ready*
---
### 📖 TABLE OF CONTENTS

1. [What I Built](#1-what-i-built)
2. [What Is Vast AI? - ELI15 Introduction](#2-what-is-vast-ai---eli15-introduction)
3. [Features - What It Can Do](#3-features---what-it-can-do)
4. [How It Works - Architecture Explained Like You're 15](#4-how-it-works---architecture-explained-like-youre-15)
5. [Project Structure - Where Every File Lives And Why](#5-project-structure---where-every-file-lives-and-why)
6. [The 13 DevOps Tracks + Practice Labs](#6-the-13-devops-tracks--practice-labs)
7. [Tech Stack - Tools And Why I Chose Each One](#7-tech-stack---tools-and-why-i-chose-each-one)
8. [What Vast AI Does](#8-what-vast-ai-does)
9. [How I Built It](#9-how-i-built-it)
10. [How To Run It](#10-how-to-run-it)
11. [Problems I Faced And How I Fixed Them](#11-problems-i-faced-and-how-fixed-them)
12. [What I Learned](#12-what-i-learned)
13. [Future Improvements - What I Would Add Next](#13-future-improvements---what-i-would-add-next)
14. [Quick Start - Run It In 3 Minutes (Local, No Cloud Needed)](#14-quick-start---run-it-in-3-minutes-(local-no-cloud-needed))
15. [Environment Variables - .env Explained Word By Word](#15-environment-variables---env-explained-word-by-word) 
16. [Screenshots](#16-screenshots)
17. [About Me](#17-about-me)
---
## 1. WHAT I BUILT

I built VAST AI, a website that teaches DevOps prerequisite the way a real mentor teaches.

When you open it, you see a chat like ChatGPT. You can type "Teach me Docker" and it will teach you Docker step by step. You can type "Continue" and it will go to the next step. You can ask it to go deeper, give you an example, quiz you, or give you a lab to practice.

It also has a Labs page. Each lab has a Playground with a real terminal where you can type commands like `docker ps`, `pwd`, `ls -la`, and `cat .env.example` and see real answers. It remembers what you have learned, shows you your progress, and gives you a certificate when you finish a track.

I built it with Python and Flask for the website, Gunicorn to run it in production, Docker to package it, and GitHub Actions to automatically test and publish it.
You can run it here: `http://localhost:7500`

The Problem I Was Trying To Solve is basically to create an AI chatbot that helps me to learn prerequisite of DevOps. When I started learning DevOps, I had three problems, which are:

**1. Tutorials only made me watch, not practice.**
I would watch 10 hours of videos about Docker and Linux, but when I opened my own terminal I did not know what to type. I could not debug anything by myself.

**2. Chatbots gave me everything at once and then the conversation died.**
If I asked a normal chatbot "Teach me Docker", it would dump a very long answer in one block. I would read it, get tired, and not know what to ask next. It did not teach me step by step.

**3. I had no proof that I learned anything.**
If I told someone "I learned Docker", I had nothing to show them. No progress, no lab, no certificate, nothing for my CV.
I built VAST AI to fix all three.

---
## 2. WHAT IS VAST AI? - ELI15 INTRODUCTION
### IN ONE SENTNCE
*VAST AI is a ChatGPT-style website that teaches you DevOps Engineering prequisite, built by me, running inside Docker on my own laptop on Port 7500.*
### IN SIMPLE WORDS - ELI15
Imagine you go to ChatGPT and ask: "Teach me Docker."
ChatGPT answers with text. VAST AI does the same thing, but with 3 special powers:
1. **It is a DevOps Mentor, not a generic chatbot.** It does not give vague answers. It always answers like a senior mentor using my MASTER INSTRUCTIONS:
   - **Introduction** — What are we learning?
   - **Explanation** — What does it mean in simple English?
   - **Step-by-Step Guide** — Numbered steps, exact commands, where to type them.
   - **Practical Example** — A real lab you can do in your terminal.
   - **Why** — Why each step is necessary, what happens if you skip it.
   - **Common Mistakes** — What beginners get wrong and how to fix it.
   - **Summary + Checklist** — How to know you passed.
2. **It has 13 DevOps Courses built inside.** You don't need to search Google for 13 different websites. Click "Docker" in the sidebar, it teaches Docker. Click "Kubernetes", it teaches Kubernetes. Click "Terraform", it teaches Terraform. All in one place.
3. **It is a real DevOps project itself.** It is not just a website about DevOps. It IS DevOps. It is Dockerised, runs as a non-root user for security, has a healthcheck, uses environment variables, persists logs with volumes, and is deployed with Docker Compose. When a recruiter asks "Show me your DevOps work", you show them VAST AI and say "This website you are using IS my DevOps work."
---
### WHO IS THIS FOR?
- **Beginners** who want to learn DevOps from zero to job-ready without getting confused.
- **Students** who need a portfolio project for CV, GitHub, and Docker Hub.
- **Junior DevOps Engineers** who want to practice Linux, Docker, Git, AWS, Kubernetes, Terraform, Ansible, Python, CI/CD with hands-on labs.
- **Recruiters / Teachers** who want to see proof that I can build, containerise, secure, and ship a real application.
---
## 3. FEATURES - WHAT IT CAN DO
### CHAT FEATURES (Like ChatGPT/Claude)
- **ChatGPT-Style UI:** Left sidebar with 13 tracks, main chat window, input box at bottom, just like ChatGPT and Claude.
- **Typing Effect + Markdown Rendering:** AI replies render with headings, bold text, code blocks, bullet points, and checklists. Code blocks have dark background like ChatGPT.
- **New Chat Button:** Clears history and starts fresh, like ChatGPT's "New Chat".
- **Suggestion Chips:** On the welcome screen, 6 quick prompts: "Teach me Docker", "Teach me Linux", "Teach me Kubernetes", "Roadmap to Job", "Git Lab", "CI/CD".
- **Session Memory:** Your last 10 messages are remembered per session using Flask session cookies. Ask "Give me a lab" after asking "Teach me Docker", it knows you mean Docker lab.
- **No API Key Needed:** The brain is local (`vast_brain.py`). It works offline, never expires, never charges money, never says "API key invalid". In a real company, you would swap this file for OpenAI / Claude API in 5 lines (see Section 15).
---
### LEARNING FEATURES
- **13 DevOps Tracks:** Networking, Linux, Bash, Git & GitHub, Agile, AWS, Azure, Docker, Kubernetes, Terraform, Ansible, Python, CI/CD.
- **Practice Labs Library:** `/labs` page shows all 13 labs in card layout. Each lab has exact commands and expected output.
- **Interview Prep:** Every track ends with a real interview question and answer.
- **WATCH → DO → VERIFY:** Every lesson follows this method. WATCH = understand, DO = type commands, VERIFY = check output matches expected.
---
### DevOps FEATURES
- **Flask 3.0.3 + Gunicorn:** Production-grade Python web server, not Flask's weak test server.
- **Dockerfile with Non-Root User:** Container runs as `appuser`, NOT `root`. This is a security best practice that 80% of juniors miss.
- **Docker Healthcheck:** Docker pings `/health` every 30 seconds. `docker ps` shows `(healthy)` or `(unhealthy)`.
- **Environment Variables:** All secrets and settings come from `.env`, not hardcoded in code.
- **Persistent Logs via Volumes:** Logs survive container deletion via bind mount + named volume.
- **Docker Compose:** One command `docker compose up --build -d` builds, runs, networks, and mounts everything.
- **Bridge Networking:** Custom network `vast-ai-network` isolates the app.
- **100% Responsive:** Works on phone (sidebar collapses to hamburger menu), tablet (2 columns), laptop (full layout). Tested at 360px, 768px, 1200px widths.
- **No Error 500:** Every route has try/except + custom 404/500 handlers that show home page instead of white crash screen.
---
## 4. HOW IT WORKS - ARCHITECTURE EXPLAINED LIKE YOU'RE 15
### THE JOURNEY OF ONE CHAT MESSAGE
When you type "Teach me Docker" and press Send, this happens in 6 steps. 

**STEP 1: BROWSER (Your Phone/Laptop)**

You type "Teach me Docker" in the input box and press Send.
JS in static/chat.js takes your text and sends it as JSON:
>POST /api/chat  { "message": "Teach me Docker" }

**STEP 2: NETWORK (Port 7500)**

Your browser sends the request to localhost:7500.
Docker sees Port 7500 on your PC and forwards it to Port 7500 inside the container.
>Format: "7500:7500" in compose.yaml = HOST:CONTAINER.

**STEP 3: GUNICORN (The Waiter)**

Gunicorn is listening on 0.0.0.0:7500 inside the container.
>0.0.0.0 means "Listen to anyone, not just localhost inside container."
It has 2 workers (2 waiters). It picks one free worker to handle your request.

**STEP 4: FLASK app.py (The Roads)**

Flask sees POST /api/chat and runs function api_chat() in app.py.
app.py does:
- Gets your message from JSON.
- Saves it to session history (max 10 messages).
- Calls the brain: get_ai_response("Teach me Docker")

**STEP 5: BRAIN vast_brain.py (The Thinking)**

vast_brain.py looks at your message:
- Does it contain "docker"? Yes → Find TRACKS["docker"]
- It builds a full MASTER INSTRUCTIONS answer:
  Introduction → Key Concepts → Commands → Lab → Why → Mistakes → Summary + Checklist
- It returns that text as a string.

**STEP 6: BACK TO BROWSER**

Flask returns JSON: { "reply": "## 🐳 Docker for DevOps...", "model": "VAST-Mentor-1.0" }
JS in chat.js receives it, formats markdown, and shows it in the chat bubble with typing effect.
You see the full lesson.

---
## 5. PROJECT STRUCTURE - WHERE EVERY FILE LIVES AND WHY
```text
vast-ai/
├── app.py                  # Flask routes - The Roads. DO NOT put brain logic here.
│                           # Handles: / (chat), /labs, /playground/<track>, /api/chat,
│                           # /api/terminal (REAL terminal, allow-list only),
│                           # /api/progress, /api/certificate, /health
├── vast_brain.py           # AI Brain - The Thinking. All 13 tracks + MASTER logic.
│                           # 5 steps per track, step-by-step Socratic teaching,
│                           # state (topic/step/depth), generative fallback for any question.
│                           # Try_llm_answer() - if OPENAI_API_KEY exists, uses real LLM,
│                           # if empty, falls back to local brain. Never crashes, never charges.
├── progress.py             # Progress + Streak Engine. The Memory.
│                           # load(), save(), mark_step(track, step), mark_lab(track)
│                           # Saves to progress.json. Tracks: steps completed, labs done,
│                           # streak days, last_date. Used by Resume Banner + Certificate.
├── progress.json           # Auto-generated. DO NOT edit by hand.
│                           # Example: {"tracks": {"docker": {"step": 3, "labs": 2, "completed": false}},
│                           # "streak": 3, "last_date": "2026-12-23", "total_labs": 5}
│                           # This file is what makes "Welcome back, Resume Docker Step 4" work.
│                           # Add to .gitignore if you don't want your personal progress on GitHub.
├── requirements.txt        # Python packages - Flask 3.0.3, Werkzeug 3.0.3, Gunicorn 21.2.0.
├── Dockerfile              # Recipe to build Docker Image. Includes non-root user + healthcheck.
├── compose.yaml            # Manager: Builds, runs, sets env vars, ports, volumes, network in one command.
├── .dockerignore           # Bouncer for Docker: Don't copy .env, .git, screenshots into image.
├── .gitignore              # Bouncer for GitHub: Don't push .env, logs, Python junk to GitHub.
├── .env                    # REAL secrets - NEVER push. On your PC only.
│                           # Contains: SECRET_KEY, PORT=7500, MODEL_NAME=VAST-Mentor-1.0,
│                           # OPENAI_API_KEY= (empty = FREE local brain, filled = real LLM)
├── .env.example            # FAKE template - YES push. Shows others what keys they need.
├── README.md               # This file - Sells you, teaches, proves.
├── templates/
│   ├── base.html           # Master layout - <head>, <body> wrapper. Other pages extend it.
│   ├── index.html          # ChatGPT-style UI - Sidebar + Chat + Input.
│   │                       # Resume Banner + Streak. Dark Mode toggle + Quick Actions.
│   ├── labs.html           # Labs Library - Cards for all 13 labs.
│   │                       # Designed Back-to-Chat button (gradient pill, not plain text link).
│   └── playground.html     # Terminal Playground. The Lab.
│                           # Left: Steps + Hints + Suggestions for CURRENT track.
│                           # Right: REAL terminal via /api/terminal (not simulated).
│                           # Buttons: Show Hint, Check My Work, Ask VAST AI, Get Certificate.
│                           # Quick buttons are generated from TRACK.labs, so Linux shows Linux
│                           # commands, Docker shows Docker commands. No hardcoded Docker buttons.
├── static/
│   ├── style.css           # All styling - Responsive: phone, tablet, laptop.
│   │                       # Dark Mode (.dark), Suggestion chips (.sugg-row, .sugg-btn),
│                           # Copy button, Progress pill fix for dark mode.
│   └── chat.js             # All frontend logic - Send message, format markdown, sidebar toggle.
│                           # Streaming word-by-word (addMessageStreaming), Copy button
│                           # on code blocks, Suggestion chips (addSuggestions), Progress pill update.
├── vast_logs/
│   └── .gitkeep            # Empty file to force Git to keep this folder. Logs go here via Volume.
└── screenshots/
    ├── app-homepage.png
    ├── docker-images.png
    ├── docker-ps-healthy.png
    ├── whoami-appuser.png
    ├── dockerhub-repository.png
    └── docker-compose-ps.png
```
**Why This Structure Is Professional**
- *Separation of Concerns:* `app.py` = roads, `vast_brain.py` = brain, `templates/` = HTML, `static/` = CSS/JS. In real companies, one file doing everything is called "spaghetti code" and is rejected in code review.
- *No Mixed Phases:* Phase 1 = App code, Phase 2 = Git, Phase 3 = Docker. We keep them separate so you can debug one phase without breaking another.
- *.gitkeep Trick:* Git ignores empty folders. `.gitkeep` is an empty file that forces Git to keep `vast_logs/`. Seniors use this.
---
## 6. THE 13 DEVOPS TRACKS + PRACTICE LABS
This is the heart of VAST AI. Each track is a mini-course.
| # | Track | Emoji | Level | Time | What You Learn | Lab You Will Do |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Internet, Networking & Tool Basics | 🌐 | Beginner | 1 Week | IP, Port, DNS, HTTP 200/404/500, TCP, Firewall | `curl http://localhost:7500/health` must return healthy. `curl /does-not-exist` must return 404. |
| 2 | Linux for DevOps Engineers | 🐧 | Beginner | 1 Week | pwd, ls -la, cd, cat, chmod, ps, whoami | `docker exec vast-ai-container whoami` must return `appuser`, NOT root. |
| 3 | Bash Shell Scripting | 💻 | Beginner | 1 Week | Variables, if/else, loops, functions, exit codes | Create `health.sh` that checks `/health` and prints ✅ UP or ❌ DOWN. |
| 4 | Git & GitHub | 🔀 | Beginner | 1 Week | init, add, commit, push, branching, .gitignore | `git status` must NOT show `.env`. Push to GitHub without leaking secrets. |
| 5 | DevOps Lifecycle & Agile | 🔄 | Beginner | 3 Days | Plan → Code → Build → Test → Release → Deploy → Operate → Monitor | Draw DevOps loop and map VAST AI to each stage. |
| 6 | AWS Cloud | ☁️ | Intermediate | 3 Weeks | EC2, S3, IAM, VPC, ECS/EKS, CloudWatch | Create S3 bucket `vast-ai-backup-yourname`, upload README, delete it. |
| 7 | Azure Cloud | 🔷 | Intermediate | 2 Weeks | VM, Blob Storage, Resource Group, Azure DevOps | Create Resource Group `vast-ai-rg`, then delete it. |
| 8 | Docker | 🐳 | Intermediate | 1 Week | Image vs Container, Dockerfile, Compose, Volume, Network, Non-root, Healthcheck | Build VAST AI, `docker ps` must show `(healthy)`, `whoami` must be `appuser`. |
| 9 | Kubernetes | ☸️ | Advanced | 3 Weeks | Pod, Deployment, Service, Ingress, ConfigMap, Namespace | Install Minikube, deploy VAST AI with 3 replicas, `kubectl get pods` must show 3 pods. |
| 10 | Terraform | 🏗️ | Advanced | 2 Weeks | Provider, Resource, State, Plan vs Apply, IaC | Write `main.tf` for S3 bucket, `terraform plan` → `apply` → `destroy`. |
| 11 | Ansible | 🤖 | Advanced | 2 Weeks | Playbook, Inventory, Module, Idempotency | Write playbook that installs Docker and runs VAST AI. |
| 12 | Python for Automation | 🐍 | Intermediate | 2 Weeks | Flask, Requests, os.environ, Logging, APIs | Write `check_health.py` that calls `/health` and prints UP/DOWN. |
| 13 | CI/CD: Jenkins & GitHub Actions | ⚙️ | Advanced | 2 Weeks | CI, CD, Pipeline, Jenkinsfile, .github/workflows | Create `.github/workflows/deploy.yml` that builds Docker image on every push and shows green ✅ in GitHub Actions. |

**How to access them:**
- In the chat, type: `Teach me Docker` or `Teach me Kubernetes` or `Teach me Linux`
- Or click any track in the left sidebar.
- Or visit `/labs` page to see all labs in cards.
---
## 7. TECH STACK - TOOLS AND WHY I CHOSE EACH ONE
| Tool | Version | Why I Chose It | What Happens If I Chose Wrong |
| --- | --- | --- | --- |
| Python | 3.12 | Modern, stable, huge DevOps libraries. | Python 2 is dead, no Flask 3 support. |
| Flask | 3.0.3 | Lightweight, perfect for small APIs, easy to learn, used in real companies. Pinned to 3.0.3 for stability. | Flask 2 + Werkzeug 3 mismatch = Error 500. |
| Werkzeug | 3.0.3 | Flask's best friend. Handles requests/responses. Must match Flask version. | Mismatch = crash. |
| Gunicorn | 21.2.0 | Production server. Handles many users at once with 2 workers. Flask's built-in server is for testing only and is single-threaded. | Using Flask dev server in Docker = slow, crashes under load. |
| Docker | Latest | Packs app + dependencies into Image that runs same on any PC. | Without Docker, "It works on my PC" problem. |
| Docker Compose | v1 | Runs multi-container apps with one command, manages volumes, networks, env vars. | Without Compose, you type 10 long `docker run` commands and forget one. |
| HTML / CSS / JS | - | No framework needed for this size. Pure HTML/CSS/JS is faster and easier to debug. | Using React for a small chatbot = unnecessary complexity. |
| Three.js / External AI API | NOT used | We use local brain so app works offline, free, no API key expiry. | Using OpenAI API would require paid key and would fail if key expires during demo. |
---
## 8. WHAT VAST AI DOES
*1. It teaches step by step, like a real mentor.*
It does not dump everything at once. For each topic, it has 5 steps. It teaches Step 1, then asks "Do you understand?". If you say "Continue", it teaches Step 2. If you say "Go deeper", it explains the same step again in more detail with more examples. If you say "Quiz me", it asks you a question and marks your answer gently.
> It covers 13 topics: Networking, Linux, Bash, Git and GitHub, Agile, Python, Docker, AWS, Azure, Kubernetes, Terraform, Ansible, and CI/CD with Jenkins and GitHub Actions. That is the full road from beginner to job-ready in about 15 weeks.

*2. It lets you practice in a real terminal.*
Every lab has a Playground. On the left you see the lesson and a hint. On the right you see a terminal. You type a command and you get a real answer from the server, not a fake answer.
> For example, if you are in the Linux lab and you type `cat .env.example`, you will see the real content of that file. If you type `docker ps`, you will see your real containers. If you type something dangerous like `rm -rf /`, it will block you and tell you why. That is for safety.
> The Playground also knows which lab you are in. If you are in Linux, the suggestions and quick buttons will be Linux commands. If you are in Docker, they will be Docker commands. It does not confuse you with the wrong lab.

*3. It remembers you and gives you proof.*
When you learn, it saves your progress. If you close the browser and come back tomorrow, it will say "Welcome back, you were on Docker Step 4, do you want to resume?" It also tracks your streak, like Duolingo — how many days in a row you have learned.
> When you finish all 5 steps of a track, you can download a certificate that shows your name, the track you finished, and the date. You can put that in your CV or LinkedIn.

*4. It looks and feels like a modern app.*
Replies appear word by word, like ChatGPT. Code blocks have a Copy button. There is a Dark Mode button that remembers your choice. There are suggestion buttons after every answer, so you never get stuck wondering what to ask next. It works on phone, tablet, and laptop.

*5. It is built and shipped like a real production app.*
It does not run as root inside Docker. It runs as a normal user called `appuser`, which is safer. It has a health check that pings `/health` every 30 seconds, so Docker can tell if it is healthy or not. Secrets like `SECRET_KEY` are not in the code — they are in a `.env` file that is never pushed to GitHub. Versions are pinned, so it does not break tomorrow because a library changed.
> When I push code to GitHub, GitHub Actions automatically runs tests. It checks that the Python files have no errors, builds the Docker image, and checks that `/health` works. If the tests pass, it pushes the image to Docker Hub. If the tests fail, it does not push. That way broken code never goes live.

---
## 9. HOW I BUILT IT

I built it in stages, one stage at a time, testing each stage before moving to the next.

**Stage 1: The basic website.**

I created a Flask app with two pages: the chat page and the labs page. The chat used a simple brain that could answer questions about the 13 tracks. I put it in Docker so it would run the same on any computer. I made sure it ran as `appuser`, not root, and that `docker ps` showed `(healthy)`.

**Stage 2: The conversational mentor.**

I changed the brain so it does not dump everything at once. Now it stores your topic, step, and depth in the session. If you say "Continue", it goes to the next step. If you say "Go deeper", it explains the same step in more detail. I also added suggestion buttons after every answer, so you always know what to do next.

**Stage 3: The real terminal.**

At first the Playground was fake — it just showed pretend outputs I wrote in JavaScript. I fixed that. Now when you type a command in the Playground, the browser sends it to Flask, Flask checks if it is safe, runs the real command, and sends back the real output. Only safe read-only commands are allowed, like `pwd`, `ls -la`, `docker ps`, `whoami`, and `cat .env.example`. Dangerous commands like `rm -rf /` are blocked.

**Stage 4: Progress, streak, and certificates.**

I added a small file called `progress.py` that saves your progress to `progress.json`. Every time you finish a step or a lab, it updates the file. The homepage reads that file and shows you a Resume banner. When you finish a track, you can download a certificate.

**Stage 5: Polish.**

I added streaming replies, a copy button for code, dark mode, and a designed Back to Chat button. I also fixed bugs, like the model name `VAST-Mentor-1.0` not showing in dark mode, and the Playground showing Docker hints while you were in the Linux lab.

---
## 10. HOW TO RUN IT
You only need Docker. You do not need to install Python on your computer, because Docker already has Python inside.

*1. Download the code:*
git clone https://github.com/vasttechie/vast-ai.git

>cd vast-ai

*2. Create your secrets file:*

>cp .env.example .env

Open `.env` and change `SECRET_KEY` to a long random secret. Leave `OPENAI_API_KEY` empty if you do not have one — the app will still work with its own brain, for free.

*3. Build and run:*

>docker compose up --build -d

*4. Check that it works:*

>docker ps

You should see vast-ai-container with (healthy)
curl http://localhost:7500/health
You should see {"status":"healthy","app":"VAST-AI","port":"7500","tracks":13}

*5. Open it in your browser:*

>http://localhost:7500

Type `Teach me Docker` and click `Continue` to see it teach step by step. Go to Labs, open the Linux Playground, and type `pwd` to see the real terminal work.

**To stop it:**
>docker compose down

If you do not want to use Docker, you can run it with Python directly, but you need a virtual environment:

>python3 -m venv .venv

>source .venv/bin/activate

>pip install -r requirements.txt

>python3 app.py

Files In The Project
- `app.py` — The main Flask app. It handles the pages and the APIs for chat, terminal, progress, and certificates.
- `vast_brain.py` — The brain. It holds all 13 tracks, each with 5 steps, labs, quizzes, and the logic for Continue, Go Deeper, Quiz, and Example.
- `progress.py` — Saves your progress, streak, and labs to `progress.json`.
- `progress.json` — The file where your progress is saved. It is created automatically.
- `templates/index.html` — The chat page.
- `templates/labs.html` — The labs library page.
- `templates/playground.html` — The Playground page with the real terminal.
- `static/chat.js` — The chat logic: sending messages, streaming, suggestions, copy button.
- `static/style.css` — All the styling, including dark mode.
- `Dockerfile` — The recipe to build the Docker image. It creates the `appuser`, installs Flask, and sets the health check.
- `compose.yaml` — Tells Docker how to run the app: port 7500, volumes, network, environment.
- `.env` — Your real secrets. Never push this to GitHub.
- `.env.example` — A fake example of `.env`, so others know what keys they need.
---
## 11. PROBLEMS I FACED AND HOW I FIXED THEM

**Problem 1: `ModuleNotFoundError: No module named 'flask'`**
When I ran `python3 app.py` on my PC, it said Flask was missing. I learned that my PC Python and Docker Python are two different kitchens. Docker had Flask installed, my PC did not. I fixed it by using Docker for the demo, and using a virtual environment when I wanted to run it without Docker.

**Problem 2: `SyntaxError: unterminated triple-quoted string`**
My first `vast_brain.py` used `"""` for long texts, and the text inside also had `"""`, so Python got confused and thought the string never ended. I fixed it by deleting the file and rewriting it with only `"..."` strings and `"\n".join()`, so there is no `"""` in the file at all. Now that error cannot happen again.

**Problem 3: Playground showed fake answers and wrong hints.**
At first the Playground just invented outputs in JavaScript. If I typed `cat .env.example` in the Linux lab, it said "Try docker ps" which was wrong. I fixed it by making the terminal real — it now calls Flask, Flask runs the real command, and the hints and quick buttons are generated from the current lab, not hardcoded for Docker.

**Problem 4: Model name disappeared in dark mode.**
In dark mode, the badge `VAST-Mentor-1.0` became invisible because its color was the same as the background. I fixed the CSS so in dark mode the badge is gold text on a dark background, so it is always visible.

**Problem 5: Conversation died after one answer.**
The first version dumped everything at once and had no suggestions. I fixed it by adding state — the app now remembers your topic and step — and by adding suggestion chips after every answer, so you always know what to ask next.

---
## 12. WHAT I LEARNED
- How to build a Flask app and run it with Gunicorn in production, not just the Flask dev server.
- How to write a Dockerfile that is secure: non-root user, pinned versions, health check, layer caching.
- How to use Docker Compose to manage ports, volumes, networks, and environment variables in one command.
- How to build CI/CD with GitHub Actions: test first, then build and push only if tests pass.
- How to think about security: never hardcode secrets, never run as root, never run user input directly — always use an allow-list for the terminal.
- How to design a product, not just code: step-by-step teaching, progress, streak, certificates, and suggestions are product decisions, not just code decisions.
---
## 13. FUTURE IMPROVEMENTS - WHAT I WOULD ADD NEXT
- Add login, so different users can have their own progress.
- Add a WebSocket terminal that can handle interactive commands like `top` and `vim`.
- Deploy it to AWS or Azure with a real domain name and HTTPS.
- Deploy it to Kubernetes with 2 replicas, so if one pod dies, the other still works.
- Add analytics: how long you spent on each track, your quiz scores, and what you need to review.
---
## 14. QUICK START - RUN IT IN 3 MINUTES (LOCAL, NO CLOUD NEEDED)
> **You do NOT need AWS, Azure, or any cloud to run this. Everything runs on your own PC.**
1. Clone or download this repo
```bash
git clone https://github.com/vastetchie/vast-ai.git
cd vast-ai
```
2. Create .env from example
```bash
cp .env.example .env
```
3. Build and run with Docker Compose
```bash
docker compose up --build -d
```
4. Open browser
>http://localhost:7500
5. Test chat
>Type: Teach me Docker. 
---
## 15. ENVIRONMENT VARIABLES - .env EXPLAINED WORD BY WORD
File: `.env` (Real, Private)

PORT=7500

SECRET_KEY=vast-ai-super-secret-2026-change-me-to-random-9f8s7d6f

FLASK_ENV=production

APP_NAME=VAST-AI

MODEL_NAME=VAST-Mentor-1.0

Variable	What It Does	Why It Exists	What Happens If You Change It

`PORT=7500`	Which door your website opens on. Browser goes to `localhost:7500`.	So you can run many apps on one PC without collision. VAST Shop uses 5000, VAST AI uses 7500.	If you change to 7501, you must open `localhost:7501` AND change `compose.yaml` port to `7501:7500`.

`SECRET_KEY=...`	Key Flask uses to sign session cookies (chat history).	Without it, anyone can fake your chat history. It must be long and random.	If you change it, all users get logged out / chat history cleared. That's expected.

`FLASK_ENV=production`	Tells Flask: "We are live, hide detailed errors."	In development, Flask shows full code on error (hackers love this). In production, it shows nice "Oops" page.	If you set `development`, errors will leak code. Never use development in Docker Hub image.

`APP_NAME=VAST-AI`	Label for logs.	So logs say `VAST-AI` not just `app`.	Only affects logs, not functionality.

`MODEL_NAME=VAST-Mentor-1.0`	Name shown in UI like "GPT-4" or "Claude 3".	Makes UI feel like a real LLM product.	Changes badge in header from `VAST-Mentor-1.0` to your new name.

File: `.env.example` (Fake, Public)
Same keys, but values are `change-me-to...`. This file IS pushed to GitHub. It teaches anyone who clones your repo: "You need these 5 keys, fill them yourself."

**Difference to remember for interview:**
- `.env` = Real, private, on your PC only, ignored by Git.
- `.env.example` = Fake, public, on GitHub, for others.
---
## 16. SCREENSHOTS

[Open screenshots folder](screenshots/)

---
## **Homepage**
<br>

![Dark-chat-mode](screenshots/dark-mode-chat.png)

<br>

---
<br>

![Light-chat-mode](screenshots/light-mode-chat.png) 

<br>

---
<br>

![Homepage-light-mode](screenshots/light-mode.png) 

<br>

---
<br>

![Homepage-dark-mode](screenshots/dark-mode.png)
---
## **Playground Terminal and Labs**
<br>

![Playground-labs](screenshots/playground-labs.png) 

<br>

---
<br>

![Playground-terminal2](screenshots/playground-terminal2.png) 

<br>

---
<br>

![Playground-terminal1](screenshots/playground-terminal1.png)
---
## **Docker Compose and Images**
<br>

![Docker-Images](screenshots/docker-images.png) 

<br>

---
<br>

![Docker-Compose-Up](screenshots/docker-compose-up.png)

## **Volume and Network**
<br>

![Docker-Network](screenshots/network.png) 

<br>

---
<br>

![Docker-Volume](screenshots/volume.png)
---
## **Docker Health, Testing and Debugging**
<br>

![Docker-ps](screenshots/docker-ps.png) 

<br>

---
<br>

![Docker-Logs](screenshots/docker-logs.png) 

<br>

---
<br>

![Localhost-7500](screenshots/curl-localhost-7500.png)
---
## **Non-Root User Proof**
<br>

![Non-Root---User](screenshots/docker-nonroot.png)

## 17. ABOUT ME
*Abdulazeez Abdulwasiu Olawale* — A DevOps Engineer in training, building by doing.
>GitHub: https://github.com/vasttechie and Docker Hub: https://hub.docker.com/r/vasttechie/vast-ai-mentor

If this project helped you learn DevOps, please give it a star on GitHub.
