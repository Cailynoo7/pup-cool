import electricalPins from './electrical-pins.json';
import components from './circuit-data.json';
import { outline, placement, interfaces } from './layout';
import { boardPropsFromRules,groundPourPropsFromRules,netPropsFor,pcbRules } from './lib/replicator-pcb';
// Electrical revision4: full-speed only; external PWM stage removed. Top normal=dog+X, X=dogZ+7.5,Y=dogY-18.
// Placement draft: exact supplier footprints; fixed notched outline from Build72.
// Boundary pin model: RAW_VBUS/GND arrive from the existing USB daughterboard.
const interfaceAttributes=(ref:string,net:string|null)=>{
  if(ref==='W_USB_P') return {isPassive:true,providesPower:true,mustBeConnected:true};
  if(ref==='W_USB_G') return {isPassive:true,mustBeConnected:true};
  return net ? {isPassive:true,mustBeConnected:true} : {doNotConnect:true,mustBeConnected:false};
};
export default () => <board outline={outline} {...boardPropsFromRules()}>
{Object.keys(pcbRules.nets).map(n=><net key={n} name={n} {...netPropsFor(n)}/>)}
{groundPourPropsFromRules().map(p=><copperpour key={p.name} {...p}/>)}
<chip name="U1" {...electricalPins.U1} footprint="jlcpcb:C54313" {...placement.U1} schSectionName="Charge power"/>
<trace from=".U1 > .pin1" to="net.TS"/>
<trace from=".U1 > .pin2" to="net.BAT"/>
<trace from=".U1 > .pin3" to="net.BAT"/>
<trace from=".U1 > .pin4" to="net.CE"/>
<trace from=".U1 > .pin5" to="net.GND"/>
<trace from=".U1 > .pin6" to="net.GND"/>
<trace from=".U1 > .pin7" to="net.PGOOD_N"/>
<trace from=".U1 > .pin8" to="net.GND"/>
<trace from=".U1 > .pin9" to="net.CHG_N"/>
<trace from=".U1 > .pin10" to="net.SYS"/>
<trace from=".U1 > .pin11" to="net.SYS"/>
<trace from=".U1 > .pin12" to="net.BQ_ILIM"/>
<trace from=".U1 > .pin13" to="net.USB_LIMITED"/>
<trace from=".U1 > .pin14" to="net.TMR"/>
<trace from=".U1 > .pin15" to="net.ITERM"/>
<trace from=".U1 > .pin16" to="net.ISET"/>
<trace from=".U1 > .pin17" to="net.GND"/>
<chip name="U2" {...electricalPins.U2} footprint="jlcpcb:C919459" {...placement.U2} schSectionName="Boost power"/>
<trace from=".U2 > .pin1" to="net.FB"/>
<trace from=".U2 > .pin2" to="net.RUN_Q"/>
<trace from=".U2 > .pin3" to="net.BOOST_IN"/>
<trace from=".U2 > .pin4" to="net.GND"/>
<trace from=".U2 > .pin5" to="net.SW"/>
<trace from=".U2 > .pin6" to="net.BOOST_OUT"/>
<chip name="U3" {...electricalPins.U3} footprint="jlcpcb:C5456188" {...placement.U3} schSectionName="MCU and power"/>
<trace from=".U3 > .pin2" to="net.AON_2V8"/>
<trace from=".U3 > .pin3" to="net.GND"/>
<trace from=".U3 > .pin4" to="net.NRST"/>
<trace from=".U3 > .pin5" to="net.BUTTON"/>
<trace from=".U3 > .pin6" to="net.ADC_BAT"/>
<trace from=".U3 > .pin7" to="net.SENSE_EN"/>
<trace from=".U3 > .pin8" to="net.MCU_RUN_ALLOW"/>
<trace from=".U3 > .pin9" to="net.CLK"/>
<trace from=".U3 > .pin10" to="net.USB_ABSENT"/>
<trace from=".U3 > .pin12" to="net.FG"/>
<trace from=".U3 > .pin13" to="net.BOOST_FAULT_N"/>
<trace from=".U3 > .pin14" to="net.PGOOD_N"/>
<trace from=".U3 > .pin15" to="net.CHG_N"/>
<trace from=".U3 > .pin16" to="net.SWDIO"/>
<trace from=".U3 > .pin17" to="net.SWCLK"/>
<chip name="U4" {...electricalPins.U4} footprint="jlcpcb:C5220176" {...placement.U4} schSectionName="MCU and power"/>
<trace from=".U4 > .pin1" to="net.SYS"/>
<trace from=".U4 > .pin2" to="net.GND"/>
<trace from=".U4 > .pin3" to="net.SYS"/>
<trace from=".U4 > .pin5" to="net.AON_2V8"/>
<chip name="U12" {...electricalPins.U12} footprint="jlcpcb:C5220176" {...placement.U12} schSectionName="Charge temperature"/>
<trace from=".U12 > .pin1" to="net.USB_LIMITED"/>
<trace from=".U12 > .pin2" to="net.GND"/>
<trace from=".U12 > .pin3" to="net.USB_LIMITED"/>
<trace from=".U12 > .pin5" to="net.TEMP_2V8"/>
<chip name="U5" {...electricalPins.U5} footprint="jlcpcb:C485802" {...placement.U5} schSectionName="Run interlock"/>
<trace from=".U5 > .pin1" to="net.GND"/>
<trace from=".U5 > .pin2" to="net.UV_OK"/>
<trace from=".U5 > .pin3" to="net.BAT_MON"/>
<chip name="U6" {...electricalPins.U6} footprint="jlcpcb:C529281" {...placement.U6} schSectionName="Run interlock"/>
<trace from=".U6 > .pin1" to="net.UV_OK"/>
<trace from=".U6 > .pin2" to="net.GND"/>
<trace from=".U6 > .pin3" to="net.USB_ABSENT"/>
<trace from=".U6 > .pin4" to="net.BASE_PERMIT"/>
<trace from=".U6 > .pin5" to="net.RUN_2V8"/>
<trace from=".U6 > .pin6" to="net.MCU_RUN_ALLOW"/>
<chip name="U7" {...electricalPins.U7} footprint="jlcpcb:C840104" {...placement.U7} schSectionName="Run interlock"/>
<trace from=".U7 > .pin1" to="net.CLK"/>
<trace from=".U7 > .pin2" to="net.RUN_2V8"/>
<trace from=".U7 > .pin4" to="net.GND"/>
<trace from=".U7 > .pin5" to="net.RUN_Q"/>
<trace from=".U7 > .pin6" to="net.RUN_CLEAR_N"/>
<trace from=".U7 > .pin7" to="net.RUN_2V8"/>
<trace from=".U7 > .pin8" to="net.RUN_2V8"/>
<chip name="U8" {...electricalPins.U8} footprint="jlcpcb:C2149796" {...placement.U8} schSectionName="Run interlock"/>
<trace from=".U8 > .pin1" to="net.BAT"/>
<trace from=".U8 > .pin2" to="net.GND"/>
<trace from=".U8 > .pin3" to="net.SENSE_EN"/>
<trace from=".U8 > .pin5" to="net.BAT_MON"/>
<trace from=".U8 > .pin6" to="net.BAT_MON"/>
<chip name="U9" {...electricalPins.U9} footprint="jlcpcb:C2149796" {...placement.U9} schSectionName="MCU and power"/>
<trace from=".U9 > .pin1" to="net.AON_2V8"/>
<trace from=".U9 > .pin2" to="net.GND"/>
<trace from=".U9 > .pin3" to="net.SENSE_EN"/>
<trace from=".U9 > .pin5" to="net.RUN_2V8"/>
<trace from=".U9 > .pin6" to="net.RUN_2V8"/>
<chip name="U10" {...electricalPins.U10} footprint="jlcpcb:C2760466" {...placement.U10} schSectionName="Charge temperature"/>
<trace from=".U10 > .pin1" to="net.TEMP_OK"/>
<trace from=".U10 > .pin2" to="net.TEMP_SENSE"/>
<trace from=".U10 > .pin3" to="net.COLD_REF"/>
<trace from=".U10 > .pin4" to="net.GND"/>
<trace from=".U10 > .pin5" to="net.TEMP_SENSE"/>
<trace from=".U10 > .pin6" to="net.HOT_REF"/>
<trace from=".U10 > .pin7" to="net.TEMP_OK"/>
<trace from=".U10 > .pin8" to="net.TEMP_2V8"/>
<chip name="U11" {...electricalPins.U11} footprint="jlcpcb:C111738" {...placement.U11} schSectionName="Boost power"/>
<trace from=".U11 > .pin1" to="net.SYS"/>
<trace from=".U11 > .pin2" to="net.GND"/>
<trace from=".U11 > .pin3" to="net.RUN_Q"/>
<trace from=".U11 > .pin4" to="net.BOOST_FAULT_N"/>
<trace from=".U11 > .pin5" to="net.BOOST_ILIM"/>
<trace from=".U11 > .pin6" to="net.BOOST_IN"/>
<chip name="U13" {...electricalPins.U13} footprint="jlcpcb:C702201" {...placement.U13} schSectionName="Charge temperature"/>
<trace from=".U13 > .pin1" to="net.GND"/>
<trace from=".U13 > .pin2" to="net.TEMP_RESET_N"/>
<trace from=".U13 > .pin3" to="net.TEMP_2V8"/>
<chip name="U14" {...electricalPins.U14} footprint="jlcpcb:C3230039" {...placement.U14} schSectionName="USB input"/>
<trace from=".U14 > .A1" to="net.RAW_VBUS"/>
<trace from=".U14 > .A2" to="net.USB_FLT_N"/>
<trace from=".U14 > .B1" to="net.RAW_VBUS"/>
<trace from=".U14 > .B2" to="net.USB_LIMITED"/>
<trace from=".U14 > .C1" to="net.GND"/>
<trace from=".U14 > .C2" to="net.USB_ILIM"/>
<chip name="U15" {...electricalPins.U15} footprint="jlcpcb:C2866750" {...placement.U15} schSectionName="Charge temperature"/>
<trace from=".U15 > .pin1" to="net.TEMP_OK"/>
<trace from=".U15 > .pin2" to="net.TS"/>
<trace from=".U15 > .pin3" to="net.TS_NORMAL"/>
<trace from=".U15 > .pin4" to="net.GND"/>
<trace from=".U15 > .pin5" to="net.GND"/>
<trace from=".U15 > .pin6" to="net.GND"/>
<trace from=".U15 > .pin7" to="net.GND"/>
<trace from=".U15 > .pin8" to="net.GND"/>
<trace from=".U15 > .pin9" to="net.GND"/>
<trace from=".U15 > .pin10" to="net.GND"/>
<trace from=".U15 > .pin11" to="net.GND"/>
<trace from=".U15 > .pin12" to="net.GND"/>
<trace from=".U15 > .pin13" to="net.GND"/>
<trace from=".U15 > .pin14" to="net.TEMP_2V8"/>
<chip name="U16" {...electricalPins.U16} footprint="jlcpcb:C529281" {...placement.U16} schSectionName="Run interlock"/>
<trace from=".U16 > .pin1" to="net.BASE_PERMIT"/>
<trace from=".U16 > .pin2" to="net.GND"/>
<trace from=".U16 > .pin3" to="net.BOOST_FAULT_N"/>
<trace from=".U16 > .pin4" to="net.RUN_CLEAR_N"/>
<trace from=".U16 > .pin5" to="net.RUN_2V8"/>
<trace from=".U16 > .pin6" to="net.RUN_2V8"/>
<chip name="Q2" {...electricalPins.Q2} footprint="jlcpcb:C20526" {...placement.Q2} schSectionName="USB input"/>
<trace from=".Q2 > .pin1" to="net.Q2_B"/>
<trace from=".Q2 > .pin2" to="net.GND"/>
<trace from=".Q2 > .pin3" to="net.USB_ABSENT"/>
<chip name="Q3" {...electricalPins.Q3} footprint="jlcpcb:C20526" {...placement.Q3} schSectionName="Charge temperature"/>
<trace from=".Q3 > .pin1" to="net.Q3_B"/>
<trace from=".Q3 > .pin2" to="net.GND"/>
<trace from=".Q3 > .pin3" to="net.CE"/>
<resistor name="R3" manufacturerPartNumber="RC0603FR-078K66L" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C141682"]}} {...placement.R3} schSectionName="Charge power" resistance="8.66k"/>
<trace from=".R3 > .pin1" to="net.ISET"/>
<trace from=".R3 > .pin2" to="net.GND"/>
<resistor name="R4" manufacturerPartNumber="RC0603FR-078K87L" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C137675"]}} {...placement.R4} schSectionName="Charge power" resistance="8.87k"/>
<trace from=".R4 > .pin1" to="net.ITERM"/>
<trace from=".R4 > .pin2" to="net.GND"/>
<resistor name="R5" manufacturerPartNumber="RC0603FR-0768K1L" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C185315"]}} {...placement.R5} schSectionName="Charge power" resistance="68.1k"/>
<trace from=".R5 > .pin1" to="net.TMR"/>
<trace from=".R5 > .pin2" to="net.GND"/>
<resistor name="R6" manufacturerPartNumber="RC0603FR-07732KL" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C246003"]}} {...placement.R6} schSectionName="Boost power" resistance="732k"/>
<trace from=".R6 > .pin1" to="net.BOOST_OUT"/>
<trace from=".R6 > .pin2" to="net.FB"/>
<resistor name="R7" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R7} schSectionName="Boost power" resistance="100k"/>
<trace from=".R7 > .pin1" to="net.FB"/>
<trace from=".R7 > .pin2" to="net.GND"/>
<resistor name="R8" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R8} schSectionName="Boost power" resistance="10k"/>
<trace from=".R8 > .pin1" to="net.RUN_Q"/>
<trace from=".R8 > .pin2" to="net.GND"/>
<resistor name="R9" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R9} schSectionName="Run interlock" resistance="100k"/>
<trace from=".R9 > .pin1" to="net.MCU_RUN_ALLOW"/>
<trace from=".R9 > .pin2" to="net.GND"/>
<resistor name="R10" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R10} schSectionName="Run interlock" resistance="100k"/>
<trace from=".R10 > .pin1" to="net.CLK"/>
<trace from=".R10 > .pin2" to="net.GND"/>
<resistor name="R13" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R13} schSectionName="USB input" resistance="10k"/>
<trace from=".R13 > .pin1" to="net.RAW_VBUS"/>
<trace from=".R13 > .pin2" to="net.Q2_B"/>
<resistor name="R14" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R14} schSectionName="USB input" resistance="100k"/>
<trace from=".R14 > .pin1" to="net.Q2_B"/>
<trace from=".R14 > .pin2" to="net.GND"/>
<resistor name="R15" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R15} schSectionName="Run interlock" resistance="100k"/>
<trace from=".R15 > .pin1" to="net.RUN_2V8"/>
<trace from=".R15 > .pin2" to="net.USB_ABSENT"/>
<resistor name="R16" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R16} schSectionName="MCU and power" resistance="100k"/>
<trace from=".R16 > .pin1" to="net.AON_2V8"/>
<trace from=".R16 > .pin2" to="net.BUTTON"/>
<resistor name="R17" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R17} schSectionName="MCU and power" resistance="10k"/>
<trace from=".R17 > .pin1" to="net.RUN_2V8"/>
<trace from=".R17 > .pin2" to="net.FG"/>
<resistor name="R18" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R18} schSectionName="MCU and power" resistance="10k"/>
<trace from=".R18 > .pin1" to="net.BAT_MON"/>
<trace from=".R18 > .pin2" to="net.ADC_BAT"/>
<resistor name="R19" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R19} schSectionName="MCU and power" resistance="10k"/>
<trace from=".R19 > .pin1" to="net.ADC_BAT"/>
<trace from=".R19 > .pin2" to="net.GND"/>
<resistor name="R20" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R20} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R20 > .pin1" to="net.TEMP_2V8"/>
<trace from=".R20 > .pin2" to="net.TEMP_SENSE"/>
<resistor name="R21" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R21} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R21 > .pin1" to="net.TEMP_2V8"/>
<trace from=".R21 > .pin2" to="net.COLD_REF"/>
<resistor name="R22" manufacturerPartNumber="RC0603FR-0715KL" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C114661"]}} {...placement.R22} schSectionName="Charge temperature" resistance="15k"/>
<trace from=".R22 > .pin1" to="net.COLD_REF"/>
<trace from=".R22 > .pin2" to="net.GND"/>
<resistor name="R23" manufacturerPartNumber="RC0603FR-0715KL" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C114661"]}} {...placement.R23} schSectionName="Charge temperature" resistance="15k"/>
<trace from=".R23 > .pin1" to="net.TEMP_2V8"/>
<trace from=".R23 > .pin2" to="net.HOT_REF"/>
<resistor name="R24" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R24} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R24 > .pin1" to="net.HOT_REF"/>
<trace from=".R24 > .pin2" to="net.GND"/>
<resistor name="R25" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R25} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R25 > .pin1" to="net.TS_NORMAL"/>
<trace from=".R25 > .pin2" to="net.GND"/>
<resistor name="R26" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R26} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R26 > .pin1" to="net.USB_LIMITED"/>
<trace from=".R26 > .pin2" to="net.CE"/>
<resistor name="R27" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R27} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R27 > .pin1" to="net.TEMP_RESET_N"/>
<trace from=".R27 > .pin2" to="net.TEMP_OK"/>
<resistor name="R28" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R28} schSectionName="Charge temperature" resistance="10k"/>
<trace from=".R28 > .pin1" to="net.TEMP_RESET_N"/>
<trace from=".R28 > .pin2" to="net.Q3_B"/>
<resistor name="R29" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R29} schSectionName="Charge temperature" resistance="100k"/>
<trace from=".R29 > .pin1" to="net.Q3_B"/>
<trace from=".R29 > .pin2" to="net.GND"/>
<resistor name="R30" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R30} schSectionName="Run interlock" resistance="100k"/>
<trace from=".R30 > .pin1" to="net.SENSE_EN"/>
<trace from=".R30 > .pin2" to="net.GND"/>
<resistor name="R31" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R31} schSectionName="Run interlock" resistance="10k"/>
<trace from=".R31 > .pin1" to="net.RUN_2V8"/>
<trace from=".R31 > .pin2" to="net.BOOST_FAULT_N"/>
<resistor name="R32" manufacturerPartNumber="0603WAF5602T5E" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C23206"]}} {...placement.R32} schSectionName="Boost power" resistance="56k"/>
<trace from=".R32 > .pin1" to="net.BOOST_ILIM"/>
<trace from=".R32 > .pin2" to="net.GND"/>
<resistor name="R33" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R33} schSectionName="Charge temperature" resistance="100k"/>
<trace from=".R33 > .pin1" to="net.CE"/>
<trace from=".R33 > .pin2" to="net.GND"/>
<resistor name="R34" manufacturerPartNumber="RC0603FR-0733KL" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C126359"]}} {...placement.R34} schSectionName="Charge temperature" resistance="33k"/>
<trace from=".R34 > .pin1" to="net.TS"/>
<trace from=".R34 > .pin2" to="net.GND"/>
<resistor name="R35" manufacturerPartNumber="RC0603FR-078K66L" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C141682"]}} {...placement.R35} schSectionName="Charge temperature" resistance="8.66k"/>
<trace from=".R35 > .pin1" to="net.USB_ILIM"/>
<trace from=".R35 > .pin2" to="net.USB_ILIM_MID"/>
<resistor name="R36" manufacturerPartNumber="RC0603FR-078K66L" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C141682"]}} {...placement.R36} schSectionName="Charge temperature" resistance="8.66k"/>
<trace from=".R36 > .pin1" to="net.USB_ILIM_MID"/>
<trace from=".R36 > .pin2" to="net.GND"/>
<resistor name="R37" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R37} schSectionName="Charge temperature" resistance="100k"/>
<trace from=".R37 > .pin1" to="net.TEMP_OK"/>
<trace from=".R37 > .pin2" to="net.GND"/>
<resistor name="R38" manufacturerPartNumber="0402WGF1002TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25744" supplierPartNumbers={{jlcpcb:["C25744"]}} {...placement.R38} schSectionName="MCU and power" resistance="10k"/>
<trace from=".R38 > .pin1" to="net.AON_2V8"/>
<trace from=".R38 > .pin2" to="net.NRST"/>
<resistor name="R39" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R39} schSectionName="MCU and power" resistance="100k"/>
<trace from=".R39 > .pin1" to="net.SWCLK"/>
<trace from=".R39 > .pin2" to="net.GND"/>
<resistor name="R40" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R40} schSectionName="Run interlock" resistance="100k"/>
<trace from=".R40 > .pin1" to="net.RUN_2V8"/>
<trace from=".R40 > .pin2" to="net.PGOOD_N"/>
<resistor name="R41" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R41} schSectionName="Run interlock" resistance="100k"/>
<trace from=".R41 > .pin1" to="net.RUN_2V8"/>
<trace from=".R41 > .pin2" to="net.CHG_N"/>
<resistor name="R42" manufacturerPartNumber="0402WGF1003TCE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C25741" supplierPartNumbers={{jlcpcb:["C25741"]}} {...placement.R42} schSectionName="USB input" resistance="100k"/>
<trace from=".R42 > .pin1" to="net.RAW_VBUS"/>
<trace from=".R42 > .pin2" to="net.USB_FLT_N"/>
<resistor name="R43" manufacturerPartNumber="0603WAF5101T5E" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Resistor_SMD/R_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C23186"]}} {...placement.R43} schSectionName="Charge power" resistance="5.1k"/>
<trace from=".R43 > .pin1" to="net.BQ_ILIM"/>
<trace from=".R43 > .pin2" to="net.GND"/>
<capacitor name="C1" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C1} schSectionName="MCU and power" capacitance="100nF"/>
<trace from=".C1 > .pin1" to="net.AON_2V8"/>
<trace from=".C1 > .pin2" to="net.GND"/>
<capacitor name="C2" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C2} schSectionName="MCU and power" capacitance="100nF"/>
<trace from=".C2 > .pin1" to="net.SYS"/>
<trace from=".C2 > .pin2" to="net.GND"/>
<capacitor name="C3" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C3} schSectionName="MCU and power" capacitance="100nF"/>
<trace from=".C3 > .pin1" to="net.BAT_MON"/>
<trace from=".C3 > .pin2" to="net.GND"/>
<capacitor name="C4" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C4} schSectionName="Run interlock" capacitance="100nF"/>
<trace from=".C4 > .pin1" to="net.RUN_2V8"/>
<trace from=".C4 > .pin2" to="net.GND"/>
<capacitor name="C5" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C5} schSectionName="Run interlock" capacitance="100nF"/>
<trace from=".C5 > .pin1" to="net.RUN_2V8"/>
<trace from=".C5 > .pin2" to="net.GND"/>
<capacitor name="C6" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C6} schSectionName="Charge power" capacitance="100nF"/>
<trace from=".C6 > .pin1" to="net.BAT"/>
<trace from=".C6 > .pin2" to="net.GND"/>
<capacitor name="C7" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C7} schSectionName="MCU and power" capacitance="100nF"/>
<trace from=".C7 > .pin1" to="net.AON_2V8"/>
<trace from=".C7 > .pin2" to="net.GND"/>
<capacitor name="C8" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C8} schSectionName="Charge temperature" capacitance="100nF"/>
<trace from=".C8 > .pin1" to="net.TEMP_2V8"/>
<trace from=".C8 > .pin2" to="net.GND"/>
<capacitor name="C9" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C9} schSectionName="Charge temperature" capacitance="100nF"/>
<trace from=".C9 > .pin1" to="net.SYS"/>
<trace from=".C9 > .pin2" to="net.GND"/>
<capacitor name="C10" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C10} schSectionName="Charge temperature" capacitance="100nF"/>
<trace from=".C10 > .pin1" to="net.USB_LIMITED"/>
<trace from=".C10 > .pin2" to="net.GND"/>
<capacitor name="C11" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C11} schSectionName="MCU and power" capacitance="100nF"/>
<trace from=".C11 > .pin1" to="net.ADC_BAT"/>
<trace from=".C11 > .pin2" to="net.GND"/>
<capacitor name="C12" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C12} schSectionName="Charge temperature" capacitance="100nF"/>
<trace from=".C12 > .pin1" to="net.TEMP_SENSE"/>
<trace from=".C12 > .pin2" to="net.GND"/>
<capacitor name="C13" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C13} schSectionName="USB input" capacitance="100nF"/>
<trace from=".C13 > .pin1" to="net.RAW_VBUS"/>
<trace from=".C13 > .pin2" to="net.GND"/>
<capacitor name="C14" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C14} schSectionName="USB input" capacitance="100nF"/>
<trace from=".C14 > .pin1" to="net.USB_LIMITED"/>
<trace from=".C14 > .pin2" to="net.GND"/>
<capacitor name="C15" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C15} schSectionName="MCU and power" capacitance="10uF"/>
<trace from=".C15 > .pin1" to="net.AON_2V8"/>
<trace from=".C15 > .pin2" to="net.GND"/>
<capacitor name="C16" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C16} schSectionName="Charge temperature" capacitance="10uF"/>
<trace from=".C16 > .pin1" to="net.TEMP_2V8"/>
<trace from=".C16 > .pin2" to="net.GND"/>
<capacitor name="C17" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C17} schSectionName="MCU and power" capacitance="1uF"/>
<trace from=".C17 > .pin1" to="net.BAT_MON"/>
<trace from=".C17 > .pin2" to="net.GND"/>
<capacitor name="C18" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C18} schSectionName="Run interlock" capacitance="1uF"/>
<trace from=".C18 > .pin1" to="net.RUN_2V8"/>
<trace from=".C18 > .pin2" to="net.GND"/>
<capacitor name="C19" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C19} schSectionName="Charge power" capacitance="10uF"/>
<trace from=".C19 > .pin1" to="net.BAT"/>
<trace from=".C19 > .pin2" to="net.GND"/>
<capacitor name="C20" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C20} schSectionName="Charge power" capacitance="1uF"/>
<trace from=".C20 > .pin1" to="net.USB_LIMITED"/>
<trace from=".C20 > .pin2" to="net.GND"/>
<capacitor name="C21" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C21} schSectionName="Charge power" capacitance="10uF"/>
<trace from=".C21 > .pin1" to="net.SYS"/>
<trace from=".C21 > .pin2" to="net.GND"/>
<capacitor name="C22" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C22} schSectionName="Boost power" capacitance="10uF"/>
<trace from=".C22 > .pin1" to="net.BOOST_IN"/>
<trace from=".C22 > .pin2" to="net.GND"/>
<capacitor name="C23" manufacturerPartNumber="CL21A226MAQNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C45783"]}} {...placement.C23} schSectionName="Boost power" capacitance="22uF"/>
<trace from=".C23 > .pin1" to="net.BOOST_OUT"/>
<trace from=".C23 > .pin2" to="net.GND"/>
<capacitor name="C24" manufacturerPartNumber="CL21A226MAQNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C45783"]}} {...placement.C24} schSectionName="Boost power" capacitance="22uF"/>
<trace from=".C24 > .pin1" to="net.BOOST_OUT"/>
<trace from=".C24 > .pin2" to="net.GND"/>
<capacitor name="C25" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C25} schSectionName="Charge temperature" capacitance="100nF"/>
<trace from=".C25 > .pin1" to="net.TEMP_2V8"/>
<trace from=".C25 > .pin2" to="net.GND"/>
<capacitor name="C26" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C26} schSectionName="Charge temperature" capacitance="100nF"/>
<trace from=".C26 > .pin1" to="net.TEMP_2V8"/>
<trace from=".C26 > .pin2" to="net.GND"/>
<capacitor name="C27" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C27} schSectionName="Run interlock" capacitance="100nF"/>
<trace from=".C27 > .pin1" to="net.RUN_2V8"/>
<trace from=".C27 > .pin2" to="net.GND"/>
<capacitor name="C28" manufacturerPartNumber="CL05B104KO5NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="jlcpcb:C1525" supplierPartNumbers={{jlcpcb:["C1525"]}} {...placement.C28} schSectionName="MCU and power" capacitance="100nF"/>
<trace from=".C28 > .pin1" to="net.NRST"/>
<trace from=".C28 > .pin2" to="net.GND"/>
<capacitor name="C29" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C29} schSectionName="USB input" capacitance="1uF"/>
<trace from=".C29 > .pin1" to="net.RAW_VBUS"/>
<trace from=".C29 > .pin2" to="net.GND"/>
<capacitor name="C30" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C30} schSectionName="USB input" capacitance="1uF"/>
<trace from=".C30 > .pin1" to="net.USB_LIMITED"/>
<trace from=".C30 > .pin2" to="net.GND"/>
<capacitor name="C31" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C31} schSectionName="Charge power" capacitance="10uF"/>
<trace from=".C31 > .pin1" to="net.BAT"/>
<trace from=".C31 > .pin2" to="net.GND"/>
<capacitor name="C32" manufacturerPartNumber="CL21A106KAYNNNE" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0805_2012Metric" supplierPartNumbers={{jlcpcb:["C15850"]}} {...placement.C32} schSectionName="Charge power" capacitance="10uF"/>
<trace from=".C32 > .pin1" to="net.SYS"/>
<trace from=".C32 > .pin2" to="net.GND"/>
<capacitor name="C33" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C33} schSectionName="Charge power" capacitance="1uF"/>
<trace from=".C33 > .pin1" to="net.USB_LIMITED"/>
<trace from=".C33 > .pin2" to="net.GND"/>
<capacitor name="C34" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C34} schSectionName="Charge power" capacitance="1uF"/>
<trace from=".C34 > .pin1" to="net.SYS"/>
<trace from=".C34 > .pin2" to="net.GND"/>
<capacitor name="C35" manufacturerPartNumber="CL10A105KB8NNNC" pcbStyle={{silkscreenTextVisibility: "hidden"}} footprint="kicad:Capacitor_SMD/C_0603_1608Metric" supplierPartNumbers={{jlcpcb:["C15849"]}} {...placement.C35} schSectionName="Charge temperature" capacitance="1uF"/>
<trace from=".C35 > .pin1" to="net.USB_LIMITED"/>
<trace from=".C35 > .pin2" to="net.GND"/>
<inductor name="L1" footprint="jlcpcb:C5441341" {...placement.L1} schSectionName="Boost power" inductance="1uH"/>
<trace from=".L1 > .pin1" to="net.BOOST_IN"/>
<trace from=".L1 > .pin2" to="net.SW"/>
{/* Side actuator deliberately overhangs the existing board notch; all four copper lands remain on board with >=0.35mm edge clearance.
    Panasonic EVQP7A01P drawing and interface-review-2026-09-24 define this fixed installed pose.
    allowOffBoard is component-body permission only; copper/edge checks remain enabled.
    API: https://github.com/tscircuit/props/blob/main/lib/common/layout.ts */}
