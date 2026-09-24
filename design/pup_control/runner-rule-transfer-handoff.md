# PCB 运行器规则传递修复交接

日期：2026-09-24。对象：pup_control。状态：**工具链阻塞；修复尚未实施，回归尚未执行**。

## 范围与冻结要求

本交接只处理规则传递，不处理布通率或细间距端点接入算法。禁止修改 PCB 源规则、布局、封装、网络、BOM 和 Build72；不通过添加 escape、提高制造下限、放宽间距或直接修改生成 DSN 来绕过问题。不运行整板 preview/check/release、KiCad DRC 或 Freerouting。

本次仅利用已有产物做只读取证。历史 DSN 对应之前的试验运行，不是恢复后布局的新验证；规则文件哈希仍与本轮冻结值一致。规则一致性修复不代表主板已经可布通或可制造。

## 问题定位与责任边界

传递链：`source/pcb.config.json → source/lib/replicator-pcb.ts → KiCad 初始 DSN → 运行器网络规则应用及细间距自动降级 → 最终 DSN`。

项目辅助库中 boardPropsFromRules（46–82 行）传递板级制造下限；netPropsFor（84–92 行）传递 nominalTraceWidth 和电源/地属性；tracePropsFor（94–102 行）选择声明宽度。没有发现 DSN 后处理钩子。公开 pcb.config 配置参考没有禁止自动降级的开关，pcb.run 也没有对应参数。项目内未找到受支持的修复入口；需运行器维护方修改 DSN 规则应用逻辑。尚未取得运行器实现源码，故未确认具体函数名或代码行。

初始 pre-rules.dsn 将网络放在默认 200 µm / 150 µm 类中。运行器随后确实读取源分类，并产生正确的普通信号 300/250 和 SYS 500/250 类，但对细间距网络主动产生 fine_pitch 类。并非单纯没有读取配置。

诊断定位键：
- `freerouting_net_classes_applied`：包含 `clampedNets` 和 `clearanceClampedNets`。
- `freerouting_automatic_fine_pitch_constraints`：未声明 escape 时仍使用制造下限继续布线。
- `freerouting_footprint_clearance_relaxed`：明确说明 DSN 规则是整网规则。

这不是完全静默的行为：日志发出警告，但警告不能代替用户授权。制造绝对下限不是允许覆盖更严格网络规则的授权。

## 已核实的差异

源配置：signal nominal/minimum/clearance = 0.30/0.25/0.25 mm；power = 0.50/0.25/0.25 mm。制造绝对线宽/间距下限 = 0.20/0.15 mm。没有任何 net.escape，footprintExceptions 为空。

最终 DSN 单位为 um，声明 `(resolution um 10)`、`(unit um)`；下列宽度、间距数字均按微米解释，不把 resolution 的 10 误作额外缩放。

- 28 条网络间距由源 0.25 mm 变为整网 0.15 mm。
- USB_FLT_N、USB_ILIM、RAW_VBUS、USB_LIMITED：DSN 线宽 0.20 mm，低于各自源最小值 0.25 mm。
- COLD_REF、HOT_REF：DSN 仍为 0.30/0.25 mm，是未降级对照项。
- SYS：DSN 仍为 0.50/0.25 mm，是电源对照项。
- 诊断记录 12 条自动线宽调整、27 条 footprint clearance 调整；两类合并去重为 28 条间距降低网络（TEMP_2V8 在前者）。全部 12 条线宽调整记录的 declaredEscape 均为 false。

28 条网络：

ADC_BAT, AON_2V8, BAT, BAT_MON, BOOST_FAULT_N, BOOST_IN, BOOST_OUT, BUTTON, CHG_N, CLK, FB, FG, MCU_PWM, MCU_RUN_ALLOW, NRST, PGOOD_N, RAW_VBUS, RUN_2V8, RUN_Q, SENSE_EN, SW, SWCLK, SWDIO, TEMP_2V8, USB_ABSENT, USB_FLT_N, USB_ILIM, USB_LIMITED。

代表性 DSN 摘录（去掉与本问题无关的 via 子句）：

```lisp
(class kicad_default_200_150_fine_pitch "USB_FLT_N" "USB_ILIM"
  (rule (width 200) (clearance 150)))
(class power_200_150_fine_pitch "RAW_VBUS" "USB_LIMITED"
  (rule (width 200) (clearance 150)))
```

## 请求运行器维护方实施的修复

1. 以显式 net 覆盖值优先于 netClass，制造下限只作为额外底线；未声明例外时不得以细间距检测结果覆盖解析后的网络规则。
2. 此项目没有声明 escape。导出应保留声明的 nominal width 和 clearance；若检测到几何不兼容，可在路由前明确阻塞，但不得以自动缩小后的 DSN 继续。
3. footprint 几何检测只用于诊断，不应自动产生整网间距授权。已有例外也不能无声扩大到未授权的长度、器件或整网。
4. 后续检查必须继续对照源 minimumWidthMm/clearanceMm，不能用 automaticWidth 或自动降低后的 effective minimum 自行降低验收标准。
5. 缓存身份必须包含有效规则和规则转换器版本。修复后旧规则产生的路由缓存不能冒充新规则结果；本交接不要求现在重算这些缓存。

## 不运行整板的回归验收

