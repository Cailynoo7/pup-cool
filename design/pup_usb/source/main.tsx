import { board, usb, rotationForOpening } from './layout';
import { boardPropsFromRules, groundPourPropsFromRules, netPropsFor, pcbRules } from './lib/replicator-pcb';
// USB carrier draft. Native supplier footprints own pad geometry.
// Top faces the existing receptacle; rear service edge carries soldered wires.
export default () => <board width={board.width} height={board.height} {...boardPropsFromRules()}>
 {Object.keys(pcbRules.nets).map(n=><net name={n} {...netPropsFor(n)} />)}
 {groundPourPropsFromRules().map(p=><copperpour {...p}/>)}
 <connector name="J1" standard="usb_c" footprint="jlcpcb:C165948" pcbX={usb.x} pcbY={usb.y} layer={usb.side} pcbRotation={rotationForOpening(usb.nativeOpening,usb.targetOpening)} schSectionName="USB input" />
 <resistor name="R1" resistance="5.1k" footprint="jlcpcb:C23186" pcbX={-3.7} pcbY={2.8} pcbRotation={180} schSectionName="USB input" />
 <resistor name="R2" resistance="5.1k" footprint="jlcpcb:C23186" pcbX={3.5} pcbY={3} schSectionName="USB input" />
 <chip name="D1" footprint="jlcpcb:C1855726" pinLabels={{pin1:'CC1',pin2:'CC2',pin3:'GND'}} pcbX={0} pcbY={2.3} schSectionName="USB input" />
 <chip name="D2" footprint="jlcpcb:C48260" pinLabels={{pin1:'VBUS',pin2:'GND'}} pcbX={-3.8} pcbY={5} schSectionName="USB input" />
 <trace from=".J1 > .CC1" to="net.CC1"/><trace from=".J1 > .CC2" to="net.CC2"/>
 <trace from=".J1 > .VBUS1" to="net.RAW_VBUS"/><trace from=".J1 > .GND1" to="net.GND"/>
 <trace from=".R1 > .pin1" to="net.CC1"/><trace from=".R1 > .pin2" to="net.GND"/>
 <trace from=".R2 > .pin1" to="net.CC2"/><trace from=".R2 > .pin2" to="net.GND"/>
 <trace from=".D1 > .pin1" to="net.CC1"/><trace from=".D1 > .pin3" to="net.GND"/><trace from=".D1 > .pin2" to="net.CC2"/>
 <trace from=".D2 > .pin1" to="net.RAW_VBUS"/><trace from=".D2 > .pin2" to="net.GND"/>

<trace from=".J1 > .VBUS2" to="net.RAW_VBUS"/><trace from=".J1 > .GND2" to="net.GND"/>
{[[-1.27,'P','RAW_VBUS'],[1.27,'G','GND']].map(([x,r,n])=><>
<chip name={'W_USB_'+r} pinLabels={{pin1:'wire'}} pcbX={x as number} pcbY={5.15} schSectionName="USB input" footprint={<footprint>
<platedhole shape="circle" holeDiameter={1} outerDiameter={2} portHints={['pin1']}/>
<silkscreentext text={r as string} pcbY={0} layer="bottom" fontSize={0.7}/>
</footprint>}/><trace from={'.W_USB_'+r+' > .pin1'} to={'net.'+n}/>
</>)}

<trace from=".J1 > .EH1" to="net.GND"/><trace from=".J1 > .EH2" to="net.GND"/><trace from=".J1 > .EH3" to="net.GND"/><trace from=".J1 > .EH4" to="net.GND"/>
</board>;
