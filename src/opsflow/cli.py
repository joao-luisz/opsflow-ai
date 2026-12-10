import argparse, json
from .models import Process, Step, StepKind
from .analysis import report

def load(path):
    d=json.load(open(path,encoding="utf-8"))
    steps=[Step(s["name"],s["minutes"],StepKind(s.get("kind","manual")),
           s.get("error_rate",0),s.get("owner",""),s.get("automation_candidate",False))
           for s in d["steps"]]
    return Process(d["name"],steps,d.get("volume_per_month",0),d.get("hourly_cost_brl",0)), d.get("implementation_cost_brl",0)

def main():
    a=argparse.ArgumentParser(prog="opsflow"); a.add_argument("file")
    args=a.parse_args(); p,cost=load(args.file)
    print(json.dumps(report(p,cost),indent=2,ensure_ascii=False))
if __name__=="__main__": main()
