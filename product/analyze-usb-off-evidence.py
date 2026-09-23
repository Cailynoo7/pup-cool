"""Ordinary-operation evidence arithmetic; never synthesizes a guaranteed total.
Run from project root. Does not simulate, test hardware, or change connectivity.
"""
import hashlib,json
from pathlib import Path
P=Path('product')
def load(f): return json.loads((P/f).read_text())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
n=load('electrical-peripheral-networks.json'); b=load('bom.json')
refs={x['ref']:x for k in ['resistors','capacitors','active_devices'] for x in n[k]}
sources={
 'usb_limiter':('c3230039-datasheet.pdf',[6,7,8,13]),
 'charger':('c54313-datasheet.pdf',[12,22]),
 'vbus_esd':('c48260-datasheet.pdf',[5]),
 'logic_switch':('c2149796-datasheet.pdf',[5,6]),
 'boost_switch':('c111738-datasheet.pdf',[7]),
 'mcu':('c5452432-datasheet.pdf',[15,48,62]),
 'ldo':('c5220176-datasheet.pdf',[6]),
 'pack':('pkcell-3898-20161129.pdf',[7])}
sources={k:{'path':str(P/'references/electrical-selection'/f),'sha256':sha(P/'references/electrical-selection'/f),'pages':pages,'visual_review':True,'visual_pages':{'usb_limiter':[6,7],'charger':[12],'vbus_esd':[5],'logic_switch':[5,6],'boost_switch':[7],'mcu':[48,62],'ldo':[6],'pack':[7]}[k]} for k,(f,pages) in sources.items()}
# Nominal constant-C sensitivity, not nonlinear capacitor charge integration.
c_uf=1.1; v=5.0
u14_est_ma=66*(19200/(17320*.98))**1.072
outside5_ma=5/9800*1000+5/98000*1000+.060+.000050+.0001
outside55_excluding_esd_ma=5.5/9800*1000+5.5/98000*1000+.060+.000050
usb={
 'measurement_boundary':'J1 VBUS before all branches; CC1/CC2 currents recorded separately, not silently declared included in a VBUS-only measurement',
 'target_ma':100,'guaranteed_total_ma':None,
 'equation':'I_VBUS = I_U14.OUT + I_U14.overhead + I_R13 + I_R42 + I_D2 + dQ_RAW/dt + other parasitic charging/leakage',
 'dc_estimate':{'limited_output_ma':u14_est_ma,'outside_at5v_ma':outside5_ma,'total_at5v_ma':u14_est_ma+outside5_ma,'outside_at5v5_excluding_D2_ma':outside55_excluding_esd_ma,'status':'scaled19.2k limit estimate,not guaranteed17.32k bound','D2_max_at5v_ua':.1,'D2_5v5_max_ua':None,'U14_ON_high_leakage_max_ua':.05,'U14_IQ_max_ua':60,'note':'R13 upper estimate ignores VBE for conservatism;R42 assumes FLT low;U14 IQ is open-output test condition; no sum here is a certified device bound'},
 'raw_input':{'refs':['C13','C29'],'nominal_uf':c_uf,'nominal_charge_at5v_uc':c_uf*v,'guaranteed_peak_ma':None,'ramp_examples':[{'linear_ramp_us':t,'nominal_cap_only_ma':c_uf*v/t*1000} for t in [10,50,100,1000]],'minimum_linear_ramp_us_for_cap_alone_100ma':c_uf*v/.100,'series_R_ohm_for_cap_alone_step100ma':v/.100,'note':'illustrative constant-C model,not measured or guaranteed; no input source slew/impedance bound;U14 does not limit its own upstream capacitors'},
 'limiter_dynamics':{'rise_us_typ':600,'turn_on_us_typ':800,'rise_conditions':'5V,25C,CL1uF,RL100ohm; not actual multi-rail load or VIN ramp test','current_response_us_typ':5,'reverse_response_us_typ':3,'reverse_current_max_at_VIN0_VOUT5_ua':38,'reverse_note':'not a direct battery drain term; USB_LIMITED is behind charger input isolation; transient reversal after unplug is separate from steady battery current','peak_guaranteed':False},
 'normal_unplug':'Track RAW_VBUS,USB_LIMITED,SYS,AON_2V8,USB_ABSENT,RUN_Q and VBUS current sign. Input capacitors may backfeed briefly; do not equate3us typical RCB with an instantaneous diode. Fault removal must not generate a new CLK.',
 'simple_series_resistor_rejected':{'R_ohm':50,'drop_at50ma_v':2.5,'reason':'5V step/cap-only100mA requires50ohm; at50mA leaves2.5V,below BQ VIN-DPM and ordinary charge operation. Not adopted.'},
 'closure':'manufacturer bound for actual17.32k setting AND upstream charge/source-slew constraint or redesigned input path; then normal insertion/reinsertion/load and VIN-DPM traces; no part selected or connection changed'
}
# Branches partition the supply path. Values with unlike conditions are not a sum.
branches=[
 {'id':'pack','refs':['battery'],'path':'cell B+/B- -> internal protection','value_ua':7,'kind':'pack_spec_limit','condition':'PKCELL2016 p7 supply current<=7uA; no explicit voltage/temperature test grid, applicability to installed pack retained as qualification','counting':'not seen by external P+/P- series meter'},
 {'id':'charger','refs':['U1'],'path':'BAT -> BQ internal -> ground','value_ua':6.5,'kind':'table_max_conditioned','condition':'input absent,CE high or low,OUT no load,TJ85C; actual SYS has loads; loaded-sleep incremental overhead not separately bounded','counting':'add SYS load once only; do not also add complete measuredJ2 current'},
 {'id':'sense_switch','refs':['U8'],'path':'BAT -> disabled BAT_MON switch','value_ua':.8,'kind':'table_max_conditioned','condition':'ON low,OUT=GND,-40..125C; verify actual off-output and no backfeed','counting':'do not add powered U5 and R18/R19 normal operating current again; downstream drain supplied through switch is not an independent BAT branch'},
 {'id':'ldo_overhead','refs':['U4'],'path':'SYS -> AON_2V8 (overhead only)','value_ua':None,'kind':'missing_loaded_max','condition':'no-load max0.060uA to85C is NOT loadedU4 bound;1% load ratio at25C typical only,specified for5uA..1mA','counting':'AON load counted separately, linear regulator is not an ideal power converter'},
 {'id':'mcu','refs':['U3'],'path':'AON_2V8 -> Shutdown MCU','value_ua':None,'kind':'characterized_points_not_board_bound','condition':'3V25C max-characterized0.072uA,3V85C1.2uA; no silent interpolation to2.8V or addition/deduplication of unspecified pad leak','counting':'DS13866Rev3 p62 gives typical-70nA but blank maximum,footnote references Ilkg(Max) and10uA allowance; cannot resolve from this table'},
 {'id':'run_switch','refs':['U9'],'path':'AON_2V8 -> disabled RUN_2V8 switch','value_ua':.8,'kind':'table_max_conditioned','condition':'same TPS22919 conditions; QOD=OUT in current circuit,24ohm is typical not guaranteed discharge resistance','counting':'U6/U7/U16 and FG/status pullups are downstream,not independently powered fromAON'},
 {'id':'boost_switch','refs':['U11'],'path':'SYS -> disabled boost input limiter','value_ua':1,'kind':'table_max_conditioned','condition':'VIN6.5V,no load onOUT,disabled; actual VIN and output loading differ','counting':'U2,L1,fan and feedback are downstream; do not add their powered Iq as another SYS branch'},
 {'id':'pins_and_passives','refs':['R16','R38','R39','R30','C15','C19','C21','C31','C32','C34'],'path':'AON/BAT/SYS -> passive leakage and MCU/cross-domain pins','value_ua':None,'kind':'unresolved','condition':'button released,NRST deasserted,debug absent; no opposing pulls; MLCC insulation/board contamination and cross-domain pin paths included','counting':'avoid double counting pin currents already captured in measured AON/J2 branch'},
 {'id':'usb_domain','refs':['U12','U10','U13','U14','U15','D1','D2','Q2','Q3'],'path':'unpowered USB/TEMP branches,possible leakage/backfeed viaU1/signals','value_ua':None,'kind':'state_dependent','condition':'RAW_VBUS/USB_LIMITED/TEMP_2V8 discharged; TS and status behavior confirmed; no assumed battery supply toU14 VOUT','counting':'do not addU14 38uA reverse test to battery sum without energized path; no claim off-domain current exactlyzero'}]
