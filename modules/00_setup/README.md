# 00 · Setup and Baseline Diagnostic

You only need this page for the labs. To practice questions, the [Study Studio](https://levantelabs.github.io/claude-certified-architect-professional/) or `python tools/quiz.py practice` work without installing anything here.

## 1. Environment

Run these in the kit's folder.

**Mac and Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

With the environment active, `python` works on every system.
Open `.env` and fill in `ANTHROPIC_API_KEY` with a key from the [Claude Console](https://platform.claude.com/). The API is billed separately from a Claude plan. (Or use `ant auth login` and you don't need a key on disk). Approximate cost of **all** the labs in the repo: a few dollars if you stick to the defaults.

## 2. Generate the notebooks

The labs live as `lab.py` files in *percent* format (run them cell by cell in VS Code/Cursor with "Run Cell"). If you prefer Jupyter:

```bash
python tools/build_notebooks.py
```

## 3. Baseline diagnostic (30 min, before studying anything)

1. Run `python modules/00_setup/lab.py`: it checks credentials and models, and shows you how to read `usage` and cost.
2. Take a **short mock exam** to find out where you stand:
   ```bash
   python tools/quiz.py mock -n 20
   ```
3. Open [docs/exam-blueprint.md](../../docs/exam-blueprint.md) and check off the objectives you have already mastered.
4. Look at your report and adjust the [study plan](../../docs/study-plan.md) to your weak domains:
   ```bash
   python tools/quiz.py stats
   ```

> The initial mock exam is **not** meant to be passed: it is the baseline against which you will measure progress (just as you would run an eval before changing a prompt — D4.2).
