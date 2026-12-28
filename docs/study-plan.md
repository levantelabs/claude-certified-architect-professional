# CCAR-P Study Plan

Two paces: **6 weeks** (~6 h/week) or a **14-day intensive** (~2 h/day). The order follows the blueprint weights and the dependencies between domains: first the foundations everything else assumes (D2, D1), then the heaviest domain (D3), then quality and risk (D4, D5), and finally the operational domains (D7, D6).

## Anthropic's free courses → domains

They are on [Claude Academy](https://academy.claude.com/courses), open to everyone and free. The matching to exam domains is ours. Lengths are the ones the Academy shows (December 2026). You don't need all of them: take the ones for the domains where you are weak.

| Course | Length | Domains | When |
|---|---|---|---|
| [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101) | 1.5 h | D1, D2, D3 (API, agent loop, tools, Managed Agents) | Week 1 |
| [Give Claude the right context](https://academy.claude.com/courses/give-claude-the-right-context) | 2 h | D2 | Week 1 |
| [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents) | 30 min | D1.4, D7.2 | Week 2 |
| [Tool use with the Messages API](https://academy.claude.com/courses/tool-use-with-the-messages-api) | 1.5 h | D3 | Week 3 |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | 1 h | D3.6, D3.7, D5.2 | Week 3 |
| [Introduction to evals](https://academy.claude.com/courses/introduction-to-evals) | 1 h | D4 | Week 4 |
| [Deploying Claude Enterprise with confidence](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence) | 2.5 h | D5 (lessons 6–12), D6 (lessons 1–3, 13–14) | Weeks 4 and 6 |
| [Introduction to agent skills](https://academy.claude.com/courses/introduction-to-agent-skills) | 1 h | D2.5, D3.7, D7.1 | Week 5 |
| [Claude Code 101](https://academy.claude.com/courses/claude-code-101) | 1.5 h | D7 | Week 5 |
| [Claude Code in action](https://academy.claude.com/courses/claude-code-in-action) | 1 h | D7 | Week 5 |

To go further: [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) (9 h: tool use, RAG and evals in depth), [Model Context Protocol: Advanced topics](https://academy.claude.com/courses/model-context-protocol-advanced-topics) (D3.6, D5.2) and [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock) or [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai) (D1.6).

**If your company is in the Claude Partner Network**, the [Partner Academy](https://anthropic-partners.skilljar.com/) has its own *Claude Architect* path and the exam guide. Two of its courses cover ground the public ones don't: *Deployment Architecture* (D1.6, D5.5) and *Delivery Methodology* (D6, D1.5, D4.2).

## 6-week plan

| Week | Focus | Repo | Courses | Practice |
|---|---|---|---|---|
| 1 | Baseline + D2 | [00](../modules/00_setup/), [02](../modules/02_models_prompting_context/) | Claude Platform 101, Give Claude the right context | `mock -n 20` (baseline), `practice -d 2` |
| 2 | D1 | [01](../modules/01_solution_design/) | Subagents | `practice -d 1` |
| 3 | **D3** (21%) | [03](../modules/03_integration/) | Tool use, MCP | `practice -d 3 -n 15` ×2 |
| 4 | D4 + D5 | [04](../modules/04_evaluation_testing/), [05](../modules/05_governance_safety/) | Evals, Deploying Claude Enterprise (6–12) | `practice -d 4`, `practice -d 5` |
| 5 | D7 + capstone (start) | [07](../modules/07_devprod_enablement/), [capstone](../modules/capstone/) | Claude Code 101, Claude Code in action, Agent skills | daily `review` |
| 6 | D6 + mock exams | [06](../modules/06_stakeholder_lifecycle/) | Deploying Claude Enterprise (1–3, 13–14) | full `mock` ×2, review of weak objectives (`stats`) |

**Criteria for booking the exam:** two consecutive full mock exams at ≥ 80% weighted, no domain < 65%, and healthy calibration (you get ≥ 85% right of what you mark as "high confidence").

## 14-day intensive

| Day | Task |
|---|---|
| 1 | Setup + `mock -n 20` + mark the blueprint checklist |
| 2–3 | D3 (lesson + lab + `practice -d 3`) |
| 4 | D1 |
| 5 | D4 |
| 6 | D5 |
| 7 | D2 |
| 8 | Full mock exam #1 → `stats` → list of weak objectives |
| 9 | D7 + D6 |
| 10–11 | Reduced capstone (design + ADR + eval plan only, no implementation) |
| 12 | Targeted review of weak objectives + `review` |
| 13 | Full mock exam #2 |
| 14 | Only `review` and rereading the blueprint's "patterns to internalize." Nothing new. |

## Daily routine (40–45 min, any pace)
1. **Study Studio sprint (25 min):** your due flashcards + interleaved scenario questions across domains.
2. `python tools/quiz.py review` — what is due today under spaced repetition.
3. 1 checklist objective: explain it out loud in 2 minutes (Feynman technique). If you get stuck, go back to the lesson.
4. Write down in `progress/journal.md` one mistake and **the general rule** you take from it.

## Exam technique
- Read the **question** first (what is being asked: "the change that *most directly*…", "the constraint that *decides*…"), then read the scenario looking for explicit constraints.
- Mentally underline: residency/compliance, irreversibility, SLA, budget, who owns the runtime.
- Eliminate: options that rely on the model "behaving" for a real risk, "no trade-off" options, and those that fix a symptom (fewer retries) instead of the mechanism (idempotency).
- Pacing: 1.7 min/item. Flag and move on if you go past 3 min; 10 items are unscored and you don't know which ones.
