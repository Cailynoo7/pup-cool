# 29项几何及制造警告逐项复核

当前运行：f188fe6f-e420-47ac-b4dc-b72c17d6cae3。原29项已清除7项，剩22项；最终0角度、0未连接、0几何DRC错误保持。整板检查仍被原8项引脚模型及中间/最终连通解释问题阻挡，未制造放行。

## 已实施

- 两对实体孔对应4条重复孔距报告。删除现已冗余的USB_G_THERMAL_ISLAND_8；USB_G_THERMAL_ISLAND_7由(-12.475,-4.1)移至(-12.44,-4.05)mm，保持原0.5mm盘径及0.3mm孔径，不放宽孔距规则。
- 删除只在inner1上接两条连续铜线的TMR过孔，保留两条铜线和原接点。
- CE死端支路清理后，其连接过孔及inner2延续段也成为死端；继续清理至真正多层主干。总计删除11条源铜线声明、3个冗余过孔。实际铜线只有CE少13段，其他网络全部线段逐项相同。
- 只请求CE清除旧冗余缓存重建。仅铜线配置文件改变，其他588份既有文件哈希保持。没有更改真实引脚属性、器件位置、外观、板框、接口、BOM、固件、全局规则或豁免。

## 剩余项的判断

13项库差异：11个SMD接口/测试点共用tscircuit:chip，库副本却是2mm铜盘、1mm钻孔的PTH。板上风扇焊盘为1.7×1.5mm，NTC为1.5×1.2mm，SWD为1×1mm，符合原接口定义。不能直接从这个公共库更新，否则会改变焊盘并增加钻孔。需要保留实际几何，修正库标识/映射；这是元数据风险，不豁免。

U4/U12的焊盘编号、类型、尺寸和孔径匹配，坐标经正常正反面变换匹配。板上少了库中的fp_circle，与丝印安全清理记录相符；尚需保留装配方向标记核验，不把它当成焊盘错误，也不宣称警告已消除。

9项丝印是真实图形干涉：SW1缺口6项、J2板边1项、C28/C11及C3/U5重叠各1项。接口和板框不移动，后续应源级修整图形或修正导出器。现有pcbStyle已隐藏文字，余下是轮廓，公开pcbStyle未见独立轮廓隐藏属性；没有猜测属性、手改生成板或降低严重性。

## 逐项对照

坐标为原生报告工作纸坐标mm，不是源板中心坐标。重复报告保持独立编号。

