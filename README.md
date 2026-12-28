# Claude Certified Architect – Professional (CCAR-P) Study Kit

A free study app for Anthropic's CCAR-P exam: scenario questions, flashcards, timed mock exams and a daily plan built from your exam date. **When you get a question wrong, it names the reasoning trap you fell for.**

**[Open the Study Studio](https://levantelabs.github.io/claude-certified-architect-professional/)**, in the browser, with no account. It installs on a phone and works offline.

**[Who it's for](#who-its-for) · [What you can do](#what-you-can-do) · [Study with Claude](#study-with-claude-as-your-coach) · [The exam](#the-exam-in-30-seconds) · [How it works](#how-it-works) · [Limits](#limits)**

[![A practice question about an agent with too many permissions. The learner picks "add it to the system prompt" and says they are sure. The app marks it wrong, labels the mistake "Trusts the model", and explains why removing the tools is the right answer](docs/img/drill.gif)](https://levantelabs.github.io/claude-certified-architect-professional/)

> **Unofficial.** Not affiliated with or endorsed by Anthropic. It contains **no real exam questions**: every one is original. The authoritative reference is the *Exam Guide* on Anthropic Partner Academy.

## Who it's for

People preparing for CCAR-P, and anyone who wants to practice the decisions behind real systems built with Claude.

> **Check this before you set a date.** Anthropic only lets people who work at a company in the Claude Partner Network [take the exam](https://anthropic-partners.skilljar.com/page/certification-eligibility), and you register with your work email. The kit is open to everyone.

You don't need to have passed *Architect – Foundations* first, but its basics are assumed: what the Claude API is, what a tool call does, what a prompt is made of. If those are new to you, start with Anthropic's [free courses](https://academy.claude.com/courses) and come back.

You don't need to write code to study here. Only the optional labs use it.

### What the questions are like

Every question tells you about a company, gives you conditions, and asks for a decision. Several options would work somewhere; only one respects the conditions. Try this one:

> A field service company has an agent that technicians use to look up parts and the availability of the shared van. The tool list includes `lookup_part`, `get_van_schedule`, `update_van_schedule` and `send_customer_email`. Technicians only ever ask questions. Last week the agent changed a van booking on its own.
>
> **Which change prevents it from happening again?**
>
> - **A.** Add "never change bookings" to the system prompt.
> - **B.** Remove `update_van_schedule` and `send_customer_email` from the agent.
> - **C.** Move to a more capable model.
> - **D.** Log every call and review the log weekly.

<details>
<summary>See the answer</summary>

**B.** The agent never needed to write anything, so take the ability away. A trusts the model to obey where you need a guarantee. C has the same problem at a higher price. D tells you after the booking has already changed.

Real exam scenarios, and most of the ones in this kit, are longer and the options are closer to each other.
</details>

A word you don't know? The [glossary](docs/glossary.md) explains the ones this kit uses, in plain English.

## What you can do

- **Find out which mistakes you repeat.** Each of the 210 wrong options is tagged with one of nine traps, such as trusting the model where you need a control, or fixing the symptom. You also say how sure you are before checking, so confident mistakes stand out.
- **Know if your date is realistic.** A 14-question check estimates the hours you need and compares them with the hours you have. If they don't fit, it says so and offers a later date, more hours a day or a shorter plan that covers less.
- **Study what you are about to forget.** 140 flashcards and 70 questions come back just before you would forget them, in mixed 25-minute sessions.
- **Rehearse the exam.** Timed mock exams use the official share of questions per topic and give no feedback until the end.
- **Go deeper.** Seven modules, each with a lesson, a lab against the Claude API and flawed artifacts to diagnose: logs, configurations, decision records.

## Study with Claude as your coach

The web app needs nothing. This second way adds a coach: [Claude Code](https://code.claude.com/docs/en/overview), Anthropic's assistant that works inside a folder on your computer. Here the folder is this kit.

**You need**

- A paid Claude plan (Pro or higher), which includes Claude Code.
- [Python 3.9 or later](https://www.python.org/downloads/). On Windows, tick *Add python.exe to PATH* in the installer.
- The kit: [download the ZIP](https://github.com/levantelabs/claude-certified-architect-professional/archive/refs/heads/main.zip) and unzip it, or clone it with git.

You don't need an API key.

**With the Claude desktop app** (no terminal)

1. [Install the app](https://code.claude.com/docs/en/desktop-quickstart) and sign in.
2. Open the **Code** tab, start a session on your computer and choose the kit's folder.
3. If it asks whether you trust the folder, say yes. Then write *hi*.

**With a terminal**

1. [Install Claude Code](https://code.claude.com/docs/en/quickstart).
2. Run these three commands, then write *hi*:

```bash
git clone https://github.com/levantelabs/claude-certified-architect-professional.git
cd claude-certified-architect-professional
claude
```

**What happens next.** Claude asks for your language, exam date and daily hours, gives you the 14-question check and builds your plan. It takes 20 to 30 minutes. After that, each session opens with the day's tasks. It quizzes you and grades your explanations in your language, while the materials stay in English, like the exam. Say **"make my app"** and it publishes a private copy of the Studio on your Claude account, with your plan and progress in it.

No Claude plan? Use the [web app](https://levantelabs.github.io/claude-certified-architect-professional/), or run `python tools/quiz.py practice` in the kit's folder (`python3` on Mac and Linux). Both are free. Every command is in the [manual](docs/manual.md).

## The exam in 30 seconds
Exam guide v1.1, in effect since Dec 7, 2026: 70 items (60 scored) · 120 min · passing score 720/1000 · USD 175 · valid for 12 months.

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
- **The bank is checked by code.** `python tools/quiz.py validate` fails on a missing explanation or an unknown trap tag, and on giveaways: the length of an option tells you nothing, because the right answer is the longest one in 15 of the 59 single-answer questions, about what chance gives.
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

[CC BY-NC-ND 4.0](LICENSE): download it, study with it and share it unchanged, with credit. No commercial use or modified versions, and no pull requests ([why](CONTRIBUTING.md)). Questions, errors and how your exam went (never what it asked) are welcome in [Discussions](https://github.com/levantelabs/claude-certified-architect-professional/discussions).

*Claude and Claude Certified Architect are trademarks of Anthropic. This project is independent and unofficial.*
