# 全速单档主板：剩余回归与供电主干修复

2026-11-11。最新检查 edbeae9b-8837-4112-8cb4-bd174ad1b33b：20项未连接、2项显式铜区断裂，其他DRC错误0项；原始端点记录22条，与归并统计口径不同。ERC错误2项、警告1032项。当前仍blocked，未放行。

## 保留的布局变更

- C33: {'pcbX': -0.2, 'pcbY': -6.4, 'pcbRotation': 0, 'layer': 'top'} → {'pcbX': -0.2, 'pcbY': -6.4, 'pcbRotation': 180, 'layer': 'top'}
- U12: {'pcbX': -0.95, 'pcbY': -5.7, 'pcbRotation': 90, 'layer': 'bottom'} → {'pcbX': -0.75, 'pcbY': -5.7, 'pcbRotation': 0, 'layer': 'bottom'}
- C16: {'pcbX': 1.9, 'pcbY': -6.25, 'pcbRotation': 90, 'layer': 'bottom'} → {'pcbX': 2.1, 'pcbY': -5.8, 'pcbRotation': 90, 'layer': 'bottom'}
- C10: {'pcbX': -7.800000000000001, 'pcbY': -6.800000000000001, 'pcbRotation': 90, 'layer': 'top'} → {'pcbX': -7.800000000000001, 'pcbY': -6.800000000000001, 'pcbRotation': 270, 'layer': 'top'}
- C8: {'pcbX': 0.65, 'pcbY': 0.05, 'pcbRotation': 180, 'layer': 'bottom'} → {'pcbX': -1.65, 'pcbY': 4.9, 'pcbRotation': 180, 'layer': 'top'}
- R24: {'pcbX': 6.8999999999999995, 'pcbY': 5.8, 'pcbRotation': 270, 'layer': 'bottom'} → {'pcbX': 6.8999999999999995, 'pcbY': 5.8, 'pcbRotation': 90, 'layer': 'bottom'}

外观、36×16×1.6mm缺口板框、六层结构、15个固定接口、108个器件、48个网络、BOM与引脚属性保持。所有布线规则、铜区和声明地过孔配置逐字节未改；未导出STEP或生产包。每轮复用铜线/过孔原始几何全保留=True；26个非地网络原铜线全程保留。地铜仍重新填充，不代表接地已通过。

## 检查记录

|检查|未连接|显式铜区断裂|其他DRC错误|
|---|---:|---:|---:|
|9db52d51-0fec-49cc-a75a-c2332d1f5cc5|19|1|0|
|570ffffa-9d91-4473-9449-6dae646f32da|21|1|0|
|7666be76-5c80-4ec9-85ca-12453cdbede1|20|2|0|
|84eb3114-354f-4268-a1b4-1f4a5a7e0302|23|2|0|
|be874dc8-5aae-4099-86f3-0f7069f4b0e1|23|2|0|
|0f4c27c1-1ce8-4931-85b2-85bb63ce7f14|18|2|0|
|edbeae9b-8837-4112-8cb4-bd174ad1b33b|20|2|0|

## 当前实际端点

### BAT

- Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1，KiCad(103.2836,103.4474)mm ↔ Zone 'makit_area_U1_BAT_PARALLEL_PINS' [BAT] on B.Cu, priority 1，KiCad(92.5200,103.0000)mm

### BOOST_FAULT_N

- Track [BOOST_FAULT_N] on In1.Cu, length 3.2261 mm，KiCad(102.8545,96.4089)mm ↔ Pad 13 [BOOST_FAULT_N] of U3 on B.Cu，KiCad(112.2999,104.2576)mm

### BOOST_IN

- Track [BOOST_IN] on In2.Cu, length 3.6457 mm，KiCad(90.2166,102.3802)mm ↔ Pad 3 [BOOST_IN] of U2 on F.Cu，KiCad(90.6000,102.2350)mm

### BOOST_OUT

- Zone 'makit_area_U2_OUTPUT_FANOUT' [BOOST_OUT] on F.Cu, priority 1，KiCad(88.7800,103.0850)mm ↔ Zone 'makit_area_U2_OUTPUT_FANOUT' [BOOST_OUT] on F.Cu, priority 1，KiCad(88.7800,103.0850)mm
- Pad 1 [BOOST_OUT] of C24 on F.Cu，KiCad(89.6500,104.6000)mm ↔ Track [BOOST_OUT] on F.Cu, length 1.0983 mm，KiCad(92.0000,105.1750)mm
- Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu，KiCad(91.0000,94.6500)mm ↔ Pad 6 [BOOST_OUT] of U2 on F.Cu，KiCad(89.1000,103.2350)mm

### CHG_N

- Pad 9 [CHG_N] of U1 on B.Cu，KiCad(93.6399,105.6500)mm ↔ Pad 2 [CHG_N] of R41 on B.Cu，KiCad(102.8672,96.5500)mm

### GND

- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm
- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0，KiCad(77.8917,86.6017)mm

### HOT_REF

