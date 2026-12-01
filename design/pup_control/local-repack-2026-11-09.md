# 全速单档主板：局部重排与地回流复核

日期：2026-11-09。最终检查：2851933d-9cf8-4e63-b67e-39aebf53cc6f。当前报告 **33 项规范化连接/铜区阻断记录（原始 34 项），其他 DRC 错误 0 项**。独立 ERC：2 项错误、1032 项警告。显式铜区断裂字段：1。当前未通过整板检查，不可作为生产放行版本。首组曾出现14项未连接，但恢复相同布局后未复现；本报告仅采用最后实测结果，不能宣称本轮已收敛或从20项减少。

本轮确实修改局部布局后检查，未对相同来源原样反复布线。保持36×16×1.6mm缺口板框、六层结构、15个固定接口、108个器件/焊盘、48个网络和全部物料身份、数量及电气拓扑。未修改外观CAD，未导出STEP或生产包。

## 实际修复

- R4移到U1同面并靠近ITERM；R3/R13让出西侧引脚出口。
- C4/C15调整以打开调试区顶层地回流空间；固定TP_GND不移动、不钻孔。
- BOOST_OUT改成U2输出至C24的短铜连接；其余电源铜区保持本轮起点布局。
- 三处定点地过孔、U1地过孔试移，以及C1/C27/R14/R10/C23等后续试排均造成整板回退或未收敛，已撤回；恢复本轮首组实际检查较好的来源后重新验证，不把临时较好数字当作最终结果。当前声明地过孔30个，逐个实际网络/尺寸核对一致：True。地过孔存在不代表整板地连通已通过。
- 全局工艺、所有逐网线宽/间距/电流要求、地铜策略、禁布与例外列表未改变。

## 检查记录

|检查|规范化连接记录|原始连接记录|显式铜区断裂字段|其他DRC错误|
|---|---:|---:|---:|---:|
|e2ad973a-0fe0-4e3e-9360-40c5332cd669|21|22|1|0|
|c0c4892b-90d4-4be7-b8e7-4aa2b65105d5|15|16|1|0|
|ead60ca5-0643-40b1-92ba-593a08847d0c|29|30|未提供|0|
|2ed62b2c-c19d-4b78-9865-568c56e9d7a8|18|18|未提供|3|
|3baf7d06-036c-4c95-9eab-6c6f6c9d86b5|20|21|未提供|0|
|8c9a413a-fc5b-4927-912a-8dd6d3bbabea|28|28|1|0|
|3f304793-57f4-4edd-94e5-32908e37d347|32|32|1|0|
|0034bfab-8bc6-4bef-87a9-60f82ffe7c6b|24|25|2|0|
|2851933d-9cf8-4e63-b67e-39aebf53cc6f|33|34|1|0|

初始记录21中显式含1项铜区断裂，对应用户提到的20项连接。后续运行没有提供该字段时，不能推定断裂为零或与初始20简单相减；以最终实际端点为准。

## 当前原始端点

### BAT

- Zone 'makit_area_U1_BAT_PARALLEL_PINS' [BAT] on B.Cu, priority 1，KiCad(92.5200,103.0000)mm ↔ Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1，KiCad(103.2836,103.4474)mm
- Pad 1 [BAT] of C6 on B.Cu，KiCad(105.2500,102.5201)mm ↔ Track [BAT] on B.Cu, length 1.1267 mm，KiCad(103.9500,104.7500)mm

### BOOST_IN

- Track [BOOST_IN] on In2.Cu, length 5.9110 mm，KiCad(91.6917,100.8886)mm ↔ Pad 3 [BOOST_IN] of U2 on F.Cu，KiCad(90.6000,102.2350)mm

### BOOST_OUT

- Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu，KiCad(91.0000,94.6500)mm ↔ Pad 6 [BOOST_OUT] of U2 on F.Cu，KiCad(89.1000,103.2350)mm

### CHG_N

- Pad 2 [CHG_N] of R41 on B.Cu，KiCad(102.8672,96.5500)mm ↔ Pad 9 [CHG_N] of U1 on B.Cu，KiCad(93.6999,105.5500)mm
- Pad 15 [CHG_N] of U3 on B.Cu，KiCad(112.2451,103.2646)mm ↔ Pad 2 [CHG_N] of R41 on B.Cu，KiCad(102.8672,96.5500)mm

### COLD_REF

- Pad 3 [COLD_REF] of U10 on B.Cu，KiCad(98.2751,96.8689)mm ↔ Track [COLD_REF] on F.Cu, length 0.1240 mm，KiCad(98.3828,95.0260)mm

### FG

- Pad 2 [FG] of R17 on F.Cu，KiCad(109.0500,102.4672)mm ↔ Pad 1 [FG] of W_FAN_3 on B.Cu，KiCad(95.6000,94.6500)mm
- Pad 12 [FG] of U3 on B.Cu，KiCad(112.2999,104.7577)mm ↔ Pad 2 [FG] of R17 on F.Cu，KiCad(109.0500,102.4672)mm

### GND

- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0，KiCad(77.8917,86.6017)mm
- Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm
- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm

### HOT_REF

- Pad 6 [HOT_REF] of U10 on B.Cu，KiCad(98.2751,101.1311)mm ↔ Pad 2 [HOT_REF] of R23 on F.Cu，KiCad(108.6750,101.1000)mm
- Pad 2 [HOT_REF] of R23 on F.Cu，KiCad(108.6750,101.1000)mm ↔ Pad 1 [HOT_REF] of R24 on B.Cu，KiCad(106.9000,94.6328)mm

### NRST

- Track [NRST] on In1.Cu, length 0.6365 mm，KiCad(116.0390,105.2938)mm ↔ Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm

