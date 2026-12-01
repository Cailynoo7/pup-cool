# 只读SWD自动采集与CSV汇总

仅补充主机脚本，不改正式候选、诊断镜像、主板、接口、选项字节或既有台架记录，不导出STEP。脚本已完成模拟检查，**尚未连接探针或实板验证**。先按bench-points接线并手动烧录已校验的诊断镜像；自动采集不提供烧录、复位、停核、改寄存器或改选项字节功能。

## 自动做什么

capture.py每次采集一个人工设置的电压点。仅调用STM32CubeProgrammer的HOTPLUG连接及--upload读取：先从0x08000000回读2228字节Flash，与本地已绑定SHA256的诊断BIN逐字节比较；不符立即停止，不自动换固件。相同镜像确认后等至少2秒，默认采10对0x20000000起始64字节RAM，快照之间及各对之间等待至少0.2秒。所有命令通过参数数组执行，不通过shell拼接，也不接受自定义目标命令。

Flash比较仅证明读取时的代码区与指定BIN一致，不证明待机、保护或ADC已经实测通过，也不是整片Flash/选项字节认证。只读调试仍可能影响目标行为；本方案只用于静态ADC误差，不能验收正式运行时序或关机电流。

每对快照复用已有decode.py，检查魔数、版本、帧序号、ADC错误标志、换算一致性及时间推进；跨对也检查时间递增。撕裂帧最多尝试3对，全部原始文件保留；其它数据错误、超时、读失败及镜像不符直接停止。不会拿旧快照或旧电压填补缺失。Ctrl-C保留已完成行和INTERRUPTED记录。输出目录必须不存在，防止覆盖旧测量。

## 每个电压点如何执行

所需程序：Python3标准库和ST官方STM32CubeProgrammer CLI。探针、2.8V参考接线、限流、DMM和固定微探针沿用bench-points及诊断README。USB/实电池/风扇断开，电源人工操作。程序不控制任何仪器。

在项目根目录运行，路径按安装位置替换；若CLI已在PATH上，可省略--cli。以下**3700/4/25均为用法示例，不是测量值**，必须填写当时的DMM实际BAT读数、该量程总不确定度mV和环境温度。板号也应替换为实物标识。

```sh
python3 design/pup_firmware/adc-diagnostic/capture.py \
  --cli /path/to/STM32_Programmer_CLI \
  --board-id PUP01 --nominal-mv 3700 \
  --dmm-mv 3700 --uncertainty-mv 4 --temperature-C 25 \
  --out ~/pup-adc-results/PUP01-3700
```

使用多探针时增加--probe-serial实际序列号（CLI参数sn）。可选--dmm-batmon-mv、--dmm-adc-mv、--dmm-aon-mv记录实测辅助电压；未填则CSV留空，绝不按设定值推算成实测。可用--samples增加采样对数；少于10对的试读只能记未完成。--timeout默认每条命令20秒。--settle至少2秒，--interval至少0.2秒。

每次调用保持一个电压点不变。按3.20→3.30→3.50→3.70→4.20V依次人工设电源、复测DMM，再各执行一次采集；修改--nominal-mv、--dmm-mv和输出目录名。脚本要求实际DMM与所选标称点相差≤50mV（操作防错默认），避免误将同一电压标成五点；这与ADC计算值的±50mV筛查是两个不同检查。每点采集期间观察DMM，若变化超出申报不确定度，Ctrl-C停止并查因、重新采集；本脚本不会自动读取DMM，也无法自行证明期间电压稳定。调整夹具必须断电。

## 留下哪些记录

每个新目录含：

- target-image.bin：本次只读Flash回读。
- 编号first/second.bin：每次尝试的两份原始RAM，包括撕裂帧。
- samples.csv：每对的板号、UTC、标称点、DMM、误差预算、RAW_BAT/RAW_VREF、CAL、VDDA、电池换算值、时间、状态及文件名。
- session.json：镜像SHA、操作者输入、完整命令、工具stdout/stderr、超时/失败原因、是否镜像匹配，以及原始文件/CSV的SHA256。

采集退出状态COLLECTED只代表读数流程完成。CSV的WITHIN_BUDGET表示该行|计算电压−BAT实测|+不确定度≤50mV；OUT_OF_BUDGET同样保留，不能当通过。ERROR、缺失、超时保持失败/未完成。空表和原有NOT_RUN验收模板不会自动改成PASS。

## 五点汇总

五点各完成后，明确列出每点一个目录；不自动扫描后挑最好的一轮：

```sh
python3 design/pup_firmware/adc-diagnostic/summarize.py \
  ~/pup-adc-results/PUP01-3200 ~/pup-adc-results/PUP01-3300 \
  ~/pup-adc-results/PUP01-3500 ~/pup-adc-results/PUP01-3700 \
  ~/pup-adc-results/PUP01-4200 \
  --out ~/pup-adc-results/PUP01-summary.csv
```

汇总会复核记录文件SHA、CSV/板号/镜像绑定，并重新解码原始快照计算误差。summary.csv按点列有效行数、最小/最大/平均误差、最大绝对误差和含不确定度的最坏预算值；文件已存在则拒绝覆盖。同一板号同一标称点重复传入会报错，不自动丢掉失败轮。控制台按板号及镜像分别报告五点完整性，少点、少于10对、任一失败/错误均不算五点完成；每点及每行超差保留。

FIVE_STATIC_POINTS_WITHIN_BUDGET仅代表所给五次静态记录均在工程预算内，不是产品或制造验收结论。供电路径、分压比与ADC参考仍按bench-points分别分析。结束后人工恢复正式固件，再执行正式运行/保护及关机验收。

官方命令依据：[ST MCU command lines：HOTPLUG连接及只读upload](https://dev.st.com/stm32cube-docs/prog/2.23.0/en/docs/markup/CubeProg_Command_Lines.html)。本轮只运行模拟传输测试，没有运行实际STM32工具或采得实物数据。
