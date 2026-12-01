# 恢复原外壳／400mAh版采购清单

更新日期：2026-12-01。对应恢复版修订086a7017d61e6310256d24370906b95961b3d74654dd8925115a75cbc0f46a5e，保持原器件身份、数量、主板、铜线和接口；已撤销C5154897扩容。**不能宣称已确认全套国内现货。**

沿用前次2026-12-01的35种在用电子料库存快照：立创30种有库存、5种缺货；MCU另有国内商家页面报货。原电池尚无确认可适配且可大陆交付的单只成品包来源；两块定制板仍需正式制造包，不能当成现货模块购买。官方原电池页有货US$6.95是美国库存；本轮补核原图制造最大尺寸超过CAD参考，电池暂停下单。PKCELL国内原厂可询样，但未确认原配置批次/样品报价或交期。其余网页库存为前次快照，未重新锁货；国内可下单渠道与中国境内现货分别记录。

## 先打印/备料

| 项目 | 单台/备料数量 | 国内渠道 | 本次结论 |
|---|---|---|---|
| 当前外壳打印件 | 9个导出对象，共10件 | 自制FDM或国内打印服务 | PETG7件、TPU3件；见打印清单。尾巴与USB鞍座已经包含在主壳，不另买/打印。 |
| PETG | 缺料才买1卷，1.75mm/1kg | [eSUN国内产品及个人购买入口](https://www.esunchina.net/petg-product/) | 默认浅奶桃肤色；#F6E3D5为显示参考，实体按耗材色卡。具体浅肤色色号现货未核实，已有材料或代打可复用。 |
| TPU95A | 需要3个小软垫；已有材料或按需代打优先 | [eSUN TPU95A国内产品页](https://www.esunchina.net/etpu-95a-product/) | 标准包装1.75mm/1kg；不必为了这3个小件强行买一整卷。 |
| USB充电线 | 1根，已有可复用 | 绿联US287-60116，USB-A转C黑色1m；京东/国内零售目录 | 已找到国内同型号商品目录，未锁库存；不是另买USB转接模块。 |
| 电子线 | 备料红黑各1m；USB跨板每根初始30mm | UL1007 28AWG多股镀锡铜，国内电子线材商/京东 | 80℃等级；用量很少，另留NTC引线余量。真实走线外径、长度和应力释放待试装。 |
| 绝缘辅料 | 1小包或复用已有 | 小口径热缩管1/2mm、聚酰亚胺胶带5mm | 规格为默认备料，具体商品现货未逐一核实；蓝色PWM线单独绝缘。 |
| 外部5V电源 | 1个，已有可复用 | USB-A输出5V、>=1A的合规成品电源 | 未指定新购型号；若没有现有电源，本项仍需选定商品。不把电源额定电流当主板已测充电电流。 |

现有模型采用卡扣、导轨、固定鞍座和TPU垫，不额外采购M2/M3螺钉、热熔嵌件、旧三件夹杯垫或独立尾巴。切片支撑和打印板不在本清单中生成。

## 必须保持原型号的主要购买件

| 项目 | 数量 | 原型号/国内来源 | 状态 |
|---|---:|---|---|
| 风机 | 1 | [Delta BSB0205HP-00EFG，得捷中国](https://www.digikey.cn/en/products/detail/delta-electronics/BSB0205HP-00EFG/11201159) | 前次搜索快照显示147件、约165.03元/件（未含运费），直读403；属于中国可下单的进口渠道，不能写为中国境内现货。页面标NRND，不擅自换后缀或相似尺寸。 |
| 电池包 | 1 | [Adafruit3898 / PKCELL LIPO801735，受保护3.7V/400mAh](https://www.adafruit.com/product/3898) | **暂停下单**：原图MAX8.2×17.5×37mm超过冻结参考7.8×17×36mm；官方有货US$6.95仅美国库存。国内优先PKCELL原厂询原配置尺寸筛选样品，尚未确认现货/大陆交付；不买通用裸芯或更大版本。 |
| 主控PCBA | 1 | pup_control定制36×16mm主板；嘉立创等国内代工 | 非现货商品，待正式制造发布；不要用装配STEP下单。 |
| USB输入PCBA | 1 | pup_usb定制USB-C小板；嘉立创等国内代工 | 非现货商品，完整装配/支撑待验收，待正式制造包。不是通用Type-C小模块。 |
| 外贴NTC | 1 | NTCLE100E3103JB0 / C141588 | 立创有库存；这是电池外贴线连件，不要漏装或重复当成板载贴片料。 |

原型号和单台数量1保持；原厂最大充电400mA、连续放电600mA，本板约100mA设置不改。[原2016图纸第8页](https://cdn-shop.adafruit.com/product-files/3898/3898_specsheet_LP801735_400mAh_3.7V_20161129.pdf)标MAX厚×宽×长8.2×17.5×37mm，而商品页7.8×17×36mm是约尺寸、现有CAD参考，不是制造最大值。之前参考模型的路径检查不能保证任意批次成品适配。采购标记未就绪，保持原外壳不动，须先证实同原配置批次完整成品包络可符合保守筛选≤7.8×17×36mm并复核PH极性；不挤压软包或拆保护板。7.8×17×36mm也不是本轮新测得的仓体净空。

| 电池渠道 | 本次采购判断 |
|---|---|
| [PKCELL深圳原厂](https://www.batterypkcell.com/contact-us/)，电话+8613902465537 | 优先询1–2件原配置尺寸筛选样品；样品视型号/库存而定，尚无报价、具体批次及大陆交期。单台BOM仍1件。 |
| [PKCELL制造商店铺](https://pkcellpower.en.made-in-china.com/product/vzwUodTyLEhc/China-Pkcell-Lithium-Battery-Lipo-801735-400mAh-3-7V-Li-Polymer-Battery-Packwith-PCM.html) | 页面US$1/MOQ1000，配置可定制且属性串型号；仅销售线索，非3898同配置单只现货价。 |
| Adafruit3898 | 美国有货US$6.95；[目的地列表](https://www.adafruit.com/shipping_locations)未列大陆，[政策](https://www.adafruit.com/shipping)不发转运仓，未证实大陆直邮。 |
| DigiKey1528-2731-ND | 搜索快照2268件（约2个月旧）/US$6.95，标仅地面运输；目录最大37×17.5×8.2mm。中国站直读403，不标已可大陆交付。 |
| Mouser485-3898 | 目录线索，中国站直读403；无大陆库存和交付证明。 |

完整证据、采购解除条件及可转交原厂的询样文本已整理在本轮原电池采购复核中。[2023版AC303128图纸](https://www.batterypkcell.com/uploads/LP801735-400mAh-3.7V-AC303128-20230329.pdf)为8.3×17.5×38mm、75±5mm引线及DW01保护IC，未批准替代。只有“801735”名称不够识别原成品配置。尚未联系供应商或下单。

本版取消C5154897以及额外PHR-2插壳、SPH-002T端子、4×70mm增补线束；原包已有PH插头，板上J2/C295747和外贴TH1/C141588保留。真实原装线束、PH抓取和TH1布置仍须试装。

## 立创缺货的5种料

| 器件/位号 | 单台数量 | 原料号 | 其他渠道证据 | 处理 |
|---|---:|---|---|---|
| STM32C011F4U6TR / U3 | 1 | C5456188 | [深圳市达森电子](https://www.dasenic.cn/product/stmicroelectronics-stm32c011f4u6tr-8102181)：商家直读页面报9906颗，10颗起订，10+约10.94元/颗；商家称深圳或香港48小时发货，未核实订单交付/溯源。 | 保留原型号；先询价/交期，未审核替代料。 |
| SN74LVC1G74DCTR / U7 | 1 | C840104 | [贸泽中国](https://www.mouser.cn/zh/ProductDetail/Texas-Instruments/SN74LVC1G74DCTR?qs=DS7Z8uEdLNwRYlUtd5z9Zw%3D%3D)：中国站型号/料号核对一致，直读无实时库存。全球/其他地区搜索快照相互矛盾，不采纳为中国可立即发货证据。 | 保留原型号；先询价/交期，未审核替代料。 |
| TPD2E2U06DCKR / D1 | 1 | C1855726 | [贸泽中国](https://www.mouser.cn/zh/ProductDetail/Texas-Instruments/TPD2E2U06DCKR?qs=xZ%2FP%252Ba9zWqa9UMTS1HgCWA%3D%3D)：只作为同型号中国进口渠道线索；不是中国境内库存，也不是实时确认。不能换为带-TP后缀的其他厂家近似料。 | 保留原型号；先询价/交期，未审核替代料。 |
| Panasonic EVQP7A01P低矮侧向轻触开关 / SW1 | 1 | C79167 | [ICGOO](https://www.icgoo.net/product/EVQ-P7A01P.html)：页面列同物料的带连字符写法及EVQP7A01P别名，数量/价格隐藏，未确认现货。 | 保留原型号；先询价/交期，未审核替代料。 |
| RC0603FR-07732KL / R6 | 1 | C246003 | [Arrow中文](https://www.arrow.com/zh/products/rc0603fr-07732kl/yageo.html)：同型号目录可查，但没有已核实中国可交货库存。保留C246003，未换阻值或封装。 | 保留原型号；先询价/交期，未审核替代料。 |

排除：RS165-1037实际为TE FSMRACD，非EVQP7A01P；带-TP后缀的TECH PUBLIC保护器件也不是原TI料。没有把这些搜索近似结果写进采购主料。

## 电子料逐项库存表

以下是当前主板与USB小板的合并单台用量；R1/R2在USB小板、R43在主板，分板不重复计数。零用量的原1M电阻不采购；Q1/R11/R12已经从全速单档电路移除，不恢复。PCBA厂代采时无需自行重复采购全部贴片料；若自行备料，最小起订/销售步进和代工损耗须在订单时确认。

| 物料 | 位号 | 单台用量 | 立创编号 | 查询时库存 | 最小起订（页面） | 国内页面 |
|---|---|---:|---|---:|---:|---|
| TYPE-C-31-M-12 16P卧贴USB-C母座 | J1 | 1 | C165948 | 70934 | 5 | [采购/规格页面](https://item.szlcsc.com/177331.html) |
| Panasonic EVQP7A01P低矮侧向轻触开关 | SW1 | 1 | C79167 | out_of_stock | 5 | [采购/规格页面](https://item.szlcsc.com/80304.html) |
| JST S2B-PH-SM4-TB(LF)(SN) 2针卧贴座 | J2 | 1 | C295747 | 2010 | 5 | [采购/规格页面](https://item.szlcsc.com/280164.html) |
| BQ24074RGTR | U1 | 1 | C54313 | 538 | 1 | [采购/规格页面](https://item.szlcsc.com/55331.html) |
| TPS61023DRLR | U2 | 1 | C919459 | 1419 | 5 | [采购/规格页面](https://item.szlcsc.com/997354.html) |
| STM32C011F4U6TR | U3 | 1 | C5456188 | out_of_stock | 1 | [采购/规格页面](https://item.szlcsc.com/6367603.html) |
| TPS7A0228PDBVR | U4、U12 | 2 | C5220176 | 513 | 1 | [采购/规格页面](https://item.szlcsc.com/5916023.html) |
| TPS3839G33DBZR | U5 | 1 | C485802 | 1024 | 1 | [采购/规格页面](https://item.szlcsc.com/494296.html) |
| SN74LVC1G11DCKR | U6、U16 | 2 | C529281 | 1896 | 5 | [采购/规格页面](https://item.szlcsc.com/549714.html) |
| SN74LVC1G74DCTR | U7 | 1 | C840104 | out_of_stock | 1 | [采购/规格页面](https://item.szlcsc.com/896080.html) |
| TPD2E2U06DCKR | D1 | 1 | C1855726 | out_of_stock | 1 | [采购/规格页面](https://item.szlcsc.com/1946539.html) |
| TPD1E10B06DPYR | D2 | 1 | C48260 | 14735 | 20 | [采购/规格页面](https://item.szlcsc.com/49267.html) |
| MMBT3904(RANGE:100-300) | Q2、Q3 | 2 | C20526 | 67807 | 50 | [采购/规格页面](https://item.szlcsc.com/21237.html) |
| NTCLE100E3103JB0 | TH1 | 1 | C141588 | 2965 | 1 | [采购/规格页面](https://item.szlcsc.com/152919.html) |
| TPS22919DCKR | U8、U9 | 2 | C2149796 | 10290 | 5 | [采购/规格页面](https://item.szlcsc.com/2241843.html) |
| TLV7042DGKR | U10 | 1 | C2760466 | 392 | 1 | [采购/规格页面](https://item.szlcsc.com/2881340.html) |
| TPS2553DBVR-1 | U11 | 1 | C111738 | 5484 | 1 | [采购/规格页面](https://item.szlcsc.com/112967.html) |
| RC0603FR-078K87L | R4 | 1 | C137675 | 844 | 100 | [采购/规格页面](https://item.szlcsc.com/148991.html) |
| RC0603FR-0768K1L | R5 | 1 | C185315 | 368 | 100 | [采购/规格页面](https://item.szlcsc.com/196720.html) |
| 0402WGF1002TCE | R8、R13、R17、R18、R19、R20、R21、R24、R25、R26、R27、R28、R31、R38 | 14 | C25744 | 57672 | 100 | [采购/规格页面](https://item.szlcsc.com/26487.html) |
| RC0603FR-0715KL | R22、R23 | 2 | C114661 | 3010 | 100 | [采购/规格页面](https://item.szlcsc.com/115905.html) |
| 0603WAF5101T5E | R1、R2、R43 | 3 | C23186 | 112622 | 100 | [采购/规格页面](https://item.szlcsc.com/23913.html) |
| 0402WGF1003TCE | R7、R9、R10、R14、R15、R16、R29、R30、R33、R37、R39、R40、R41、R42 | 14 | C25741 | 19644 | 100 | [采购/规格页面](https://item.szlcsc.com/26484.html) |
| RC0603FR-07732KL | R6 | 1 | C246003 | out_of_stock | 100 | [采购/规格页面](https://item.szlcsc.com/243504.html) |
| 0603WAF5602T5E | R32 | 1 | C23206 | 1624 | 100 | [采购/规格页面](https://item.szlcsc.com/23933.html) |
| CL05B104KO5NNNC | C1、C2、C3、C4、C5、C6、C7、C8、C9、C10、C11、C12、C13、C14、C25、C26、C27、C28 | 18 | C1525 | 118404 | 100 | [采购/规格页面](https://item.szlcsc.com/1877.html) |
| CL10A105KB8NNNC | C17、C18、C20、C29、C30、C33、C34、C35 | 8 | C15849 | 49273 | 50 | [采购/规格页面](https://item.szlcsc.com/16531.html) |
| CL21A106KAYNNNE | C15、C16、C19、C21、C22、C31、C32 | 7 | C15850 | 90051 | 20 | [采购/规格页面](https://item.szlcsc.com/16532.html) |
| CL21A226MAQNNNE | C23、C24 | 2 | C45783 | 102 | 20 | [采购/规格页面](https://item.szlcsc.com/46786.html) |
| TPS3839G25DBZR | U13 | 1 | C702201 | 848 | 1 | [采购/规格页面](https://item.szlcsc.com/737277.html) |
| TPS22950YBHR | U14 | 1 | C3230039 | 2312 | 1 | [采购/规格页面](https://item.szlcsc.com/3793059.html) |
| TMUX1511PWR | U15 | 1 | C2866750 | 25205 | 1 | [采购/规格页面](https://item.szlcsc.com/3071427.html) |
| XEL4030-102MEC | L1 | 1 | C5441341 | 2180 | 1 | [采购/规格页面](https://item.szlcsc.com/6327762.html) |
| RC0603FR-078K66L | R3、R35、R36 | 3 | C141682 | 101 | 100 | [采购/规格页面](https://item.szlcsc.com/153013.html) |
| RC0603FR-0733KL | R34 | 1 | C126359 | 13072 | 100 | [采购/规格页面](https://item.szlcsc.com/137639.html) |

## 可下单范围

现在可以先取得打印材料和首轮外壳试装件；风机可从得捷中国渠道核对订单交期。全套采购尚未闭合，尤其电池原配置批次最大尺寸/极性及大陆交付、缺货料交期、外部电源（若没有现有电源）及两块定制PCBA正式制造包。没有因为采购目标而修改器件、板框、接口、铜线或真实引脚属性，也没有进行发布、下单、付款或STEP导出。

## 本版不再采购的扩容候选件

| 已撤候选 | 本版采购数量 | 原因 |
|---|---:|---|
| FLY.602540.450 / C5154897 600mAh包 | 0 | 用户恢复原外壳及400mAh版本，26×42.5mm宽长不适配原仓。 |
| PHR-2 / C157955增补插壳 | 0 | 原电池自带PH插头，不是取消板上J2。 |
| SPH-002T-P0.5S / C111515增补端子 | 0 | 不再加工C515电池线端。 |
| C515专用4×70mm UL1571线束 | 0 | 取消扩容布线路径；原USB/TH1通用备线仍保留。 |

历史候选的价目及失败/通过记录保留作追溯，不作为当前下单依据。采购清单已同步，但仍不宣称全套国内现货或PCBA制造放行；没有下单、付款或导出STEP。
