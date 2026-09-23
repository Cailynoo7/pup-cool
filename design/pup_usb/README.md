# Pup USB daughterboard — routed export, integration pending

Current exported build: 3; release `08fc1e894a0b8ba885290a96f80ec2fec14afaf8380ab7e5d9bacd13c87e4086`.

12 × 13 × 1.0 mm, 2-layer FR4, 1 oz. Exact C165948 USB receptacle, C1855726 dual CC ESD, C48260 VBUS ESD and two C23186 5.1k resistors. Two soldered wire lands feed RAW_VBUS/GND. D+/D-/SBU deliberately unused. TOP carries all five purchased parts; connector mouth faces negative board Y.

## Validation and limitations

Build3 KiCad check passed. Routed-board readback confirms W_USB_P pad1 is RAW_VBUS and W_USB_G pad1 is GND; both drill1.0/pad2.0mm. The preceding build1 release has unassigned wire lands and must not be ordered. Build3 has Gerbers, separate PTH/NPTH drills, JLC BOM/CPL, STEP and GLB in its immutable manufacturing release.

Latest independent review found no demonstrated P0; unresolved P1s: wire lands are7mm apart rather than the hardware document's default2.54mm; router used0.15mm clearance onCC1/CC2/RAW_VBUS without explicit source exception to0.25mm class clearance. The two individually soldered wires can use these lands, but the discrepancy is not declared resolved. Do not describe this as a complete system or unconditional order approval.

The supplier footprint also emits0.6mm locator holes as bothNPTH and Edge.Cuts circles. First review flagged below-profile milling semantics; latest review did not repeat this, but no footprint correction has been applied. The exact same-part KiCad alternative was attempted and rejected by the supplier-binding gate. Leave generated files untouched; repair supported footprint conversion before calling this concern closed.

## Mechanical integration

Build72 has no imported PCB release. This new12×13mm board and its soldered wire exits were not in that model. Preserve existingJ1 installed pose when integrating; verify support under insertion load, strain relief, mainboard clearance and extraction. No CAD was changed in this PCB query.

## Making and assembly

Not ordered. Wire+ andG markers are present. Independent insulated wires are soldered after reflow; support must not rely on wires or solder joints. Do not order the earlier build1 release. Resolve the above fabrication-policy and footprint issues and check installed fit before physical manufacture.
