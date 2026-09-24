# 独立固件控制逻辑（主机验证版）

状态：C99 核心和主机逻辑测试已实现；**不是可烧录 STM32 固件，不是实物验收通过**。不依赖 PCB 布线，无 GPIO、HAL、ADC、定时器、充电器驱动及实际低功耗操作。没有改 PCB、规则、BOM 或 Build72。

## 来源与默认值边界

| 行为/参数 | 来源 | 实现/测试 |
|---|---|---|
| 单键，短按低/中/高循环、长按开关机 | product/requirements.json /requirements/controls，source=user | QUALIFY/RUNNING；short_off、three_speeds、long_off_once |
| 1.5秒长按、开机后低/中/高/低 | 同文件 /requirements/acceptance_controls，source=default；本次用户上下文沿用该验收目标 | 1500ms，threshold_and_startup |
| USB插入停止，拔出不自动重启 | product/constraints.json /electrical/hardware_interlock；electrical-peripheral-networks.json /sequence/6 | 任意阶段优先停止；usb_all_phases、usb_priority_and_rearm |
| 欠压/硬件故障后不自动重启 | 同上及 /sequence/7 | LOCKOUT；faults_no_restart、uv_continuous |
| 40/65/100%风扇高电平占空比、300ms全速启动 | constraints.json /electrical/firmware，均为已有 default | duties、STARTUP；不是经实测校准的风量档位 |
| PWM 25kHz | 同上，default | 保留为 HAL 集成目标；核心不生成波形，主机未验证频率 |
| 3.5V启动资格、低于3.3V连续1秒停止、启动后FG丢失1秒 | 同上，default；sequence/2、7 | eligibility、uv_continuous、fg_timeout |
| 感测启用后等待400ms；风扇电源建立后至少100ms不调制 | electrical-peripheral-networks.json /sequence/2、4，既有工程顺序 | QUALIFY与长按计时重叠；电源ready后300ms保持全速，包含100ms不调制要求 |
| 复位不恢复运行，按键唤醒与复位分开 | sequence/0、1、8 | reset_held_and_wake |

未修改原需求的 source 标签。已有默认值仍是默认，不因本次测试变成用户确认或实测数据。

**本次新增实现假设（source=default，仅本模块）：**20ms按下/释放消抖；启动总是低档且不保存档位；WAIT_POWER超时1000ms；电池读数无效时停止；电源ready丢失时停止；FAULT与USB优先于用户事件；STARTUP期间短按忽略；启动长按的释放不算换档；未知复位原因按普通复位处理，需释放再重新长按。默认值集中在controller.c常量及状态分支中，可后续修改，未写回PRD/BOM。

## 状态与接口

| 状态 | 输出/退出条件 |
|---|---|
| OFF | 所有输出安全关闭；新的有效按下进入QUALIFY |
| QUALIFY | 仅sense_enable；持续消抖后长按≥1500ms且感测已等待≥400ms，电池≥3500mV、uv_ok、无USB/故障后启动；提前释放取消 |
| WAIT_POWER | run_allow=true，一次clock_event，全速逻辑请求；等待power_ready，1000ms超时锁定 |
| STARTUP | 从power_ready首次确认起300ms全速，不调制；之后进入RUNNING |
| RUNNING | 40/65/100%短按释放循环；新长按停止；监测软件欠压和FG |
| LOCKOUT | 所有输出关闭；故障解除本身不启动，必须观察到无故障的稳定释放，再收到新的长按 |

controller_step接受原始按钮、归一化USB/硬件故障/UV、电池有效标志与mV值、power_ready、FG边沿事件，使用外部单调uint64毫秒时钟。按钮由核心消抖，安全输入不消抖。在同一调用中USB/硬件故障优先于启动、换档和clock_event。

clock_event是**一次性动作请求，不是GPIO电平**。适配层必须依序建立sense、保持Q1关闭、置RUN_ALLOW，再产生一次满足硬件时序的CLK脉冲。fan_duty是风扇高电平百分比；现有反相驱动的MCU高占空比是100-fan_duty。关闭时fan_duty=0是“无风扇功率请求”哨兵，不能反相为MCU 100%；应先撤销RUN_ALLOW，关闭CLK/PWM驱动，再关闭SENSE_EN。这组物理动作的先后和延时未由纯逻辑核心实现。

主循环/适配层前提：
- 建议≤5ms调用周期（本次集成默认）；所有计时从消抖确认/首次采样时刻算起，实际长按时间包含20ms及采样误差，不声称1.500秒物理精度。
- HAL负责32位tick扩展到64位，不能直接把回绕后的低32位传入。核心对时间倒退安全停止，但这不是自动时钟恢复机制。
- battery_valid须代表新鲜且经校准的测量；power_ready必须代表风扇电源确已建立，不能用软件使能请求冒充。当前可用硬件如何提供/资格化这个信号仍需集成解决，未新增传感器或改BOM。
- USB/故障瞬态必须由硬件互锁及HAL事件锁存捕获；单纯采样不能捕捉调用之间消失的脉冲。uv_ok在启动资格时读取，OFF感测未启用时不据此永久禁止资格检查。
- fg_edge是自上次调用以来已捕获的边沿；HAL负责中断竞态、去伪脉冲、时间戳及溢出扩展。启动期不累计FG超时，进入RUNNING后给予1000ms观察窗口。
- 普通reset/brownout/watchdog调用init(...,false)：按键已按住也不会自动启动。仅确知Shutdown按键唤醒才允许init(...,true)，仍需新的1500ms资格。STOP/LOCKOUT跨复位持久化未实现；普通复位仍安全关闭。
- 充电温度窗口/NTC开短路/USB限流由既有硬件负责；核心没有充电使能接口，不以软件代替独立保护。

## 主机测试

在项目根目录运行：

```sh
sh design/pup_firmware/tests/run_host_tests.sh
```

依赖C99编译器和AddressSanitizer/UndefinedBehaviorSanitizer，不依赖第三方库。测试二进制只写临时目录并自动删除。macOS脚本显式使用SDK（可通过SDKROOT覆盖）；不会调用任何PCB工具或构建MCU镜像。

16组测试：1499/1500ms长按、启动300ms边界、三档循环、连续持键不重复动作、消抖、USB同时事件及全部活动阶段、故障解除不自启、3499/3500mV启动、3299/3300mV和999/1000ms欠压、FG窗口/超时、电源就绪超时/丢失、普通复位与按钮唤醒、无效传感/倒退时钟、跨32位时间界限，以及100000次确定性伪随机输入安全不变量。随机测试不是穷举或形式化证明；定向测试负责覆盖活动状态。

## 软件验证与实物验证分界

已验证：同一C核心在主机上的状态转移、命令输出、时间边界和停止后重新操作要求；无PCB依赖。

**仍需实物验证，未执行：**
- 关机松键≤20µA、USB≤100mA及测量条件；实际低功耗唤醒和跨电源域漏电。
- 充电10–40°C窗口、滞回、NTC断短路和独立硬件禁充。
- PWM频率/极性/上升下降沿，启动电源建立后≥100ms无调制、300ms全速及能否可靠起转。
- ADC电压精度、3.3/3.5V阈值、欠压和USB异步关断延迟、FG捕获与堵转响应。
- CLK实际脉宽、RUN_Q互锁、电源跌落复位、按钮机械消抖及所有接口电平。
- 真实风量、噪声、温升、续航；任何布线DRC或制造可行性。

交付边界：可移植逻辑核心，不是可烧录固件。下一步可独立设计HAL接口适配，但不得在未验证引脚、时钟、电源就绪来源和停机顺序前声称可上板。
