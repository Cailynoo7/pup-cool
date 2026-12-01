# 全速单档保护与启动时序复核 — 2026-11-26

结论：有效供电下的异步停机/不自行重新置位连接关系得到器件资料支持；**启动、掉电和软硬件集成尚未通过验收**。本轮仅复核并记录，没有改电路、阻值、固件、真实引脚属性、布局或铜线，没有导出STEP或制造文件。

当前复核绑定既有检查2be4ae7d-bf57-4de9-aab6-5febf4ade003。核对主板源文件与上一轮地回流改进的哈希一致，822段铜线、154过孔共976项保留；六层、36×16×1.6mm、108器件、15固定接口不变。现有填铜后未连接0、几何DRC错误0/警告16；8项真实引脚模型冲突和路由中间报告17项矛盾仍阻止整体验收。本轮不重复布线，也不将旧检查冒充新检查。

## 具体问题和顺序

### SEQ01 / 优先级1

端点：U3-11(PA6)=NC；W_FAN_4=NC；controller.c STARTUP/RUNNING；adapter.c PWM_MODULATE。

主板为全速单档，但主机核心仍在电源ready后300ms从100%切到40%，短按循环40/65/100；适配层仍要求Q1/PWM动作。3秒FG启动屏蔽也未实现。旧测试通过不能作为当前需求验收。

处理：先将控制核心、适配动作和测试统一到全速单档；删除外部PWM物理动作，保留长按开关、USB/UV/故障停机和释放后重启。不要改回三档需求或恢复Q1。

### SEQ02 / 优先级1

端点：U7-5 RUN_Q；R8-1 RUN_Q / R8-2 GND (100k)；U2-2 EN；U11-3 EN。

U7断电Ioff为高阻，并非主动拉低；100k下拉的最坏泄漏裕量不足以证明EN关断。仅10uA×101k=1.01V的保守筛查已超过U2的0.35V低门限最小值，也跨入U11的0.66..1.1V门限区。

处理：优先评估同位置同封装R8降低阻值、或具保证掉电低输出的方案。10k仅为候选：同一10uA预算约0.101V，正常运行增加约252uA，需全漏电/逻辑驱动/待机预算后再实施；本轮保持100k及物料。

证据边界：1.01V是泄漏预算筛查，不是实测节点电压；Ioff表列VO5.5V测试，不能假定实际低电压I-V或据此宣称已经误启动。U2 EN泄漏、PCB漏电、部分上电区仍需界定。

### SEQ03 / 优先级1

端点：U3-6 ADC_BAT；U3-10 USB_ABSENT；U3-13 BOOST_FAULT_N；U2-6 BOOST_OUT；U11-6 BOOST_IN；adapter.c PowerEvidence.ready/off。

MCU目前没有BOOST_OUT电压就绪/已放电输入，也没有直接RUN_Q/UV_OK输入。PGOOD_N来自充电器输入状态，不能当作升压PG。适配层从初始化即等待外部PowerEvidence.off，板上未实现该证据来源。

处理：在现有接口约束内明确控制命令完成与实际电压归零的不同验收；选择可落地的时序/FG确认方案或内部电压检测方案后实现HAL。不得把RUN_ALLOW、延时结束、USB_PGOOD或FG静止伪装成BOOST_OUT电压证据。

### SEQ04 / 优先级1

端点：U3-7 SENSE_EN；U8-6 BAT_MON；U9-6 RUN_2V8；U5-2 UV_OK；U6-4 BASE_PERMIT；U16-4 RUN_CLEAR_N；U7-1 CLK。

UV释放计时120..350ms从BAT_MON有效越阈开始，不是从SENSE_EN命令开始。现有400ms仅工程资格初值；正常1.5秒长按提供更长等待，但不能覆盖未界定慢升沿/中途跌落。适配层RUN_HIGH后立即调用CLK_PULSE，未实现门链建立、CLR恢复、CLK脉宽/边沿的物理延时合同。

处理：建立SENSE有效、ADC新鲜且稳定、UV资格、无USB/故障、RUN_ALLOW建立、门链稳定、一次CLK沿的顺序；在HAL实现有限等待及失败锁定。U7时序表和GPIO实测共同决定最小脉宽/建立时间，不用函数调用顺序代替。

### SEQ05 / 优先级1

端点：U11-1 SYS；U11-6 BOOST_IN；U2-3 BOOST_IN；U2-6 BOOST_OUT；W_FAN_1 BOOST_OUT；R32 56k。

U11和U2共用RUN_Q；700us升压软启动是无载典型值，不能替代真实风扇带载启动。既有56k限流418..527mA与风扇平均150mA不能证明启动峰值不触发5..10ms故障。EN低也不能证明BOOST_OUT已放完或叶轮立即停。

处理：保留限流不盲目提高；先捕获低电池/满电、残压重启、堵转与短路时的BAT/SYS/BOOST_IN/BOOST_OUT及输入电流、FAULT_N/RUN_Q/FG。区分电气关断时间、输出衰减时间和机械停转时间。

