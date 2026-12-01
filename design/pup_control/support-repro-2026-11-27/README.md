# pup_control：两组验证解释问题的最小证据复现包

绑定运行：6fe8e989-ea47-4aef-adb2-4f8631ffbfcf，2026-11-27。KiCad版本10.0.5。当前实测硬件状态未知；本包没有生产放行含义，没有STEP、Gerber、采购信息或固件。不得对本包的原始报告、引脚类型或规则改值后继续称同一复现。

## 问题A：真实双向端被描述成“两输出”

涉及仅三个器件，8对端点：U1-2/3 ↔ J2-1；U15-5/6/8/9/11/12 ↔ J2-2。

现有源与已编译端口：U1 BAT及U15 S/D是is_bidirectional=true，can_use_push_pull=false、is_using_push_pull=false；J2触点是is_passive=true，并保留外部电池的provides_power/provides_ground边界。每对连接键一致。

实际观察：原生ERC将相同8对列为“Bidirectional and Power output”相连的warning；Makit报告将它们升级为error并说明“两outputs wired to the same net”。将一个双向端和一个电源边界描述成两个主动输出，与输入模型及器件事实不符。

期望：准确报告真实端口类型，识别充电电池端/双向模拟通道的意图，或提供有证据且不会删除真实源声明的建模方式。此包不要求全局忽略warning，也不要求改假属性或免除所有ERC。

工程证据：BQ24074 BAT为充电功率输出兼电池电压感测输入，手册表7-1明确I/O且接电池正极；TMUX1511为双向模拟开关，未用通道SEL接地关断，GND在允许信号范围内；JST PH触点为无源导体。TMUX未用S/D接地是工程判断，不表述成厂商明确推荐。datasheet-evidence记录准确型号、页码、原来源和已保存PDF的SHA256，不重复装入整份PDF。

minimal-pin-cases.json是从当前编译结果提取的8对最小证据夹具，逐项包含源属性、编译属性、原生warning及应用error。它不是新编造电路，也不是已单独编译通过的缩小版PCB。

## 问题B：中间路由统计与最终板连通状态的阻挡逻辑

同一运行中：

| 阶段 | 观察 |
|---|---|
| Freerouting统计 | 初始68，最终61项未完成 |
| 中间网络诊断 | 只列BAT partial，具体端点J2-1 |
| 最终铺铜KiCad报告 | unconnected_items为空，几何error=0，warning=29 |
| 角度检查 | 无声明角度或最终角度门禁错误 |
| 应用最终状态 | blocked，包含2条上述路由门禁及8条问题A门禁 |

期望：说明固定铜线/导入/填铜后哪些剩余项真实阻挡，以及为什么仍把BAT/J2-1视为stranded；若中间61包含延迟处理的地网或重复逻辑端点，应与最终板结果分别呈现，不能将它们直接等同于最终物理断点。

不同阶段数字变化本身不必然是路由器算法错误。本包报告的是阶段解释与阻挡状态未被协调，不能仅凭最终0断点就删除其它检查，也不能凭中间61就移动真实已接通接口。为保持拥挤条件、固定铜线和填铜过程的因果关系，问题B保留完整原板快照，未伪称三器件缩小板也能复现。

routing-stage-comparison.json并列原始阶段诊断和最终数字，原报告保存在evidence中。原生ERC还有70条unconnected_wire_endpoint警告，这是原理图导出线端提示，不能误报为PCB有70条断线；本包不宣称已经修复它们。

## 包内材料

- source：当前电路、布局、引脚模型、铜线规则、器件数据及直接导入的规则辅助代码，均逐字节复制。不是新的设计源入口，不要覆盖当前项目。
- native：冻结的KiCad PCB、原理图、项目规则、符号与本地封装库，支持不联网核对原生ERC/DRC。
- evidence：同一次Makit运行的完整门禁/路由/原生ERC/DRC及路由视图来源报告；independent-native-*为本次对冻结快照重新执行的结果。
- minimal-pin-cases.json、routing-stage-comparison.json：两组问题的窄范围输入/输出对照。
- manifest.json：每个文件的SHA256、长度、运行号及源文件绑定。
- verify_bundle.py：只读、离线校验包完整性及8对端点/阶段事实，不调用Makit或KiCad，不改变板、检查器或状态。

## 最短复核步骤

1. 解压到单独目录，不覆盖原项目；进入目录运行`python3 verify_bundle.py`。应得到8对端点、路由中间61、BAT/J2-1、最终未连接0、几何错误0、角度提示0以及整体blocked。它只是对所附证据的一致性断言，不是独立电气仿真或新一次完整流水线。
2. 在同版本KiCad中，对native/pup_control.kicad_sch运行只读ERC，对native/pup_control.kicad_pcb运行只读DRC，输出放到包外。附带项目规则、sym-lib-table、fp-lib-table和本地库。独立重跑预期：ERC 8条pin_to_pin warning及70条wire endpoint warning；DRC 0 error、0 unconnected、29 warning。库或版本不同可改变警告，不能把差异隐藏。
3. 在Makit中复核时使用pcb.kicad_cli，例如args=["pcb","drc","--format","json","--output",".work/repro-drc.json","design/pup_control/support-repro-2026-11-27/native/pup_control.kicad_pcb"]；ERC相应换成sch erc及kicad_sch。不要从代理shell直接运行KiCad。
4. 阅读minimal-pin-cases与routing-stage-comparison，再对照应用pipeline-state。完整Makit端复现应在独立项目副本和相同运行环境中使用附带source；pcb.run(check)会重新编译/路由并覆盖生成缓存，**本次未为整理材料再次运行它**。未包含私有运行器，不承诺单靠本包能在任意环境一键复现完整Makit门禁。
5. 支持人员可借运行号与用户通过Report issue取得的RPL ID追查Makit端解释。未读取或打包应用安装目录；Makit应用版本未在所收集报告中给出，需从RPL诊断补充，不能猜测。

## 本次核验边界

独立快照检查已实际执行：KiCad10.0.5 ERC为78条warning（8条端口类型+70条原理图线端），DRC为29条warning、0 error、0未连接。原项目所有既有设计、产品、制造文件及当前KiCad板的哈希保持，未修改铜线、引脚属性、布局、规则、外观、板框、接口或固件；未重布线、导出STEP、制造文件或提交Git。

材料仅在项目本地生成，未邮件、上传或公开。用户可通过回答下Not right → Report issue发送本次诊断并复制RPL ID，再附本包；也可将RPL ID及本包邮件发给hello@makit.build。
