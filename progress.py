import os
import json
import datetime
FILE = "progress.json"
def load():
    if not os.path.exists(FILE):
        return {"tracks": {}, "streak": 0, "last_date": "", "total_labs": 0, "total_quiz": 0}
    try:
        with open(FILE) as f:
            return json.load(f)
    except Exception:
        return {"tracks": {}, "streak": 0, "last_date": "", "total_labs": 0, "total_quiz": 0}
def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)
def mark_step(track, step):
    d = load()
    today = datetime.date.today().isoformat()
    if d.get("last_date") != today:
        try:
            last = datetime.date.fromisoformat(d.get("last_date", today))
            diff = (datetime.date.today() - last).days
            d["streak"] = d.get("streak", 0) + 1 if diff == 1 else 1
        except Exception:
            d["streak"] = 1
        d["last_date"] = today
    t = d["tracks"].setdefault(track, {"step": 0, "labs": 0, "quiz": 0, "completed": False})
    try:
        step = int(step)
    except Exception:
        step = 0
    t["step"] = max(t.get("step", 0), step)
    if step >= 4:
        t["completed"] = True
    save(d)
    return d
def mark_lab(track):
    d = load()
    t = d["tracks"].setdefault(track, {"step": 0, "labs": 0, "quiz": 0, "completed": False})
    t["labs"] = t.get("labs", 0) + 1
    d["total_labs"] = d.get("total_labs", 0) + 1
    save(d)
    return d