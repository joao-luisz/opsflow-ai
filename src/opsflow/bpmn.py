from xml.sax.saxutils import escape
from .models import Process
def to_bpmn(p: Process) -> str:
    tasks="".join(f'<bpmn:task id="t{i}" name="{escape(s.name)}"/>' for i,s in enumerate(p.steps))
    flows="".join(f'<bpmn:sequenceFlow id="f{i}" sourceRef="t{i}" targetRef="t{i+1}"/>' for i in range(len(p.steps)-1))
    return f'<?xml version="1.0"?><bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"><bpmn:process id="p" name="{escape(p.name)}">{tasks}{flows}</bpmn:process></bpmn:definitions>'
