# 全速单档适配接口与时序合同

2026-11-27；仅主机C99实现与模拟验证，已增加CMSIS/LL目标驱动及候选镜像，尚未实物验证。当前主板及R8/地回流保持原样。旧档位、占空比和调速动作已移除。

## 调用及时间

必须init→step，单线程串行、不可重入；ISR只锁存事件/时间戳，交给HAL原子快照。不得从外部直接驱动内部Controller、修改相位或重放启动请求。

所有输入时间均为扩展的单调uint64微秒；HAL负责硬件计数器回绕和跨低功耗时基。普通主循环目标≤5ms，活动阶段最大间隔20ms，倒退和超限安全停机且锁存适配错误。时间故障不允许自动重新解释为新时间轴。

Apply签名为ApplyResult(context, Action, uint64_t *completed_us)，返回APPLY_OK/APPLY_USB_VETO/APPLY_FAULT_VETO/APPLY_ERROR。HAL在完成GPIO写入后重新读取单调计时器并写出completed_us；禁止用调用入口时间、预约截止时间或旧时间戳冒充完成时间。时间戳不得倒退，整个step/init回调序列总预算1ms；缺失、倒退、超预算或真实APPLY_ERROR都会锁定。非阻塞：回调不等待升压建立、叶轮停止或供电放完。

**CLK_HIGH回调还必须原子检查已锁存的USB/FAULT禁止事件，有事件则返回对应APPLY_USB_VETO/APPLY_FAULT_VETO并清零；若事件在写入后才观察到，立即撤销许可/CLK，不宣称零能量脉冲。** ISR锁存不能在检查与写入之间丢失。当前C代码给出该HAL合同及模拟拒绝测试；目标驱动已实现临界区及CLK写入前后检查，仍需实测并发与瞬态窗口。硬件异步互锁负责调用间的快速停机，主循环和看门狗不能代替它。

## 现有引脚映射

下表依据现有主板源和引脚电气复核，未改引脚模式属性或板上连接。MCU为STM32C011F4U6TR。

| 动作/输入 | MCU端点 | HAL含义 |
|---|---|---|
| RUN_LOW / RUN_HIGH | PA3，U3-8，MCU_RUN_ALLOW | 输出低/高；上电先写低锁存再切输出模式 |
| CLK_LOW / CLK_HIGH | PA4，U3-9，CLK | 输出低/高；不能由定时器自由运行或生成额外边沿 |
| SENSE_LOW / SENSE_HIGH | PA2，U3-7，SENSE_EN | 输出低/高，分别关闭/开启U8/U9 |
| button | PA0，U3-5 | 原始按键按下=true，常开按键接地，外部AON上拉 |
| battery_mv | PA1，U3-6，ADC_BAT | 由BAT_MON的10k/10k分压计算电池电压；ADC校准/VREFINT及误差由HAL负责 |
| usb_present | PA5，U3-10，USB_ABSENT | 感测域有效时低=true；断电时低电平不构成USB事件 |
| boost_fault | PA8，U3-13，BOOST_FAULT_N | 有效域内低=true；需要锁存短暂故障 |
| FG | PA7，U3-12 | 资格化的捕获/边沿时间戳，不靠调速周期计时 |
| 充电状态 | PA11/U3-14、PA12/U3-15 | PGOOD_N/CHG_N只代表充电器状态，不能当升压电压就绪 |
| 未用脚 | 包括PA6/U3-11 | 不连接，模拟无上下拉；不创建调速输出 |

IO_ACTIVE配置感测输入/ADC并保持控制输出安全低，不恢复旧外设或旧RUN_ALLOW；IO_HIGH_Z只把跨感测域输入设为模拟无上下拉，保留RUN_ALLOW、CLK、SENSE低电平。按键/唤醒及必要调试接口独立管理。目标已配置Shutdown及PWR下拉；真实GPIO行为、外部下拉和待机电流仍需实测验收。

## 输入证据

BoardInputs只有button和合格的已锁存usb_trip/fault_trip事件。事件由HAL原子取出，一次交付；应在感测域有效时从真实引脚/硬件事件取得，不能将未上电输入的低电平视为故障。停止保持期间事件不丢弃，下一次处理即锁定，专属按钮唤醒也不能越过事件。

SenseSample包含status_valid、USB/FAULT状态、battery_valid及mV、采样时间、epoch、FG事件及其原始时间戳。

- 每次成功SENSE_HIGH增加epoch，HAL观察到新周期后重新采样。只能使用当前epoch；旧数据不能重打标签。
- sampled_us必须不早于SENSE_HIGH命令完成后5ms，不来自未来，年龄≤20ms。5ms为现有工程稳定初值，非实测电源就绪保证。
- battery_valid意味着新鲜、经过校准并考虑测量误差的ADC结果；status_valid独立代表当前USB/FAULT引脚可读。不得给缓存读数重打时间戳。
- 核心连续400ms观察到有效电池≥3500mV且状态有效，1.5s长按决策点才允许启动。中间一次无效、低压或状态未知就重启资格窗；决策点不满足则锁定并要求新操作。
- UV_OK没有接到MCU；不能填一个假的UV输入。ADC资格窗为软件许可，U5异步硬件清零仍独立有效。采样间短暂欠压可能使CLK不能置位，此后FG超时会锁定，禁止重发CLK碰运气。
- FG事件必须属于本次epoch，使用真实捕获时间；早于本次CLK、早于屏蔽期、来自未来或重复时间的事件不能延长监测窗。1s无FG后才来的边沿也不能掩盖超时。HAL仍需抑制伪边沿和处理ISR溢出/竞争；这里没有把一次FG等同于升压PG。

