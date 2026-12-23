import os
import logging
import subprocess
from datetime import datetime
from flask import Flask, render_template, request, jsonify, session
from vast_brain import get_ai_response, TRACKS, SYSTEM_PROMPT
from progress import load as load_progress, mark_step as mark_step_fn, mark_lab as mark_lab_fn
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "vast-ai-fallback-secret")
app.config['SESSION_PERMANENT'] = True
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("VAST-AI")
@app.route("/")
def home():
    try:
        return render_template("index.html", tracks=TRACKS, model=os.environ.get("MODEL_NAME", "VAST-Mentor-1.0"))
    except Exception as e:
        logger.error(f"Home error: {e}")
        return "VAST AI is loading...", 200
@app.route("/labs")
def labs():
    return render_template("labs.html", tracks=TRACKS)
@app.route("/playground/<track_key>")
def playground(track_key):
    track = TRACKS.get(track_key)
    if not track:
        return render_template("index.html", tracks=TRACKS), 404
    return render_template("playground.html", track=track, track_key=track_key, tracks=TRACKS)
@app.route("/api/chat", methods=["POST"])
def api_chat():
    try:
        data = request.get_json(force=True, silent=True) or {}
        user_msg = data.get("message", "").strip()
        if not user_msg:
            return jsonify({"reply": "Please type a question.", "suggestions": ["Teach me Docker", "Teach me Linux"]}), 400
        state = session.get("vast_state", {"topic": None, "step": 0, "depth": 1})
        result = get_ai_response(user_msg, state)
        session["vast_state"] = result.get("state", state)
        session.modified = True
        # Auto-save progress when user advances step
        if result.get("topic") and result.get("state", {}).get("step") is not None:
            try:
                mark_step_fn(result.get("topic"), int(result.get("state", {}).get("step", 0)))
            except Exception:
                pass
        logger.info(f"CHAT: {user_msg[:100]} | topic={result.get('topic')}")
        return jsonify({"reply": result["reply"], "suggestions": result.get("suggestions", []), "topic": result.get("topic"), "model": os.environ.get("MODEL_NAME", "VAST-Mentor-1.0")}), 200
    except Exception as e:
        logger.error(f"Chat error: {e}")
        return jsonify({"reply": "Sorry, I recovered. Please ask again, e.g. Teach me Docker", "suggestions": ["Teach me Docker", "Teach me Linux"]}), 200
@app.route("/api/tracks")
def api_tracks():
    return jsonify({"tracks": TRACKS}), 200
@app.route("/api/clear", methods=["POST"])
def api_clear():
    session["vast_state"] = {"topic": None, "step": 0, "depth": 1}
    return jsonify({"status": "cleared"}), 200
@app.route("/health")
def health():
    return jsonify({"status": "healthy", "app": "VAST-AI", "model": os.environ.get("MODEL_NAME", "VAST-Mentor-1.0"), "port": os.environ.get("PORT", "7500"), "tracks": len(TRACKS), "time": datetime.now().isoformat()}), 200
