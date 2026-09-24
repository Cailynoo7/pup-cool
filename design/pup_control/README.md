# Pup main controller — interface repair incomplete; do not fabricate

36×16×1.6 mm notched two-layer control board. Top normal=dog+X; boardX=dogZ+7.5; boardY=dogY−18. Build72 CAD, board outline, switch placement and manufacturing rules remain unchanged.

## Current validated repair

J2 uses the verified JST S2B-PH-SM4-TB(LF)(SN) footprint (C295747). Manufacturer SM4 side-entry drawings identify the mating face on the anchor side. The previous orientation faced into the board. It now faces +Y, toward the rear service side, at bottom-side (12,2.96) mm and 180 degrees. The component now reads placement.J2 instead of ignoring it through hardcoded coordinates. Signal pin1 remains BAT and pin2 GND; anchors3/4 remain mechanically connected only. Minimum copper-edge gap is 0.31494 mm against the unchanged 0.30 mm rule.

Final preview 9efd65b5-f709-476f-b775-37956eb84372 has zero component overlap errors and two copper-edge errors, both SW1. The J2 pair is resolved. This is a validated local repair, not a passed whole-board check.

## Blocking switch interface

The Panasonic EVQP7A01P land pattern matches the manufacturer drawing. SW1 pads2/4 remain only 0.1500 mm from the notch. Shrinking them is not justified. Moving the switch inward by 0.20 mm would yield about 0.35 mm edge clearance, but without a matching mechanical change the pretravel rises from0.15 to0.35 mm. Existing0.40 mm button travel would leave0.05 mm, less than the0.20 mm switch stroke. A user choice about the existing Build72 freeze is pending before that dependent repair. No CAD geometry was changed.

## Remaining electrical and review work

New routing check is blocked by those placement errors. Earlier routed copper is stale after J2 relocation; earlier unconnected counts are not evidence about this candidate. Ground return continuity, fine-pitch USB_LIMITED escape, via-in-pad findings and unconnected nets still need repair and fresh DRC. No mainboard Build or fabrication release is available.

Current placement top, bottom and schematic previews were inspected. Silkscreen remains crowded; full visual acceptance is not claimed. SW1 repeated contacts1/3 and2/4 match the manufacturer drawing. External battery harness polarity and populated assembly/cable clearance remain unverified. STM32 exposed-pad assembly review and previously recorded decoupling-placement concerns also remain open.

The interface review records exact supplier evidence and measured geometry. This board remains an engineering draft; do not order it or treat the CAD board placeholder as a released assembly.