standby={
 'target_ua':20,'whole_device_upper_ua':None,'sum_of_incompatible_table_maxima_ua':None,
 'equation':'I_cell_electrical = I_external_J2 + I_protection; I_external_J2 = I_U8 + I_U1_overhead + I_SYS_load + directBAT_leak; I_SYS_load = I_U11 + I_U4_overhead + I_AON_load + SYS_leak',
 'branches':branches,
 'measurement_correction':{'old_claim_withdrawn':'measuring protectedpack terminals automatically includes protectionboard consumption','external_terminal_measurement_includes_protection':False,'do_not_open_pack':True,'external_target_if7ua_applicable':13,'acceptance':'I_external_J2 measured upper including instrument uncertainty + applicable protectionboard upper <=20uA. If7uA scope is not supported, keep cell-total result unresolved even if external current<=13uA. Never dismantle protected pack for this check.','self_discharge':'chemical self-discharge is not directly measured by this electrical current method'},
 'diagnostic_examples':{'button_held_2v8_100k_ua':28,'button_released_but_internal_pulldown_25k_100k_ua':2.8/125000*1e6,'NRST_forced_low_2v8_10k_ua':280,'sense_divider_accidentally_on_4v2_20k_ua':210,'note':'nominal diagnostic examples only; internal25k is datasheet weakpull minimum when enabled,not a claim thatShutdown enables it'},
 'shutdown_sequence_contract':['clear run permit before disablingSENSE_EN','disable ADC/VREF and debug clocks,stop PWM/timers; no firmware implemented','deassert NRST; button released before clear wake flags; WKUP1 falling edge','no internal pull opposing R16; configure low-power pulls as well asGPIOPUPDR; verify reference-manual register semantics before implementation','R30/R9/R10/R12/R8 passive pulldowns must hold safe states after MCU context loss; do not rely on retained push-pull output','check BAT_MON/RUN_2V8 collapse and no periodic wake; QOD typical falltime not guaranteed settling deadline'],
 'closure':'confirm pack-spec applicability and loadedBQ/LDO/pad bounds or capture separate external current and qualified pack allowance over normal operating conditions; no17uA claim'
}
checks=[]
def check(name,ok):checks.append({'name':name,'passed':bool(ok)})
check('raw caps upstream',all(refs[r]['connection']=='RAW_VBUS-GND' for r in ['C13','C29']))
check('USB detector upstream',refs['R13']['connection']=='RAW_VBUS-Q2.B')
check('U14 ON follows raw input',refs['U14']['pinmap']['A1']=='RAW_VBUS')
check('load switches disabled together',all(refs[r]['pinmap']['3']=='SENSE_EN' for r in ['U8','U9']))
check('local switch discharge wired',all(refs[r]['pinmap']['5']==refs[r]['pinmap']['6'] for r in ['U8','U9']))
check('button pullup stays AON',refs['R16']['connection']=='AON_2V8-BUTTON')
check('no guaranteed total invented',usb['guaranteed_total_ma'] is None and standby['whole_device_upper_ua'] is None)
check('external boundary excludes protection',not standby['measurement_correction']['external_terminal_measurement_includes_protection'])
check('7uA leaves13uA conditional external allocation',20-7==standby['measurement_correction']['external_target_if7ua_applicable'])
check('no performance claim from BOM readiness',usb['guaranteed_total_ma'] is None and standby['whole_device_upper_ua'] is None)
r={'date':'2026-09-23','status':'evidence_refined_not_product_validated','network_sha256':sha(P/'electrical-peripheral-networks.json'),'sources':sources,'usb':usb,'standby':standby,'checks':checks,'physical_tests_performed':False,'pcb_changed':False,'extreme_fault_research_resumed':False}
(P/'usb-off-current-evidence.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
assert all(x['passed'] for x in checks)
print(f"{len(checks)}/{len(checks)} evidence consistency checks passed; USB/off-current product targets remain unverified")
print('5V steady estimate mA:',usb['dc_estimate']['total_at5v_ma'])
