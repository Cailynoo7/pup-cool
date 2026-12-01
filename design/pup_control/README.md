# Pup main controller — local power/control repack, not qualified

## RUN_Q shutdown-margin improvement — 2026-11-26

Latest implementation: runq-shutdown-improvement-2026-11-26.json and readable companion. R8 changes100k to existing0402C25744/10k at the sameposition with identicalpads. Conditional10.5uA leakage budget falls1.0711V to0.1071V including1%tolerance and100ppm/°C thermal screen; nominalrun current increases252uA. U2ENunspecifiedleakage andpartialpower waveforms still require verification. All976priortracks/vias, recentcharger/boostground improvements, truepinattributes, 15interfaces, boardoutline andCAD/firmware retained. Newcheck960f6e4d-4913-45a7-9b62-b4013e31b554:0finalopens/0geometricDRCerrors/16warnings;same8pinmodelconflicts and17intermediatereportitems block qualification. NoSTEP/release. The prior100k startupreview below is historical forR8; its otherintegration andwaveformgaps remain open.


## Protection and startup sequencing evidence — 2026-11-26

Latest review: protection-startup-review-2026-11-26.json and its readable companion. Static USB/UV/fault asynchronous-clear and no-new-clock/no-restart topology is supported within valid logic supply conditions. Startup/off-state margin is not qualified: legacy host firmware still implements three speeds/PWM, RUN_Q100k off-level leakage budget is open, no on-board BOOST_OUT ready/off measurement feeds the adapter, physical CLK/clear guards and actual fan startup/fault/charge-ramp waveforms remain unverified. Existing16core+8adaptertests pass the old behavior, not the single-speed acceptance. No circuit/value/pin/placement/copper or firmware edits. All976tracks/vias, recent charger/boost ground improvements, fixed interfaces/outline/exterior retained; current source-bound check still has0finalopens/0geometricDRC errors but8pin conflicts and17intermediate-report items. No STEP or release. Ground improvement sections below remain implementation evidence; earlier reviews are historical.


## Additive charger/bypass ground-return improvement — 2026-11-26

Current source-bound details are in charge-ground-improvement-2026-11-26.json and its readable companion. Added one off-paste C21/EP-ground via (nearest C21 via1.705→0.943mm) and a0.50mm-wide8.840mm In2 power-ground bridge from the C20 ground piece's existing via to the U1 EP/C21 ground piece's existing via. All971priortracks/vias,including the boost bridge/C24 parallel via, are retained. C19 keeps its existing shared-inner-plane return; no safe closer EP via was found by the constrained screen. All pin attributes,netlist,poses,15interfaces,outline/exterior and manufacturing files retained. Final0opens/0geometricDRC errors; existing8pin-model conflicts and17-item routing-report contradiction still block qualification. Thermal/Kelvin/HF/startup performance not qualified. No STEP or release. Older reviews are historical.


## Additive boost-ground return improvement — 2026-11-26

Current implementation, exact new copper, candidate screening, six-layer views and preservation audit are in boost-ground-improvement-2026-11-26.json and its readable companion. Added a0.50mm-wide4.518mm In2 GND bridge between the existing U2/C22-ground vias and one0.35/0.20mm parallel C24 GND via. All prior967 tracks/vias, true pin types, nets, component poses,15interfaces, outline/exterior and existing manufacturing files retained. Final physical opens/fragmentation/geometric DRC errors remain0; existing8pin-model conflicts and17-item intermediate routing contradiction still block overall qualification. These additions do not move the capacitors or prove high-frequency/startup/thermal performance. No STEP or release. Older source-bound reviews remain historical.


## Full-speed power and ground-return evidence review — 2026-11-26

The conditional current/voltage/capacitance/thermal budget, exact return endpoints and repair order are in fullspeed-power-return-review-2026-11-26.json and its readable companion. Worst reviewed steady allocation is355mA battery current versus600mA continuous rating, with U11 DC limit418–527mA; startup is not verified. U2/C22/C24 local high-frequency return and U1 bypass/EP return remain unqualified despite zero final opens/zero geometric DRC errors. All editable design sources, true pin attributes,967 tracks/vias,15 fixed interfaces, outline/exterior and existing manufacturing files are retained. Source pours are unchanged; generated fill refreshed with small polygon-record differences. Overall check remains blocked by existing pin and intermediate-router interpretation issues. No STEP or release.


