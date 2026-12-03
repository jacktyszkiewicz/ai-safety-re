# Setup guide (Windows): about 1–2 hours, once

**Why WSL2 (Linux inside Windows):** Cloud GPUs run Linux. The Week 5 Inspect AI / ControlArena sandboxes need Docker, which works best with WSL2. Most ML tooling assumes Linux. Setting this up now avoids switching environments mid-plan.

**Where the repo lives:** `C:\Users\<you>\Documents\ai-safety-re`. Keeping it in Documents lets the Claude desktop app share it with your Project chats (step 9). From WSL the same folder is at `/mnt/c/Users/<you>/Documents/ai-safety-re`.

---

## 1. Install WSL2 + Ubuntu
Open **PowerShell as Administrator**:
```powershell
wsl --install
```
Reboot. Ubuntu opens and asks you to create a Linux username and password. Then:
```bash
sudo apt update && sudo apt install -y git build-essential unzip curl
```

## 2. Install VS Code (on Windows)
- Install VS Code from code.visualstudio.com.
- Install the **WSL** and **Python** extensions.
- Do **not** install GitHub Copilot or other AI autocomplete. The repo's `.vscode/settings.json` turns off inline suggestions, so your drills stay autocomplete-free.

## 3. Put the starter kit in place
Unzip `ai-safety-re.zip` into `C:\Users\<you>\Documents\` so you have `Documents\ai-safety-re\CLAUDE.md`, etc. Then in Ubuntu:
```bash
cd /mnt/c/Users/<you>/Documents/ai-safety-re
code .
```
VS Code opens connected to WSL.

## 4. Python environment (Miniforge / conda)
```bash
cd ~
curl -L -O https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh
bash Miniforge3-Linux-x86_64.sh   # accept defaults, say yes to init
exec bash
conda create -n aisafety python=3.11 -y
conda activate aisafety
```

**PyTorch:** get the exact command from https://pytorch.org/get-started/locally/ (Linux, Pip, Python).
- **NVIDIA GPU:** pick the CUDA build. Install the latest NVIDIA driver on *Windows*; WSL uses it automatically.
- **No NVIDIA GPU:** pick CPU. That's fine for ARENA Chapter 0. Use Colab or your cloud GPU for heavier Chapter 1 work.

Then:
```bash
cd /mnt/c/Users/<you>/Documents/ai-safety-re
pip install -r requirements.txt
python -m ipykernel install --user --name aisafety
pytest -q -s       # should pass and print cpu or cuda
```

## 5. Git + GitHub
```bash
git config --global user.name "Jack Tyszkiewicz"
git config --global user.email "364208655+jacktyszkiewicz@users.noreply.github.com"
git init && git add . && git commit -m "Initial repo scaffold"
```
Create an empty **public** repo named `ai-safety-re` on github.com, then follow GitHub's "push an existing repository" commands. Commit after every session: a steady commit history is itself a signal to hiring managers.

## 6. ARENA materials
Follow the current setup instructions at https://www.arena.education/. They link the course repo and Colab versions. Copy each exercise file into `exercises/` before working on it.

## 7. Claude Code
In Ubuntu (WSL):
```bash
curl -fsSL https://claude.ai/install.sh | bash
```
(Native Windows alternative, in PowerShell: `irm https://claude.ai/install.ps1 | iex`. Use the WSL one, since your code runs in WSL.)

Then:
```bash
cd /mnt/c/Users/<you>/Documents/ai-safety-re
claude          # log in with your Claude account the first time
```

**Verify the guardrails (2 minutes):**
1. Run `/config` → Output style should show `socratic-tutor`. If not, select it, then run `/clear`.
2. Ask: *"Add a comment to exercises/README.md."* It should be **blocked**. If it isn't, tell your Project chat and we'll fix the permission rule.
3. Ask: *"Write a matplotlib helper in src/aisre/utils/plotting.py that plots an ROC curve."* This should work, because it's allowed boilerplate.

## 8. Cloud GPU (Week 1 Saturday, not tonight)
Create a RunPod or Lambda account. Set a spending cap. Don't launch anything until you need it.

## 9. Let your Project chats see your code (optional, recommended)
In the **Claude desktop app**, open a chat in the *AI Safety Learning* Project → **+** menu → **Add folder** → choose `Documents\ai-safety-re`. Claude can then read your files directly instead of you pasting them.

## 10. Docker Desktop (Week 5, not now)
Install Docker Desktop with the WSL2 backend when you reach Inspect AI / ControlArena.
