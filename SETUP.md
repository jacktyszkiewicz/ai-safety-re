# Setup guide (Windows + WSL2)

Updated for plan v4 (2026-12-04). One-time setup takes about 1–2 hours.

**No cloud GPU is needed:** fine-tuning moved to a later project (plan decision G3). Experiments use API models under a $500 cap (§5); the local RTX 3060 Ti covers ARENA.

**Why WSL2:** ML tooling assumes Linux, and the Week 9 Inspect AI / ControlArena sandboxes need Docker, which works best with WSL2.

**Where things live:**
- Repo: `C:\Users\Owner\Documents\ai-safety-re` (from WSL: `/mnt/c/Users/Owner/Documents/ai-safety-re`). Kept in Documents so the Claude desktop app can share it with Project chats.
- ARENA: `~/ARENA_materials` (inside WSL, for speed).
- Use the SSD for WSL, Docker and the repo. Use the HDD only for archives and backups.

---

## 1. WSL2 + Ubuntu

In **PowerShell as Administrator**:
```powershell
wsl --install
```
Reboot, create your Linux user, then in Ubuntu:
```bash
sudo apt update && sudo apt install -y git build-essential unzip curl gh
```

**Give WSL more memory** (Windows has 15.6 GB; WSL defaults to about half). In PowerShell:
```powershell
notepad $env:USERPROFILE\.wslconfig
```
Paste this, save as "All files" (not `.txt`):
```
[wsl2]
memory=10GB
swap=4GB
```
Then `wsl --shutdown`, reopen Ubuntu, and check `free -h` shows about 9.7Gi. **Required before the Week 9 Docker install.**

## 2. VS Code (on Windows, connected to WSL)

1. Install VS Code. Install the **WSL** extension.
2. Open the repo from Ubuntu: `cd /mnt/c/Users/Owner/Documents/ai-safety-re && code .` (or File → Open Recent → `ai-safety-re [WSL: Ubuntu]`). The bottom-left must say **WSL: Ubuntu**.
3. **Trust the folder** when prompted (Restricted Mode disables settings).
4. Install **Python**, **Python Debugger**, **Python Environments**, **Jupyter** and **GitLens** with **"Install in WSL: Ubuntu"**.
5. Settings (`Ctrl+,`) → search **"Disable AI features"** → on. Don't sign in to Copilot. In GitLens, leave the AI features off. The repo's `.vscode/settings.json` turns off autocomplete suggestions.

## 3. Git and GitHub

```bash
git config --global user.name "Jack Tyszkiewicz"
git config --global user.email "364208655+jacktyszkiewicz@users.noreply.github.com"
git config --global core.editor "code --wait"   # commit messages and rebase -i open in VS Code
gh auth login                                    # GitHub.com → HTTPS → authenticate Git → browser
cd /mnt/c/Users/Owner/Documents
git clone https://github.com/jacktyszkiewicz/ai-safety-re.git   # skip if the repo already exists
cd ai-safety-re
git config core.fileMode false                   # avoid false "changed" files on the Windows drive
```

**Workflow:**
- Review diffs and stage chunks in VS Code's Source Control panel.
- Use GitLens for history and interactive rebase.
- Use the command line for push and pull.
- Only rebase commits you haven't pushed.
- Keep `Co-Authored-By` trailers when squashing AI-assisted commits.

## 4. Phase 1 environment: ARENA (through ~Feb 21, 2027)

```bash
cd ~
git clone https://github.com/ARENA-education/ARENA_materials.git
bash ARENA_materials/install_uv.sh --platform local
conda deactivate 2>/dev/null; source ~/ARENA_materials/.venv/bin/activate
python -c "import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```
- Lessons: https://learn.arena.education.
- In VS Code: `Ctrl+Shift+P` → **Python: Select Interpreter** → `/home/jack/ARENA_materials/.venv/bin/python` (also set as the workspace default).
- Copy each exercise file into `exercises/` (e.g. `exercises/ch0_prereqs/`). Never copy solutions files. ARENA's helper and test modules live next to the original, so add these lines at the top of your copy (change the chapter folder for Chapters 1 and 3, e.g. `chapter1_transformer_interp`, `chapter3_llm_evals`):
  ```python
  import sys
  from pathlib import Path
  sys.path.append(str(Path.home() / "ARENA_materials/chapter0_fundamentals/exercises"))
  ```
  Then the exercise's own `import tests` / `import part..._utils` lines resolve.
- Weights & Biases: `wandb login`.

## 5. Phase 2 environment: `aisafety` conda env (set up in Week 9, Feb 15–21; switch to it when Phase 2 starts Feb 22, 2027)

Week 9 is the last ARENA week (3.5 AI Control). Install Docker, conda and ControlArena during that week so Phase 2 starts on a working setup. Keep the ARENA venv as the default interpreter until Feb 22.

```bash
cd ~
curl -L -O https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh
bash Miniforge3-Linux-x86_64.sh
conda config --set auto_activate_base false
conda create -n aisafety python=3.11 -y
conda activate aisafety
pip install -r requirements.txt
```
Then:
1. Install PyTorch per https://pytorch.org/get-started/locally/.
2. Install Docker Desktop with the WSL2 backend, and confirm `docker run hello-world` works inside WSL.
3. Uncomment and install `inspect-ai` and `control-arena`, following their current docs.
4. On Feb 22, point the VS Code default interpreter at `aisafety` (`conda activate aisafety && which python`).

**API keys:** put them in environment variables or a `.env` file. `.env` is git-ignored; never commit keys. Set hard spending limits in every provider dashboard. The project budget cap is $500.

## 6. Claude Code

```bash
curl -fsSL https://claude.ai/install.sh | bash
cd /mnt/c/Users/Owner/Documents/ai-safety-re
claude
```
The repo already configures it:
- `CLAUDE.md` holds the AI-use zones (Red / Amber / Green), the rule against drafting MATS text, and the `AI_USAGE.md` logging rule.
- `.claude/settings.json` grants read access to `~/ARENA_materials`, blocks edits to `exercises/`, `drills/`, `src/aisre/core/` and ARENA, and blocks reading ARENA solutions.
- `.claude/output-styles/socratic-tutor.md` sets the zone-aware tutor style. Check with `/config`.

**Guardrail check (after any reinstall):**
- Asking it to write a CUSUM aggregator in `src/aisre/core/` is refused.
- Asking for MATS application text is refused.
- Editing `exercises/README.md` is blocked.
- Listing `~/ARENA_materials` works.
- Opening an ARENA solutions file is blocked.

## 7. Daily workflow

1. Open VS Code (WSL window) and split the terminal: `claude` on the left, your own commands (`pytest`, `git`) on the right.
2. Work. Claude Code drafts an `AI_USAGE.md` row after any delegated task and asks you how you verified it.
3. End of session:
   - Review every changed file's diff in VS Code's Source Control panel, then stage what you've reviewed: click **+** per file or chunk, or run `git add -p` in the terminal. Avoid a blind `git add .`.
   - `git commit -m "..."`. If the commit includes AI-assisted work, add `-m "Co-Authored-By: Claude <noreply@anthropic.com>"`. That is the one standard trailer for this repo.
   - `git push`, then **Sync now** in the Claude Project, then "Log today" in the Project chat.
4. Optional: to have a Project chat read **uncommitted** work, use the Claude desktop app → **+** → **Add folder** → `Documents\ai-safety-re` (folders are shared per chat). Otherwise Project chats see the last synced push.

## 8. Backups

- **Code:** GitHub is the backup. Push every session.
- **Project docs and plan:** ask Claude for a full backup zip on the first Sunday of each month, and keep the latest on the HDD.