## Pin electrical evidence review — 2026-11-26

The eight exact endpoints, datasheet evidence, rejected source-removal trial, current check and full copper-preservation audit are in pin-electrical-review-2026-11-26.json and its readable companion. Non-digital-push-pull attributes are explicit while true bidirectional/passive/external battery source roles remain intact. All 967 routed copper records, terminal nets, placements, outline and 15 interfaces are unchanged. Final filled-board open connections and geometric DRC errors are zero, but the same eight part-pin checker conflicts and contradictory intermediate routing report still block qualification. No STEP or fabrication release. Earlier reviews remain historical.


## Ground and power connectivity — 2026-11-26

Current source-bound results and polygon-level ground diagnosis are in ground-power-convergence-2026-11-26.json and its readable companion. All three actual open connections are closed; final filled-board connectivity, fragmentation and geometric DRC errors are zero. Overall check remains blocked by eight existing part-pin conflicts and the contradictory intermediate routing report; no fabrication qualification. R5 and R26 are locally repositioned, all fixed interfaces/outline/exterior and verified protected copper retained. No STEP, release or commit. All earlier numeric reviews below are historical.

## USB input and remaining-connection repair — 2026-11-26

The current source-bound check, exact endpoints, preserved fixed copper, rejected trials and unresolved ground/power gates are recorded in input-and-remaining-connections-2026-11-26.json and its readable companion. Five original open connections are restored and the RAW input pour fracture is eliminated. The board remains unqualified while the final connectivity and eight existing part-pin ERC gates remain open. All older review counts below are historical. Component positions, exterior, outline, interfaces, identities, pin attributes and global process/routing rules remain unchanged. No STEP, release or commit.

## SYS/BAT continuity repair — 2026-11-25

Current retained C32/reference-block repack, source-fixed SYS/BAT/control/temperature branches, exact remaining endpoints and validation are recorded in sys-bat-continuity-2026-11-25.json and its readable companion. SYS and BAT continuity are restored in the checked candidate, with protected C21/C34, control and temperature branches intact. Exterior, notched outline,15fixedinterfaces, electrical topology, exact components and all manufacturing/routing floors remain unchanged. Other connection/ERC/input-pour gates remain open; this is not a fabrication-qualified board. No STEP or fabrication release. Earlier reviews are historical.

## Coordinated power-area repair — 2026-11-25

Current power-area trials, reverted placement regressions, source-fixed verified SYS branches, exact final endpoints and preservation checks are recorded in power-area-repack-2026-11-25.json and its readable companion. Components/outline/interfaces/BOM/topology/rules/exterior remain unchanged in the retained candidate; no STEP or fabrication release. The candidate remains unqualified while connectivity/pour/ERC gates fail. Earlier counts are historical.

## SYS/BAT endpoint repair — 2026-11-25

The source-bound local power repairs, preserved control/temperature copper, exact remaining endpoints and validation are recorded in sys-bat-endpoints-2026-11-25.json and its readable companion. Fixed exterior, outline, interfaces, exact components and electrical topology are preserved; no STEP or fabrication release. Earlier reviews are historical.

## Protection/control and power convergence — 2026-11-25

Current source-bound results, endpoint inventory, copper reuse, rejected trials, ERC pin-direction evidence and fixed-interface checks are recorded in protection-control-repack-2026-11-25.json and its readable companion. This is a routing candidate, not fabrication approval. Earlier numeric results are historical. Exterior, notched outline, fixed interfaces and exact BOM are preserved; no STEP or fabrication release.

## Latest regression recovery — 2026-11-11

Current exact routing results, protected CE/TEMP_SENSE/C6 branch checks, actual reusable copper comparison, trial decisions and remaining endpoints are recorded in regression-recovery-2026-11-11.json and its readable companion. Earlier counts are historical. Fixed outline/interfaces, exterior CAD, BOM identities/netlist/pin attributes and routing rules remain unchanged. No STEP or fabrication release.

