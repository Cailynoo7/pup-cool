# 全速单档主板：保留铜线与分块修复

日期2026-11-10。最新检查25125fef-cef6-4968-8a13-bc60e26ff844：28项未连接，1项铜区断裂报告，其他DRC错误0项；原始端点记录30项，统计口径不同。独立ERC错误2项、警告1032项。当前状态blocked，未放行生产。

## 保留与修改

- C23南移0.70mm；C6旋转270→180；C31实际旋转180→0。C21、U1、R43和C19试排均撤回。
- 固定15个接口、36×16×1.6mm缺口板框、六层结构、108个器件/焊盘、48个网络、所有元件身份/数量/引脚属性和电气连接。布线规则、铜区和30个声明地过孔配置逐字节未变。未改外观CAD、未导出STEP或生产包。
- 第一轮旧缓存未匹配、全板重布，不能称原始全部铜线已固定。后续已验证逐网复用；第二轮保留第一轮已接通网络的原有铜线且未使这些完整网络断开。
- 最后一步实际复用36个网络，逐条检查被复用的非地铜线/过孔：原有铜线全部保留=True。地铜仍重新填充，不能称已固定或接地通过。
- 不支持的手画铜线已移除；指定过孔只生成空占位而未落成实际过孔，相关3个标记也全部移除。未修改后台、未绕过检查、未增加工艺例外。

## 检查记录

|检查|未连接|显式铜区断裂|其他DRC错误|
|---|---:|---:|---:|
|2851933d-9cf8-4e63-b67e-39aebf53cc6f|32|1|0|
|e1b3882e-f2ab-4d87-a106-0c3022f9ac4a|17|2|2|
|2d3ee1e8-bf9d-4f37-a6da-b7eeaea1e7fe|22|1|0|
|3b4a0be4-2d18-4c41-ba1e-962dd1fe9a10|20|2|0|
|adfee385-ab58-4422-b832-ded7d451ef5f|22|1|0|
|cf88445e-ce54-4e84-b887-20a1320e66f6|25|1|1|
|db79d08f-42e2-4ac9-ac6e-778ba8e239dc|28|1|0|
|25125fef-cef6-4968-8a13-bc60e26ff844|28|1|0|

## 当前原始端点

### BAT

- Pad 1 [BAT] of C19 on B.Cu，KiCad(92.0000,100.7000)mm ↔ Zone 'makit_area_U1_BAT_PARALLEL_PINS' [BAT] on B.Cu, priority 1，KiCad(92.5200,103.0000)mm
- Zone 'makit_area_U1_BAT_PARALLEL_PINS' [BAT] on B.Cu, priority 1，KiCad(92.5200,103.0000)mm ↔ Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1，KiCad(103.2836,103.4474)mm

### BOOST_IN

- Pad 1 [BOOST_IN] of L1 on F.Cu，KiCad(84.8651,101.5500)mm ↔ Zone 'makit_area_U2_VIN_LOCAL_FANOUT' [BOOST_IN] on F.Cu, priority 1，KiCad(90.2800,102.4200)mm
- Zone 'makit_area_U2_VIN_LOCAL_FANOUT' [BOOST_IN] on F.Cu, priority 1，KiCad(90.2800,102.4200)mm ↔ Pad 6 [BOOST_IN] of U11 on F.Cu，KiCad(92.9500,99.6509)mm
- Pad 6 [BOOST_IN] of U11 on F.Cu，KiCad(92.9500,99.6509)mm ↔ Pad 1 [BOOST_IN] of C22 on F.Cu，KiCad(90.3000,98.3500)mm

### BOOST_OUT

- Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu，KiCad(91.0000,94.6500)mm ↔ Pad 6 [BOOST_OUT] of U2 on F.Cu，KiCad(89.1000,103.2350)mm

### CHG_N

- Pad 15 [CHG_N] of U3 on B.Cu，KiCad(112.2451,103.2646)mm ↔ Track [CHG_N] on B.Cu, length 1.2669 mm，KiCad(102.8672,95.2831)mm

### CLK

- Pad 1 [CLK] of U7 on F.Cu，KiCad(104.0251,101.7250)mm ↔ Pad 9 [CLK] of U3 on B.Cu，KiCad(113.2499,105.6925)mm
- Pad 1 [CLK] of R10 on F.Cu，KiCad(111.2672,94.3000)mm ↔ Pad 1 [CLK] of U7 on F.Cu，KiCad(104.0251,101.7250)mm

### GND

- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm
- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0，KiCad(77.8917,86.6017)mm

### HOT_REF

