<!-- replicator:review
design: pup_usb
candidate: 7c7d462ff25c550ade2c1a251f9ff024b1180eb9d5736a387908fc232bcc09e9
build: 3
candidateManifestSha256: 02ea58bbea8f1943f7089008dd8332f312037e43bbfebd3de56bd73a468411f5
reviewedAt: 2026-09-23T07:11:58.808Z
reviewer: subagent:pcb-release-review (fallback)
-->

# PCB Release Review

Summary: The frozen `pup_usb` build 3 has no demonstrated P0 blocker. Final KiCad DRC reports no unconnected items or electrical/clearance errors, and measured board thickness matches the declared 1.0 mm. Two implementation-to-policy discrepancies remain; enclosure integration is deferred.

**P1: Wire-land spacing contradicts the specified interconnect.** `product/bom.json:2151` and `product/constraints.json:1245` specify 2.54 mm pitch. `pcb.measure` places W_USB_P at (96.5, 95.0) mm and W_USB_G at (103.5, 95.0) mm: **7.0 mm pitch**. Their measured 1.0 mm drills and 2.0 mm pads match the other termination requirements. Individually soldered wires remain usable, but the produced interface does not match its documented spacing.

**P1: Routing clearance policy is relaxed without a source-declared exception.** `source/pcb.config.json` specifies 0.25 mm signal/power-class clearance and contains no footprint or PCB-rule exceptions. `reports/freerouting-diagnostics.json:199–242` records reductions to **0.15 mm** for CC1, CC2 and RAW_VBUS around J1, noting that the DSN rules are net-wide. This remains within the declared manufacturing floor, but the applied routing policy differs from the source-declared class policy.

**Deferred: Daughterboard support and installed clearance.** Can the populated daughterboard preserve J1’s installed position while providing housing-supported insertion-force restraint, independent wire strain relief, and a clear service-extraction path? The supplied constraints explicitly assign these questions to mechanical integration. An installed assembly model including the board, support, soldered wires and extraction sweep would answer them; they are not established PCB defects.
