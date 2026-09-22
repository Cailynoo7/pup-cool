"""TS output stage: conditional DC calculations, not transient or physical validation."""
from pathlib import Path
import itertools,json,hashlib
P=Path('product');checks=[]
def ck(n,b):checks.append({'name':n,'passed':bool(b)})
# D1 hard grounded. TS--10k--S1. Source current positive into switch.
values=[]
for i,r0,r1,leak in itertools.product([72e-6,78e-6],[33000*.98,33000*1.02],[10000*.98,10000*1.02],[-2e-6,2e-6]):
 ts=(i-leak)*r0;s=ts-leak*r1;values.append((ts,s))
tsrange=[min(t for t,s in values),max(t for t,s in values)]
srange=[min(s for t,s in values),max(s for t,s in values)]
ck('VDD0 TS remains above2.2V with specified Ipoff',tsrange[0]>2.2)
ck('S stays in explicit0..3.6V test interval',srange[0]>=0 and srange[1]<=3.6)
remaining=72e-6-2.2/(33000*.98)-2e-6
ck('positive remaining board sink budget',remaining>0)
# On-state is illustrative:4.5ohm RON rated at8mA, not independently proven at TS microamp current.
on=[]
for i,r0,r1,ron in itertools.product([72e-6,78e-6],[33000*.98,33000*1.02],[10000*.98,10000*1.02],[0,4.5]):on.append(i/(1/r0+1/(r1+ron)))
ck('conditional on state between trip thresholds',min(on)>.33 and max(on)<2.0)
# Control node:47k pullup to validTEMP,100k pulldown; assumed combined leakage +/-3uA.
# 3uA is a design target, not a claim extending endpoint current specs.
sel=[]
for v,ru,rd,il in itertools.product([2.5,2.9],[47000*.98,47000*1.02],[100000*.98,100000*1.02],[-3e-6,3e-6]):sel.append((v/ru-il)/(1/ru+1/rd))
ck('conditional SEL high above1.2V',min(sel)>1.2)
# Valid clamp output <=0.25V is required, not guaranteed across low-supply trajectory.
ck('valid clamp below SEL VIL',.25<.45)
clamp_ma=(2.9-.25)/(47000*.98)*1000
frozen=json.loads((P/'charge-temperature-research.json').read_text())['frozen']
for f,h in frozen.items():ck('frozen '+f,hashlib.sha256(Path(f).read_bytes()).hexdigest()==h)
d=json.loads((P/'ts-output-research.json').read_text())
for e in d['evidence']:ck('evidence '+e['code'],hashlib.sha256(Path(e['path']).read_bytes()).hexdigest()==e['sha256'])
ck('not installed and not closed',not d['installed'] and not d['output_stage_closed'])
r={'status':'conditional_DC_checks','passed':sum(c['passed'] for c in checks),'total':len(checks),'checks':checks,'physical_validation':False,'output_stage_closed':False,'VDD0':{'TS_v':tsrange,'S1_v':srange,'D1_v':0,'Ipoff_abs_max_ua':2,'remaining_other_sink_budget_ua':remaining*1e6},'on_conditional_TS_v':[min(on),max(on)],'SEL_conditional_v':[min(sel),max(sel)],'clamp_pullup_current_ma':clamp_ma,'residual_supply_leakage_upper_ua':None,'system_off_upper_ua':None,'full_system_disable_time_max_us':None}
(P/'ts-output-validation.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if all(c['passed'] for c in checks) else 1)
