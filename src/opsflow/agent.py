"""Interview agent: turns operator answers into a measurable AS-IS map."""
QUESTIONS=["What triggers the process?","What are the steps, in order?","Where do errors happen?",
"How many cases per month?","What does one hour of the team cost?","What must never be automated?"]
def next_question(answered:int)->str|None:
    return QUESTIONS[answered] if answered<len(QUESTIONS) else None
def score_readiness(p)->dict:
    checks={"steps_mapped":len(p.steps)>=3,"volume_known":p.volume_per_month>0,
    "cost_known":p.hourly_cost_brl>0,"errors_measured":any(s.error_rate for s in p.steps)}
    return {"score":round(sum(checks.values())/len(checks)*100),"checks":checks}