<chip name="SW1" {...electricalPins.SW1} footprint="jlcpcb:C79167" {...placement.SW1} allowOffBoard schSectionName="Control"/>
<chip name="J2" {...electricalPins.J2} footprint="jlcpcb:C295747" {...placement.J2} schSectionName="Power"/>
{/* EVQP7A datasheetp2: 1/1prime same pole,2/2prime opposite pole. */}
<trace from=".SW1 > .pin1" to="net.BUTTON"/><trace from=".SW1 > .pin3" to="net.BUTTON"/>
<trace from=".SW1 > .pin2" to="net.GND"/><trace from=".SW1 > .pin4" to="net.GND"/>
{/* Battery wiring definition: pad1 BAT,pad2 GND; mechanically retained pads3/4 unconnected. */}
<trace from=".J2 > .pin1" to="net.BAT"/><trace from=".J2 > .pin2" to="net.GND"/>
{/* W_FAN_4 retains its mechanical land only; no external PWM circuit or blue-wire solder joint. */}
{/* Service-only pads; battery powers programming,VREF is sense-only. Wire exits follow enclosure service path. */}
{interfaces.map(p=><>
<chip name={p.ref} {...placement[p.ref]} pinLabels={{pin1:'contact'}} pinAttributes={{pin1:interfaceAttributes(p.ref,p.net)}} schSectionName={p.section} footprint={<footprint>
{p.hole ? <platedhole shape="circle" holeDiameter={1} outerDiameter={2} portHints={['pin1']}/> : <smtpad shape="rect" width={p.width} height={p.height} portHints={['pin1']}/>}
</footprint>}/>{p.net && <trace from={'.'+p.ref+' > .pin1'} to={p.ref==='W_USB_P'?'.U14 > .pin1':p.ref==='W_USB_G'?'.U14 > .pin5':'net.'+p.net}/>}
</>)}
</board>;
