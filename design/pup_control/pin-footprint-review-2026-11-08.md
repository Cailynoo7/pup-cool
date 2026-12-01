# 全速单档主板：引脚、封装及重新布局检查

日期：2026-11-08。状态：检查完成但连接仍阻塞，不可作为生产板。

20 个芯片/晶体管/接口器件已声明电源、地、输入、输出、开漏/开集、双向和 NC 属性；16 个 IC 的物理脚号保持供应商封装映射。MCU UFQFPN20、U1 EN1/EN2、U7 DCT SM8 和 U14 WCSP 球位已按具体型号复核。U1 OUT10/11、U8/U9 OUT5/6 为内部公共节点，只声明一个真实电源驱动，另一并联脚为必须连接的被动端；原理连接没有删除。

46 处0402改用同一 C1525/C25741/C25744 的供应商封装，消除了封装不一致告警。未替换型号或改变数量。13 个线端/测试焊盘为裸板几何，不伪造厂商封装。J2 180°底面朝板内 +Y 的既有插接方向声明已补齐。自动数据表读取仍有20项告警，显式属性已在编译后端口中确认；实体焊接、CPL及满高装配仍待验证。

21 个内部件调整；15 个固定接口、277 对原理连接、108 个器件/焊盘、48 个网络不变。板框36×16mm缺口、板厚1.6mm、六层工艺、制造间距及既有例外列表不变。其他设计源逐文件哈希不变，未导出STEP或生产包。

最新检查 ae3a713e-58c6-4396-bd2f-7cb6ce024a9a：35 项规范化未连接，2 处铜区断裂；37 项原始连接报告采用不同计数。其他 DRC 错误 0；14项非阻塞板级告警及94项独立的KiCad库副本差异告警仍记录在案（不同于已修复的46处供应商封装映射告警）。独立 ERC：2 个错误、1032 个警告；不能声称 ERC 通过。具体端点、地铜区域、来源哈希和每轮检查都保存在结构化同名报告。

去掉5个非必要辅助铜区，保留并联供电脚和开关电源关键局部宽铜。最新局部尝试绕开已测 RUN_Q 对升压输入的切断，并翻转 C6/C14 的地端方向。三个确切地铜小区域在0.5/0.3和0.35/0.2mm过孔的保守全层间距筛查中均无安全位置，没有猜测加孔。是否接通以最新填铜结果为准。

## 剩余原始连接端点

### BASE_PERMIT

- Pad 1 [BASE_PERMIT] of U16 on B.Cu ↔ Pad 4 [BASE_PERMIT] of U6 on F.Cu

### BAT

- Pad 3 [BAT] of U1 on B.Cu ↔ Track [BAT] on In3.Cu, length 2.4890 mm

### BOOST_IN

- Zone 'makit_area_BOOST_INPUT_CAP_INDUCTOR_U11' [BOOST_IN] on F.Cu, priority 1 ↔ Zone 'makit_area_BOOST_INPUT_CAP_INDUCTOR_U11' [BOOST_IN] on F.Cu, priority 1

### BOOST_OUT

- Pad 1 [BOOST_OUT] of W_FAN_1 on B.Cu ↔ Pad 6 [BOOST_OUT] of U2 on F.Cu

### BQ_ILIM

- Pad 1 [BQ_ILIM] of R43 on B.Cu ↔ Pad 12 [BQ_ILIM] of U1 on B.Cu

### CHG_N

- Pad 2 [CHG_N] of R41 on B.Cu ↔ Pad 9 [CHG_N] of U1 on B.Cu
- Pad 15 [CHG_N] of U3 on B.Cu ↔ Pad 2 [CHG_N] of R41 on B.Cu

### COLD_REF

- Pad 3 [COLD_REF] of U10 on B.Cu ↔ Pad 2 [COLD_REF] of R21 on F.Cu
- Pad 2 [COLD_REF] of R21 on F.Cu ↔ Pad 1 [COLD_REF] of R22 on F.Cu

### FG

- Pad 2 [FG] of R17 on F.Cu ↔ Pad 1 [FG] of W_FAN_3 on B.Cu
- Pad 12 [FG] of U3 on B.Cu ↔ Pad 2 [FG] of R17 on F.Cu

### GND

- Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0 ↔ Zone 'makit_gnd_pour_bottom' [GND] on B.Cu, priority 0

### HOT_REF

- Track [HOT_REF] on In4.Cu, length 2.3165 mm ↔ Pad 6 [HOT_REF] of U10 on B.Cu

### ITERM

- Pad 1 [ITERM] of R4 on F.Cu ↔ Track [ITERM] on B.Cu, length 0.2810 mm