### SEQ06 / 优先级2

端点：Q2-3 USB_ABSENT；U5-2 UV_OK；U11-4 BOOST_FAULT_N；U7-6 RUN_CLEAR_N；U7-5 RUN_Q。

供电有效时，任一USB存在、UV无效、MCU不允许或U11故障可经与门异步清零U7。故障释放或U11因EN低复位后，没有CLK上升沿，Q仍低。该静态结论不等于慢电源斜坡/欠压失效区/窄脉冲可保证。

处理：用无新CLK条件覆盖USB插拔、UV回弹、过流故障解除、MCU复位与持键；检查CLK没有毛刺。USB慢升/跌落以RAW_VBUS-Q2路径门限和脉宽为依据，不能按USB线物理接触时刻承诺零延迟。

### SEQ07 / 优先级2

端点：U13-2 TEMP_RESET_N；R28 Q3_B；Q3-3 CE；R27 TEMP_OK；U10-1/7 TEMP_OK；U15-1 SEL1；U1-1 TS。

实际Q3基极由TEMP_RESET_N经R28驱动，而非TEMP_OK。U13复位期间CE被拉高；释放后CE允许充电，温度窗口经U15把10k支路接入TS，越界只断该支路，由33k产生原生TS冷暂停。TS暂停保留定时器且CHG可保持低。

处理：保持该分工；不将CHG_N低解释成一定在充电。检查USB_LIMITED/TEMP_2V8/RESET/CE/TEMP_OK/TS慢升慢降和NTC断短路；50ms是TS故障去抖典型值，不作最坏禁充时间。U10 POR高阻及U13低压带载条件必须纳入。

## 时序合同

| 阶段 | 必须保持的关系 |
|---|---|
| reset/off | RUN_ALLOW=0,CLK=0,SENSE_EN=0; no restored run state; establish documented reset/wake/release policy. R8 shutdown margin still open. |
| sense qualification | Valid fresh longpress; RUN_ALLOW/CLK stay0; enableSENSE, acquire calibratedADC after settling; require stable battery>=3500mV, UV qualification complete and USB/fault veto inactive. 400ms is existingdefault, not a ramp-independent proof. |
| arm | Set RUN_ALLOW; allow U6/U16clear-release propagation and U7setup; emit exactlyone documentedCLK pulse; noexternalPWM action. |
| fullspeed startup | Keep singlefullspeed request, no300ms drop to40%; FG masking existingdefault3s fromRUN_Q start intent needs actualtiming bound and measuredqualification. Do not fabricate aBOOST_OUTready indication. |
| running | Shortpress does not change speed; <3300mV continuously1s is existingsoftwaredefault; USB/hardwareUV/fault veto independent of firmware; noFG continuously1s afterstartupmask locks off. |
| stop/rearm | DeassertRUN_ALLOW, holdCLKlow first; confirmcommandpath/clear guard before SENSE removal and IO highZ. Define separately when output is electrically discharged; on USB/fault release noCLK, require a fresh released-then-held button operation. |
| USB charging | RAW_VBUS detector inhibitsrun; U13qualifiescharge rail, Q3controlsCE; U10/U15/TS handletemperaturepause without cyclingCE. Charging may resume aftertemperature valid; fanmustnot autoresume. |

## 器件证据与限制

器件页码均为PDF物理页；精确文件哈希、实际编译端点及16种互锁输入真值组合保存在伴随JSON。