### PGOOD_N

- Pad 2 [PGOOD_N] of R40 on B.Cu，KiCad(103.6672,106.3000)mm ↔ Pad 7 [PGOOD_N] of U1 on B.Cu，KiCad(94.4500,104.3001)mm

### Q2_B

- Track [Q2_B] on B.Cu, length 0.7017 mm，KiCad(89.5000,98.7000)mm ↔ Pad 2 [Q2_B] of R13 on F.Cu，KiCad(90.3000,100.0672)mm

### Q3_B

- Pad 2 [Q3_B] of R28 on B.Cu，KiCad(97.5672,93.2500)mm ↔ Pad 1 [Q3_B] of R29 on B.Cu，KiCad(95.4672,93.2500)mm

### RAW_VBUS

- Pad 1 [RAW_VBUS] of R42 on F.Cu，KiCad(89.1000,100.5828)mm ↔ Pad 1 [RAW_VBUS] of C29 on B.Cu，KiCad(86.7500,101.4750)mm

### RUN_Q

- Pad 3 [RUN_Q] of U11 on F.Cu，KiCad(94.8500,101.9491)mm ↔ Pad 2 [RUN_Q] of U2 on F.Cu，KiCad(90.6000,102.7351)mm

### SYS

- Pad 10 [SYS] of U1 on B.Cu，KiCad(93.1998,105.5500)mm ↔ Track [SYS] on F.Cu, length 0.9377 mm，KiCad(92.9500,101.9491)mm
- Pad 1 [SYS] of C32 on F.Cu，KiCad(95.0500,96.7000)mm ↔ Track [SYS] on F.Cu, length 0.6696 mm，KiCad(92.2804,101.0114)mm
- Track [SYS] on In3.Cu, length 2.5477 mm，KiCad(105.8760,99.5501)mm ↔ Pad 1 [SYS] of C34 on F.Cu，KiCad(106.0750,103.2000)mm

### TEMP_2V8

- Pad 14 [TEMP_2V8] of U15 on F.Cu，KiCad(96.4500,98.8999)mm ↔ Pad 1 [TEMP_2V8] of C26 on B.Cu，KiCad(95.6000,100.2799)mm
- Pad 14 [TEMP_2V8] of U15 on F.Cu，KiCad(96.4500,98.8999)mm ↔ Pad 1 [TEMP_2V8] of R21 on F.Cu，KiCad(97.5172,95.1500)mm
- Pad 8 [TEMP_2V8] of U10 on B.Cu，KiCad(96.9749,101.1311)mm ↔ Pad 1 [TEMP_2V8] of C26 on B.Cu，KiCad(95.6000,100.2799)mm
- Track [TEMP_2V8] on B.Cu, length 0.7618 mm，KiCad(99.5834,101.0604)mm ↔ Pad 8 [TEMP_2V8] of U10 on B.Cu，KiCad(96.9749,101.1311)mm
- Track [TEMP_2V8] on B.Cu, length 0.3183 mm，KiCad(103.3466,99.6202)mm ↔ Track [TEMP_2V8] on F.Cu, length 0.8367 mm，KiCad(104.0850,99.1500)mm

### TEMP_OK

- Track [TEMP_OK] on In1.Cu, length 2.8727 mm，KiCad(96.3811,102.2495)mm ↔ Pad 7 [TEMP_OK] of U10 on B.Cu，KiCad(97.6251,101.1311)mm

### TEMP_SENSE

- Track [TEMP_SENSE] on F.Cu, length 0.9639 mm，KiCad(98.3000,96.3799)mm ↔ Pad 2 [TEMP_SENSE] of U10 on B.Cu，KiCad(97.6251,96.8689)mm

### USB_FLT_N

- Pad 2 [USB_FLT_N] of U14 on B.Cu，KiCad(85.2001,100.8001)mm ↔ Pad 2 [USB_FLT_N] of R42 on F.Cu，KiCad(89.1000,99.7172)mm

### USB_LIMITED

- Track [USB_LIMITED] on In2.Cu, length 2.1999 mm，KiCad(91.1749,105.4914)mm ↔ Track [USB_LIMITED] on B.Cu, length 0.8517 mm，KiCad(88.4500,101.4250)mm
- Track [USB_LIMITED] on In2.Cu, length 6.4865 mm，KiCad(97.6614,105.4914)mm ↔ Pad 1 [USB_LIMITED] of C10 on F.Cu，KiCad(92.2000,107.2201)mm

### UV_OK

- Pad 2 [UV_OK] of U5 on F.Cu，KiCad(109.1000,104.7000)mm ↔ Pad 1 [UV_OK] of U6 on F.Cu，KiCad(109.9000,99.2400)mm

## 后续修复顺序与限制

1. First preserve completed non-ground copper as source-owned fixed functional blocks before further edits; repeated critical pad escapes didnotconverge and earlier14missing result didnotreproduce after source restoration. Do not repeat unchanged full-board routing.
2. Prioritize actual remaining BOOST_IN/BOOST_OUT,SYS/BAT pad escapes. Keep completed copper fixed unless it obstructs a measured escape.
3. Resolve U1PGOOD/CHG and boostRUN_Q using real opposite-side pad shadows and local source-ground geometry.
4. Close current filled GND orphan(s),then remaining control/temperature/clock paths.
5. Resolve generatedRUN_2V8ERC rail-label problem without changing source supply topology or suppressing findings.

器件高度、完整线束和满高装配未在本轮验证；移动器件已做XY边框/导轨带/邻件与源地过孔筛查。C15离U4输出更远，后续仍需动态、热和EMI复核。本轮所有检查保留原始失败，没有降低电气要求或隐藏检查项。
