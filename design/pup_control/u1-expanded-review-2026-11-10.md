# 全速单档主板：扩大U1/SYS/BAT局部重排

日期2026-11-10。当前源版本最新检查44d77728-fc97-44ae-882a-892512f7b67f：22项未连接，3项显式铜区断裂报告，其他DRC错误0项；原始端点记录26项，统计口径不同。独立ERC错误2项、警告1032项。当前状态blocked，未放行生产。

固定15个接口、36×16×1.6mm缺口板框、六层结构、108个器件/焊盘、48个网络、所有元件身份/数量/引脚属性和电气连接。布线规则、铜区和30个声明地过孔配置逐字节未变。未改外观CAD、未导出STEP或生产包。

## 保留的局部重排

- U1: {'pcbX': -7.05, 'pcbY': -4.05, 'pcbRotation': 90, 'layer': 'bottom'} → {'pcbX': -7.11, 'pcbY': -4.15, 'pcbRotation': 90, 'layer': 'bottom'}
- C21: {'pcbX': -3.85, 'pcbY': -6.15, 'pcbRotation': 90, 'layer': 'bottom'} → {'pcbX': -3.69, 'pcbY': -6.15, 'pcbRotation': 90, 'layer': 'bottom'}
- R43: {'pcbX': -8.65, 'pcbY': -7.0, 'pcbRotation': 180, 'layer': 'bottom'} → {'pcbX': -8.65, 'pcbY': -7.1, 'pcbRotation': 180, 'layer': 'bottom'}
- R4: {'pcbX': -10.0, 'pcbY': -4.7, 'pcbRotation': 90, 'layer': 'bottom'} → {'pcbX': -10.06, 'pcbY': -4.7, 'pcbRotation': 90, 'layer': 'bottom'}
- C34: {'pcbX': 6.85, 'pcbY': -3.2, 'pcbRotation': 0, 'layer': 'top'} → {'pcbX': 6.85, 'pcbY': -3.2, 'pcbRotation': 180, 'layer': 'top'}
- C2: {'pcbX': 6.5, 'pcbY': 0.9, 'pcbRotation': 270, 'layer': 'bottom'} → {'pcbX': 6.5, 'pcbY': 1.0, 'pcbRotation': 180, 'layer': 'bottom'}

最后一步复用36个网络；复用的非地铜线/过孔原始几何全部保留=True。地铜重新填充，不能称已固定或接地通过。跨整轮保留与每一步逐网对照见JSON；主动释放的TS/BAT_MON/RUN_2V8有BAT通道分析依据，不能称这些网络铜线全程锁定。

## 检查记录

|检查|未连接|显式铜区断裂|其他DRC错误|
|---|---:|---:|---:|
|25125fef-cef6-4968-8a13-bc60e26ff844|28|1|0|
|9f6fc1a7-a802-4eda-a088-6ed81b9555a9|23|2|0|
|bf7ae9b8-70f9-4388-b45e-dd208f3375d8|27|1|0|
|d78f77a8-3abb-4304-bb43-4d14ba02dc45|23|2|0|
|3b939ad9-de4c-4fab-9623-4198ba118815|23|2|0|
|53c3b565-9e86-447d-93d4-e99727439c97|22|3|0|
|44d77728-fc97-44ae-882a-892512f7b67f|22|3|0|

## 当前原始端点

### BAT

- Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1，KiCad(103.2836,103.4474)mm ↔ Zone 'makit_area_U1_BAT_PARALLEL_PINS' [BAT] on B.Cu, priority 1，KiCad(92.5200,103.0000)mm
- Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1，KiCad(103.2836,103.4474)mm ↔ Pad 1 [BAT] of C6 on B.Cu，KiCad(104.8299,102.1000)mm
- Track [BAT] on B.Cu, length 3.2854 mm，KiCad(108.1731,101.3002)mm ↔ Pad 1 [BAT] of C6 on B.Cu，KiCad(104.8299,102.1000)mm

### BOOST_IN

- Track [BOOST_IN] on In3.Cu, length 3.0001 mm，KiCad(91.2588,99.4286)mm ↔ Pad 3 [BOOST_IN] of U2 on F.Cu，KiCad(90.6000,102.2350)mm

### BOOST_OUT

- Zone 'makit_area_U2_OUTPUT_FANOUT' [BOOST_OUT] on F.Cu, priority 1，KiCad(88.7800,103.0850)mm ↔ Zone 'makit_area_U2_OUTPUT_FANOUT' [BOOST_OUT] on F.Cu, priority 1，KiCad(88.7800,103.0850)mm
- Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu，KiCad(91.0000,94.6500)mm ↔ Pad 6 [BOOST_OUT] of U2 on F.Cu，KiCad(89.1000,103.2350)mm

### CE

- Pad 3 [CE] of Q3 on B.Cu，KiCad(95.2000,98.0000)mm ↔ Track [CE] on In1.Cu, length 6.7741 mm，KiCad(90.6852,93.4491)mm