## Latest protection and power repair — 2026-11-11

Current source-bound results, actual copper preservation, remaining endpoints, and trial decisions are recorded in protection-power-review-2026-11-11.json and its readable companion. Restore CE/TEMP_SENSE first, then coordinate SYS/BAT block layout. The fixed outline,15 interfaces, exact BOM, netlist, pin attributes and routing rules remain unchanged. No exterior CAD change,STEP or fabrication release. Earlier numeric results are historical.

## Latest expanded U1 block — 2026-11-10

Current exact results,source hashes,remaining endpoints and actual copper-preservation evidence are in u1-expanded-review-2026-11-10.json and its readable companion. Earlier numeric results are historical. U1/R43/C21are coordinated within the existing envelope; exact netlist,BOM,15fixedinterfaces,notchedoutline andallroutingrulesremainunchanged. The board is not production-qualified while latest checks are blocked. No CADchange,STEP orfabricationrelease.

## Latest block routing — 2026-11-10

Current source-bound endpoints,trial dispositions,exact latest DRC/ERC counts and actual copper-preservation evidence are in block-routing-review-2026-11-10.json and its readable companion. The board remains unqualified for production. Earlier numeric sections below are historical.

RetainC23south0.70mm,C6rotation180andC31rotation0. U1/R43/C19/C21trialsreverted; no addedparts,manualcopper,explicitvia placeholders orroutingrulechanges. Fixedinterfaces,outline,exteriorCADandexactBOMremainunchanged. Per-netreuseisverifiedfromrealroutedcopper;manualpcbPathtracksarenotsupportedbycurrentruntime,andexplicitvia previewmarkersdidnotbecomeactualboardvias. NoSTEP orreleasegenerated.

## Latest local repack — 2026-11-09

Current endpoint inventory,source hashes,trial dispositions and final DRC/ERC results are in local-repack-2026-11-09.json and its readable companion. Earlier numeric sections are historical.

Retained local repack: R4onU1sameface forITERM; R3/R13open that control-pin region; C4/C15open topGNDspace; shortU2-to-C24BOOST_OUTarea. LaterC19/R10/ground-via/U2input/C1/C27/R14/R13north/C23south trials regressed or didnotconverge and were reverted. The retained first checked source was restored and revalidated. All exact components,net bindings,15fixedinterfaces,36x16x1.6mmnotchedoutline,6layers,global/individualnetrules and exceptionlists remain unchanged. No CADchange,STEP orfabricationrelease.

Latestcheck: 33normalizedconnection/copperrecords,34rawfindings,1explicitfragmentation,0otherDRCerrors; independentERC 2errors. This is not a passedproductionversion.


## Latest connectivity continuation — 2026-11-08

Current measurements, exact endpoints, source hashes and final route/DRC/ERC results are in connectivity-continuation-2026-11-08.json and its readable companion. All numeric results in the earlier sections below are historical.

Kept the notched36×16×1.6mm outline,15 fixed interface poses,exact BOM identities and quantities,108 components/lands,48 nets and every explicit electrical binding. C14/R42/U10 internal placement changed and L1 rotated in place to open opposite-face USB via escape. Removed two obsolete declared ground-via sites that the routed board had assigned to control nets, and added one diagnosed R4 bridge plus four polygon-localized ground bridges. Local power fanouts no longer assume long fragmented areas connect separate capacitor lands. Ten dense low-voltage networks use0.15mm clearance; global fabrication floors and power widths/current-capacity requirements are preserved. Exact end-guide bounds and actual source-to-via net mapping must be checked on the final build.

No STEP, CAD change or fabrication release. Full-height assembly, wiring and powered protection tests remain pending. This board is not qualified.


## Latest pin, footprint and routing review — 2026-11-08

Explicit electrical pin attributes added to20 active/interface parts; physical package pin maps reviewed.46 supplier-footprint disagreements removed using the same exact supplier parts.21 internal poses adjusted, including local C6/C14 ground orientation. The15 fixed interface poses,277 trace binding pairs,108 components/lands,48 nets, notched36×16×1.6mm outline and six-layer manufacturing rules are unchanged. All other design sources are hash-identical.