### MCU_RUN_ALLOW

- Pad 8 [MCU_RUN_ALLOW] of U3 on B.Cu ↔ Pad 1 [MCU_RUN_ALLOW] of R9 on F.Cu

### NRST

- Pad 1 [NRST] of C28 on F.Cu ↔ Pad 4 [NRST] of U3 on B.Cu

### PGOOD_N

- Pad 2 [PGOOD_N] of R40 on B.Cu ↔ Pad 7 [PGOOD_N] of U1 on B.Cu

### Q3_B

- Pad 1 [Q3_B] of R29 on B.Cu ↔ Pad 1 [Q3_B] of Q3 on B.Cu
- Pad 2 [Q3_B] of R28 on B.Cu ↔ Pad 1 [Q3_B] of R29 on B.Cu

### RUN_2V8

- Track [RUN_2V8] on B.Cu, length 0.5414 mm ↔ Pad 1 [RUN_2V8] of C27 on F.Cu
- Pad 6 [RUN_2V8] of U9 on B.Cu ↔ Pad 1 [RUN_2V8] of R15 on B.Cu
- Pad 5 [RUN_2V8] of U9 on B.Cu ↔ Track [RUN_2V8] on F.Cu, length 0.7517 mm

### RUN_CLEAR_N

- Pad 4 [RUN_CLEAR_N] of U16 on B.Cu ↔ Pad 6 [RUN_CLEAR_N] of U7 on F.Cu

### SYS

- Pad 10 [SYS] of U1 on B.Cu ↔ Track [SYS] on F.Cu, length 0.8178 mm
- Pad 1 [SYS] of C32 on F.Cu ↔ Track [SYS] on F.Cu, length 0.3507 mm
- Pad 1 [SYS] of C21 on B.Cu ↔ Track [SYS] on F.Cu, length 2.0742 mm

### TEMP_2V8

- Pad 1 [TEMP_2V8] of R20 on B.Cu ↔ Pad 5 [TEMP_2V8] of U12 on B.Cu

### TEMP_OK

- Pad 1 [TEMP_OK] of U15 on F.Cu ↔ Pad 7 [TEMP_OK] of U10 on B.Cu
- Pad 1 [TEMP_OK] of U10 on B.Cu ↔ Track [TEMP_OK] on F.Cu, length 0.0243 mm
- Pad 7 [TEMP_OK] of U10 on B.Cu ↔ Pad 1 [TEMP_OK] of U10 on B.Cu

### TEMP_RESET_N

- Pad 1 [TEMP_RESET_N] of R28 on B.Cu ↔ Track [TEMP_RESET_N] on F.Cu, length 1.0936 mm

### TEMP_SENSE

- Pad 1 [TEMP_SENSE] of W_NTC_1 on F.Cu ↔ Track [TEMP_SENSE] on B.Cu, length 1.5147 mm
- Pad 2 [TEMP_SENSE] of R20 on B.Cu ↔ Track [TEMP_SENSE] on B.Cu, length 1.4475 mm
- Pad 1 [TEMP_SENSE] of C12 on F.Cu ↔ Pad 2 [TEMP_SENSE] of U10 on B.Cu

### USB_LIMITED

- Pad 1 [USB_LIMITED] of C14 on B.Cu ↔ Zone 'makit_area_U14_LIMITED_OUTPUT_FANOUT' [USB_LIMITED] on B.Cu, priority 1
- Pad 1 [USB_LIMITED] of C30 on B.Cu ↔ Pad 1 [USB_LIMITED] of C14 on B.Cu
- Pad 1 [USB_LIMITED] of C30 on B.Cu ↔ Pad 13 [USB_LIMITED] of U1 on B.Cu

## 下一轮处理顺序

1. 先处理升压输入及地回流的实际断开铜片；不得用全局铜区原点猜测过孔。
2. 重排U1编程电阻和U10温度检测的局部引脚逃线；按端点完成USB/SYS/BAT主干。
3. 完成FG、复位、互锁和调试网络；复查旁路电容回路。
4. 修复生成原理图的电源标号连接，再做独立ERC；保留全部真实引脚类型和检查级别。
5. 最后复查满高装配、线束、温度/电流/保护及固件实测。当前不发布生产文件或最新STEP。

本轮三次改变源文件后的布线均未通过；细间距逃线和升压输入/地铜断开仍复现。当前源接口不能锁定单条非地信号的过孔路径，也不能阻止其他网穿过指定电源铜区；未修改生成的铜层或降低检查级别。21个移动器件的旋转庭院/本体边界与既有导轨XY保留带无交叠，该筛查不代替满高装配。