### CHG_N

- Track [CHG_N] on B.Cu, length 0.5118 mm，KiCad(103.6483,97.8778)mm ↔ Pad 9 [CHG_N] of U1 on B.Cu，KiCad(93.6399,105.6500)mm

### GND

- Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm
- Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm
- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm

### HOT_REF

- Via [HOT_REF] on F.Cu - B.Cu，KiCad(107.6622,100.9616)mm ↔ Pad 6 [HOT_REF] of U10 on B.Cu，KiCad(98.2751,101.1311)mm

### NRST

- Pad 1 [NRST] of C28 on F.Cu，KiCad(114.5000,104.9799)mm ↔ Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm
- Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm ↔ Track [NRST] on F.Cu, length 0.7767 mm，KiCad(116.4000,95.4000)mm

### PGOOD_N

- Pad 7 [PGOOD_N] of U1 on B.Cu，KiCad(94.3900,104.4001)mm ↔ Pad 2 [PGOOD_N] of R40 on B.Cu，KiCad(103.6672,106.3000)mm
- Pad 2 [PGOOD_N] of R40 on B.Cu，KiCad(103.6672,106.3000)mm ↔ Pad 14 [PGOOD_N] of U3 on B.Cu，KiCad(112.2999,103.7577)mm

### RAW_VBUS

- Zone 'makit_area_U14_RAW_INPUT_TO_C13' [RAW_VBUS] on B.Cu, priority 1，KiCad(84.6500,102.9500)mm ↔ Zone 'makit_area_U14_RAW_INPUT_TO_C13' [RAW_VBUS] on B.Cu, priority 1，KiCad(84.6500,102.9500)mm
- Pad 1 [RAW_VBUS] of C29 on B.Cu，KiCad(86.7500,101.4750)mm ↔ Pad 1 [RAW_VBUS] of R42 on F.Cu，KiCad(89.1000,100.5828)mm

### RUN_2V8

- Pad 6 [RUN_2V8] of U9 on B.Cu，KiCad(109.6000,104.8500)mm ↔ Pad 1 [RUN_2V8] of R17 on F.Cu，KiCad(109.0500,103.3328)mm
- Track [RUN_2V8] on F.Cu, length 2.2390 mm，KiCad(110.6000,106.6140)mm ↔ Pad 5 [RUN_2V8] of U9 on B.Cu，KiCad(110.2500,104.8500)mm

### SYS

- Track [SYS] on F.Cu, length 1.0727 mm，KiCad(91.6000,101.6718)mm ↔ Pad 1 [SYS] of C32 on F.Cu，KiCad(95.0500,96.7000)mm
- Track [SYS] on F.Cu, length 0.3922 mm，KiCad(92.6727,101.6718)mm ↔ Pad 10 [SYS] of U1 on B.Cu，KiCad(93.1398,105.6500)mm
- Track [SYS] on B.Cu, length 1.8211 mm，KiCad(95.0223,106.4877)mm ↔ Track [SYS] on In2.Cu, length 3.0434 mm，KiCad(106.9275,104.2675)mm
- Track [SYS] on F.Cu, length 0.9017 mm，KiCad(106.5502,99.5501)mm ↔ Pad 3 [SYS] of U4 on F.Cu，KiCad(108.4498,99.5501)mm

### TEMP_SENSE

- Pad 1 [TEMP_SENSE] of W_NTC_1 on F.Cu，KiCad(90.3000,94.7000)mm ↔ Track [TEMP_SENSE] on B.Cu, length 1.7260 mm，KiCad(97.6251,96.8689)mm
- Pad 1 [TEMP_SENSE] of C12 on F.Cu，KiCad(98.3000,96.3799)mm ↔ Pad 2 [TEMP_SENSE] of U10 on B.Cu，KiCad(97.6251,96.8689)mm

## 后续修复顺序

1. 先恢复本轮回归：CE的Q3集电极到内层铜线；TEMP_SENSE的W_NTC_1/C12/U10支路。
2. 协同重排SYS的U1/C32/U4出口和BAT的U1铜区/U8/C6支路，电源线宽保持0.50mm；保留可复用铜线，不再原样重复布线。
3. 修复U2升压输出铜区分裂及到风扇正极的断点，再处理地回流和剩余控制网络。
4. 重新检查DRC/ERC及实际高度装配间隙后才考虑后续生产放行；本轮不导出STEP。

## 当前局限与回归

本轮起点28项未连接、1项显式铜区断裂；当前22项未连接、3项显式铜区断裂，不能仅按未连接数量宣称整体通过。CE新增1条原始端点记录，TEMP_SENSE新增2条；BAT原始记录由2条增至3条。它们已明确列为下一步优先修复项。本轮局部布局仍为未放行草案。

30个声明地过孔全部对应真实GND过孔，但接地仍有断点和铜区分裂。连续针对性重修后主要失败类型重复，不再做相同布局下的重复布线。