Latest check ae3a713e-58c6-4396-bd2f-7cb6ce024a9a remains BLOCKED: 35 normalized missing connections,2 fragmented copper area(s),37 raw connectivity findings, and0 other DRC errors. Independent ERC reports2 errors and1032 warnings. This is not ERC-clean or fabrication-ready. The dated pin-footprint review is the current endpoint, source-hash and validation authority; all older counts and source hashes below are historical.

Removed5 auxiliary areas prone to fragmentation; retained critical local power copper. Diagnosed ground islands had no safely screened via candidates, so no arbitrary GND vias were added. Actual-height assembly, harness insertion, power/thermal performance and firmware protection tests remain pending. No CAD changes, STEP export or fabrication release.


36×16×1.6 mm notched control board; six-layer engineering candidate, not released. Top normal=dog+X; boardX=dogZ+7.5; boardY=dogY−18. Exterior and board outline are unchanged.

## Full-speed single-mode circuit — 2026-11-08

RemovedQ1/R11/R12 andFAN_PWM/MCU_PWM/Q1_B. Retain exactMCU for button,FG,ADC and power/fault sequencing, plus independent hardware inhibits and latch. FixedW_FAN_4 land remains unconnected; fan blue lead is independently insulated. Physical interfaces/outline/retained poses unchanged. Preview 144a4416-f3bf-42ef-9e4a-046cf767a187 passed with108 footprints and48 nets,0 blocking errors. Pin-electrical-type, footprint-agreement and documentation warnings remain; no ERC, new route, release orSTEP. The older47-missing checks below describe the previous circuit and are not current validation. See the dated single-speed circuit review for exact disposition and remaining protection tests.

## Earlier connectivity endpoint inventory — 2026-11-08

The current47 missing connections and2 separately normalized copper-zone fragments have been catalogued, with exact pad/track/zone endpoints, layers, board-frame coordinates, raw-report indices, physical track UUIDs, source-net terminal lists and six ordered repair groups. See connectivity-repair-order-2026-11-08.md and its structured companion. The remaining GND finding is localized to the bottom filled region containing R14.2; its polygon bounds were checked against routed copper, rather than using the global zone anchor. This was a documentation/read-only review: source and routing are unchanged, the board remains blocked at the existing check, and no STEP or fabrication release was generated.

## Current CE/BAT and ground repair — 2026-11-07

Latest check7f08efb5-4d25-4198-ad59-905e07f1bc34 completed normally but remains BLOCKED:47 normalized missing connections,2 normalized fragmented copper zones (SYS at U4 and BQ_ILIM at U1/R43),0 via-in-SMD-pad and0 other DRC errors;11 nonblocking DRC warnings remain. The missing count was55 at this query start. Raw KiCad unconnected findings49 and router34 unrouted items use different accounting. This is not an accepted board or fabrication release.

C19 was reversed and the U1 BAT neck routed west, removing CE from that local copper area. U1 BAT is now one piece,98.1% filled, with no crossing net. CE and TS have no raw missing findings. This does not establish whole-board power continuity: BAT still has2 raw missing findings, GND1, and BOOST_OUT1. RUN_2V8 severs the U4 SYS area; USB_LIMITED severs BQ_ILIM. The U12 USB area is also locally split by control routes and constrained by the original R20 land. Ground at the remaining narrow return region is unresolved.

Retained8 internal pose changes: C19, R3, U12, C24, C30, R42, R10 and R29. All15 fixed interfaces,111 component identities, electrical endpoint pairs and main.tsx bytes are unchanged from query start. The notched36×16×1.6mm board, six copper layers, exterior and shell guides are unchanged. C9 and R20 retain their query-start poses; later trial moves were reverted. Source now has19 local copper areas and28 declared GND stitching vias. Measured actual vias:74×0.35/0.20mm,3×0.50/0.30mm and18×0.60/0.30mm. Seven low-current bias/reference/control nets use0.25mm nominal/minimum width while retaining0.25mm clearance. Existing power widths and0.20mm track,0.15mm clearance,0.30mm copper-edge process floors remain unchanged. No exceptions or via-in-pad allowances were added.