旧PowerEvidence/ready/off接口已删除。现板无BOOST_OUT检测，本适配层不推断输出电压已建立或已经归零。

## 启动和停机的实际命令相位

1. 初始化立刻尝试RUN_LOW、CLK_LOW，两项即使前一项失败仍分别尝试。
2. 两个低命令均成功并提供有效完成时间后，保持感测域至少1ms，再SENSE_LOW→IO_HIGH_Z。完成这一调用不处理启动；不等待不存在的电压off证据。
3. 新开机资格操作：RUN_LOW→CLK_LOW→IO_ACTIVE→SENSE_HIGH；采用SENSE_HIGH完成时间起算采样稳定窗口，建立新epoch。
4. 核心资格通过后发RUN_HIGH；以完成时间起算至少10µs建立等待，然后CLK_HIGH。
5. CLK高完成后至少10µs再CLK_LOW；两个完成标记间超过10ms也锁定停机。低命令完成后至少保持10µs，再对核心报告clocked及本次高命令完成标记。该报告只证明命令序列，不证明U7 Q已被测得。
6. 从高命令完成标记开始屏蔽启动FG3s，随后1s观察窗；有新的合格FG即继续运行。整个过程没有300ms降档步骤。
7. 任意撤销许可、USB/FAULT或内部错误：RUN_LOW→CLK_LOW；两者成功后保持1ms，再SENSE_LOW→IO_HIGH_Z。正常关机不重发CLK。部分上电和实际清零波形尚未验证，1ms是正常有效域的工程命令保护等待。

RUN_LOW或CLK_LOW失败时进入STOP_FAILED并保留感测域，不执行SENSE_LOW，避免在清零命令不确定时撤除保护域。SENSE_LOW/IO_HIGH_Z失败也锁定，不以自动重试隐藏错误。合格CLK禁止事件会尝试同一清零序列并保持可经松键/新长按恢复，不锁io_failed；只有真实错误锁住。其它动作失败会尝试同一紧急停机序列；即使清理完成，io_failed仍保持，不能运行或睡眠，需要排除故障后明确重新初始化。

adapter_can_sleep只在当前调用已更新按键、QUIET、请求输出均关闭、无适配失败/待处理事件且按键稳定释放20ms时为真。它不执行深睡，不证明叶轮停止、电容放空或整机≤20µA。硬件互锁、有效唤醒、实际低功耗及看门狗配置仍由HAL负责。

## 唤醒与验证范围

在抽象核心接口中，只有flags恰好等于WAKE_SHUTDOWN_BUTTON才允许当前新按下开始长按计时；复位、看门狗、欠压、软件复位、未知及混合标志先稳定释放再按。目标在清除标志前保存原始值，但Shutdown丢失可靠来源，始终传RESET_UNKNOWN；不能按开机时按钮为低推断Shutdown唤醒。

14组控制核心、17组适配和4组关机策略主机测试及源码绑定记录见验证JSON。测试覆盖GPIO命令顺序和完成时间、资格/按键/CLK/FG边界、各脉冲阶段禁止事件、采样周期/年龄、每一种回调失败、事件锁存、持键和低功耗门控。主机模拟器不是STM32寄存器实现；新增目标驱动另经交叉编译，GPIO边沿、供电、R8部分掉电裕量、实际启动电流、温度禁充和ISR原子性均未实测。现有温度/充电保护继续独立工作，未增加软件CE控制。

## Shutdown目标实现

目标通过power_policy在安全关机且松键后等待5秒，再按官方PWR顺序使能PA0/WKUP1下降沿；最后一次检查按键/WUF后不再清WUF，避免漏掉临界按键。关闭ADC、计时器和普通中断，GPIO转模拟并用PWR下拉维持三个控制信号，设置LPMS=Shutdown/SLEEPDEEP后WFI。若因晚到事件退出WFI，立即系统复位，不再运行停止的计时器。nRST_SHDW不允许则拒绝睡眠并报告，不写选项字节。

按键在关机后先唤醒、松开，再于5秒窗口内长按开机。Shutdown无法保留可靠唤醒来源（RM0490第98/101页），不依据按钮低电平或SBF推断专属唤醒，不使用备份寄存器/Flash cookie绕过冷上电安全约束。SBF与RCC/PWR原始标志仅诊断。核心的WAKE_SHUTDOWN_BUTTON抽象接口留作测试，本目标从不传该标志。

Cortex-M0+ CMSIS注明核心Debug寄存器只能经DAP访问，目标不能读取DHCSR检测探针连接。正式版进入Shutdown会断调试；调试需独立PUP_DEBUG_AWAKE=1构建（诊断状态2），不能拿它验收关机电流。状态1=选项位阻止；3=ADC关闭异常；4=已提交睡眠请求，唤醒后该RAM值会丢失。硬件唤醒/待机电流/部分掉电波形尚未实测。
