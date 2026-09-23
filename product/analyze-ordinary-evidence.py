"""Reproduce typical-curve design estimates, not guaranteed capacitance bounds."""
import json,hashlib
from pathlib import Path
P=Path('product');R=P/'references/electrical-selection'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
parts={}
for key,stem,mpn,nom,tol in [('c_10uf','cl21a106','CL21A106KAYNNNE',10,.1),('c_22uf','cl21a226','CL21A226MAQNNNE',22,.2),('c_1uf','cl10a105','CL10A105KB8NNNC',1,.1)]:
 p=R/(stem+'-page.txt');t=p.read_text();i=t.index('"graphType" : "DCBias"');g,_=json.JSONDecoder().raw_decode(t[t.rfind('{',0,i):]);d=g['selectPartsList'][0]
 assert d['partsName']==mpn[:-1]
 xy=sorted((float(x['x']),float(x['y'])) for x in d['chartList'][0]['data'])
 parts[key]={'mpn':mpn,'source_url':'https://product.samsungsem.com/mlcc/'+mpn[:-1]+'.do','source_path':str(p),'sha256':sha(p),'nominal_uf':nom,'tolerance':tol,'temperature_c':d['degC'],'measurement_hz':d['dsDcFre'],'ac_signal_v':d['dsDcSign'],'dc_bias_delta_c_percent':xy,'guaranteed':False,'source_disclaimer':'typical data for design reference only','lifecycle':'NRND' if stem=='cl21a226' else 'Mass Production','packaging_note':'Manufacturer page identifies electrical body with trailing #; BOM retains exact packaging suffix.'}
def estimate(key,v):
 p=parts[key];xy=p['dc_bias_delta_c_percent']
 for (a,b),(c,d) in zip(xy,xy[1:]):
  if a<=v<=c:
   retention=1+(b+(d-b)*(v-a)/(c-a))/100
   typical=p['nominal_uf']*retention
   return {'typical_uf':typical,'allocated_uf':typical*(1-p['tolerance'])*.85*.95,'retention':retention}
 raise ValueError(v)
# Capacitor-only arithmetic. Parallel parts share the same lot/curve uncertainty.
rows=[]
for name,key,refs,v,minimum,maximum in [('AON LDO output','c_10uf',['C15'],2.9,.5,22),('TEMP LDO output','c_10uf',['C16'],2.9,.5,22),('BAT charger bypass','c_10uf',['C19','C31'],4.3,4.7,47),('SYS charger bypass','c_10uf',['C21','C32'],4.5,4.7,47),('BOOST_IN','c_10uf',['C22'],4.5,None,None),('BOOST_OUT','c_22uf',['C23','C24'],5.5,4,1000),('USB_LIMITED BQ input','c_1uf',['C20','C30','C33'],5.5,1,10),('AON LDO local input','c_1uf',['C34'],4.5,None,None),('TEMP LDO local input','c_1uf',['C35'],5.5,None,None),('BAT_MON','c_1uf',['C17'],4.3,None,None),('RUN_2V8','c_1uf',['C18'],2.9,None,None),('RAW_VBUS','c_1uf',['C29'],5.5,None,None)]:
 e=estimate(key,v);num=len(refs);alloc=e['allocated_uf']*num
 rows.append({'node':name,'bom_id':key,'refs':refs,'voltage_v':v,'typical_total_uf':e['typical_uf']*num,'allocated_total_uf':alloc,'minimum_uf':minimum,'maximum_uf':maximum,'nominal_plus_tolerance_uf':parts[key]['nominal_uf']*num*(1+parts[key]['tolerance']),'allocated_minimum_met':None if minimum is None else alloc>=minimum,'guaranteed_minimum_uf':None})
result={'date':'2026-09-23','status':'typical_curve_design_supported_not_guaranteed','parts':parts,'assumptions':{'initial_tolerance':'10% or20% by exact identity','temperature_factor':.85,'temperature_factor_source':'X5R classification, multiplied with typical25C DC-bias curve; joint dependence not guaranteed','aging_factor':.95,'aging_source':'default5% engineering reserve,not manufacturer aging-rate/lifetime guarantee','method':'linear interpolation of sorted raw curve points; excludes0.1uF decouplers for conservatism'},'nodes':rows,'prior_single_cap_estimates_uf':{'BAT_C19_at4v3':estimate('c_10uf',4.3)['allocated_uf'],'SYS_C21_at4v5':estimate('c_10uf',4.5)['allocated_uf'],'USB_2x1u_at5v5':2*estimate('c_1uf',5.5)['allocated_uf']},'not_claimed':['lot minimum capacitance','full lifetime aging','independent proof from correlated parallel capacitors','PCB stability/transient verification']}
(P/'ordinary-capacitance-evidence.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
assert all(x['allocated_minimum_met'] is not False for x in rows)
print(json.dumps(rows,ensure_ascii=False,indent=2))
