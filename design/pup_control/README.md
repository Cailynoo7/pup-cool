# Pup main controller — edge repair complete, routing blocked

36×16×1.6 mm notched control board; four-layer engineering candidate, not released. Top normal=dog+X; boardX=dogZ+7.5; boardY=dogY−18. Exterior and board outline are unchanged.

## Verified interface repairs

J2 is the supplier-verified JST S2B-PH-SM4-TB(LF)(SN), bottom (12,2.96) mm, 180 degrees, mating toward rear +Y. Pin1 BAT, pin2 GND; mechanical anchors unconnected. Minimum copper-edge distance is 0.31494 mm against the unchanged 0.30 mm rule.

The user authorized local switch/pushrod adjustment on 2026-09-24. SW1 now reads placement.SW1 at top (3,4.3) mm, 180 degrees. Its original Panasonic EVQP7A01P land pattern is retained. Edge clearance is 0.35000 mm. U13 and U7 moved inward 0.20 mm to preserve placement clearance. The CAD switch face moved to dog-local Y24.4 mm and the pushrod tip to Y24.55 mm, preserving 0.15 mm resting pretravel. All 105 static assembly pairs have zero interference. Exterior and mechanical board envelope remain unchanged. Full pressed travel, possible overtravel and tolerance/return behavior require a prototype.

## Routing and review — 2026-09-25

Check 294c866f-d0df-447c-abf7-9a5018922409 completed but failed. Board measurement confirms 36×16×1.6 mm and four copper layers. No placement, mechanical interface or CAD geometry changed in this update.

Source now hides 76 dense resistor/capacitor reference texts. Generated and KiCad silkscreen clearance gates have zero errors. Seven nonblocking silk-to-edge warnings remain on SW1/J2 outline segments; pin-1 marks and available body outlines remain. Assembly references remain in schematic/BOM data.

Final results: zero copper-edge errors, 84 normalized missing connections plus two fragmented ground pours (102 raw findings), two unintended via-in-SMD-pad occurrences (R29/SW1), six overlength power escape routes and one starved thermal at W_USB_G. No passed mainboard Build or manufacturing release exists. The router rerouted 50 named networks and retained USB_ILIM_MID.

The runtime now honors explicit 0.15 mm signal clearances and silkscreen visibility. It still rejects the same-net U1 SYS manual bridge at compile time; that trial was removed. SYS local escape remains absent from the emitted DSN class, and six other power nets remain narrow beyond the declared 2 mm local escape limit. These failures are recorded with concrete reproduction and acceptance checks in the dated routing review.

Current top, bottom, schematic and both inner copper layers were visually inspected. The interactive inner-layer renderer still fails, but KiCad CLI PDF export provided a usable review. In1 GND is interrupted by routed channels; geometry review is not a connectivity pass. Physical harness polarity, populated assembly/cable clearance, exposed-pad assembly, decoupling and button-motion checks remain open. The CAD board remains a mechanical reference, not a released populated PCB.

Do not fabricate this candidate. Continue local fanout/trunk support repair, connectivity and ground repair, unintended via-in-pad removal and SW1/J2 silk-edge cleanup before a fresh check.