Measured off-paste ground returns at C14/R42 and R29 plus corrected C23/C24/U4/U9/U12/C16/harness returns remove the current via-in-pad and other DRC blockers. Close-to-paste annuli and small power vias still require process, current and thermal review. C10 decoupling placement remains unverified. All111 compiled rotated courtyard/body envelopes, extruded0.4mm off each board face, have zero exact intersection with the existing restored-shell end guides. This conservative screen does not verify full component heights, harness insertion or powered assembly.

All six copper layers, both outer composites and the schematic were visually inspected for the final check. In1/In4 retain broad ground with routing channels; In2/In3 are sparse. Twelve complete checks failed to produce stable full connectivity: later routing repeatedly clipped other local copper. The transient39-missing candidate was not reproducible; final source restores that candidate's geometry plus the measured R29 ground bridge, and the delivered current count is47. An explicit non-ground signal via trial was rejected by the supported source interface and removed. Individual signal via waypoints cannot be locked with the supported source controls; no ground reclassification or output-file edits were used to bypass this limit. Supplier/official document fetch failures left compact-package alternatives unverified, so no part or footprint was substituted.

No CAD geometry changed, no latest STEP was exported, and no PCB fabrication package was generated. The dated CE/ground review records current hashes, all checks, retained changes, remaining nets and limitations. Earlier sections below are historical and superseded by this section.

## Earlier functional-block review — 2026-11-07

Repacked96 movable components across both faces. All15 fixed SW1/J2/wire/test-point placements are identical to the query-start source. The notched36×16mm outline,1.6mm thickness, six copper layers, component identities and explicit electrical endpoint pairs are preserved. No CAD geometry, guide, exterior or STEP export changed.

The USB/protection/charger/boost path occupies the left and centre; control, thermal monitoring and MCU functions occupy the remaining area. U2/L1/C22/U11 and C23/C24/R6 were arranged to keep their input, switching and output copper continuous. R34 ultimately remains on TOP beside U15; C10/R33 moved to clear that placement. All111 current compiled rotated courtyard/body bounds extruded0.4mm off the board faces have zero exact intersection with the existing restored-shell guide solids. This closes the earlier diagnostic guide flags, not full actual-height populated assembly or harness fit.

Source has12 local copper areas and24 declared GND return vias. The automatic-via engineering trial is0.35/0.20mm; actual board has61 of those,3×0.5/0.3mm and20×0.6/0.3mm. GND per-net clearance and pour margins are0.20mm. The0.20mm track-width floor,0.15mm copper-clearance floor and0.30mm copper-edge rule are unchanged. No gate exceptions or via-in-pad allowances were added. Small vias improve fine-pitch escape, but add fabrication cost and require electrical/thermal review on power nets. Official process evidence is recorded in the manufacturing-geometry review.

Latest check 223a6f02-5fb7-4bf7-a4aa-42ff60721902 completed but FAILED:55 normalized missing connections plus2 fragmented copper zones (58 raw findings),0 via-in-SMD-pad,0 other DRC errors and12 nonblocking DRC warnings. The two fragmented zones are bottom GND and U1 BAT; they are not both ground zones. The router reports24 incomplete networks and55 unrouted items, a separate accounting basis. Missing connections decreased from74 at query start, but this board is not accepted or ready to fabricate.

