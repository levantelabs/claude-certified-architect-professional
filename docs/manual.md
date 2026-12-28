# Manual

Everything that does not fit on the front page. Words you don't know are in the [glossary](glossary.md).

Commands are written with `python`. On Mac and Linux, type `python3` instead.

## Getting started in Claude Code (recommended)

Open the repo in Claude Code and say hi. On the first session Claude runs the `study-setup` skill:

1. It asks your **study language**, your **exam date** and how many **hours a day** you have.
2. It runs a short **diagnostic test**: 14 questions, 2 per domain, with no feedback until the end. From the results it estimates the hours you need and compares them with the hours you have. If the date isn't realistic, it says so and offers three ways out: move the exam (with the earliest sensible date), study more hours a day, or follow a shorter plan that covers part of each domain, more of the ones worth most.
3. It builds your personal workspace in `my/` (git-ignored): `profile.json`, a day-by-day `PLAN.md` in your language, and a glossary of the English exam terms if you study in another language.
4. Every later session opens with today's tasks and days left. Claude coaches in your language (quizzing, Socratic hints, Feynman grading), while the materials stay in English like the exam.

Change your date or pace any time with `/study-setup`. The plan comes from `python tools/make_plan.py --exam YYYY-MM-DD`, which uses the same algorithm as the Study Studio. Add `--triage` for the shorter plan.

## Getting started without Claude Code

To practice you need Python 3.9 or later and nothing else: go to [Practice](#practice). Install the rest only if you want to run the labs, which call the Claude API with your own key.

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

Then follow [modules/00_setup](../modules/00_setup/) (first check of your level) and the **[study plan](study-plan.md)** (6 weeks or a 14-day intensive, with Anthropic's free courses mapped to each domain).

## Practice

```bash
python tools/quiz.py practice -d 3
python tools/quiz.py review
python tools/quiz.py mock
python tools/quiz.py stats
```

| Command | What it does |
|---|---|
| `practice [-d N] [-o D3.8] [-n 10] [--tutor]` | Adaptive practice: unseen, missed, or overdue questions first. `--tutor` opens a tutor with Claude when you miss one (needs the lab installation and an API key) |
| `review` | The questions due today: the ones you got right come back later and later, the ones you missed come back soon |
| `mock [-n 60]` | Timed mock exam, items distributed by blueprint weights, per-domain report and estimated scaled score |
| `stats` | Accuracy by domain and objective, readiness index, confidence calibration, weakest objectives, trap profile (which reasoning errors catch you) |
| `validate` | Checks the question bank and flashcards (schema, trap tags, and biases such as "the correct answer is the longest one") |

## Study Studio

**Open it: [levantelabs.github.io/claude-certified-architect-professional](https://levantelabs.github.io/claude-certified-architect-professional/)**

The Study Studio is an interactive web app. Set your exam date and it builds an adaptive day-by-day plan. It combines spaced-repetition flashcards, 25-minute interleaved sprints, scenario drills with confidence rating and trap analysis, a timed weighted mock exam, and a progress dashboard. It is built from `question_bank/` and `flashcards/` by running `python tools/build_studio.py`.

**Phone, desktop and offline.** The Studio is an installable web app (PWA). Open it once while online, then install it: on Android or desktop Chrome/Edge use *Install app*, and on iPhone use Safari → Share → *Add to Home Screen*. After that it works with no connection, for example on the metro. Progress is saved on each device; use **Settings → Export / Import** to move it between your phone and your laptop. Import merges the two, so nothing is lost. Run it locally with `python tools/studio.py`. The public copy is served from GitHub Pages, so it installs on any phone.

**Your own private app (with Claude Code).** Open the repo in Claude Code (desktop app or claude.ai/code) and say **"make my app"**. Claude builds the Studio with your exam date, daily hours and answers loaded and publishes it as a private artifact on your Claude account: only you can open it. Progress is saved to your account, so your phone and your laptop show the same thing, and Claude grades your Feynman explanations inside the app. Say "update my app" after studying in chat and it adds those answers. It needs a connection; for study with no signal, use the installed public Studio and move progress with Export / Import.

## Structure

```
docs/
  glossary.md           the vocabulary, in plain English
  exam-blueprint.md     objectives D1.1–D7.3 + checklist + exam patterns
  study-plan.md         6-week / 14-day plan + Anthropic's free courses by domain
  features-roadmap.md   included and proposed learning features
  conventions.md        how to write lessons, labs, questions, and flashcards
modules/
  00_setup/             environment + baseline diagnostic
  01…07/                README (lesson) · lab.py (→ lab.ipynb) · artifacts/
  capstone/             end-to-end project covering all 7 domains
question_bank/          d1.json … d7.json (original scenario questions)
flashcards/             cards.json (decision-rule flashcards)
tools/
  quiz.py               practice engine
  claude_helpers.py     client, models, cost, and usage
  build_notebooks.py    lab.py → lab.ipynb
  build_studio.py       question_bank/ + flashcards/ → Study Studio web app (--app: your private app in my/app/)
  make_plan.py          exam date → day-by-day plan (used by /study-setup)
  studio.py             build + serve the Study Studio locally
studio/                 Study Studio web app (index.html + data/, installable and offline: manifest + sw.js)
.claude/skills/         study-setup, today, quiz, my-app: coaching skills for Claude Code
CLAUDE.md               how Claude coaches you in this repo
my/                     your personal plan, profile, notes (git-ignored)
```

## Labs and models
The labs use the official `anthropic` SDK with `claude-opus-5-6` by default (Sonnet 5.6 / Haiku 5.5 only when the exercise compares tiers or cost). Opus 5.6 requires 30-day data retention unless your organization qualifies to use it under zero data retention. Each lab states its estimated cost. Run them cell by cell in VS Code/Cursor, or generate notebooks with `python tools/build_notebooks.py`.

## FAQ

**What is the CCAR-P exam?** The Claude Certified Architect – Professional certification from Anthropic. It tests architectural decisions for production systems built on Claude: solution design, models and prompting, integration (tools, MCP, RAG), evaluation, governance and safety, stakeholder communication, and developer productivity. Details are in [docs/exam-blueprint.md](exam-blueprint.md).

**How long does it take to prepare?** It depends on your starting level. Take the diagnostic in the Study Studio: it estimates the hours you need and compares them with the hours you have before your exam date. The [study plan](study-plan.md) has a 6-week track and a 14-day intensive.

**Are these real exam questions?** No. Every question is original and written for this kit. Sharing real exam items violates the exam agreement, and memorizing a question bank doesn't prepare you for scenario questions.

**Does it cost anything?** No. The Study Studio and the question bank are free and need no account. The optional labs call the Claude API with your own key, and each lab states its estimated cost.

**Can I use it offline or on my phone?** Yes. Install the Study Studio and it works with no connection. Use Settings → Export / Import to move your progress between devices.

