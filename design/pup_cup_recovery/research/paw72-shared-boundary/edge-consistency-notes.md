# Build72共享边表达：逐边检查与原公差追溯

## 范围和结论

仅研究右爪四面临时组合，不修改CAD建模源码、设计brief、装配、交付STEP。严格要求仍是Build72原公差、内侧不改、不增删原分面、不改面边连接。**方案未接纳，Build72保留。**

## 更正前轮两个判断

1. build123d的常规边列表报告13条边；直接遍历OCCT拓扑得到14条，其中球面极点处有一条退化边。13条非退化边逐条生成均返回True；退化边没有普通3D曲线并返回False，使批量BuildCurves3d返回False。不是13条普通边仍无法生成。不能删除退化边，也不应强行赋予其普通曲线。
2. 前轮original_tolerances取自NURBS转换后的组合，不是转换前Build72原STEP。转换自动增加了两条边的公差。先前“没有增加公差”的证据只覆盖控制点变形和边线修复阶段，不能覆盖转换阶段。必须撤回整个方案满足原公差的说法。

核查本地OCP 7.8.1.1对应的OCCT V7_8_1 BRepLib.cxx源代码，并用逐边实测确认。参考源：`https://raw.githubusercontent.com/Open-Cascade-SAS/OCCT/V7_8_1/src/BRepLib/BRepLib.cxx`。本轮查询获得的响应切片SHA-256：`2eeef37036fe03ae598ee73fa640b41a1e14a10aea56292e5b662631fe9d3528`。此文不复制第三方源码。

## 公差账本（mm，非退化边零基索引）

| 边 | Build72原STEP | NURBS转换后 |
|---|---:|---:|
| 0（腕部） | 1.132382581580365e-6 | 1.3908017577756325e-6 |
| 11（爪尖连接） | 1.0262693281090628e-7 | 3.3165430031765156e-7 |

其余非退化边及退化边均为1e-7，无此增量。所有验收应使用左列；不允许自动转换增量成为新门槛。

## 试验路线

- 逐边采用1e-7拟合：13条非退化边均生成成功，但独立采样发现边10超出其1e-7公差。
- 收紧拟合到1e-9：普通边改善到约1e-9或更小；边10和11仍受两侧参数曲线不一致影响。不是单纯增加分段即可解决。
- 保持曲面及参数曲线不动，针对边10和11拟合两侧空间轨迹平均值。均匀插值在曲线变化位置误差过大，改用自适应插值。
- 每次保留同一个拓扑边，仅更新3D曲线。共有21个面上参数曲线出现项（包含参数缝两侧），使用GeomLib_CheckCurveOnSurface、参数范围精度1e-12及非并行模式进行独立内核检查；局部BRepCheck_Analyzer exact模式也有效。
- 自适应平均曲线：边10内核最大差4.8492231477523684e-8，低于其原公差1e-7；边11最大差1.7145414946255742e-7，低于转换后公差，但**超过Build72原公差1.0262693281090628e-7**。局部有效不能替代真实原公差检查。
- 曲面/参数曲线控制数据摘要在边线修复前后一致；原14条拓扑边及面边连接保持；退化边未加普通曲线，极点采样聚合误差约4.65e-12 mm。以上只覆盖局部曲面组合，不能证明完整实体已通过。

## 参数曲线重新投影试验

用原有曲面重新投影平均3D曲线，投影精度1e-10，没有改变曲面或实际Build72。内核检查：

| 曲线组合权重（圆柱侧/球面侧） | 圆柱侧最大差mm | 球面侧最大差mm | 对Build72原公差 |
|---|---:|---:|---|
| 0.50 / 0.50 | 1.0432961626865661e-7 | 8.89978485074837e-8 | 圆柱侧失败 |
| 0.53 / 0.47 | 1.0436050687756327e-7 | 7.273007400039896e-8 | 圆柱侧失败 |

圆柱侧超差未实质改善。停止重复微调，没有把微小超差当可忽略，没有增大公差；最终研究脚本不把投影结果写回形状。

## 复现与结果含义

从项目根目录运行，结果仅写TMPDIR：

```sh
OPENBLAS_NUM_THREADS=1 python design/pup_cup_recovery/research/paw72-shared-boundary/joint_g1.py
OPENBLAS_NUM_THREADS=1 python design/pup_cup_recovery/research/paw72-shared-boundary/edge_consistency.py
OPENBLAS_NUM_THREADS=1 python design/pup_cup_recovery/research/paw72-shared-boundary/edge_projection.py --weight .5
OPENBLAS_NUM_THREADS=1 python design/pup_cup_recovery/research/paw72-shared-boundary/edge_projection.py --weight .53
```

研究脚本的零退出码仅表示实验跑完。`local_true_tolerance_gate_passed=false`及`accepted_for_full_model=false`才是严格验收结论。初段打印的FINAL_LOCAL和kernel_all_within_converted_tolerance只是转换后局部条件，不可单独引用为通过。

## 剩余工作

下一条技术路线应从转换时生成的参数曲线误差来源着手，直接构造/协调爪尖共享边的参数表达，避免继承已放大公差的转换结果；不应继续增加拟合分段、试更多微小权重或提升公差。原内侧全域固定、完整外壳闭合、双爪、20%截面厚度、均匀过渡和轻微椭圆尖均未验收，需保留原要求。通过前不创建替代Build或导出STEP。
