# 全速单档主板：连接与地回流修复

日期2026-11-08。最新检查e2ad973a-0fe0-4e3e-9360-40c5332cd669：**20项规范化未连接，1处铜区断裂，其他DRC错误0**；原始连接记录22项采用不同口径。整板状态blocked，未放行生产。独立ERC有2项错误及1032项警告。

保持36×16×1.6mm缺口板框、15个固定接口、108个器件/焊盘、48个网络、277对显式静态连接及动态接口映射和所有BOM身份/数量。仅调整C14、R42、U10并原位旋转L1；其他设计源逐文件哈希未变。未修改CAD，未导出STEP或生产包。

升压输入/输出、U1SYS改为短的引脚局部扩铜；宽焊盘间必须实际布线，不再用易断裂的大铜区预先假定连通。移除U12OUT至C16的非必要辅助铜区。10个密集低压网络改用0.15mm间距；0.20mm线宽下限、0.15mm全局间距下限、0.30mm铜到板边、过孔工艺、电源线宽及电流约束均未放宽。

两个旧声明地过孔在实际结果中分别带有Q2_B/USB_FLT_N，已移除。R4以及C9/C14/U16/R24的地回流均按实际断开铜片定位；后四处同时重排穿过过孔位置的可移动走线。当前30个声明地过孔的网络一致性：True。原始GND连接报告还剩3项；不能仅凭过孔存在宣布整板接地通过。

## 检查记录

|检查|未连接|铜区断裂|其他DRC错误|
|---|---:|---:|---:|
|ae3a713e-58c6-4396-bd2f-7cb6ce024a9a|35|2|0|
|1e2b6f47-0a1b-4f86-8205-d69f66a5760c|35|1|0|
|5c6f6fbf-d47a-4433-8dac-ce379c1dc07b|39|1|0|
|e09e0f71-c4ab-41d7-bf6a-6af1ea3d2e66|28|1|0|
|1311f938-1f9d-4c75-9fc9-f7681c4d8f67|22|1|0|
|e7c6b440-87be-4239-8e88-bfd25b52aa38|23|2|0|
|e00247ae-d972-4b7d-ba29-1a86ca75b959|18|1|0|
|ef4100ff-514c-4421-a853-ea415cdfe93f|17|1|0|
|e2ad973a-0fe0-4e3e-9360-40c5332cd669|20|1|0|

## 当前原始端点

### BAT

- Pad 1 [BAT] of C31 on B.Cu ↔ Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1
- Zone 'makit_area_U8_BAT_INPUT_FANOUT' [BAT] on B.Cu, priority 1 ↔ Pad 1 [BAT] of C6 on B.Cu
- Pad 1 [BAT] of C6 on B.Cu ↔ Track [BAT] on B.Cu, length 2.3017 mm

### BOOST_OUT

- Pad 6 [BOOST_OUT] of U2 on F.Cu ↔ Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu
- Track [BOOST_OUT] on F.Cu, length 0.8767 mm ↔ Pad 1 [BOOST_OUT] of C23 on F.Cu

### GND

- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0 ↔ Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0
- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0 ↔ Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0
- Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0 ↔ Zone 'makit_gnd_pour_top' [GND] on F.Cu, priority 0

### ITERM

- Pad 1 [ITERM] of R4 on F.Cu ↔ Pad 15 [ITERM] of U1 on B.Cu

### PGOOD_N

- Pad 7 [PGOOD_N] of U1 on B.Cu ↔ Pad 2 [PGOOD_N] of R40 on B.Cu
- Pad 2 [PGOOD_N] of R40 on B.Cu ↔ Pad 14 [PGOOD_N] of U3 on B.Cu

### Q3_B

- Pad 1 [Q3_B] of R29 on B.Cu ↔ Pad 1 [Q3_B] of Q3 on B.Cu
- Pad 2 [Q3_B] of R28 on B.Cu ↔ Pad 1 [Q3_B] of R29 on B.Cu

### SENSE_EN

- Pad 7 [SENSE_EN] of U3 on B.Cu ↔ Track [SENSE_EN] on F.Cu, length 0.8930 mm

### SYS

- Track [SYS] on F.Cu, length 0.6507 mm ↔ Pad 1 [SYS] of C32 on F.Cu
- Pad 10 [SYS] of U1 on B.Cu ↔ Track [SYS] on F.Cu, length 0.4689 mm
- Zone 'makit_area_U1_SYS_PARALLEL_PINS' [SYS] on B.Cu, priority 1 ↔ Pad 1 [SYS] of C21 on B.Cu
- Track [SYS] on B.Cu, length 0.1901 mm ↔ Track [SYS] on F.Cu, length 0.1479 mm
- Track [SYS] on F.Cu, length 0.1479 mm ↔ Pad 1 [SYS] of C21 on B.Cu
- Pad 1 [SYS] of C2 on B.Cu ↔ Pad 1 [SYS] of U4 on F.Cu
- Pad 1 [SYS] of U4 on F.Cu ↔ Pad 3 [SYS] of U4 on F.Cu

### TEMP_SENSE

- Pad 2 [TEMP_SENSE] of U10 on B.Cu ↔ Pad 1 [TEMP_SENSE] of C12 on F.Cu

## 后续优先级

1. 以本轮剩余实际端点处理电源、地铜和供电开关逃线。
2. 完成温度模拟网、复位/运行许可、FG和充电状态信号；避免重复整板布线破坏已接通网络。
3. 复核独立ERC的RUN_2V8电源标号及生成原理图告警。
4. 全部连接通过后再做满高装配和供电/温度/保护实测；本轮不导出STEP或生产包。

最终复试复用39个已接通网络，但新增路径又切开其他地铜，未连接由中间17项回升至当前20项，另有1处顶层地铜断裂。交付状态以最后一次结果为准，不能以中间较低计数放行。C14回流、USB供电和升压输入已保持接通；U1编程/状态脚、控制线及C4地铜返回仍需新的局部布局方案。C4区域保守筛查未找到不触碰焊盘的安全地过孔位置，未在固定地测试焊盘内钻孔或增加via-in-pad例外。