- Pad 6 [HOT_REF] of U10 on B.Cu，KiCad(98.2751,101.1311)mm ↔ Pad 2 [HOT_REF] of R23 on F.Cu，KiCad(108.6750,101.1000)mm
- Pad 2 [HOT_REF] of R23 on F.Cu，KiCad(108.6750,101.1000)mm ↔ Pad 1 [HOT_REF] of R24 on B.Cu，KiCad(106.9000,94.6328)mm

### NRST

- Pad 1 [NRST] of C28 on F.Cu，KiCad(114.5000,104.9799)mm ↔ Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm
- Pad 4 [NRST] of U3 on B.Cu，KiCad(115.2001,104.7577)mm ↔ Track [NRST] on F.Cu, length 0.7767 mm，KiCad(116.4000,95.4000)mm

### PGOOD_N

- Pad 7 [PGOOD_N] of U1 on B.Cu，KiCad(94.4500,104.3001)mm ↔ Pad 2 [PGOOD_N] of R40 on B.Cu，KiCad(103.6672,106.3000)mm
- Pad 2 [PGOOD_N] of R40 on B.Cu，KiCad(103.6672,106.3000)mm ↔ Pad 14 [PGOOD_N] of U3 on B.Cu，KiCad(112.2999,103.7577)mm

### RAW_VBUS

- Pad 1 [RAW_VBUS] of R42 on F.Cu，KiCad(89.1000,100.5828)mm ↔ Pad 1 [RAW_VBUS] of C29 on B.Cu，KiCad(86.7500,101.4750)mm

### RUN_2V8

- Pad 5 [RUN_2V8] of U9 on B.Cu，KiCad(110.2500,104.8500)mm ↔ Track [RUN_2V8] on F.Cu, length 2.4922 mm，KiCad(110.6000,106.8672)mm

### SYS

- Track [SYS] on F.Cu, length 0.3922 mm，KiCad(92.6727,101.6718)mm ↔ Pad 1 [SYS] of C32 on F.Cu，KiCad(95.0500,96.7000)mm
- Pad 10 [SYS] of U1 on B.Cu，KiCad(93.1998,105.5500)mm ↔ Track [SYS] on F.Cu, length 0.3922 mm，KiCad(92.6727,101.6718)mm
- Zone 'makit_area_U1_SYS_PARALLEL_PINS' [SYS] on B.Cu, priority 1，KiCad(92.5200,105.1750)mm ↔ Pad 1 [SYS] of C21 on B.Cu，KiCad(96.1500,105.2000)mm
- Pad 1 [SYS] of C21 on B.Cu，KiCad(96.1500,105.2000)mm ↔ Pad 1 [SYS] of C34 on F.Cu，KiCad(106.0750,103.2000)mm
- Pad 1 [SYS] of U4 on F.Cu，KiCad(106.5502,99.5501)mm ↔ Pad 1 [SYS] of C2 on B.Cu，KiCad(106.5000,99.5201)mm
- Pad 1 [SYS] of U4 on F.Cu，KiCad(106.5502,99.5501)mm ↔ Pad 1 [SYS] of C34 on F.Cu，KiCad(106.0750,103.2000)mm
- Pad 3 [SYS] of U4 on F.Cu，KiCad(108.4498,99.5501)mm ↔ Pad 1 [SYS] of U4 on F.Cu，KiCad(106.5502,99.5501)mm

### TMR

- Pad 1 [TMR] of R5 on B.Cu，KiCad(91.4250,92.9000)mm ↔ Pad 14 [TMR] of U1 on B.Cu，KiCad(91.4500,104.3001)mm

### USB_LIMITED

- Track [USB_LIMITED] on B.Cu, length 0.8517 mm，KiCad(88.4500,101.4250)mm ↔ Track [USB_LIMITED] on B.Cu, length 0.0342 mm，KiCad(88.9750,105.6797)mm
- Track [USB_LIMITED] on In1.Cu, length 1.9699 mm，KiCad(88.9992,105.6555)mm ↔ Pad 1 [USB_LIMITED] of C10 on F.Cu，KiCad(92.2000,107.2201)mm
- Track [USB_LIMITED] on In1.Cu, length 1.0571 mm，KiCad(101.1662,103.8718)mm ↔ Pad 1 [USB_LIMITED] of R26 on F.Cu，KiCad(106.5172,101.9000)mm

## 后续修复顺序

1. Keep verified reusable routes fixed; unlock only the next measured failing functionalblock.
2. Prioritize actualremaining SYS/BAT/BOOST_OUT,U1PGOOD/CHG/CE/TMRpadexits and their opposite-sidepad/ground-via shadows.
3. Close measuredtop/bottom GNDcomponents,thenremainingcontrolnets; do not use zoneorigin as via coordinate.
4. RecheckfreshDRC/ERC and fullheightassembly before any laterrelease; noSTEP in thisquery.