| 编号 | 类型 | 对象及坐标 | 结论 |
|---|---|---|---|
| W01 | via_dangling | Via [GND] on F.Cu - B.Cu {'x': 86.35, 'y': 104.3} | 已清除 |
| W02 | track_dangling | Track [CE] on F.Cu, length 0.4267 mm {'x': 107.3828, 'y': 101.9} | 已清除 |
| W03 | via_dangling | Via [TMR] on F.Cu - B.Cu {'x': 90.6906, 'y': 92.9} | 已清除 |
| W04 | silk_edge_clearance | Segment on Edge.Cuts {'x': 106.25, 'y': 94.1}；Segment of SW1 on F.Silkscreen {'x': 101.244702, 'y': 94.149991} | 真实丝印/板边干涉，未清除 |
| W05 | silk_edge_clearance | Segment on Edge.Cuts {'x': 106.25, 'y': 94.1}；Segment of SW1 on F.Silkscreen {'x': 102.1447, 'y': 93.500005} | 真实丝印/板边干涉，未清除 |
| W06 | silk_edge_clearance | Segment on Edge.Cuts {'x': 106.25, 'y': 94.1}；Segment of SW1 on F.Silkscreen {'x': 102.1447, 'y': 94.149991} | 真实丝印/板边干涉，未清除 |
| W07 | silk_edge_clearance | Segment on Edge.Cuts {'x': 106.25, 'y': 94.1}；Segment of SW1 on F.Silkscreen {'x': 103.844697, 'y': 94.149991} | 真实丝印/板边干涉，未清除 |
| W08 | silk_edge_clearance | Segment on Edge.Cuts {'x': 106.25, 'y': 94.1}；Segment of SW1 on F.Silkscreen {'x': 104.744695, 'y': 94.149991} | 真实丝印/板边干涉，未清除 |
| W09 | silk_edge_clearance | Segment on Edge.Cuts {'x': 106.25, 'y': 94.1}；Segment of SW1 on F.Silkscreen {'x': 104.744695, 'y': 94.169879} | 真实丝印/板边干涉，未清除 |
| W10 | silk_edge_clearance | Segment on Edge.Cuts {'x': 118.0, 'y': 92.0}；Segment of J2 on B.Silkscreen {'x': 114.399995, 'y': 92.115003} | 真实丝印/板边干涉，未清除 |
| W11 | hole_to_hole | PTH pad 1 [GND] of W_USB_G {'x': 87.04, 'y': 104.8}；Via [GND] on F.Cu - B.Cu {'x': 86.35, 'y': 104.3} | 已清除 |
| W12 | hole_to_hole | PTH pad 1 [GND] of W_USB_G {'x': 87.04, 'y': 104.8}；Via [GND] on F.Cu - B.Cu {'x': 87.525, 'y': 104.099999} | 已清除 |
| W13 | hole_to_hole | PTH pad 1 [GND] of W_USB_G {'x': 87.04, 'y': 104.8}；Via [GND] on F.Cu - B.Cu {'x': 86.35, 'y': 104.3} | 已清除 |
| W14 | hole_to_hole | PTH pad 1 [GND] of W_USB_G {'x': 87.04, 'y': 104.8}；Via [GND] on F.Cu - B.Cu {'x': 87.525, 'y': 104.099999} | 已清除 |
| W15 | lib_footprint_mismatch | Footprint W_NTC_1 {'x': 90.3, 'y': 94.7} | 库标识/图形差异，未清除 |
| W16 | lib_footprint_mismatch | Footprint TP_SWCLK {'x': 114.8, 'y': 95.4} | 库标识/图形差异，未清除 |
| W17 | lib_footprint_mismatch | Footprint U4 {'x': 107.5, 'y': 98.45} | 库标识/图形差异，未清除 |
| W18 | lib_footprint_mismatch | Footprint TP_AON_2V8 {'x': 111.6, 'y': 95.4} | 库标识/图形差异，未清除 |
| W19 | lib_footprint_mismatch | Footprint TP_NRST {'x': 116.4, 'y': 95.4} | 库标识/图形差异，未清除 |
| W20 | lib_footprint_mismatch | Footprint TP_GND {'x': 110.0, 'y': 95.4} | 库标识/图形差异，未清除 |
| W21 | lib_footprint_mismatch | Footprint W_NTC_2 {'x': 92.5, 'y': 94.7} | 库标识/图形差异，未清除 |
| W22 | lib_footprint_mismatch | Footprint TP_SWDIO {'x': 113.2, 'y': 95.4} | 库标识/图形差异，未清除 |
| W23 | lib_footprint_mismatch | Footprint W_FAN_4 {'x': 97.9, 'y': 94.65} | 库标识/图形差异，未清除 |
| W24 | lib_footprint_mismatch | Footprint W_FAN_3 {'x': 95.6, 'y': 94.65} | 库标识/图形差异，未清除 |
| W25 | lib_footprint_mismatch | Footprint W_FAN_2 {'x': 93.3, 'y': 94.65} | 库标识/图形差异，未清除 |
| W26 | lib_footprint_mismatch | Footprint W_FAN_1 {'x': 91.0, 'y': 94.65} | 库标识/图形差异，未清除 |
| W27 | lib_footprint_mismatch | Footprint U12 {'x': 99.25, 'y': 105.7} | 库标识/图形差异，未清除 |
| W28 | silk_overlap | Segment of C28 on F.Silkscreen {'x': 115.00249, 'y': 106.121385}；Segment of C11 on F.Silkscreen {'x': 115.097535, 'y': 105.628615} | 真实丝印重叠，未清除 |
| W29 | silk_overlap | Segment of C3 on F.Silkscreen {'x': 113.878615, 'y': 99.50249}；Segment of U5 on F.Silkscreen {'x': 115.056154, 'y': 99.625822} | 真实丝印重叠，未清除 |

已查看USB地孔、SW1/J2固定接口和两对丝印干涉区域。此前复现包保持冻结在旧运行，不代表本轮修改后的板。未导出STEP、制造包，未提交Git或发送外部消息。原始条目、逐项解释、库比较、保持性和文件哈希见同名JSON。
