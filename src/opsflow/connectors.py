"""Connector contracts. Implementations plug real APIs without changing core."""
from typing import Protocol
class Connector(Protocol):
    name:str
    def fetch_events(self)->list[dict]: ...
    def push_action(self,action:dict)->dict: ...
class WebhookConnector:
    name="webhook"
    def __init__(self,url): self.url=url
    def fetch_events(self): return []
    def push_action(self,action):
        import urllib.request,json
        req=urllib.request.Request(self.url,data=json.dumps(action).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=10) as r: return {"status":r.status}
# Planned: WhatsApp Business, Google Sheets, ERP/CRM webhooks — same contract.
