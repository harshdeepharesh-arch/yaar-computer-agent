# Yaar Computer Agent 🤖

Computer control karne wala agent — by **Harshdeep Singh**.
Windows, Linux aur macOS par chalta hai. Ek hi file, koi bada setup nahi.

## Chalana
```bash
python agent.py
```
Phir task likho, jaise:
- `info` — system ki jaankari
- `shell dir` — koi bhi command
- `open notepad` — app kholo
- `web https://youtube.com` — browser me site kholo
- `screenshot` — screen ki photo
- `click 500 300` — mouse click
- `type Hello` — keyboard se type
- `ls C:\Users` — folder ki list

## Mouse / Keyboard / Screenshot
```bash
pip install pyautogui pillow
```

## AI mode (natural language)
API key environment variable me do, code me kabhi mat likho:
```bash
# Windows
setx AGENT_API_KEY "tumhari-key"
# Linux / macOS
export AGENT_API_KEY="tumhari-key"
```
Phir seedha bolo: *"Downloads folder ki files dikhao aur ek note banao"*
Agent khud steps bana kar chalega. `AGENT_API_URL` aur `AGENT_MODEL`
se koi bhi OpenAI-compatible provider (Groq, Gemini, OpenRouter) chalega.

## Safety
- Delete / format / shutdown jaise kaam bina `yes` confirmation ke nahi hote
- Har shell command `agent.log` me likhi jati hai
- Password ya API key chat/code me kabhi mat dalo

## Cloud Windows ke saath
GitHub Codespaces wale Windows (PC-Free) ke andar ye agent chalao to
wo usi cloud computer ko control karega.

## Mix Languages 🌐
Wahi agent, 5 languages me:
| File | Language | Chalana |
|---|---|---|
| `agent.py` | Python | `python agent.py` |
| `agent.js` | JavaScript (Node.js) | `node agent.js` |
| `agent.ps1` | PowerShell (Windows) | `powershell -ExecutionPolicy Bypass -File agent.ps1` |
| `agent.sh` | Bash (Linux/macOS) | `bash agent.sh` |
| `index.html` | HTML/CSS/JS | Browser me kholo |

Python version sabse powerful hai (mouse, keyboard, AI mode).
PowerShell version me Windows screenshot built-in hai, bina install ke.

## Apna Brain 🧠 (v3)
Agent ka apna trained brain hai — `brain.py` + `brain.json`, bina API, bina internet:
- **328 examples** par pehle se trained (Hinglish + English), 10 intents:
  info, open, web, screenshot, ls, shell, click, type, learn, recall
- Seedha bolo: *"ram kitni hai bhai"*, *"notepad kholo"*, *"screenshot le lo"*
- **Yaad:** *"yaad karo mera naam Harshdeep"* → phir *"kya yaad hai tumhe"*
- **Khud seekhta hai:** har nayi seekh `brain.json` me save, agent waqt ke saath behtar
- Sach ye hai: training variations par test 100% aaya, bilkul naye shabdon par
  galti ho sakti hai — jitna use karoge, utna seekhega. "Unlimited training"
  jaisi cheez nahi hoti; brain chhota aur tez hai, ChatGPT jaisa bada model nahi.
