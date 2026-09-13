# 80 mm参考杯 — 场景与挂杯接口基准

## 用途
此设计只用于与`pup_cup_cooler`共享世界坐标的挂杯姿态、前爪/后脚接触和杯沿接口检查。它不是产品BOM零件，不属于小狗产品制造交付。

## 几何基准
标称内径80 mm、杯壁3.5 mm、杯高65 mm、杯底4 mm。杯轴位于世界Y=-40 mm，杯口顶面位于Z=0，与此前Build153之前使用的参考杯位置和尺寸一致。侧把手仅用于辨认杯子朝向，不作为小狗安装接口。

## 交付边界
本设计在产品合同中登记为`visual_review`。它拥有独立的参考STEP，仅供场景预览和尺寸核对；`pup_cup_cooler`的`manufacturing_handoff` STEP不得包含`reference_mug`实体。

## Making and assembly
参考杯不打印、不采购、不计入产品BOM，也不发送给产品结构制造商。需要检查挂杯姿态时，在共享CAD场景中同时显示`reference_mug`和`pup_cup_cooler`；需要制造小狗零件时，只使用`pup_cup_cooler`发布包。
