# Claude Certified Architect – Professional (CCAR-P) Study Kit

A free study app for Anthropic's CCAR-P exam: scenario questions, flashcards, timed mock exams and a daily plan built from your exam date. **When you get a question wrong, it names the reasoning trap you fell for.**

**[Open the Study Studio](https://levantelabs.github.io/claude-certified-architect-professional/)**, in the browser, with no account. It installs on a phone and works offline.

**[What you can do](#what-you-can-do) · [Study with Claude](#study-with-claude-as-your-coach) · [The exam](#the-exam-in-30-seconds) · [How it works](#how-it-works) · [Limits](#limits)**

[![A practice question about an agent with too many permissions. The learner picks "add it to the system prompt" and says they are sure. The app marks it wrong, labels the mistake "Trusts the model", and explains why removing the tools is the right answer](docs/img/drill.gif)](https://levantelabs.github.io/claude-certified-architect-professional/)

> **Unofficial.** Not affiliated with or endorsed by Anthropic. It contains **no real exam questions**: every one is original. The authoritative reference is the *Exam Guide* on Anthropic Partner Academy.

## What you can do

- **Find out which mistakes you repeat.** Each of the 210 wrong options is tagged with one of nine traps, such as trusting the model where you need a control, or fixing the symptom. You also say how sure you are before checking, so confident mistakes stand out.
- **Know if your date is realistic.** A 14-question diagnostic estimates the hours you need and compares them with the hours you have. If they don't fit, it says so and offers a later date, more hours a day or a shorter plan.
- **Study what you are about to forget.** 140 flashcards and 70 questions come back at growing intervals, mixed across domains in 25-minute sprints.
- **Rehearse the exam.** Timed mocks follow the official weight of each domain and give no feedback until the end.
- **Go deeper.** Seven modules, each with a lesson, a lab against the Claude API and flawed artifacts to diagnose: logs, configurations, decision records.

## Study with Claude as your coach

Clone the repo, open it in Claude Code and say hi.

```bash
git clone https://github.com/levantelabs/claude-certified-architect-professional.git
```

Claude asks for your language, exam date and daily hours, runs the diagnostic and builds your plan. After that, each session opens with the day's tasks. It quizzes you and grades your explanations in your language, while the materials stay in English, like the exam. Say **"make my app"** and it publishes a private copy of the Studio on your Claude account, with your plan and progress in it.

Prefer the terminal? With Python installed, `python tools/quiz.py practice` works with no key and nothing else to install. Every command is in the [manual](docs/manual.md).

## The exam in 30 seconds (guide v1.1, effective Dec 7, 2026)
70 items (60 scored) · 120 min · passing score 720/1000 · USD 175 · valid for 12 months.

| Domain | Weight | Module |
|---|---|---|
| 1 · Solution Design and Architecture | 18% | [01_solution_design](modules/01_solution_design/) |
| 2 · Claude Models, Prompting, and Context Engineering | 13% | [02_models_prompting_context](modules/02_models_prompting_context/) |
| 3 · Integration | **21%** | [03_integration](modules/03_integration/) |
| 4 · Evaluation, Testing, and Optimization | 17% | [04_evaluation_testing](modules/04_evaluation_testing/) |
| 5 · Governance, Safety, and Risk Management | 16% | [05_governance_safety](modules/05_governance_safety/) |
| 6 · Stakeholder Communication and Lifecycle Management | 7% | [06_stakeholder_lifecycle](modules/06_stakeholder_lifecycle/) |
| 7 · Developer Productivity and Operational Enablement | 8% | [07_devprod_enablement](modules/07_devprod_enablement/) |

Objective details and checklist: **[docs/exam-blueprint.md](docs/exam-blueprint.md)**.

## How it works

```mermaid
flowchart LR
    B[70 questions and 140 cards<br>in JSON, one source] --> S[Study Studio<br>web app, offline]
    B --> T[quiz.py<br>terminal]
    B --> C[Claude Code skills<br>coach in chat]
    V[Validator] --> B
```

- **One question bank, three ways to study.** The app, the terminal and the coach read the same files.
- **The bank is checked by code.** `python tools/quiz.py validate` fails on a missing explanation or an unknown trap tag, and looks for giveaways. The right answer is the longest option in 1 of 59 single-answer questions.
- **Your answers stay on your device.** The public app has no server and no account. Export and import move your progress between devices.
- **Every question links to the official documentation** behind its answer.

Plain HTML and JavaScript for the app, Python for the tools, the `anthropic` SDK for the labs.

## Limits

- Nobody has yet measured how scores here relate to scores on the real exam. The readiness figure and the estimated score are guides, not predictions.
- Two diagnostic questions per domain give a rough signal, no more.
- 70 questions is about one full exam. Repeat them too often and you will remember answers instead of reasoning.
- The labs call the Claude API with your own key. Each one states its estimated cost.
- Models and prices change. The kit follows exam guide v1.1.

## License

[CC BY-NC-ND 4.0](LICENSE): download it, study with it and share it unchanged, with credit. No commercial use or modified versions, and no pull requests ([why](CONTRIBUTING.md)). Questions, errors and exam stories are welcome in [Discussions](https://github.com/levantelabs/claude-certified-architect-professional/discussions).

*Claude and Claude Certified Architect are trademarks of Anthropic. This project is independent and unofficial.*
