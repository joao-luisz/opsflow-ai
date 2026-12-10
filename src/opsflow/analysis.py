from .models import Process, StepKind

def cycle_time_minutes(p: Process) -> float:
    p.validate(); return sum(s.minutes for s in p.steps)

def manual_time_minutes(p: Process) -> float:
    return sum(s.minutes for s in p.steps if s.kind==StepKind.MANUAL)

def expected_errors_per_month(p: Process) -> float:
    return round(p.volume_per_month * sum(s.error_rate for s in p.steps), 2)

def monthly_cost_brl(p: Process) -> float:
    return round(cycle_time_minutes(p)/60 * p.volume_per_month * p.hourly_cost_brl, 2)

def automation_opportunities(p: Process) -> list[dict]:
    """Rank steps by monthly hours saved if automated (80% reduction assumed)."""
    out=[]
    for s in p.steps:
        if s.automation_candidate:
            hours=s.minutes*0.8/60*p.volume_per_month
            out.append({"step":s.name,"hours_saved_month":round(hours,2),
                        "brl_saved_month":round(hours*p.hourly_cost_brl,2),
                        "error_rate":s.error_rate})
    return sorted(out,key=lambda x:x["brl_saved_month"],reverse=True)

def roi(p: Process, implementation_cost_brl: float) -> dict:
    saved=sum(o["brl_saved_month"] for o in automation_opportunities(p))
    payback=round(implementation_cost_brl/saved,2) if saved else None
    return {"monthly_saving_brl":round(saved,2),"payback_months":payback,
            "annual_saving_brl":round(saved*12,2)}

def report(p: Process, implementation_cost_brl: float=0) -> dict:
    return {"process":p.name,"cycle_time_minutes":cycle_time_minutes(p),
      "manual_minutes":manual_time_minutes(p),
      "expected_errors_month":expected_errors_per_month(p),
      "monthly_cost_brl":monthly_cost_brl(p),
      "opportunities":automation_opportunities(p),
      "roi":roi(p,implementation_cost_brl)}
