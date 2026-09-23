# Pup USB daughterboard — routed export, locator conversion unresolved

Current exported build: 4; release `abba0f789d0b13cf8c6eea5aa27c2cf780834a90fbf07919a213115d420bd029`.

12 × 13 × 1.0 mm, 2-layer FR4, 1 oz. Exact C165948 USB receptacle, C1855726 dual CC ESD, C48260 VBUS ESD and two C23186 5.1k resistors. Two soldered wire lands feed RAW_VBUS/GND. D+/D-/SBU deliberately unused. TOP carries all five purchased parts; connector mouth faces negative board Y.

## Validation and limitations

Build4 routed check passed. Wire lands are now at X=-1.27/+1.27,Y=5.15mm, restoring the specified2.54mm pitch, with1.0mm drill/2.0mm copper. CC1/CC2/RAW_VBUS now explicitly declare0.15mm clearance with fine-pitch connector rationale. D1,R1,D2 placement was repaired without altering topology. Routed previews and exported top/bottom Gerber and assembly previews were inspected. Separate PTH/NPTH drills are present; via drills are0.3mm.

Gerbers/drills, JLC BOM/CPL, STEP and GLB were published. This is not unconditional order approval: the independent Build4 review still reports a P1 fabrication-data problem. The two0.6mm locator holes are emitted both asNPTH drills and Edge.Cuts circles, below the declared1.0mm milling minimum. The drilled openings exist; the duplicate milling representation remains unresolved. The earlier same-part KiCad alternative was rejected by supplier connector binding; no generated files were edited to conceal this. A supported footprint conversion repair is needed before treating the manufacturing instructions as unambiguous.

The old build1 release has unassigned wire lands and must not be ordered. Build3 has obsolete wire pitch and undeclared clearance policy; use neither as the current candidate.

## Mechanical integration

Build72 has no imported PCB release. This new12×13mm board and its soldered wire exits were not in that model. Preserve existingJ1 installed pose when integrating; verify support under insertion load, strain relief, mainboard clearance and extraction. No CAD was changed in this PCB query. Integration is deferred work, not a demonstrated PCB defect or a prerequisite for authoring copper.

## Making and assembly

Not ordered. Wire+ andG markers are present. Independent insulated wires are soldered after reflow; support must not rely on wires or solder joints. Do not order the earlier build1 release. Resolve the locator-hole conversion issue and check installed fit before physical manufacture.
