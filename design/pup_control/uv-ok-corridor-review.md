# UV_OK corridor investigation — 2026-09-23

Status: investigation completed; connection NOT repaired; board NOT releasable.

## Source binding

- layout.ts SHA256: 3347cd93a5dc0942107d507c25918b18222a1a849af37a52c1164623a684eba5
- pcb.config.json SHA256: 134ec3ef37644d70cf3b16653fa5ad100d2990b3245fa4e091090c6ab3d7aa6d
- Build72 design.json SHA256: 93d6cf5c6e97b6484acef9cc21f5b4e6e74c0f54f279200ad03ddb1fbf3dc67f
- No authored placement, circuit, footprint, rule, or CAD changes in this investigation. C3 and R5/R43 were not moved. U1 diagnosis remains separate.

## Endpoint and corridor findings

Coordinates below are board-space millimetres, not mirrored bottom-view pixels.

UV_OK connects U5 pin2 (8.574398,-3.050040), top, to U6 pin1 (11.869574,0.737222), top. U6 pin1-to-pin2 pitch ~0.649986 mm supports a 0.30 mm trace at the pin center with ~0.32498 mm adjacent-pad clearance; this is not the U1 fine-pitch center-entry problem.

The matching original-layout pre-autoroute board at `.work/pcb/pup_control/routing/2026-09-23T12-56-44-912Z/pup_control.pre-autoroute.kicad_pcb` contains locked MCU_RUN_ALLOW top copper around the U6 pin1 exit:

- vertical centerline x=11.292899, y=0.0355 to1.3872, width0.30;
- upper turn via (11.6312,1.7255) to(11.8696,1.7255), then U6 pin6;
- lower diagonal to R9 pin1 at(12.0244,-0.696).

The pin1 center is only0.576675mm from the left vertical centerline. With two0.30mm traces the remaining edge clearance there is0.276675mm, leaving only0.026675mm lateral margin before violating0.25mm. The adjacent U6 pin2 blocks the right side. The upper and lower MCU_RUN_ALLOW turns further restrict escape. A0.60mm via centered at pin1 would have only0.126675mm clearance to that vertical track and ~0.17498mm to pin2, both below0.25mm; no via was authored.

U5's direct exits encounter C30 to the right, C3 above, BAT_MON copper to the left, and its own GND pin below. A conservative local diagnostic found a potential two-face via site around(7.8,-5.8). The nearest included copper was U5 pin1 at0.5924mm from site center, leaving~0.2924mm with0.30mm via radius; bottom CLK copper leaves~0.3131mm. This is only a candidate, not a DRC-validated via or a complete connection.

## Diagnostic method and limits

A read-only scratch geometry calculation used current compiled pads and KiCad tracks/vias, with0.30mm trace width,0.25mm clearance and0.60mm via diameter. Final local grid step0.025mm; region x=5..15,y=-6..3. Pads were conservatively enclosed by axis-aligned rectangles, including polygon pads; a half-cell-diagonal margin was added. The calculation omitted zone refill, routing heuristics, and mechanical drill/keepout acceptance, so it is a candidate screen, NOT routing/DRC authority or proof of global impossibility. No scratch path or copper was imported into source.

On final copper, the sampled U6 reachable region stayed near x=11.875..11.925,y=0.225..1.15, with no reachable via site. The U5 and U6 sampled two-layer regions did not intersect. A diagnostic-only exclusion of MCU_RUN_ALLOW expanded the U6 region, but remaining SYS copper, R9 and other pads still obstructed a complete sampled route. A possible U6-side via candidate near(11.1,0.15) in that hypothetical case is NOT usable against the actual MCU_RUN_ALLOW copper and was not placed. These negative grid results do not prove that every continuous path is impossible.

## Actual supported reroute and result

`pcb.run(check, reroute_nets=[UV_OK, MCU_RUN_ALLOW])` run4ee93e2a-1293-4986-a8e8-b5b5a8b82d00 ran fresh against the unchanged current source. UV_OK and MCU_RUN_ALLOW were resolved as requested; BAT_MON was also invalidated automatically because the preceding cached geometry came from the reverted C3 experiment. Other reported cached nets were reused.

The new pre-autoroute board in routing/2026-09-23T13-17-50-474Z had0 MCU_RUN_ALLOW segments and0 UV_OK segments. The final board has5 MCU_RUN_ALLOW segments and0 UV_OK segments: old copper was genuinely removed, but routing recreated the obstructing pattern. UV_OK remains disconnected, and MCU_RUN_ALLOW still has a disconnected MCU endpoint. Repeating the same reroute is not an evidenced repair.

Fresh DRC:106 unconnected items,4 copper-edge errors,1 USB_LIMITED track-width error (0.1848mm versus0.2000mm board minimum). Post-route silkscreen cleanup also remains blocked. DRC SHA256 d0b0b76c855e9bbe109b826ed822eb3199af8874b7927e1b555cc98795e55e4c. Final top/bottom and schematic previews were inspected, without claiming fabrication acceptance.

Earlier cached103-item verdicts are historical, not this fresh result. Current report files were freshly regenerated; do not use the earlier stale mixed-source artifacts for new conclusions. No Build/release or manufacturing output was published.

## Remaining work

A useful next local change must open U6 pin1's corridor while preserving the MCU_RUN_ALLOW connection, and must be checked against SYS/R9 copper/pads and the opposite-side via area. A full feasible path needs to be established before selecting component moves; neither another C3-only shift nor a guessed via is justified. Rules, fixed interfaces and Build72 remain frozen.
