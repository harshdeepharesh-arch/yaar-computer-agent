#!/usr/bin/env python3
"""
Yaar Computer Agent — computer control agent by Harshdeep Singh.
Windows / Linux / macOS par chalta hai. Bina API key ke bhi basic commands
samajhta hai; LLM key do to natural language task ko steps me todta hai.

Safety: delete/format/shutdown jaise kaam bina 'yes' confirmation ke nahi hote.
Password/API key kabhi code me mat likho — environment variable use karo:
  setx AGENT_API_KEY "tumhari-key"      (Windows)
  export AGENT_API_KEY="tumhari-key"    (Linux/macOS)
Optional: AGENT_API_URL (OpenAI-compatible), AGENT_MODEL
Mouse/keyboard/screenshot ke liye: pip install pyautogui pillow
"""
import json, os, platform, re, shutil, subprocess, sys, urllib.request, webbrowser
from pathlib import Path

DANGEROUS = re.compile(r"\b(rm\s+-rf|del\s+/[sq]|format\s|shutdown|restart|mkfs|dd\s+if=|reg\s+delete)\b", re.I)
LOG = Path(__file__).with_name("agent.log")

def log(msg):
    with LOG.open("a", encoding="utf-8") as f: f.write(msg + "\n")

def confirm(what):
    return input(f"⚠️  Khatarnak kaam: {what}\nPakka karna hai? 'yes' likho: ").strip().lower() == "yes"

def run_shell(cmd):
    if DANGEROUS.search(cmd) and not confirm(cmd):
        return "Rok diya — confirmation nahi mila."
    log(f"SHELL: {cmd}")
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=120)
    return (r.stdout + r.stderr).strip()[:4000] or f"(exit {r.returncode}, koi output nahi)"

def sys_info():
    total, used, free = shutil.disk_usage(Path.home())
    return (f"OS: {platform.system()} {platform.release()} | Machine: {platform.machine()} | "
            f"Python: {platform.python_version()} | Disk free: {free//2**30} GB / {total//2**30} GB | "
            f"Home: {Path.home()}")

def gui():
    try:
        import pyautogui; return pyautogui
    except ImportError:
        return None

def screenshot(path="screenshot.png"):
    g = gui()
    if not g: return "Screenshot ke liye pehle: pip install pyautogui pillow"
    g.screenshot(path); return f"Screenshot save ho gaya: {Path(path).resolve()}"

def click(x, y):
    g = gui()
    if not g: return "Mouse control ke liye pehle: pip install pyautogui pillow"
    g.click(int(x), int(y)); return f"Click ho gaya ({x}, {y})"

def type_text(text):
    g = gui()
    if not g: return "Keyboard control ke liye pehle: pip install pyautogui pillow"
    g.typewrite(text, interval=0.02); return "Type ho gaya."

def open_app(name):
    if platform.system() == "Windows":
        return run_shell(f'start "" "{name}"')
    return run_shell(f'({name} >/dev/null 2>&1 &)' if platform.system()=="Linux" else f'open -a "{name}"')

TOOLS = {
    "shell": lambda a: run_shell(a),
    "info": lambda a: sys_info(),
    "screenshot": lambda a: screenshot(a or "screenshot.png"),
    "click": lambda a: click(*a.split()),
    "type": lambda a: type_text(a),
    "open": lambda a: open_app(a),
    "web": lambda a: (webbrowser.open(a), f"Browser me khola: {a}")[1],
    "read": lambda a: Path(a).expanduser().read_text(encoding="utf-8", errors="ignore")[:4000],
    "ls": lambda a: "\n".join(sorted(p.name for p in Path(a or ".").expanduser().iterdir()))[:4000],
}

def llm_plan(task):
    """LLM se task ko tool steps me todo. Key na ho to None."""
    key = os.environ.get("AGENT_API_KEY")
    if not key: return None
    url = os.environ.get("AGENT_API_URL", "https://api.openai.com/v1/chat/completions")
    model = os.environ.get("AGENT_MODEL", "gpt-4o-mini")
    prompt = ("Tum computer control agent ho. Task ko sirf in tools se steps me todo: "
              + ", ".join(TOOLS) + ". Jawab sirf JSON list do, har item "
              '{"tool": "...", "arg": "..."}. Koi extra text nahi.\nTask: ' + task)
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(url, body, {"Content-Type": "application/json",
                                               "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        text = json.load(r)["choices"][0]["message"]["content"]
    return json.loads(re.search(r"\[.*\]", text, re.S).group(0))

def do(task):
    task = task.strip()
    if not task: return
    # Seedha tool command: "shell dir", "info", "web https://...", "open notepad"
    head, _, rest = task.partition(" ")
    if head.lower() in TOOLS:
        print(TOOLS[head.lower()](rest.strip())); return
    steps = None
    try: steps = llm_plan(task)
    except Exception as e: print(f"LLM plan fail ({e}), basic mode me try karta hun.")
    if steps:
        for s in steps:
            print(f"▶ {s['tool']}: {s.get('arg','')}")
            print(TOOLS[s["tool"]](s.get("arg", "")))
        return
    # Apna trained brain (brain.py + brain.json) — bina API, bina internet
    try:
        from brain import Brain
        brain = Brain(); intent = brain.predict(task); low = task.lower()
        print(f"🧠 Brain samjha: {intent}")
        if intent == "learn":
            m = re.search(r"(?:yaad karo|remember)\s+(.+?)\s+(?:hai\s+|=)?(\S+)$", low)
            print(brain.remember(m.group(1), m.group(2)) if m else
                  "Aise bolo: yaad karo mera naam Harshdeep")
        elif intent == "recall":
            print(brain.recall())
        elif intent == "open":
            app = next((w for w in low.split() if w not in
                        ("kholo","open","chalao","bhai","please","jaldi","karo")), "")
            print(open_app(app))
        elif intent == "web":
            m = re.search(r"([a-z0-9.-]+\.[a-z]{2,})", low)
            print(TOOLS["web"]("https://" + m.group(1)) if m else "Site ka naam bolo, jaise youtube.com")
        elif intent == "ls":
            folder = next((w for w in task.split() if w[0].isupper() or ":\\" in w), ".")
            print(TOOLS["ls"](folder))
        elif intent in ("click", "type", "shell"):
            print({"click": "Kahan click karun? Bolo: click 500 300",
                   "type": "Kya likhun? Bolo: type tumhara text",
                   "shell": "Kaunsi command? Bolo: shell tumhari command"}[intent])
        elif intent in TOOLS:
            print(TOOLS[intent](""))
        brain.note_result(intent, True)
        return
    except Exception as e:
        print("Brain error:", e)
    print("Samajh nahi aaya. Try karo: info | shell <command> | open <app> | web <url> | screenshot")

if __name__ == "__main__":
    print("🤖 Yaar Computer Agent —", sys_info())
    try:
        from brain import Brain; print("🧠", Brain().report())
    except Exception: pass
    print("Task likho, 'exit' se band karo.")
    if len(sys.argv) > 1:
        do(" ".join(sys.argv[1:])); sys.exit(0)
    while True:
        try: task = input("\nTask> ")
        except (EOFError, KeyboardInterrupt): break
        if task.strip().lower() in ("exit", "quit", "band"): break
        try: do(task)
        except Exception as e: print("Error:", e)
