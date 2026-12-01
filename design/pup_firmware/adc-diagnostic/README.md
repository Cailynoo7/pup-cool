# ADC静态台架诊断镜像

本镜像仅用于B13多点ADC误差测量，尚未烧录、尚未验证SWD实机读取。正式全速候选及其原台架规程保持原样。本诊断构建不调用启动/CLK高命令，RUN_ALLOW和CLK一直保持低；成功初始化后持续开启SENSE并等待既有5ms稳定期。沿用同一ADC校准、通道切换、采样时间和整数公式，每次BAT/VREFINT转换后等待1ms，每100ms发布一次最新帧；此节奏不等于正式固件的精确采样时序。IWDG继续监护，无Shutdown，无PWM/UART/USB通信，不改选项字节或接口。转换错误锁存、撤销SENSE，复位后才重测；坏值和错误不能被旧有效电压覆盖。

诊断镜像不能验收风扇起转、CLK/USB/欠压保护时序、Shutdown或待机电流；恢复正式候选后按原规程执行这些项目。两者均存于项目中，**同一MCU Flash不能同时保留两个运行镜像**，诊断完成需重新烧录原正式HEX。

## 构建和版本

项目根目录运行：

```sh
ARM_CC=arm-none-eabi-gcc PUP_ADC_DIAG=1 python3 design/pup_firmware/build_target.py
```

默认输出在本目录artifacts，名为pup-adc-static.elf/.hex/.bin；与正式artifacts分开。构建器禁止将诊断输出设到正式artifacts目录。镜像、遥测地址及SHA256由本目录artifacts/build-report.json给出；本次帧位于0x20000000、长64字节，不得沿用到未知新镜像。

## 接线与烧录

先沿用原台架B00的接线和限流检查：断开风扇功率支路，检查AON_2V8、GND、SWDIO、SWCLK、NRST及目标参考电压。探针只参考板内电压，禁止向AON强送3.3V。主板不必增加任何线端口，探针和DMM均使用现有测点。将本诊断HEX的完整位置替换下列diag.hex，再用ST官方工具：

```sh
STM32_Programmer_CLI -c port=SWD mode=UR freq=50 -w diag.hex -v -rst
```

记录板号、诊断HEX的SHA256、正式候选SHA256、环境温度、电源限流、DMM/探针型号。模式UR烧录会复位；数值采集改用HOTPLUG，禁止使用halt、复位、改选项字节或RAM写入命令。热插读取方式尚需实机确认；若读数不更新或核心被暂停，本次测量无效。

## 采集与判断

依次设置BAT为3.20/3.30/3.50/3.70/4.20V，用DMM测实际BAT、BAT_MON和AON。每点待电源/DMM稳定至少2秒，连续采10对快照、每对间隔至少0.2秒；换电压后重新等待。记录原始文件，不用电源面板设定值替代DMM。当前目标每100ms发布：

```sh
STM32_Programmer_CLI -c port=SWD mode=HOTPLUG freq=50 --upload 0x20000000 64 first.bin
# 间隔至少0.2秒，再读取
STM32_Programmer_CLI -c port=SWD mode=HOTPLUG freq=50 --upload 0x20000000 64 second.bin
python3 design/pup_firmware/adc-diagnostic/decode.py first.bin second.bin --dmm-mv 3700 --uncertainty-mv 4
```

3700和4仅为示例，须填写当前DMM真实值和该测量的不确定度（毫伏）。解码器只读本地文件，不访问或改写硬件；拒绝长度/魔数/版本不符、奇数或不匹配序号、错误标志、非法原始值、换算不一致、两个快照时间未前进及重复采样编号。不接受读到一半更新的数据；失败则重复采集。软件检查不能独立证明已存文件刚从硬件采得，仍需记录采集时间、帧推进和板号。

单点筛查预算沿用B13工程默认：|计算电压−DMM|+仪器不确定度≤50mV；每点10对均有效并在预算内才可记录该点通过。另记录BAT_MON/BAT比值、AON与VDDA计算差及原始码分布，分开定位分压误差、ADC参考误差和噪声。无滤波或用DMM结果反写校准常数。此预算不是新增产品精度承诺。过渡采样、正式阈值及负载波动仍需正式镜像另测。

## 64字节帧

全为小端uint32，偏移从0起，顺序为：magic、version、seq_begin、sample_id、time_lo、time_hi、raw_bat、raw_ref、cal、vdda_mv、battery_mv、flags、duration_us、adc_cr、adc_isr、seq_end。

magic=0x50414443、version=1。两端序号非零且相同偶数才可读；time_hi:time_lo为本次转换开始时刻的64位微秒计数，duration_us为本次转换耗时。sample_id为本次启动以来采样尝试编号，复位会清空。没有持久日志。cal为工厂VREFINT 3V/12bit校准码；VDDA=3000×cal/raw_ref，BAT=2×raw_bat×VDDA/4095，均按正式固件整数截断顺序计算；分压比沿用10k/10k，不假定真实电阻零误差。

flags按位：1=初始化失败，2=BAT转换失败，4=VREF转换失败，8=CAL无效，16=原始码为异常边界，32=VDDA超出2200–3600mV。失败时battery_mv=0xffffffff，不能当数值；部分状态下vdda_mv也为此哨兵。原始寄存器仅供诊断，不能据此认定硬件校准通过。

依据：[ST官方CLI读写/校验文档](https://dev.st.com/stm32cube-docs/prog/2.23.0/en/docs/markup/CubeProg_Command_Lines.html)，以及项目已保存的ST CMSIS/LL定义与RM0490。B13当前只有诊断手段和离线检查就绪，所有实物结果保持NOT_RUN。
