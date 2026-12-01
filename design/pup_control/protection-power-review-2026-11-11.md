# 全速单档主板：保护网络与SYS/BAT修复

2026-11-11。最新检查 9db52d51-0fec-49cc-a75a-c2332d1f5cc5：19项未连接、1项显式铜区断裂，其他DRC错误0项；原始端点记录20条，与归并统计口径不同。ERC错误2项、警告1032项。当前仍blocked，未放行。

## 保留的布局变更

- C12: {'pcbX': -1.7, 'pcbY': 3.2, 'pcbRotation': 270, 'layer': 'top'} → {'pcbX': -1.35, 'pcbY': -2.8, 'pcbRotation': 0, 'layer': 'bottom'}
- Q3: {'pcbX': -5.8, 'pcbY': 2.0, 'pcbRotation': 0, 'layer': 'bottom'} → {'pcbX': -5.8, 'pcbY': 2.1, 'pcbRotation': 90, 'layer': 'bottom'}
- C6: {'pcbX': 5.25, 'pcbY': -2.1, 'pcbRotation': 180, 'layer': 'bottom'} → {'pcbX': 5.25, 'pcbY': -3.1, 'pcbRotation': 180, 'layer': 'bottom'}
- R21: {'pcbX': -2.05, 'pcbY': 4.85, 'pcbRotation': 0, 'layer': 'top'} → {'pcbX': -1.7, 'pcbY': 3.3, 'pcbRotation': 90, 'layer': 'top'}
- R20: {'pcbX': -1.35, 'pcbY': -2.8, 'pcbRotation': 0, 'layer': 'bottom'} → {'pcbX': 3.1, 'pcbY': 4.7, 'pcbRotation': 0, 'layer': 'bottom'}

外观、36×16×1.6mm缺口板框、六层结构、15个固定接口、108个器件/焊盘、48个网络、BOM与引脚属性保持。所有布线规则、铜区和声明地过孔配置逐字节未改；未导出STEP或生产包。每轮复用铜线/过孔原始几何全保留=True；23个非地网络原铜线全程保留。地铜仍重新填充，不代表接地已通过。

## 检查记录

|检查|未连接|显式铜区断裂|其他DRC错误|
|---|---:|---:|---:|
|44d77728-fc97-44ae-882a-892512f7b67f|22|3|0|
|eed17df5-cc91-4ab2-b029-6c9dbb608ec0|22|2|0|
|fa999879-9613-4ad8-ad54-46f6c8e2cf17|23|4|0|
|648d2e48-21b4-4987-a684-aa69f10f4449|17|2|0|
|005706ef-0653-40a9-b3de-330bde0ea06a|22|1|0|
|e56050fa-e9c5-4fdf-ab04-f4514bf78e8a|16|4|0|
|483a2a2b-c65d-4d0e-9f4d-96804687fcd8|18|1|0|
|5fe44fbb-cc2e-4ddb-88cc-4fea902b19bb|21|2|0|
|9db52d51-0fec-49cc-a75a-c2332d1f5cc5|19|1|0|

## 当前实际端点

### BAT

- Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1，KiCad(103.2836,103.4474)mm ↔ Zone 'makit_area_U1_BAT_PARALLEL_PINS' [BAT] on B.Cu, priority 1，KiCad(92.5200,103.0000)mm

### BOOST_IN

- Pad 3 [BOOST_IN] of U2 on F.Cu，KiCad(90.6000,102.2350)mm ↔ Track [BOOST_IN] on In2.Cu, length 3.7921 mm，KiCad(86.7357,102.3685)mm

### BOOST_OUT

- Zone 'makit_area_U2_OUTPUT_FANOUT' [BOOST_OUT] on F.Cu, priority 1，KiCad(88.7800,103.0850)mm ↔ Zone 'makit_area_U2_OUTPUT_FANOUT' [BOOST_OUT] on F.Cu, priority 1，KiCad(88.7800,103.0850)mm
- Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu，KiCad(91.0000,94.6500)mm ↔ Pad 6 [BOOST_OUT] of U2 on F.Cu，KiCad(89.1000,103.2350)mm

### FG

- Pad 12 [FG] of U3 on B.Cu，KiCad(112.2999,104.7577)mm ↔ Track [FG] on F.Cu, length 0.3803 mm，KiCad(109.0500,102.4672)mm

### GND

- Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm

### HOT_REF

- Track [HOT_REF] on B.Cu, length 2.2666 mm，KiCad(106.9000,96.8994)mm ↔ Pad 6 [HOT_REF] of U10 on B.Cu，KiCad(98.2751,101.1311)mm

### NRST

- Pad 1 [NRST] of C28 on F.Cu，KiCad(114.5000,104.9799)mm ↔ Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm
- Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm ↔ Track [NRST] on F.Cu, length 0.7767 mm，KiCad(116.4000,95.4000)mm

