# Pup main controller — edge repair complete, routing blocked

36×16×1.6 mm notched control board; four-layer engineering candidate, not released. Top normal=dog+X; boardX=dogZ+7.5; boardY=dogY−18. Exterior and board outline are unchanged.

## Verified interface repairs

J2 is the supplier-verified JST S2B-PH-SM4-TB(LF)(SN), bottom (12,2.96) mm, 180 degrees, mating toward rear +Y. Pin1 BAT, pin2 GND; mechanical anchors unconnected. Minimum copper-edge distance is 0.31494 mm against the unchanged 0.30 mm rule.

The user authorized local switch/pushrod adjustment on 2026-09-24. SW1 now reads placement.SW1 at top (3,4.3) mm, 180 degrees. Its original Panasonic EVQP7A01P land pattern is retained. Edge clearance is 0.35000 mm. U13 and U7 moved inward 0.20 mm to preserve placement clearance. The CAD switch face moved to dog-local Y24.4 mm and the pushrod tip to Y24.55 mm, preserving 0.15 mm resting pretravel. All 105 static assembly pairs have zero interference. Exterior and mechanical board envelope remain unchanged. Full pressed travel, possible overtravel and tolerance/return behavior require a prototype.

## Latest regression — 2026-10-02

The backend contract changed: source trace geometry is explicitly unsupported, and escape applies a narrow width to a whole net. The previous short-escape/wide-trunk acceptance is not implemented by escape alone. The supported copperAreas alternative is now used for U1 SYS pins10/11 and U2 VIN/C22.

Two checks verified SYS pins10/11 remain joined in a single 99% filled copper area, including a forced SYS reroute. Actual SYS tracks remain0.50 mm. The U2 VIN/C22 area is one97.4% filled piece; BOOST_IN DSN width is now0.50 mm but its remaining tracks were not routed, so full-net width/connectivity is not verified. Other five power networks still have only0.20/0.25 mm tracks. Overall acceptance remains incomplete; disappearance of the old escape-length error does not establish compliance.

Final check c9344343-5212-4803-b8ad-3e215e136dcb:90 normalized missing connections plus2 fragmented pours,2 via-in-SMD-pad findings,0 other DRC errors and7 nonblocking warnings. All four copper layers and the schematic were inspected using KiCad PDF fallback; the board is not accepted. Exterior,36×16×1.6 mm envelope, component placement and topology are unchanged. No release was produced.

Remaining work is engineering the other power areas and nearby decoupling placement, completing BOOST_IN and other routes, repairing ground continuity and unintended via-in-pad. Do not repeatedly rerun unchanged source expecting escape to widen trunks.

## Prior regression — 2026-09-28

The requested toolchain acceptance regression failed. Manual SYS bridge preview 5a49456f-563f-47ce-8e32-c2465b7d78cb still rejects source-owned routed copper; the trial was removed and PCB source is byte-identical to the prior committed design. Check 95b2616e-d5f3-4fc2-bb2e-028118cec6f7 explicitly rerouted SYS, USB_LIMITED, AON_2V8, BAT, BOOST_IN, BOOST_OUT and RAW_VBUS. SYS still exports the 0.50/0.25 mm whole-net class. Five networks still exceed their 2 mm narrow escape length: AON_2V8 10.22 mm, BAT 2.98 mm, BOOST_IN 15.84 mm, RAW_VBUS 2.32 mm and USB_LIMITED 15.80 mm.

Current result has 85 normalized missing connections plus two fragmented pours, six via-in-SMD-pad findings and one other DRC error. Current outer views were inspected; inner copper was not re-reviewed and is not signed off. No geometry or manufacturing rules were changed, and no fabrication release was produced. Verify that the active backend actually includes the fixes before repeating these acceptance cases. The dated regression record contains exact evidence and the checks blocked at compilation.

## Prior routing and review — 2026-09-25

Check 294c866f-d0df-447c-abf7-9a5018922409 completed but failed. Board measurement confirms 36×16×1.6 mm and four copper layers. No placement, mechanical interface or CAD geometry changed in this update.

Source now hides 76 dense resistor/capacitor reference texts. Generated and KiCad silkscreen clearance gates have zero errors. Seven nonblocking silk-to-edge warnings remain on SW1/J2 outline segments; pin-1 marks and available body outlines remain. Assembly references remain in schematic/BOM data.

Final results: zero copper-edge errors, 84 normalized missing connections plus two fragmented ground pours (102 raw findings), two unintended via-in-SMD-pad occurrences (R29/SW1), six overlength power escape routes and one starved thermal at W_USB_G. No passed mainboard Build or manufacturing release exists. The router rerouted 50 named networks and retained USB_ILIM_MID.

The runtime now honors explicit 0.15 mm signal clearances and silkscreen visibility. It still rejects the same-net U1 SYS manual bridge at compile time; that trial was removed. SYS local escape remains absent from the emitted DSN class, and six other power nets remain narrow beyond the declared 2 mm local escape limit. These failures are recorded with concrete reproduction and acceptance checks in the dated routing review.

Current top, bottom, schematic and both inner copper layers were visually inspected. The interactive inner-layer renderer still fails, but KiCad CLI PDF export provided a usable review. In1 GND is interrupted by routed channels; geometry review is not a connectivity pass. Physical harness polarity, populated assembly/cable clearance, exposed-pad assembly, decoupling and button-motion checks remain open. The CAD board remains a mechanical reference, not a released populated PCB.

Do not fabricate this candidate. Continue local fanout/trunk support repair, connectivity and ground repair, unintended via-in-pad removal and SW1/J2 silk-edge cleanup before a fresh check.
