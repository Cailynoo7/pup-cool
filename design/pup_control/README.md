# Pup main controller — edge repair complete, routing blocked

36×16×1.6 mm notched control board; four-layer engineering candidate, not released. Top normal=dog+X; boardX=dogZ+7.5; boardY=dogY−18. Exterior and board outline are unchanged.

## Verified interface repairs

J2 is the supplier-verified JST S2B-PH-SM4-TB(LF)(SN), bottom (12,2.96) mm, 180 degrees, mating toward rear +Y. Pin1 BAT, pin2 GND; mechanical anchors unconnected. Minimum copper-edge distance is 0.31494 mm against the unchanged 0.30 mm rule.

The user authorized local switch/pushrod adjustment on 2026-09-24. SW1 now reads placement.SW1 at top (3,4.3) mm, 180 degrees. Its original Panasonic EVQP7A01P land pattern is retained. Edge clearance is 0.35000 mm. U13 and U7 moved inward 0.20 mm to preserve placement clearance. The CAD switch face moved to dog-local Y24.4 mm and the pushrod tip to Y24.55 mm, preserving 0.15 mm resting pretravel. All 105 static assembly pairs have zero interference. Exterior and mechanical board envelope remain unchanged. Full pressed travel, possible overtravel and tolerance/return behavior require a prototype.

## Routing and review

Final check bf8c8567-9cf0-4f98-9380-2d3717388961 completed but failed: zero copper-edge errors; 84 normalized missing connections plus two fragmented ground pours (94 raw KiCad unconnected findings), six via-in-SMD-pad occurrences, five overlength power escape paths and 52 unresolved silkscreen references. There is no passed mainboard Build or fabrication release.

The four-layer default candidate reduced connectivity findings compared with the two-layer trial. Thickness, minimum 0.20 mm trace, 0.15 mm absolute clearance, 0.30 mm edge clearance and 0.6/0.3 mm vias are retained. Explicit narrow low-current signal rules and maximum 2 mm local power fanout rules do not authorize narrow power trunks. Current routing exceeds that 2 mm allowance on AON_2V8, BAT, BOOST_OUT, RAW_VBUS and USB_LIMITED.

A source-defined U1 SYS bridge was rejected because the runtime accepts connectivity declarations only; the trial was removed. An attempted silkscreen visibility property had no effect and was removed. Restored source preview e59e074a-9665-4a36-9df7-0522ab537e34 passes placement. Repeating the router without resolving these limitations and congestion has not closed the remaining connections.

Latest routed top/bottom and schematic overview were inspected. Silkscreen is visibly crowded and unacceptable. Inner-layer viewing failed in the runtime and is not signed off. Physical harness polarity, populated assembly/cable clearance, exposed-pad assembly and decoupling placement review remain open. The CAD board is a mechanical reference, not a released populated PCB.

See the dated interface and routing reviews for source hashes, exact findings and supplier evidence. Do not fabricate this candidate.
