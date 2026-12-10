import sys; sys.path.insert(0,"src")
from opsflow.models import Process, Step
from opsflow.analysis import cycle_time_minutes, roi, automation_opportunities
def sample(): return Process("P",[Step("A",60,error_rate=.1,automation_candidate=True),Step("B",30)],100,50)
def test_cycle(): assert cycle_time_minutes(sample())==90
def test_ranking(): assert automation_opportunities(sample())[0]["step"]=="A"
def test_roi(): assert roi(sample(),8000)["payback_months"]>0
