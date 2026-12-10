import sys; sys.path.insert(0,"src")
from opsflow.models import Process, Step
from opsflow.analysis import cycle_time_minutes, roi, automation_opportunities
def sample(): return Process("P",[Step("A",60,error_rate=.1,automation_candidate=True),Step("B",30)],100,50)
def test_cycle(): assert cycle_time_minutes(sample())==90
def test_ranking(): assert automation_opportunities(sample())[0]["step"]=="A"
def test_roi(): assert roi(sample(),8000)["payback_months"]>0
from opsflow.bpmn import to_bpmn
from opsflow.agent import next_question, score_readiness
def test_bpmn(): assert "bpmn:task" in to_bpmn(sample())
def test_agent(): assert next_question(0) and score_readiness(sample())["score"]==75
from opsflow.api import analyze
def test_api():
    r=analyze({"name":"X","volume_per_month":10,"hourly_cost_brl":50,"steps":[{"name":"A","minutes":60,"automation_candidate":True}]})
    assert r["cycle_time_minutes"]==60
