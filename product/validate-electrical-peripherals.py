"""Numbered connection/BOM consistency and conditional ordinary calculations.
NOT ERC, SPICE, prototype validation, or extreme-fault proof.
Run from repository root: python3 product/validate-electrical-peripherals.py
"""
import json, hashlib, itertools, math, csv
from pathlib import Path
P=Path('product')
def load(n): return json.loads((P/n).read_text())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def norm(v):
 if isinstance(v,dict): return {k:norm(x) for k,x in v.items()}
 if isinstance(v,list): return [norm(x) for x in v]
 return int(v) if isinstance(v,float) and v.is_integer() else v
checks=[]
def check(name,c): checks.append({'name':name,'passed':bool(c)})
b=load('bom.json');s=load('component-selection.json');n=load('electrical-peripheral-networks.json');c=load('constraints.json')
r=load('requirements.json')['requirements']
digest=hashlib.sha256(json.dumps(norm({k:v['value'] for k,v in r.items()}),sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
check('requirements unchanged',digest=='a901a252a2635aea3c060d3ae5c0d9ab492bf86d66cb563d8efceb9932aa89a4')
for name,d in [('bom',b),('selection',s)]:
 check(name+' BOM readiness is not performance certification',d['bom_ready'] is True and d['status']=='identities_and_architecture_ready_for_pcb_not_performance_verified')
 check(name+' requirements digest',d['requirements_digest']==digest)
 check(name+' unique ids',len({x['id'] for x in d['items']})==len(d['items']))
 refs=[]
 for x in d['items']:
  refs+=x.get('designators',[])
  if x.get('designators'): check(name+' quantity '+x['id'],x['quantity']==len(x['designators']))
  identity=hashlib.sha256('\0'.join(str(x.get(k,'')).strip().lower() for k in ['mpn','part_number','manufacturer','lcsc_code']).encode()).hexdigest()[:16]
  check(name+' identity '+x['id'],x.get('part_identity')==identity)
  ev=x.get('evidence',{})
  if 'datasheet_path' in ev: check(name+' evidence '+x['id'],sha(ev['datasheet_path'])==ev['sha256'])
 check(name+' unique references',len(refs)==len(set(refs)))
by={x['id']:x for x in b['items']}
for x in s['items']:check('selection synchronized '+x['id'],x==by[x['id']])
for sec in ['resistors','capacitors','inductors','active_devices']:
 for x in n[sec]:check('network binding '+x['ref'],x['ref'] in by[x['bom_id']]['designators'])
check('resistor sequence', [x['ref'] for x in n['resistors']]==['R'+str(i) for i in range(1,44)])
check('capacitor sequence', [x['ref'] for x in n['capacitors']]==['C'+str(i) for i in range(1,36)])
u={x['ref']:x['pinmap'] for x in n['active_devices']}
check('MCU 20 pads accounted',set(u['U3'])==set(map(str,range(1,21))))
check('MCU unique assigned signal pads',len(set(u['U3'].values()))==20)
check('DCT latch uses Q not inverted Q',u['U7']['5']=='RUN_Q' and u['U7']['3']=='NC')
check('TS not hard biased valid',u['U15']['2']=='TS' and u['U15']['3']=='TS_NORMAL')
res={x['ref']:x for x in n['resistors']}
check('CE startup only not temperature cycling',res['R28']['connection']=='TEMP_RESET_N-Q3.B')
check('CE USB bias only',res['R26']['connection']=='USB_LIMITED-CE')
check('fault separate gate, no pushpull/open-drain short',u['U5']['2']=='UV_OK' and u['U11']['4']=='BOOST_FAULT_N' and u['U16']['3']=='BOOST_FAULT_N' and u['U7']['6']==u['U16']['4'])
check('original USB limiter not C variant',by['usb_current_limiter']['mpn']=='TPS22950YBHR')
check('selected manufacturer-recommended inductor',by['boost_inductor']['mpn']=='XEL4030-102MEC')
check('no rejected inductor selected',all(x.get('lcsc_code')!='C161082' for x in b['items']))
check('Build72 source unchanged',sha('design/pup_cup_recovery/source/design.json')=='93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f')
check('Build72 STEP unchanged',sha('manufacturing/pup_cup_recovery/releases/export-4f37b42969e31c1410340fb5ca3f030c/model.step')=='df3e9a286819c0e9ce2852ce82965c73a4c669186ac51db78f2d95893810efd0')
check('standby bound remains unknown',c['electrical']['standby']['budget_ua'] is None)
# Electrical calculations are explicitly conditional, not pass/fail evidence for physical hardware.
vmin=2.267;unc=.008+.025+.005
cold_ref=15000*1.02/(15000*1.02+10000*.98)
hot_ref=10000*.98/(10000*.98+15000*1.02)
ntc10=19872*.95*(1-.0053);ntc40=5330*1.05*(1+.0048)
cold_margin=vmin*(ntc10/(ntc10+10200)-cold_ref)-unc
hot_margin=vmin*(hot_ref-ntc40/(ntc40+9800))-unc
check('conditional10C static inhibit',cold_margin>0)
check('conditional40C static inhibit',hot_margin>0)
check('conditional NTC open inhibit',vmin*(1-cold_ref)>unc)
check('conditional NTC short inhibit',vmin*hot_ref>unc)
curve=[(10,19872),(15,15698),(20,12488),(25,10000),(30,8059),(35,6535),(40,5330)]
def temp(res):
 for (ta,ra),(tb,rb) in zip(curve,curve[1:]):
  if rb<=res<=ra:return ta+(tb-ta)*math.log(ra/res)/math.log(ra/rb)
ts_valid=[]
for its,a,bb in itertools.product([72e-6,78e-6],[.98,1.02],[.98,1.02]):
 r1=33000*a;r2=10000*bb+4.5
 ts_valid.append(its/(1/r1+1/r2))
ts_invalid=[(its+leak)*33000*f for its,leak,f in itertools.product([72e-6,78e-6],[-2e-6,2e-6],[.98,1.02])]
check('conditional TS normal bounds',min(ts_valid)>.33 and max(ts_valid)<2.0)
check('conditional TS cold pause',min(ts_invalid)>2.2)
check('TMUX off signal within3.6V',max(ts_invalid)<3.6)
check('ISET range with2pct allocation',8660*1.02<8900)
check('BQ ILIM range with2pct allocation',5100*.98>=1100 and 5100*1.02<=8000)
check('TMR range with2pct allocation',68100*.98>=18000 and 68100*1.02<=72000)
# Use full hysteresis as uncertainty; 5mV input leakage allocation not a vendor bound.
temperature={'conditional_only':True,'rail_floor_v':vmin,'nominal_window_c':[temp(15000),temp(10000*.4/.6)],'cold10_margin_mv':cold_margin*1000,'hot40_margin_mv':hot_margin*1000,'uncertainty_mv':38,'leakage_allocation_mv':5,'TS_valid_v':[min(ts_valid),max(ts_valid)],'TS_invalid_v':[min(ts_invalid),max(ts_invalid)],'TS_off_leakage_allocation_ua':2,'startup':'G25 reset delay >=120ms under specified rail conditions; TLV7042 startup200us typical,not max','thermal_attachment_verified':False}
# 19.2k/50mA table scaled as an ENGINEERING ESTIMATE only. No claimed vendor bound.
rk=2*8.66
nom=1180/rk**1.072
low=34*(19.2/(rk*1.02))**1.072;high=66*(19.2/(rk*.98))**1.072
raw_branch=5.5/9800*1000+5.5/98000*1000+.060
usb={'nominal_ma':nom,'estimated_output_range_ma':[low,high],'estimate_method':'scale19.2k34/50/66mA table by exponent1.072; not guaranteed beyond table test condition','outside_limited_path_ma':raw_branch,'outside_path_terms':'Q2 base resistor <=5.5/9.8k; U14 FLT pullup<=5.5/98k; U14 IQ60uA. ESD leakage and cap charging not bounded here.','estimated_total_before_esd_and_inrush_ma':high+raw_branch,'guaranteed_total_ma':None,'raw_input_cap_nominal_uf':1.1,'raw_input_charge_at5v_uc':5.5,'normal_inrush_verified':False,'BQ_VINDPM_v':[4.35,4.5,4.63],'charger_ISET_nominal_ma':890000/8660,'termination_nominal_ma':10*8870/8660,'termination_range_ma_with2pct':[8*8870*.98/(8660*1.02),12*8870*1.02/(8660*.98)],'nominal_safety_timer_h':68100*360/2.7/1e6,'timer_note':'BQ datasheet p28: VIN-DPM/DPPM/thermal regulation proportionally slows fast-charge timer; TS pauses it. Retain timer, no thermal CE reset.','practical_charge_estimate':'For52mA actual:400/52=7.69h ideal CC; CV adds time. Not a promised completion time or minimum current.'}
check('conditional USB steady estimate below100mA',usb['estimated_total_before_esd_and_inrush_ma']<100)
lims={'min_ma':25230/(56*1.02)**1.016,'max_ma':22980/(56*.98)**.94}
# Feedback tolerance +/-2% allocation, PWM/PFM VREF min/max from datasheet.
vout=[v*(1+732000*a/(100000*bb)) for v,a,bb in itertools.product([.580,.585,.610],[.98,1.02],[.98,1.02])]
vin=3.1;eta=.8;iout=.15;vdesign=max(vout)
iavg=vdesign*iout/(vin*eta);leff=1e-6*.8*.7;freq=1e6
delta=vin*(1-vin/vdesign)/(leff*freq)
boost={'input_limiter_ma':lims,'remaining_battery_current_at_limit_ma':600-lims['max_ma'],'feedback_static_range_v':[min(vout),max(vout)],'feedback_note':'excludes ripple/transient and unspecified full-temperature FB leakage; no single-faultOVP claim','assumptions':{'vin_v':vin,'efficiency':eta,'fan_output_a':iout,'frequency_hz_typical':freq,'L_effective_uh':leff*1e6},'normal_input_average_a':iavg,'CCM_ripple_estimate_a':delta,'CCM_peak_estimate_a':iavg+delta/2,'peak_note':'conditional CCM approximation; light-load/DCM and startup need measurement','inductor_isat_a':9,'inductor_isat_is_typical':True,'inductor_DCR_max_ohm':.00978,'output_cap_nominal_uf':44,'output_cap_energy_at5v_mj':.5*44e-6*25*1000,'startup_cap_energy_with20pct_tolerance_mj':.5*44e-6*1.2*25*1000,'continuous_load_margin_ma':lims['min_ma']-iavg*1000,'biased_capacitance_verified':False,'typical_bias_design_evidence':'product/ordinary-capacitance-evidence.json'}
check('conditional fan operating current below limiter minimum',boost['continuous_load_margin_ma']>0)
check('conditional static feedback within fan4.5..5.5V',min(vout)>=4.5 and max(vout)<=5.5)
# Ideal asynchronous clear truth table. Removal of a fault cannot synthesize a clock edge.
truth=[]
for uv,usb_abs,allow,fault in itertools.product([0,1],repeat=4):
 permit=uv & usb_abs & allow & fault
 q=1 if permit else 0
 restored=q # no clock after inputs are restored
 truth.append(dict(uv=uv,usb_absent=usb_abs,run_allow=allow,boost_fault_n=fault,clear_n=permit,q_after_clear=q,q_after_restore_without_clock=restored))
check('ideal fault removal cannot restart',all(x['q_after_restore_without_clock']==0 for x in truth if not x['clear_n']))
# Flatten aliases to produce reviewable pin/net listing; NC pads deliberately excluded.
alias=n['symbolic_pin_aliases']|n['net_aliases']
def canon(net):
 seen=set()
 while net in alias and net not in seen:seen.add(net);net=alias[net]
 return net
netlist={}
for sec in ['resistors','capacitors','inductors']:
 for x in n[sec]:
  ends=x['connection'].split('-');check('two-ended '+x['ref'],len(ends)==2)
  for pad,net in enumerate(ends,1):netlist.setdefault(canon(net),[]).append(x['ref']+'.'+str(pad))
for x in n['active_devices']:
 for pad,net in x['pinmap'].items():
  if not net.startswith('NC'):netlist.setdefault(canon(net),[]).append(x['ref']+'.'+pad)
check('temperature reference wiring',{'U10.3','R21.2','R22.1'}<=set(netlist['COLD_REF']))
check('TS switch wiring',{'U1.1','U15.2','R34.1'}<=set(netlist['TS']))
check('no CE temperature gate', 'U15.1' in netlist['TEMP_OK'] and 'R28.1' not in netlist['TEMP_OK'])
# Human-facing export is not a KiCad/ERC netlist.
with (P/'electrical-connections.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator="\n");w.writerow(['net','component_pad_endpoints','status'])
 for net,ends in sorted(netlist.items()):w.writerow([net,';'.join(ends),'draft_no_erc'])
with (P/'electrical-bom.csv').open('w',newline='') as f:
 w=csv.writer(f,lineterminator="\n");cols=['id','mpn','lcsc_code','designators','quantity','package','image_url'];w.writerow(cols)
 for x in s['items']:w.writerow([';'.join(x.get(k,[])) if k=='designators' else x.get(k,'') for k in cols])
cap_ev=load('ordinary-capacitance-evidence.json')
for key,part in cap_ev['parts'].items():
 check('bias source hash '+key,sha(part['source_path'])==part['sha256'])
 check('bias exact electrical body '+key,part['mpn']==by[key]['mpn'])
for node in cap_ev['nodes']:
 check('bias node bindings '+node['node'],all(ref in by[node['bom_id']]['designators'] for ref in node['refs']))
 if node['minimum_uf'] is not None:check('conditional capacitance '+node['node'],node['allocated_total_uf']>=node['minimum_uf'])
check('physical capacitance not falsely certified',all(x['guaranteed_minimum_uf'] is None for x in cap_ev['nodes']))
follow=load('usb-off-current-evidence.json')
check('USB off evidence bound to current connections',follow['network_sha256']==sha(P/'electrical-peripheral-networks.json'))
for key,src in follow['sources'].items():
 check('USB off source hash '+key,sha(src['path'])==src['sha256'])
check('USB total not falsely guaranteed',follow['usb']['guaranteed_total_ma'] is None)
check('off total not falsely guaranteed',follow['standby']['whole_device_upper_ua'] is None)
check('external meter excludes internal protection',follow['standby']['measurement_correction']['external_terminal_measurement_includes_protection'] is False)
check('pack allowance keeps original20uA target',follow['standby']['target_ua']==20 and follow['standby']['measurement_correction']['external_target_if7ua_applicable']==13)
check('USB off physical tests not falsely claimed',follow['physical_tests_performed'] is False)
usb['normal_operation_followup']='product/usb-off-current-evidence.json'
result={'status':'document_and_conditional_checks_passed' if all(x['passed'] for x in checks) else 'document_checks_failed','electrical_validation_status':'ordinary_evidence_pending_not_release','passed':sum(x['passed'] for x in checks),'total':len(checks),'checks':checks,'temperature':temperature,'usb':usb,'boost':boost,'ideal_interlock_truth_table':truth,'standby_ua':{'target':20,'guaranteed_upper_bound':None},'remaining':b['unresolved_items'],'not_performed':['ERC','SPICE','PCB placement/routing','CAD changes','physical tests','independent review','extreme-fault proof']}
(P/'electrical-peripheral-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['checks','ideal_interlock_truth_table','remaining']},ensure_ascii=False,indent=2))
for x in checks:
 if not x['passed']: print('FAIL:',x['name'])
raise SystemExit(0 if all(x['passed'] for x in checks) else 1)