维护方在运行器代码库增加单元/边界测试：用最小合成 net、class、pad-limit 记录及小型 DSN 字符串作为内存输入，直接调用规则解析/DSN 规则转换函数。若当前不可独立调用，先抽取纯函数。隔离临时输出；不得写回本项目生成目录。以下是待执行条件，不是本次已经通过的测试。

| ID | 输入/场景 | 必须满足的结果 |
|---|---|---|
| R01 | signal 0.30/0.25/0.25、制造 0.20/0.15，无 escape，普通焊盘 | 解析及导出为 300 µm / 250 µm，最小值仍 250 µm |
| R02 | R01 + U14 类 padLimit=0.184988 mm | 保留原规则，或在路由前返回可定位的几何冲突；不得产生 200/150 后继续 |
| R03 | power 0.50/0.25/0.25 + 细间距，无 escape | 保留 500/250 或明确阻塞；不得自动生成 300/150 或 200/150 |
| R04 | 只有 footprint 内间距小于 0.25 mm | 发出检测结果，但有效整网间距保持 0.25 mm；不得以制造下限覆盖 |
| R05 | 合成显式 net 规则覆盖 class，且高于制造下限 | net 覆盖值优先；两个未覆盖网络不受影响 |
| R06 | 合成显式规则低于制造绝对下限 | 明确拒绝，不静默修正，不输出可继续路由的输入 |
| R07 | 合成明确声明的局部 escape | 只能在授权对象/长度范围生效；若实现不支持局部规则则明确不支持，不能整网放宽。不得在本项目添加 escape 来通过测试 |
| R08 | 已有 28 网降级清单作为回归样本 | 无未经声明的 clearance 0.15；4 条 USB 网不得低于源最小 0.25。保留 COLD_REF/HOT_REF 300/250、SYS 500/250 对照 |
| R09 | 0.20 mm 合成已路由段、源最小0.25，制造最小0.20 | 源规则验证必须失败；自动降级元数据不能使其通过 |
| R10 | 规则转换前后 net/pin/via/placement 数据 | 除规则及明确诊断外，拓扑、引脚映射、via尺寸及 placement 均不变 |
| R11 | µm 单位、重复执行、旧缓存版本 | 单位转换正确；输出确定且幂等；旧转换器缓存被拒绝或失效，不自动启动整板重跑 |
| R12 | 整套测试运行边界 | 对进程启动器设 spy/mock，证明没有调用 pcb.run、tsci build、KiCad CLI、Java/Freerouting、DRC、release；没有改动项目文件 |

通过条件：R01–R12 均有逐项结果，附运行器修复 commit、测试命令、输入/输出摘要和未启动外部流程的记录。现有 4 个低线宽及 28 个低间距反例在新断言下必须被检出；修复后的输出必须消除此类未授权降级或明确阻塞。不能把“检测到冲突并阻塞”写成“已布通”。

完成上述离线回归后，只可声称规则传递修复已验证；实际主板连通性、原规则 DRC、细间距中心接入及制造发布仍是另外的工作，未经新指令不启动。

## 证据与冻结 SHA-256

以下 .work 文件为现存历史证据，可能被后续流程替换。交接接收方应核对哈希；若文件缺失应使用本文事实摘要并请求原始证据，不能重跑整板伪装重现。本次不将生成文件作为源文件提交。

- `design/pup_control/source/pcb.config.json`
  - SHA-256: `134ec3ef37644d70cf3b16653fa5ad100d2990b3245fa4e091090c6ab3d7aa6d`
- `design/pup_control/source/layout.ts`
  - SHA-256: `3347cd93a5dc0942107d507c25918b18222a1a849af37a52c1164623a684eba5`
- `design/pup_control/source/main.tsx`
  - SHA-256: `7eb7f529601d9fb574d43d752fda9f4618ceeec0fc98592e0e62680e13f6d67b`
- `design/pup_control/source/circuit-data.json`
  - SHA-256: `161fae9e7818145e063ef2ace8a3618c762dc35c62257a509a9bb298513ff8b4`
- `design/pup_control/source/lib/replicator-pcb.ts`
  - SHA-256: `446c7d489653a9e6125a446821c4cda92ebc274c6c96a13ef1e8e8067856993c`
- `design/pup_cup_recovery/source/design.json`
  - SHA-256: `93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f`
- `.work/pcb/pup_control/reports/freerouting-diagnostics.json`
  - SHA-256: `1282fca1c9c49c9415fc17babfc91a1235d31a35fd6497d0c733e3325cfacec5`
- `.work/pcb/pup_control/routing/2026-09-23T14-07-56-374Z/pup_control.dsn`
  - SHA-256: `f5e9ce505451de88ab3ea1a6dac41016e033d0ea7428053b69fe1498b1685f01`
- `.work/pcb/pup_control/routing/2026-09-23T14-07-56-374Z/pup_control.pre-rules.dsn`
  - SHA-256: `7441d50391679ce90beb37260f1a4758c258fc4ca04a1832772d288f418ea031`

## 当前交接状态

本次仅文档交付。未修改运行器，未实施规则修复，未执行上述运行器回归；只验证现有证据、差异计数、摘要准确性和冻结文件哈希。需要运行器代码库及维护方来实施；不应要求产品用户放宽规则作为解阻条件。
