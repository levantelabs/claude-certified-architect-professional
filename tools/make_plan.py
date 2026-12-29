"""Diagnostic, feasibility check and day-by-day study plan up to the exam date.

    python tools/make_plan.py --pick-diagnostic                      # 14 question IDs (2 per domain) for a baseline
    python tools/make_plan.py --exam 2027-03-06 --hours 2            # Markdown plan + feasibility verdict
    python tools/make_plan.py --exam 2027-03-06 --hours 2 --json     # same, as data (used by /study-setup)
    python tools/make_plan.py --exam 2027-03-06 --hours 1 --triage   # a shorter plan that fits the hours you have

Levels come from `progress/progress.json`: the latest attempt at each question, whether it was
recorded by the diagnostic (`quiz.py record --mode diagnostic`), practice in chat, or the CLI.
The plan therefore recalibrates itself as you study.

How it works (same idea as the Study Studio's adaptive plan):
  * Level per domain = smoothed accuracy on the latest attempts (0.5 when unknown).
  * Required minutes per domain = (lesson + flashcards + questions) × (1.6 − level),
    plus the free Claude Academy courses for domains whose level is below 0.5.
  * Feasible when required ≤ hours/day × days left. Otherwise it proposes: more hours a day,
    a later exam date, or a triage plan that covers the highest-value domains first.
  * Every unseen question and card is spread over the learning days; each day focuses on the
    two domains with the highest need (blueprint weight × unseen share × weakness). Lessons are
    spread one by one, and courses are cut into sessions that fit the hours left each day.
  * With --triage the plan keeps your date and hours and covers only the share of each domain
    that fits, heaviest and weakest first.
  * The day before the exam is a full timed mock; the exam day is light review;
    with 5+ days left there is a 20-item checkpoint mock halfway.
Weights follow exam guide v1.1 (Dec 7, 2026).
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = {
    "dec7": {1: 18, 2: 13, 3: 21, 4: 17, 5: 16, 6: 7, 7: 8},
}
NAMES = {1: "Solution Design and Architecture", 2: "Claude Models, Prompting, and Context Engineering",
         3: "Integration", 4: "Evaluation, Testing, and Optimization", 5: "Governance, Safety, and Risk Management",
         6: "Stakeholder Communication and Lifecycle Management", 7: "Developer Productivity and Operational Enablement"}
MODULES = {1: "01_solution_design", 2: "02_models_prompting_context", 3: "03_integration", 4: "04_evaluation_testing",
           5: "05_governance_safety", 6: "06_stakeholder_lifecycle", 7: "07_devprod_enablement"}
# Free Claude Academy courses to add when a domain is weak (see docs/study-plan.md), with rough minutes.
COURSES = {
    1: (["Claude Platform 101", "Introduction to subagents"], 120),
    2: (["Give Claude the right context"], 120),
    3: (["Tool use with the Messages API", "Introduction to Model Context Protocol"], 150),
    4: (["Introduction to evals"], 60),
    5: (["Deploying Claude Enterprise with confidence (lessons 6-12)"], 70),
    6: (["Deploying Claude Enterprise with confidence (lessons 1-3, 13-14)"], 40),
    7: (["Claude Code 101", "Claude Code in action"], 150),
}
LESSON_MIN, CARD_MIN, QUESTION_MIN = 45, 0.5, 2.5
EVE_MIN, DAILY_OVERHEAD_MIN, CHECKPOINT_MIN = 165, 30, 40
FEYNMAN_MIN, SHORT_DAILY_MIN = 16, 15  # a short (triage) plan keeps 15 min a day for reviews, so a lesson still fits in 1 h

def load() -> tuple[list[dict], list[dict], set[str], dict]:
    qs = [q for f in sorted((ROOT / "question_bank").glob("d*.json")) for q in json.loads(f.read_text(encoding="utf-8"))]
    cp = ROOT / "flashcards" / "cards.json"
    cards = json.loads(cp.read_text(encoding="utf-8")) if cp.exists() else []
    pp = ROOT / "progress" / "progress.json"
    prog = json.loads(pp.read_text(encoding="utf-8")) if pp.exists() else {}
    # seen = cards already learned + questions already answered (any mode)
    seen = set(prog.get("cards", {})) | {h["id"] for h in prog.get("history", [])}
    latest = {}
    for h in prog.get("history", []):
        latest[h["id"]] = {"ok": bool(h.get("ok"))}
    return qs, cards, seen, {"answers": latest}


def pick_diagnostic(qs: list[dict]) -> list[str]:
    """Two questions per domain from different objectives, single-answer, medium/hard first."""
    out = []
    for d in range(1, 8):
        pool = sorted((q for q in qs if q["domain"] == d),
                      key=lambda q: (q["select"] != 1, -q.get("difficulty", 1) if q.get("difficulty", 1) < 3 else 0, q["id"]))
        chosen, objs = [], set()
        for q in pool:
            if q["objective"] not in objs:
                chosen.append(q["id"]); objs.add(q["objective"])
            if len(chosen) == 2:
                break
        out += chosen
    return out


def levels(qs: list[dict], diag: dict) -> dict[int, dict]:
    by = {d: [0, 0] for d in range(1, 8)}
    dom = {q["id"]: q["domain"] for q in qs}
    for qid, a in diag.get("answers", {}).items():
        if qid in dom:
            by[dom[qid]][1] += 1
            by[dom[qid]][0] += bool(a.get("ok"))
    return {d: {"correct": c, "asked": n, "level": round((c + 0.5) / (n + 1), 2) if n else 0.5, "measured": n > 0}
            for d, (c, n) in by.items()}


def pace(verdict: str | None) -> str | None:
    """For a learner who kept the date: the feasibility verdict at their committed hours, as a pace signal."""
    return {"feasible": "on_track", "tight": "slipping", "not_feasible": "behind"}.get(verdict or "")


def build(exam: date, hours: float | None = None, today: date | None = None, short: bool = False) -> dict:
    today = today or date.today()
    left = (exam - today).days
    if left < 0:
        return {"error": "exam date is in the past"}
    guide = "dec7"
    w = WEIGHTS[guide]
    qs, cards, seen, diag = load()
    lv = levels(qs, diag)
    rem_q = {d: sum(1 for q in qs if q["domain"] == d and q["id"] not in seen) for d in w}
    rem_c = {d: sum(1 for c in cards if c["domain"] == d and c["id"] not in seen) for d in w}
    total_q = {d: sum(1 for q in qs if q["domain"] == d) for d in w}
    # the lesson counts as done once half the domain's questions have been answered
    lesson = {d: 0 if total_q[d] and rem_q[d] <= total_q[d] / 2 else LESSON_MIN for d in w}
    weak = [d for d in w if lv[d]["asked"] >= 2 and lv[d]["level"] < 0.5]  # one answer is not evidence

    # ---- feasibility
    eve = left - 1 if left >= 3 else -1
    learn_days = max(1, left - 1 if left >= 3 else left)
    checkpoint = learn_days // 2 if left >= 5 else -1
    study = {d: (lesson[d] + rem_c[d] * CARD_MIN + rem_q[d] * QUESTION_MIN) * (1.6 - lv[d]["level"]) for d in w}
    per_domain = {d: round(study[d] + (COURSES[d][1] if d in weak else 0)) for d in w}
    required = sum(per_domain.values()) + (EVE_MIN if eve >= 0 else 60) + (DAILY_OVERHEAD_MIN + FEYNMAN_MIN) * learn_days \
        + (CHECKPOINT_MIN if checkpoint >= 0 else 0)
    feas = {"required_minutes": required, "per_domain_minutes": per_domain}
    baseline = None
    if any(v["measured"] for v in lv.values()):
        baseline = round(sum(w[d] * lv[d]["level"] for d in w) / sum(w.values()), 2)
        feas["baseline_weighted_level"] = baseline
        # how ready the learner is today, independent of the time left
        feas["readiness"] = "ready" if baseline >= 0.75 else "gaps" if baseline >= 0.55 else "not_ready"
    # the short plan never counts on less time than the material takes, even in a strong domain
    full = {d: max(study[d], lesson[d] + rem_c[d] * CARD_MIN + rem_q[d] * QUESTION_MIN) for d in w}
    covers = triage(w, lv, full, hours * 60 * (learn_days if eve >= 0 else max(1, left)) - SHORT_DAILY_MIN * learn_days) if hours else []
    if hours:
        available = round(hours * 60 * max(1, left))
        ratio = required / available
        feas.update(available_minutes=available, ratio=round(ratio, 2),
                    verdict="feasible" if ratio <= 1 else "tight" if ratio <= 1.25 else "not_feasible")
        if ratio > 1:
            need_h = math.ceil(required / max(1, left) / 30) / 2
            need_days = math.ceil(required / (hours * 60))
            new_date = today + timedelta(days=need_days + 1)
            feas["options"] = {
                # keep the date anyway: the learner may refuse to move and commit to the extra effort
                "more_hours": {"hours_per_day": need_h, "total_hours": round(required / 60, 1),
                               "effort": "very_high" if need_h >= max(5, hours * 1.5) else "high",
                               "note": f"{need_h} h/day keeps {exam.isoformat()}; the plan re-checks the pace every day"},
                "move_exam": {"earliest_date": new_date.isoformat(), "days_of_study": need_days},
                "triage": {"covers": covers},
            }
        if baseline is not None and baseline < 0.4 and left < 7:
            feas["warning"] = "Baseline below 40% with under a week left: moving the exam is strongly advised."

    # ---- day-by-day plan
    short = bool(short and hours)
    cover = {x["domain"]: x["coverage"] for x in covers} if short else {d: 1.0 for d in w}
    if short:
        checkpoint = -1
        rem_q = {d: int(rem_q[d] * cover[d]) for d in w}
        rem_c = {d: int(rem_c[d] * cover[d]) for d in w}
    eve_items, eve_min = (60, EVE_MIN) if not short or hours >= 2.5 else (40, 110) if hours >= 2 else (20, 55)
    eve_items = min(eve_items, len(qs))
    lessons = [d for d in sorted(w, key=lambda d: -w[d]) if lesson[d] and cover[d] >= (0.6 if short else 0)]
    courses = [] if short else [[d, COURSES[d][1]] for d in sorted(weak, key=lambda d: -w[d])]
    q_left, c_left = sum(rem_q.values()), sum(rem_c.values())
    if short:
        # lessons go in whole, heaviest domain first, while they fit next to the questions and cards
        day_room = max(0, hours * 60 - SHORT_DAILY_MIN)
        per_day = int(day_room // LESSON_MIN)
        spare = day_room * learn_days - q_left * QUESTION_MIN - c_left * CARD_MIN
        lessons = lessons[: max(0, min(per_day * learn_days, int(spare // LESSON_MIN)))]
    days = []
    for i in range(left + 1):
        d = today + timedelta(days=i)
        day = {"date": d.isoformat(), "weekday": d.strftime("%A"), "kind": "learn", "focus": [], "new_cards": 0,
               "new_questions": 0, "feynman": 0, "mock_items": 0, "tasks": [], "minutes": 0}
        if i == left:
            day.update(kind="exam", minutes=20,
                       tasks=["Skim the Study Studio's Rules & traps page (15 min)", "Clear only due cards", "No new material"])
        elif i == eve:
            day.update(kind="eve", mock_items=eve_items, minutes=eve_min,
                       tasks=[f"Timed mock ({eve_items} questions)", "Review every missed question and its trap tag",
                              "Clear everything due", "Re-read the decision tables of your weakest lesson"])
        else:
            days_rem = learn_days - min(i, learn_days - 1)
            n_read = math.ceil(len(lessons) / days_rem)
            if short:
                nq, nc = fit_day(q_left, c_left, len(lessons), n_read, days_rem, day_room)
            else:
                nq, nc = math.ceil(q_left / days_rem), math.ceil(c_left / days_rem)
            q_left, c_left = q_left - nq, c_left - nc
            need = sorted(((w[k] * (rem_q[k] + rem_c[k] / 2) / (1 + total_q[k]) * (1.6 - lv[k]["level"]), k)
                           for k in w if rem_q[k] + rem_c[k] > 0), reverse=True)
            focus = [k for _, k in need[:2]]
            tq, tc = nq, nc
            for _, k in need:
                a = min(rem_q[k], tq); rem_q[k] -= a; tq -= a
                b = min(rem_c[k], tc); rem_c[k] -= b; tc -= b
            order = list(dict.fromkeys([k for _, k in need] + lessons))
            read = [k for k in order if k in lessons][:n_read]
            lessons = [k for k in lessons if k not in read]
            mock = 20 if i == checkpoint else 0
            minutes = (nc * CARD_MIN + nq * QUESTION_MIN + len(read) * LESSON_MIN + (CHECKPOINT_MIN if mock else 0)
                       + (SHORT_DAILY_MIN if short else FEYNMAN_MIN + DAILY_OVERHEAD_MIN))
            tasks = [f"Read lesson {k}, {NAMES[k]} (modules/{MODULES[k]}/README.md, {LESSON_MIN} min)" for k in read]
            # fill the day with course sessions of 10 min or more; what is left of a course can be shorter
            room = hours * 60 - minutes if hours else math.ceil(sum(m for _, m in courses) / days_rem / 15) * 15
            while courses:
                k, m = courses[0]
                take = m if m <= room else int(room // 5) * 5
                if take < min(m, 10):
                    break
                whole = COURSES[k][1]
                tasks.append(f"Free Anthropic course for D{k} (it tested weak): {' + '.join(COURSES[k][0])}, "
                             + (f"about {whole} min" if take == whole else f"{'last ' if take == m else ''}{take} of about {whole} min"))
                minutes, room = minutes + take, room - take
                courses[0][1] -= take
                if not courses[0][1]:
                    courses.pop(0)
            tasks += [t for t, on in ((f"Learn {nc} new flashcards", nc), (f"Answer {nq} new scenario questions", nq),
                                      ("Clear everything due (cards + questions)", True),
                                      ("Explain 2 objectives from the focus domains in your own words", not short)) if on]
            if mock:
                tasks.append("Checkpoint mock: 20 questions")
            day.update(focus=focus, new_cards=nc, new_questions=nq, feynman=0 if short else 2, mock_items=mock,
                       tasks=tasks, minutes=round(minutes))
        days.append(day)
    plan = {"exam": exam.isoformat(), "days_left": left, "guide": guide, "weights": w, "levels": lv,
            "guide_note": "Exam guide v1.1 (Dec 7, 2026): 70 items, 60 scored.",
            "feasibility": feas, "days": days}
    if short:
        plan["short_plan_covers"] = covers
    if courses:
        plan["did_not_fit"] = [f"{' + '.join(COURSES[k][0])} (D{k}, {m} min)" for k, m in courses]
    if hours:
        plan["over_budget_days"] = [x["date"] for x in days if x["minutes"] > hours * 60]
    return plan


def fit_day(q_left: int, c_left: int, lessons: int, n_read: int, days_rem: int, room: float) -> tuple[int, int]:
    """Short plan: today's new questions and cards. Lessons come first; the rest is spread without going over `room`."""
    rest = q_left * QUESTION_MIN + c_left * CARD_MIN
    if not rest:
        return 0, 0
    read = n_read * LESSON_MIN
    level = (rest + lessons * LESSON_MIN) / days_rem - read  # brings today up to the average of the days left
    target = min(room - read, rest, math.ceil(max(rest / days_rem, level)))
    nc = min(c_left, int(c_left * target / rest))
    nq = min(q_left, int((target - nc * CARD_MIN) // QUESTION_MIN))
    nc += min(c_left - nc, int((target - nq * QUESTION_MIN - nc * CARD_MIN) // CARD_MIN))
    return nq, nc


def triage(w: dict, lv: dict, per_domain: dict, budget: float) -> list[dict]:
    """Split the time budget in proportion to exam value (weight × gap), capped at what each domain needs."""
    value = {d: w[d] * (1.1 - lv[d]["level"]) for d in w}
    alloc, open_, left = {d: 0.0 for d in w}, set(w), max(0.0, budget)
    while open_ and left > 1:
        tot = sum(value[d] for d in open_)
        spill = 0.0
        for d in list(open_):
            give = left * value[d] / tot
            room = per_domain[d] - alloc[d]
            if give >= room:
                alloc[d] = per_domain[d]; spill += give - room; open_.discard(d)
            else:
                alloc[d] += give
        left = spill
    return sorted(({"domain": d, "weight": w[d], "coverage": math.floor(alloc[d] / per_domain[d] * 100) / 100 if per_domain[d] else 1.0}
                   for d in w), key=lambda x: -x["weight"])


def to_markdown(plan: dict, hours: float | None) -> str:
    f = plan["feasibility"]
    out = [f"# Study plan · exam on {plan['exam']} ({plan['days_left']} days)", "", plan["guide_note"], ""]
    lv = plan["levels"]
    if any(v["measured"] for v in lv.values()):
        out.append("Baseline: " + " · ".join(f"D{d} {v['correct']}/{v['asked']}" for d, v in lv.items() if v["measured"]))
    out.append(f"Required ≈ {f['required_minutes'] / 60:.1f} h" + (f" · available ≈ {f['available_minutes'] / 60:.1f} h → **{f['verdict']}**" if "verdict" in f else ""))
    if "options" in f:
        o = f["options"]
        out += ["", "Options:", f"- Study {o['more_hours']['hours_per_day']} h/day and keep the date.",
                f"- Move the exam to {o['move_exam']['earliest_date']} or later.",
                "- Keep both and use a shorter plan (add --triage). Share of each domain it covers: " + ", ".join(f"D{x['domain']} {int(x['coverage'] * 100)}%" for x in o["triage"]["covers"])]
    if plan.get("short_plan_covers"):
        out.append("\n**This is the shorter plan.** What it leaves out is a risk on exam day.")
    if plan.get("did_not_fit"):
        out.append("\nDidn't fit your hours: " + "; ".join(plan["did_not_fit"]) + ".")
    if f.get("warning"):
        out.append(f"\n⚠️ {f['warning']}")
    out.append("")
    for d in plan["days"]:
        warn = " ⚠️ over your daily budget" if hours and d["minutes"] > hours * 60 else ""
        focus = " · focus " + ", ".join(f"D{k} {NAMES[k]}" for k in d["focus"]) if d["focus"] else ""
        out.append(f"## {d['weekday']} {d['date']} · ≈{d['minutes']} min{focus}{warn}")
        out += [f"- [ ] {t}" for t in d["tasks"]] + [""]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exam", help="exam date, YYYY-MM-DD")
    ap.add_argument("--hours", type=float, help="hours available per day (enables the feasibility verdict)")
    ap.add_argument("--triage", action="store_true", help="shorter plan: only what fits your hours (needs --hours)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    ap.add_argument("--pick-diagnostic", action="store_true", help="print the 14 diagnostic question IDs")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if a.pick_diagnostic:
        print(json.dumps(pick_diagnostic(load()[0])))
        return 0
    if not a.exam:
        ap.error("--exam is required")
    plan = build(date.fromisoformat(a.exam), a.hours, short=a.triage)
    if "error" in plan:
        print(plan["error"], file=sys.stderr)
        return 1
    print(json.dumps(plan, indent=1, ensure_ascii=False) if a.json else to_markdown(plan, a.hours))
    return 0


if __name__ == "__main__":
    sys.exit(main())