- U7 / SN74LVC1G74DCTR：第6,7,10页。VCC operating minimum1.65V; unpowered Ioff disables output, not active-low drive; Ioff +/-10uA atVCC0,VI/VO5.5V; async clear and rising-edge D/Q truth table; clock/clear setup and pulse widths must be implemented. [原厂资料](https://www.ti.com/lit/ds/symlink/sn74lvc1g74.pdf)
- U5/U13 / TPS3839G33DBZR / TPS3839G25DBZR：第7,8页。G33 falling3.003/3.080/3.126V; G25 falling2.267/2.325/2.360V; reset release120/200/350ms; falling delay20us typical only; 0.6V valid-reset statement hasIOL1uA condition. [原厂资料](https://www.ti.com/lit/ds/symlink/tps3839.pdf)
- U8/U9 / TPS22919DCKR：第3,5,6页。pin5QOD and6VOUT are correctly tied together; discharge is enabled on BAT_MON andRUN_2V8. Fall times are typical under listed capacitance/load conditions, not total-system maximum shutdown times. [原厂资料](https://www.ti.com/lit/ds/symlink/tps22919.pdf)
- U11 / TPS2553DBVR-1：第7,14页。Exact -1 latch-off version. EN threshold0.66..1.1V; ENleak+/-0.5uA under listed tests. OCfault delay5..10ms; reversefault2..6ms. ENtoggle/powercycle resets fault, but U7still requires a fresh clock edge. 2us short response is typical, not total response bound. [原厂资料](https://www.ti.com/lit/ds/symlink/tps2553-1.pdf)
- U2 / TPS61023DRLR：第5页。700us soft-start typical atVIN2.5V,Ceff10uF,no load, no max. EN falling threshold min0.35V. Simultaneous U11/U2enable is cascaded power-up, not proof of ready output. OVP5.5..6.0V, not guaranteed fan5.5V clamp. [原厂资料](https://www.ti.com/lit/ds/symlink/tps61023.pdf)
- U1 / BQ24074RGTR：第8,13,29页。CE high disables charging while OUT staysactive. TSfault suspends charging and timer counting, CHG remainslow. TSfaultdelay50ms typical only; INTC72..78uA, VHOT270..330mV, VCOLD2.0..2.2V. [原厂资料](https://www.ti.com/lit/ds/symlink/bq24074.pdf)
- U10 / TLV7042DGKR：第17页。Open-drain output remains high impedance in POR belowminimum supply, not a guaranteed logic-low temperature veto. [原厂资料](https://www.ti.com/lit/ds/symlink/tlv7042.pdf)
- U15 / TMUX1511PWR：第20页。SEL high connects bidirectional analog channel; powered-off isolation and internalSELpulldown. Keep actual analogbidirectional pin properties. [原厂资料](https://www.ti.com/lit/ds/symlink/tmux1511.pdf)
- fan / Delta BSB0205HP-00EFG：第3,9,10页。PWM disconnected => maximumspeed.150mA maximumaverage explicitly excludespeak; peak needs oscilloscope. Typical startup/FG diagram is not a worst-case startup guarantee. No externalPWM is driven in this board.

TS电阻容差筛查：正常10k∥33k约7.674kΩ，以1%电阻和72–78µA偏置估计0.547–0.605V；断开10k支路时33k的偏置估计下限2.352V，高于冷门限上限2.2V。此项未纳入模拟开关漏电、钳位、比较器失调和真实NTC温度误差，不构成10–40°C窗口或电源斜坡验收。

## 本轮验证

现有主机核心16组、适配层8组测试均通过，使用原测试脚本的地址/未定义行为检查。它们验证旧三档逻辑，明确要求启动后40%及三档循环，与当前单档需求冲突；不是可烧录程序或上板通过。此次没有修改固件，避免将复核偷换成尚无电压证据的HAL实现。

后续先关闭RUN_Q关断裕量，再统一全速控制逻辑、可观察状态和CLK/关机顺序；随后执行下述波形矩阵。不要靠提高限流或放宽引脚规则得到“通过”。

## 尚未执行的实物验收矩阵

| 情形 | 激励 | 观察与验收 |
|---|---|---|
| cold start / residual-voltage restart | Actualfan, battery3.5V startupthreshold and4.2V fullcharge; physical min/max qualifiedtemperature later; sweep reset and buttonheld cases. | BAT / SYS / BOOST_IN / BOOST_OUT / input current / RUN_Q / CLK / FG；No unintendedrun/reset; successfulfullspeedstart without false U11latch; no artificialPG evidence. |
| USB insertion/removal | Fast/slowRAW_VBUS0..5V ramps atOFF/QUALIFY/arm/start/run; simultaneousCLK andheldbutton; repeatedplug/unplug. | RAW_VBUS / USB_ABSENT / RUN_CLEAR_N / RUN_Q / BOOST_OUT；QualifiedUSBdetect clearsrun; removal alone never restoresQ; report electrical latency and rotorcoast separately. |
| UV/brownout/reset | Battery falls/rises across3.3V software and3.003..3.126V hardware thresholds; MCUreset andRUN_2V8ramps, no freshCLK. | AON_2V8 / RUN_2V8 / BAT_MON / UV_OK / RUN_CLEAR_N / CLK / RUN_Q；No autoarm onrebound orlogicrail decay; collect offstate ENpeak to closeR8margin. |
| overcurrent/blocked rotor | Controlledfanstartup/lockedrotor/short fault with currentlimitedtestsource; faultrelease withoutbutton. | SYS current / BOOST_IN / BOOST_OUT / BOOST_FAULT_N / RUN_CLEAR_N / RUN_Q；Protection shuts down, no selfrestart afterENresetsU11; compare pulse width/current to actuallimits; no inventedpeakbudget. |
| charging temperature/ramp | USBslowrise/drop; nominalNTC,hot/coldwindow,opensensor,shortsensor. | USB_LIMITED / TEMP_2V8 / TEMP_RESET_N / CE / TEMP_OK / TS / CHG_N / battery current；No unqualifiedcharge window; temperaturepause viaTS,timerretained; record actuallatency, do not equateCHG_Nlow withchargecurrent. |

所有实测项均为待验证，不是测量结果。外观、板框、接口、充电及升压区地桥/并联过孔与已有制造文件均保留。