ALLOWED_COMMANDS = {
    "pwd": ["pwd"],
    "ls -la": ["ls", "-la"],
    "ls": ["ls", "-la"],
    "whoami": ["whoami"],
    "docker ps": ["docker", "ps"],
    "docker images": ["docker", "images"],
    "docker logs": ["docker", "logs", "vast-ai-container", "--tail", "20"],
    "docker volume ls": ["docker", "volume", "ls"],
    "docker network ls": ["docker", "network", "ls"],
    "git status": ["git", "status"],
    "git log": ["git", "log", "--oneline", "-5"],
    "cat .env.example": ["cat", ".env.example"],
    "ps aux": ["ps", "aux"],
    "curl health": ["curl", "-s", "http://localhost:7500/health"],
}
@app.route("/api/terminal", methods=["POST"])
def api_terminal():
    try:
        data = request.get_json(force=True, silent=True) or {}
        user_cmd = data.get("command", "").strip()
        if not user_cmd:
            return jsonify({"output": "Please type a command."}), 400
        low = user_cmd.lower()
        # Block dangerous commands - allow only | grep pattern
        dangerous = ["rm ", "rm -", "sudo", "passwd", "shadow", "mkfs", "dd ", "shutdown", "reboot", "`", "$(", ";", "&&", ">", ">>"]
        for b in dangerous:
            if b in low:
                return jsonify({"output": "Blocked for safety: " + user_cmd + "\nThis command is not allowed in Playground. Try: pwd, ls -la, docker ps, whoami, curl /health"}), 403
        if user_cmd in ALLOWED_COMMANDS:
            result = subprocess.run(ALLOWED_COMMANDS[user_cmd], capture_output=True, text=True, timeout=5, cwd=".")
            out = result.stdout or result.stderr or "(no output)"
            return jsonify({"output": out, "real": True}), 200
        if "ps aux | grep" in low:
            word = user_cmd.split("grep")[-1].strip()
            if not word or len(word) > 20:
                return jsonify({"output": "Usage: ps aux | grep gunicorn"}), 400
            r1 = subprocess.run(["ps", "aux"], capture_output=True, text=True, timeout=5)
            lines = [l for l in r1.stdout.splitlines() if word in l]
            return jsonify({"output": "\n".join(lines) if lines else "No process found for: " + word, "real": True}), 200
        if low.startswith("cat ") and ".." not in low:
            fname = user_cmd[4:].strip().split()[0]
            allowed_files = ["app.py", "vast_brain.py", ".env.example", "Dockerfile", "compose.yaml", "requirements.txt", "README.md"]
            if fname in allowed_files:
                r = subprocess.run(["cat", fname], capture_output=True, text=True, timeout=5)
                return jsonify({"output": r.stdout[:2000] or r.stderr, "real": True}), 200
            return jsonify({"output": "Only these files allowed: " + ", ".join(allowed_files)}), 403
        if low.startswith("echo "):
            return jsonify({"output": user_cmd[5:] + "\nEcho prints text.", "real": True}), 200
        if low.startswith("curl ") and "localhost:7500/health" in low:
            r = subprocess.run(["curl", "-s", "http://localhost:7500/health"], capture_output=True, text=True, timeout=5)
            return jsonify({"output": r.stdout or r.stderr, "real": True}), 200
        return jsonify({"output": "Command not in Playground allow-list: " + user_cmd + "\n\nAllowed: pwd, ls -la, whoami, docker ps, docker images, docker logs, git status, git log, cat .env.example, ps aux | grep <word>, curl /health, echo <text>\n\nTry one of those, or ask VAST AI in Chat to explain: " + user_cmd}), 200
    except Exception as e:
        logger.error(f"Terminal error: {e}")
        return jsonify({"output": "Terminal error: " + str(e)}), 200
@app.route("/api/progress")
def api_progress():
    return jsonify(load_progress()), 200
@app.route("/api/progress/step", methods=["POST"])
def api_progress_step():
    data = request.get_json(force=True, silent=True) or {}
    track = data.get("track", "docker")
    step = int(data.get("step", 0))
    return jsonify(mark_step_fn(track, step)), 200
@app.route("/api/progress/lab", methods=["POST"])
def api_progress_lab():
    data = request.get_json(force=True, silent=True) or {}
    track = data.get("track", "docker")
    return jsonify(mark_lab_fn(track)), 200
@app.route("/api/certificate/<track_key>")
def api_certificate(track_key):
    d = load_progress()
    t = d.get("tracks", {}).get(track_key, {"step": 0, "labs": 0, "quiz": 0, "completed": False})
    if not t.get("completed"):
        return jsonify({"error": "Not completed yet", "need": "Finish all 5 steps to unlock certificate", "progress": t}), 400
    return jsonify({"certificate": "VAST AI Certificate of Completion", "student": "Abdulazeez Abdulwasi Olawale", "track": track_key, "steps": "5/5", "labs": t.get("labs", 0), "date": datetime.now().date().isoformat(), "verify": "Verified by VAST AI - Flask + Docker on Port 7500", "message": "This student completed " + track_key + " with WATCH-DO-VERIFY, labs, and quiz."}), 200
@app.route("/api/export-progress")
def api_export():
    return jsonify(load_progress()), 200
@app.errorhandler(404)
def not_found(e):
    return render_template("index.html", tracks=TRACKS), 404
@app.errorhandler(500)
def server_error(e):
    logger.error(f"500 error: {e}")
    return render_template("index.html", tracks=TRACKS), 500
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 7500))
    app.run(host="0.0.0.0", port=port, debug=False)