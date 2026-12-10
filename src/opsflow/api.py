"""Zero-dependency HTTP API: POST /analyze with process JSON."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .cli import load
from .models import Process, Step, StepKind
from .analysis import report
def analyze(d):
    steps=[Step(s["name"],s["minutes"],StepKind(s.get("kind","manual")),s.get("error_rate",0),s.get("owner",""),s.get("automation_candidate",False)) for s in d["steps"]]
    return report(Process(d["name"],steps,d.get("volume_per_month",0),d.get("hourly_cost_brl",0)),d.get("implementation_cost_brl",0))
class H(BaseHTTPRequestHandler):
    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        out=json.dumps(analyze(body)).encode()
        self.send_response(200);self.send_header("Content-Type","application/json");self.end_headers();self.wfile.write(out)
    def do_GET(self):
        self.send_response(200);self.end_headers();self.wfile.write(b'{"status":"ok","service":"opsflow-ai"}')
def main(): HTTPServer(("0.0.0.0",8000),H).serve_forever()
if __name__=="__main__": main()
