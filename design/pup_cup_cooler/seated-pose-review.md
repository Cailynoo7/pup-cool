# 两种坐姿验证 — Build 17

本记录替代旧Build10坐姿评述；历史通过Git保留。本轮不改用户要求，只实现已明确的竖直本体、完整圆润后脚、整体倾转挂杯。

## 几何与视觉
- 本体竖直：Build16同一本体零旋转，位置(110,0,40)，臀部底面Z=0。躯干无预制倾角。CAD分析底面f276，面积139.799052 mm²，法向-Z；双脚最低切点也在Z=0。没有额外平台实体或另一只变形小狗。
- 后脚：总长44 mm，球端直径15 mm，脚中心间距27 mm。球端与圆柱相切构成完整凸曲面；没有用杯壁、地面或趾槽减去脚部。布尔并集只用于与腿和身体连接。
- 挂杯：Build17只有刚性摆放改变，X旋转25°，位置(0,1.3366960414304963,3) mm。25°是代理选择，非用户指定或重力求解结果。
- 当前参考杯内径80 mm、壁厚3.5 mm。CAD正式碰撞检查无共享体积、最小间距0。
- 以最终源码和持久参数只读重算、同一安装矩阵核对：左右脚到实际参考杯间距2.36e-11和4.92e-11 mm，重叠体积均0；左右前爪间距均0，重叠体积均0。源内逐脚接触断言也通过。
- 平台侧视和等轴视显示直立坐姿、前伸圆足；挂杯等轴视显示头和前爪探向杯中，后脚抵外壁。图像描述对“熊/狗”及隐藏趾纹存在不确定，精确后脚曲面结论以源码与内核共同核对，不声称造型已获用户审美认可。

## 风口方向
本体局部嘴部轴线水平，安装后向下25°。参考起点(0,-17.5687,15.1484)，示意液面Z=-10时轴线交点(0,-71.4997,-10)，位于参考杯口内，不是杯中心；不代表真实气流覆盖或适应所有水位。

## 保留的未完成项
独立评审Build17指出3个P0：后进风和嘴部为不连通的盲槽，缺风机腔；无电池/控制板装配空间；前爪4.20 mm固定径向槽无法容纳5 mm厚杯沿。姿态修改不解决这些整机工程要求。重心、摩擦、按键力、振动、60–100 mm杯型全范围尚未验证。旧包络及侵入12 mm目标不作为通过。

## 工具情况
两次set_parameter调用仍返回interference.skipped格式错误，未提交；采用可用的edit_part和place完成修改。CAD inspect design也曾报schema错误，改用持久参数读回及可用analysis检查，未篡改运行时或生成物。

## 交付
manufacturing/pup_cup_cooler/releases/export-2b340afb783539f8904881975a1d1217/model.step
SHA256 d6e58a334a6ef3ffbc4fa57f7c35168b07afec8acc8748162fa0f568380a14db

## CAD Look证据路径
平台姿态侧视：.work/cache/cad-workbench/designs/pup_cup_cooler/observations/b6e5495fedec53dd0122db42200bd014274943cdfc7fccc7aedded048044ed6e/look-7910ba01c3790a8c1c370337/workbench_right.png
平台姿态底视：.work/cache/cad-workbench/designs/pup_cup_cooler/observations/b6e5495fedec53dd0122db42200bd014274943cdfc7fccc7aedded048044ed6e/look-7910ba01c3790a8c1c370337/workbench_bottom.png
挂杯等轴视：.work/cache/cad-workbench/designs/pup_cup_cooler/observations/cc14a0c4cd2f3f8b8a36d5a8eec5f05c0060651016d921b3a1edf4aa7e4f0656/look-bc6f94e15f1fdc293d6d7e42/workbench_iso.png
挂杯正视：.work/cache/cad-workbench/designs/pup_cup_cooler/observations/cc14a0c4cd2f3f8b8a36d5a8eec5f05c0060651016d921b3a1edf4aa7e4f0656/look-bc6f94e15f1fdc293d6d7e42/workbench_front.png
