"""Conditional DC/startup envelope arithmetic. Not a circuit simulator or qualification."""
from pathlib import Path
import hashlib, itertools, json
P=Path('product')
d=json.loads((P/'ts-residual-startup-research.json').read_text())
a=d['calculation_inputs']; checks=[]
def ck(name, ok): checks.append({'name':name,'passed':bool(ok)})
def v(key):return a[key]['value']
def corners(n):return [n*(1-v('passive_error')),n*(1+v('passive_error'))]
ru=corners(v('sel_up_ohm'));rd=corners(v('sel_down_ohm'));il=v('sel_total_leak_abs_a')
def node_range(supply):
 vals=[(supply/r+i)/(1/r+1/s) for r,s,i in itertools.product(ru,rd,[-il,il])]
 return [min(vals),max(vals)]
def clamp_required(supply,vol):
 return max((supply-vol)/r-vol/s+il for r,s in itertools.product(ru,rd))
# Independent worst threshold/hysteresis corners; settled-state argument only.
bq_uvlo_down_min=3.2-.3
ck('common VCHG sub1.5 is below worst settled BQ falling UVLO',bq_uvlo_down_min>1.5)
old_sel=.8*100/(47+100)
ck('old47k100k is rejected even without leakage belowPOR',old_sel>.45)
low=node_range(.8)
ck('conditional belowPOR passive SEL low',low[1]<.45)
por_i=clamp_required(1.3,.2)
ck('conditional POR clamp needs less than15uA',por_i<15e-6)
mid_i=clamp_required(1.8,.3)
ck('conditional middle clamp below0.4mA',mid_i<.4e-3)
normal_i=clamp_required(5.5,.4)
ck('conditional normal clamp below1mA',normal_i<1e-3)
ck('documented0.3V and0.4V clamp levels below VIL',max(.3,.4)<.45)
R=corners(v('rc_resistor_ohm'));cmin,cmax=v('rc_cap_effective_f');inj=v('vsup_positive_injection_max_a')
# Worst ideal charging slope neglects loads; any positive injection counted separately.
rise_min= cmin/(5.5/min(R)+inj)
ck('conditional RC slope slower than15us per volt',rise_min>=15e-6)
vsup_min=v('vchg_settled_enable_range_v')[0]-max(R)*v('vsup_load_max_a')
ck('settled normal VSUP in supervisor range',vsup_min>=1.8 and 5.5<=6.5)
high=node_range(vsup_min)
ck('conditional settled normal SEL high',high[0]>=1.2)
ck('SEL stays below5.5V maximum in model',node_range(5.5)[1]<5.5)
delay_margin_ms=12-.450
ck('minimum release delay longer than comparator startup',delay_margin_ms>0)
bleed=corners(v('vchg_bleed_ohm'))
floating=[{'injection_ua':i*1e6,'vchg_upper_v':i*max(bleed)} for i in v('vchg_external_injection_sweep_a')]
# These values are requirements on injection, never inferred guarantees.
residual_limit_ua=1.5/max(bleed)*1e6
nocharge_limit_ua=bq_uvlo_down_min/max(bleed)*1e6
ck('conditional100uA equilibrium below1.5V',100e-6*max(bleed)<1.5)
ck('zero-volt inference explicitly false for positive injection',2e-6*max(bleed)>0)
# Worst direct supply RC resistor current: upstream current limiting must absorb this.
inrush_ma=5.5/min(R)*1000
bleed_ua=5.5/min(bleed)*1e6
# Analog state-machine unknowns remain unknown in the evidence record.
ck('item1 and installation remain false',not d['item1_closed'] and not d['installed'] and not d['bom_ready'])
ck('all residual evidence gaps remain explicit',len(d['risks'])==6 and all(x['status']=='open' for x in d['risks']))
for e in d['evidence']:
 ck('evidence SHA '+e['code'],hashlib.sha256(Path(e['path']).read_bytes()).hexdigest()==e['sha256'])
base=json.loads((P/'charge-temperature-research.json').read_text())
for f,h in base['frozen'].items():ck('frozen '+f,hashlib.sha256(Path(f).read_bytes()).hexdigest()==h)
# Also preserve all installed BOM/constraint sources relative to snapshot in research report.
for f,h in d.get('additional_frozen',{}).items():ck('additional frozen '+f,hashlib.sha256(Path(f).read_bytes()).hexdigest()==h)
r={'status':'conditional_calculation_only','passed':sum(x['passed'] for x in checks),'total':len(checks),'checks':checks,
 'results':{'bq_settled_falling_uvlo_min_v':bq_uvlo_down_min,'old_sel_at_0_8_no_leak_v':old_sel,
 'new_sel_at_0_8_v':low,'belowPOR_low_margin_mv':(.45-low[1])*1000,
 'POR_clamp_required_ua':por_i*1e6,'middle_clamp_required_ua':mid_i*1e6,'normal_clamp_required_ua':normal_i*1e6,
 'ideal_RC_rise_min_us_per_v':rise_min*1e6,'VSUP_settled_min_v':vsup_min,'SEL_settled_min_range_v':high,
 'startup_release_minus_detector_ms':delay_margin_ms,'floating_sensitivity':floating,
 'injection_to_reach1_5V_ua':residual_limit_ua,'injection_to_reach2_9V_ua':nocharge_limit_ua,
 'bleed_at5_5V_max_ua':bleed_ua,'supervisor_RC_initial_input_ma':inrush_ma},
 'scope_limits':['No validated injection maxima; all leakage-target dependent results conditional','No transient simulation; no arbitrary brownout or rearm proof','BQ UVLO static exclusion is not zero-delay cutoff','New rails not installed; upstream USB protection and LDO remain unresolved'],
 'item1_closed':False,'system_off_upper_ua':None,'full_disable_delay_max_us':None,'physical_validation':False}
(P/'ts-residual-startup-validation.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(r,ensure_ascii=False,indent=2))
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)