### PGOOD_N

- Track [PGOOD_N] on B.Cu, length 0.5467 mm，KiCad(103.6672,106.3000)mm ↔ Pad 7 [PGOOD_N] of U1 on B.Cu，KiCad(94.3900,104.4001)mm

### RAW_VBUS

- Pad 1 [RAW_VBUS] of R42 on F.Cu，KiCad(89.1000,100.5828)mm ↔ Pad 1 [RAW_VBUS] of C29 on B.Cu，KiCad(86.7500,101.4750)mm

### RUN_2V8

- Pad 5 [RUN_2V8] of U9 on B.Cu，KiCad(110.2500,104.8500)mm ↔ Track [RUN_2V8] on F.Cu, length 2.0963 mm，KiCad(110.0034,104.9716)mm

### SYS

- Pad 10 [SYS] of U1 on B.Cu，KiCad(93.1398,105.6500)mm ↔ Track [SYS] on F.Cu, length 0.9377 mm，KiCad(92.9500,101.9491)mm
- Zone 'makit_area_U1_SYS_PARALLEL_PINS' [SYS] on B.Cu, priority 1，KiCad(92.5200,105.1750)mm ↔ Pad 1 [SYS] of C21 on B.Cu，KiCad(96.3100,105.2000)mm
- Pad 1 [SYS] of C32 on F.Cu，KiCad(95.0500,96.7000)mm ↔ Track [SYS] on F.Cu, length 0.6696 mm，KiCad(92.2804,101.0114)mm
- Via [SYS] on F.Cu - B.Cu，KiCad(105.5357,98.5356)mm ↔ Pad 1 [SYS] of C32 on F.Cu，KiCad(95.0500,96.7000)mm
- Track [SYS] on F.Cu, length 0.9017 mm，KiCad(108.4498,99.5501)mm ↔ Pad 1 [SYS] of C34 on F.Cu，KiCad(107.6250,103.2000)mm

### TEMP_2V8

- Track [TEMP_2V8] on In3.Cu, length 0.8003 mm，KiCad(96.6014,103.4776)mm ↔ Pad 5 [TEMP_2V8] of U12 on B.Cu，KiCad(100.0001,104.5999)mm
- Track [TEMP_2V8] on In3.Cu, length 2.1582 mm，KiCad(97.4017,103.4776)mm ↔ Pad 1 [TEMP_2V8] of C8 on B.Cu，KiCad(100.2299,99.9500)mm

### UV_OK

- Pad 2 [UV_OK] of U5 on F.Cu，KiCad(109.1000,104.7000)mm ↔ Pad 1 [UV_OK] of U6 on F.Cu，KiCad(109.9000,99.2400)mm

## 后续顺序

1. 保持已接通的CE、TEMP_SENSE、TEMP_OK及C6电池支路；先修复本轮回归的TEMP_2V8两处支路、FG到U3、UV_OK的U5到U6。按真实端点诊断，不重复同一布局下整板布线。
2. 重排SYS的U1/C21/C32/C34实际断点和BAT的U1铜区到U8铜区主干。维持0.50mm电源宽度和现有板框；已撤回无效U4/U6、C32及端点旋转试排。
3. 再修复RUN_2V8、BOOST_IN/OUT、复位/状态和剩余地铜断点；30个地过孔网络正确不代表地回路连续。
4. 独立ERC仍有2项错误；完整实际高度、线束、导轨及供电/温升/保护测试仍未完成，不可投板，本轮不导出STEP。

## 最终评估与回归

CE与TEMP_SENSE整网无未连接报告，TEMP_OK/COLD_REF/AON_2V8/CHG_N也无未连接报告；这不等同于温度保护、电池保护或整机功能测试通过。BAT原始端点记录3→1，C6支路接通，U1与U8电池铜区仍未贯通；SYS原始记录4→5。新增失败网络为TEMP_2V8两条、FG一条、UV_OK一条，必须优先恢复。RUN_2V8原始记录2→1，仍未接通。

U4/U6/C2、C32以及C8/R17/U5的无效试排均已撤回。保留Q3、C12、R20、R21、C6的调整。注意C12换面后的实际TEMP_SENSE焊盘为(-0.9299,-2.8000)mm，不是早期几何假设中的原R20西侧焊盘；最终绑定和连通以实际编译/DRC为准。

UV_OK的U5到U6断点在回退、端点朝向、定向重布和按实测释放按键障碍后仍重复，SYS/BAT主干亦持续失败；本轮停止重复相同布线，不宣称整体完成。所有可复用网络逐条原铜线/过孔对照均保留，23个非地网络原有铜线全程保留。30个声明地过孔对应真实GND，但仍有地回路未连接。未导出STEP或制造包。
