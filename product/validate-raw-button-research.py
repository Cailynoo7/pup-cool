"""Abstract event model: proves only software policy under trusted events, not hardware behavior."""
import json,hashlib
from pathlib import Path
P=Path('product');d=json.loads((P/'raw-button-isolation-research.json').read_text());checks=[]
def ck(n,b):checks.append(dict(name=n,passed=bool(b)))
for p,h in d['frozen'].items():ck('frozen '+p,hashlib.sha256(Path(p).read_bytes()).hexdigest()==h)
for x in d['items']:ck('PDF '+x['lcsc_code'],hashlib.sha256(Path(x['evidence_path']).read_bytes()).hexdigest()==x['sha256'])
class Policy:
 def __init__(self,fresh=False):self.armed=fresh;self.start=None;self.run=False
 def tick(self,t,pressed,valid=True,inhibit=False,reset=False):
  if inhibit or reset or not valid:
   self.armed=False;self.start=None;self.run=False;return self.run
  if not pressed:
   self.armed=True;self.start=None;return self.run
  if self.armed and not self.run:
   if self.start is None:self.start=t
   if t-self.start>=1500:self.run=True
  return self.run
p=Policy(True);p.tick(100,True);ck('no backdate to wake',not p.tick(1500,True));ck('1500ms observed press',p.tick(1600,True))
p=Policy(True);p.tick(100,True);p.tick(700,False);p.tick(710,True);ck('release restarts timer',not p.tick(1600,True));ck('fresh full duration after release',p.tick(2210,True))
for cause in ['inhibit','reset','invalid']:
 p=Policy(True);p.tick(100,True)
 p.tick(500,True,valid=cause!='invalid',inhibit=cause=='inhibit',reset=cause=='reset')
 ck(cause+' held cannot restart',not p.tick(3000,True))
 p.tick(3010,False);p.tick(3020,True);ck(cause+' new press may restart',p.tick(4520,True))
p=Policy(False);ck('generic cold boot held not authorized',not p.tick(5000,True))
p=Policy(True);p.tick(100,True);p.tick(200,False);ck('short press does not start',not p.tick(2000,False))
# Brute-force fault/release times: events are assumed detected, not GPIO polling claims.
cases=0
for fault in range(0,1500,25):
 p=Policy(True);p.tick(0,True);p.tick(fault,True,inhibit=True);ck('fault%04d no recovery restart'%fault,not p.tick(5000,True));cases+=1
ck('no invented current upper bound',d['button_path_upper_ua'] is None and d['system_off_upper_ua'] is None)
ck('not installed',all(x['quantity_selected']==0 for x in d['items']))
ck('BOM not ready',json.loads((P/'bom.json').read_text())['bom_ready'] is False)
r=dict(status='abstract_research_checks_passed' if all(c['passed'] for c in checks) else 'failed',passed=sum(c['passed'] for c in checks),total=len(checks),checks=checks,hardware_verified=False,event_detection_assumed=True,cold_wake_token_assumed_not_implemented=True,swept_fault_cases=cases,button_path_upper_ua=None,system_off_upper_ua=None)
(P/'raw-button-isolation-validation.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(r['status'],r['passed'],r['total'])
raise SystemExit(0 if all(c['passed'] for c in checks) else 1)