SW, BOOST_IN and BOOST_OUT have no raw missing-connection findings. Their local copper is respectively99%,98% and100% filled in one piece. CE still cuts the U1 BAT copper into two pieces. SYS, USB_LIMITED, BAT, AON_2V8 and temperature/control connections remain incomplete. Ground rescue still identifies narrow regions near C9, C14 and R29. W_USB_G thermal starvation and unintended C31/Q2 vias were removed, but two USB-ground return vias retain nonblocking hole-gap warnings (~0.202mm against the board's0.2495mm warning threshold); supplier0.20mm minimum evidence is not board-rule acceptance.

All six copper layers, both outer composite views and the schematic were visually reviewed for this check. In1/In4 carry broad GND with routed channels; In2/In3 remain sparse. Four source-changing routing iterations still fail connectivity. Further work must change the specific pin escapes, CE/BAT crossing and return geometry rather than repeat an unchanged route. C10 was moved away from U12 to make room and its100nF decoupling placement must be reviewed before acceptance. Actual component heights, complete populated/harness fit, small power-via current capacity and final process cost remain unverified.

No fabrication package or latest CAD STEP was generated. The full current measurements and preserved-interface comparison are in the dated block re-layout review; earlier observations below are historical and superseded where they conflict with this section.

## Earlier power/retention review — 2026-11-07

Exterior, notched36×16mm outline,1.6mm thickness and all fixed SW1/J2/wire/test-point poses are preserved. Explicit electrical trace endpoint pairs are unchanged. Six copper layers are an engineering default trial, superseding the prior four-layer candidate; no accepted Build or fabrication release exists.

Source now has12 local supply/fanout copper areas and12 source-owned GND bridges. Parallel charger SYS/BAT pins and the boost input/switch/output region have local copper connections; overlapping same-net BOOST_IN areas were combined to remove zone-priority errors. Ordinary control nets use0.25mm widths. Auto vias are0.5/0.3mm, explicit GND bridges0.6/0.3mm. The0.20mm process floor,0.15mm clearance and0.30mm copper-edge rule remain unchanged. Seven principal power nets have0.50mm existing track segments; this does not prove end-to-end connectivity or current capacity. BAT_MON/RUN_2V8/TEMP_2V8 existing tracks remain0.30mm.

Small U7/U10 placement errors and boost feedback/enable/limiter placement were repaired. R35/R36/R33/R38/R13/R39/C1/C11/C28 moved clear of selected end-guide risks. C1/C11 rotate next to the MCU; the MCU ultimately retains its original pose. Fresh preview passes placement gates. Eight diagnostic0.4mm-high body envelopes have zero intersection with the existing guide solids. Complete populated fit is still blocked: diagnostic envelopes for existing R29/C13/C14/C24/C31 intersect end guides; U14/Q2 also have conservative bbox flags requiring actual body review. The CAD board remains a mechanical reference.

The actual shell guides engage boardX end bands[-18,-16.5] and[16.5,18], boardY[-7.5,3.5], with0.15mm face clearance to a1.6mm bare board. Do not infer a populated fit from the older generic long-edge reservation. No guide or exterior geometry was edited.

Final check56a83085-0e04-46c7-95b5-03a12db108c4 completed but failed:74 normalized missing connections,3 fragmented ground pours,1 undeclared via-in-pad at C31,0 other DRC errors. In4 GND was added beside the existing top/In1/bottom pours; it did not reduce those connectivity counts, and automatic ground rescue created the C31 via. All six copper layers and the schematic were visually reviewed. Dense local pin escapes, cross-net tracks clipping supply copper, and fragmented return paths remain unresolved; repeated routing alone is not a repair.

Next engineering work is a functional re-layout of the end regions and power/control blocks around the actual guide bands, followed by fresh connectivity, return-path and populated-clearance checks. No mainboard fabrication package and no new CAD STEP were exported. The restored80mm reference-cup static review is recorded separately; hooks/feet touch but straight forearms retain approximately0.7145mm inner-rim clearance. Static contact is not a friction/vibration acceptance.

## Verified interface repairs

J2 is the supplier-verified JST S2B-PH-SM4-TB(LF)(SN), bottom (12,2.96) mm, 180 degrees, mating toward rear +Y. Pin1 BAT, pin2 GND; mechanical anchors unconnected. Minimum copper-edge distance is 0.31494 mm against the unchanged 0.30 mm rule.

The user authorized local switch/pushrod adjustment on 2026-09-24. SW1 now reads placement.SW1 at top (3,4.3) mm, 180 degrees. Its original Panasonic EVQP7A01P land pattern is retained. Edge clearance is 0.35000 mm. U13 and U7 moved inward 0.20 mm to preserve placement clearance. The CAD switch face moved to dog-local Y24.4 mm and the pushrod tip to Y24.55 mm, preserving 0.15 mm resting pretravel. All 105 static assembly pairs have zero interference. Exterior and mechanical board envelope remain unchanged. Full pressed travel, possible overtravel and tolerance/return behavior require a prototype.

## Prior regression — 2026-10-02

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