- Track [HOT_REF] on B.Cu, length 3.2775 mm，KiCad(107.4467,93.7672)mm ↔ Pad 6 [HOT_REF] of U10 on B.Cu，KiCad(98.2751,101.1311)mm

### NRST

- Pad 1 [NRST] of C28 on F.Cu，KiCad(114.5000,104.9799)mm ↔ Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm
- Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm ↔ Pad 1 [NRST] of TP_NRST on F.Cu，KiCad(116.4000,95.4000)mm

### PGOOD_N

- Pad 7 [PGOOD_N] of U1 on B.Cu，KiCad(94.3900,104.4001)mm ↔ Track [PGOOD_N] on B.Cu, length 1.3224 mm，KiCad(103.6672,105.7533)mm

### RAW_VBUS

- Pad 1 [RAW_VBUS] of C29 on B.Cu，KiCad(86.7500,101.4750)mm ↔ Pad 1 [RAW_VBUS] of R42 on F.Cu，KiCad(89.1000,100.5828)mm

### RUN_Q

- Pad 3 [RUN_Q] of U11 on F.Cu，KiCad(94.8500,101.9491)mm ↔ Zone 'makit_area_U2_RUN_Q_PIN_ESCAPE' [RUN_Q] on F.Cu, priority 1，KiCad(90.2800,102.8750)mm
- Pad 5 [RUN_Q] of U7 on F.Cu，KiCad(102.0749,105.3750)mm ↔ Pad 1 [RUN_Q] of R8 on F.Cu，KiCad(105.4500,105.4328)mm
- Pad 5 [RUN_Q] of U7 on F.Cu，KiCad(102.0749,105.3750)mm ↔ Pad 3 [RUN_Q] of U11 on F.Cu，KiCad(94.8500,101.9491)mm

### SYS

- Track [SYS] on F.Cu, length 0.9377 mm，KiCad(92.9500,101.9491)mm ↔ Track [SYS] on In2.Cu, length 3.5702 mm，KiCad(98.2077,97.7650)mm
- Track [SYS] on F.Cu, length 0.9377 mm，KiCad(92.9500,101.9491)mm ↔ Pad 10 [SYS] of U1 on B.Cu，KiCad(93.1398,105.6500)mm
- Track [SYS] on B.Cu, length 0.6717 mm，KiCad(106.0799,99.0000)mm ↔ Pad 1 [SYS] of U4 on F.Cu，KiCad(106.5502,99.5501)mm
- Track [SYS] on F.Cu, length 0.3786 mm，KiCad(108.4498,99.5501)mm ↔ Pad 1 [SYS] of C34 on F.Cu，KiCad(107.6250,103.2000)mm

### UV_OK

- Pad 2 [UV_OK] of U5 on F.Cu，KiCad(109.1000,104.7000)mm ↔ Pad 1 [UV_OK] of U6 on F.Cu，KiCad(109.9000,99.2400)mm

## 后续顺序

1. 锁定已接通的 CE、TEMP_SENSE、C6 支路、TEMP_2V8、FG 和 USB_LIMITED；以每轮实际铜线/过孔几何比对决定复用。
2. 扩大保护/控制功能区的协同布局，处理 UV_OK 的 U5.2↔U6.1 原断点，以及本轮新增 RUN_Q 三处、BOOST_FAULT_N 的 U3.13、CHG_N 的 U1.9↔R41.2；HOT_REF 原有 U10.6 支路仍未接通。避免相同布局重复自动布线。
3. 控制出口稳定后处理 SYS 的四条实际断点，再桥接 U8/U1 两片 BAT 铜区；保留 C6 已恢复支路，不以破坏旧连接换取主干局部接通。
4. 最后关闭 BOOST_IN/BOOST_OUT、RAW_VBUS、PGOOD_N、NRST 及 GND 余项；重新填铜并复核地回流、实铜连接、导轨间隙和独立 ERC/DRC。全部通过前不放行，不导出 STEP。

## 本轮结论与限制

TEMP_2V8、FG 和 RUN_2V8 的原断点已关闭；USB_LIMITED 本轮短暂回归后恢复。CE、TEMP_SENSE、C6 支路保留；C6 位置未改，当前无 C6 未连接端点。15 个固定接口的实际焊盘几何与本轮开始时逐项一致。

UV_OK 的 U5.2↔U6.1 仍未连接。SYS 原始记录由5降至4，BAT仍1；全板未连接由19增至20，显式铜区断裂由1增至2，不能称整体改善。新增断线网络为 RUN_Q（3）、BOOST_FAULT_N（1）、CHG_N（1）；HOT_REF 开始时已有1处，目前仍1处。

已撤回 U5/C18/R30/R17、C9/C19 的失败布局试验。多种协同重排及选择性释放邻网铜线后，UV_OK 仍是相同端点；停止同范围重复布线。下一轮需扩大保护/控制功能区布局。六层实铜已查看，地回流仍有狭窄/割裂位置；30个声明地过孔映射正确不能证明地平面连续。ERC仍2错误、1032警告。当前不能投板。
