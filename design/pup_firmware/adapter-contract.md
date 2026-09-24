# 硬件适配接口与模拟验收

状态：仅主机C99接口和模拟实现验证，不是STM32 HAL或可烧录版本。controller.c/h保持原样。所有物理阈值、寄存器、引脚及实际时序由未来HAL负责，未改PCB/BOM/Build72。

## 接口边界

adapter.h/c包裹现有Controller。唯一输出接口是同步返回bool的Apply回调，记录Action及参数；成功表示命令已被执行/接受，而非电气效果已测得。输入为单调64位毫秒、Inputs快照、PowerEvidence。必须单线程串行调用；ISR只锁存事件并通过原子快照交接，禁止重入。外部禁止直接调用内部core或重复重放clock_event。

安全前提：既有USB/UV/故障硬件互锁始终有效。同步回调必须有界完成，禁止阻塞等待电源建立；CLK_PULSE仅完成一个经硬件时序资格化的脉冲。调用之间的故障需要HAL锁存及硬件异步关断；本接口不证明微秒级响应。参数/指针必须有效且按init→step生命周期使用。

## power_ready 与供电关闭确认

- Inputs.power_ready被适配层忽略，禁止用软件使能或计时器冒充就绪。
- PowerEvidence包含valid、ready、off、sampled_ms、epoch。ready/off不能同时为真；可同时为假表示正在过渡。
- epoch在每次开始停机和每次成功发出启动脉冲后变化。证据必须与适配层当前epoch一致；采样必须发生于相应start_ms/stop_ms之后（含同毫秒），不得来自未来。
- 最大证据年龄20ms为**本次接口默认值**，不是已验证的电源规格。HAL必须先观察epoch变化，再实际重新获取证据；禁止给旧读数重打时间戳或epoch。仅整数毫秒和epoch不能自行证明这一点，这是生产者必须满足的约定。
- 本次没有指定电压阈值/稳定窗口，也没有认定现有板有专用power-good/off检测引脚。生产HAL必须给出依据：直接电源测量，或经数据手册与实物验证的间接资格方法；方法必须证明风扇供电建立/撤销。RUN_Q高、无FAULT、使能置位以及单纯固定延时均不自动构成证据。
- 缺失/无效/过期证据：WAIT_POWER不进入STARTUP，核心1000ms超时后停机；STARTUP/RUNNING丢失有效ready时停止；停机无有效off时保持停机等待，不关SENSE、不宣告可深睡、不自动重新启动。
- 模拟器直接注入证据仅为接口测试，不代表实际硬件存在测量能力。

**上板阻塞项：**ready/off证据来源、有效电压范围和稳定时间尚未实物资格化。必须解决后才能实现生产HAL，不能通过自动假定true或改BOM来绕过本交付。

## 输出时序

初始化即执行：RUN_LOW → CLK_LOW → PWM_SAFE。随后等待本次有效off，再执行SENSE_LOW → IO_HIGH_Z，下一次调用才处理按键。

启动资格时：IO_ACTIVE → CLK_LOW → PWM_SAFE → SENSE_HIGH。IO_ACTIVE必须恢复安全的低输出/无意外脉冲，不能恢复旧定时器或旧RUN_ALLOW值。

核心通过资格后：PWM_SAFE → RUN_HIGH → CLK_PULSE。只发一个脉冲；回调保证RUN_ALLOW建立时间和CLK高/低宽度，数值待HAL工程证据确定。之后本次epoch的有效ready才允许进入STARTUP。核心在ready后300ms保持100%逻辑风扇占空比，包含已有至少100ms不调制要求。

运行：PWM_MODULATE参数=100−fan_duty，即低/中档MCU高占空比60/35%；高档使用PWM_SAFE使Q1关闭、风扇PWM浮高。PWM_SAFE表示停定时器并保持Q1关闭，不等于风扇断电。25kHz及波形边沿由未来HAL负责。

停机：
1. RUN_LOW（撤销运行资格）
2. CLK_LOW（防止再次锁存）
3. PWM_SAFE（撤除调制，Q1关闭）
4. 等待有效off供电关闭确认
5. SENSE_LOW
6. IO_HIGH_Z（跨域信号模拟/无上下拉）

前三项即使某项失败也依次尝试；供电已断开前，不以PWM占空比换算替代断电。关闭核心输出fan_duty=0是关闭哨兵，不能转换成MCU100%。停止保持期间观察到的USB/硬件故障会在软件锁存并交给核心，避免初始化等待off时吞掉故障后持键误启动。

适配层不调用深睡。未来电源管理还必须检查：停止完成、按键稳定释放、唤醒引脚/互锁已正确配置、无IO失败。SENSE_LOW/IO_HIGH_Z调用成功不是实测漏电验收。

## 唤醒原因

flags是位掩码；**仅恰好WAKE_SHUTDOWN_BUTTON**允许核心的wake_by_button=true，且仍需新的1500ms长按资格。POWER/BROWNOUT/WATCHDOG/SOFTWARE/UNKNOWN或混合标志、零值、未知位一律按普通复位处理，必须稳定释放再新按。

HAL负责在清标志前读取并保存复位原因，证明是从受控Shutdown由按钮唤醒；多个原因不明确时从严处理。禁止仅根据“开机时按钮为低”推断按钮唤醒。未知原因使用false，不恢复持久化运行状态。

## 故障与适配器状态

任何Apply失败会锁存io_failed，尝试安全停机；禁止后续自动启动，需外部明确重新初始化并排除故障。若RUN_LOW失败，软件不能保证供电关闭，只能依赖硬件互锁并报告失败。没有自动重试输出动作以掩盖失败。时间倒退同样锁存适配失败。初始化/停止等待不设自动退出超时；这是安全保持而非“设备可正常运行”。

## 模拟测试与复跑

```sh
sh design/pup_firmware/tests/run_host_tests.sh
sh design/pup_firmware/tests/run_adapter_tests.sh
```

模拟回调记录调用顺序/参数，允许按Action注入失败。8组适配测试：
1. 启动命令次序、CLK单次、ready后299/300ms边界、MCU占空比60%。
2. 忽略Inputs.power_ready；拒绝缺失、错epoch、未来、过期、ready/off矛盾的证据；运行后过期停止。
3. USB停机前三项精确顺序；未收到off不关SENSE；错epoch不放行；off后顺序和持键不重启。
4. 普通复位、欠压复位、看门狗、软件复位、未知、混合flags不误启动；专属按钮唤醒允许长按。
5. PWM回调失败后依次安全动作，恢复回调也不自动解锁。
6. 启动阈值同时USB抑制CLK。
7. 无ready达1000ms触发核心超时停机。
8. 初始化停机等待期间短暂USB被锁存，解除后持续持键不启动。

测试通过仅证明模拟调用和核心转移，不证明GPIO电平、CLK宽度、电源稳定、ISR并发、物理高阻、低功耗或任何实物安全指标。未实现ADC、TIM、EXTI、看门狗驱动或烧录产物。测试未穷举所有回调失败组合和所有异步竞态。

依据：product/electrical-peripheral-networks.json /sequence/0–8，product/constraints.json /electrical/firmware，已有README.md。新增20ms证据有效期及分阶段off确认是接口默认设计，不改变已确认硬件需求。
