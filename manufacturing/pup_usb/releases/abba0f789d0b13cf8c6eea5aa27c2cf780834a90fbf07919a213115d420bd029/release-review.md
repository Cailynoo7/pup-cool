<!-- replicator:review
design: pup_usb
candidate: bf7ac187bbf1badbb5c08488a5e2bdbc8628597f0b535a281f43e73f9d4a9d1f
build: 4
candidateManifestSha256: c9df6af042bdf4c600ccad48c300c7ad2adc519728ce0b83fbfd394876d35836
reviewedAt: 2026-09-23T07:56:59.208Z
reviewer: subagent:pcb-release-review (fallback)
-->

# PCB Release Review

Summary: Frozen `pup_usb` build 4 has one fabrication-data issue. The routed-board report shows no unconnected items or electrical DRC errors, but the connector locating holes are represented redundantly as drilled holes and undersized milling contours.

**P1: J1 locating holes also appear as unsupported Edge.Cuts contours.** `pcb.measure` confirms two Ø0.6 mm NPTH holes at board-frame positions (97.1001, 101.5944) and (102.8999, 101.5944) mm. The frozen `kicad/pup_usb.kicad_pcb`, lines 1102–1122, also contains Edge.Cuts circles at those positions. `reports/freerouting-diagnostics.json`, lines 118–168, flags these contours as below the stated 1.0 mm non-copper milling minimum. The drilled openings are present, so this is not a missing-hole defect; the redundant milling representation creates conflicting fabrication instructions and a CAM clarification/rejection risk.

**Deferred: Daughterboard support and installed clearance.** `product/constraints.json`, under `electrical.pcb_architecture`, leaves daughterboard clearance, support, strain relief, and extraction unverified and requires housing support to carry USB insertion force. An integrated mechanical assembly assessment incorporating this candidate, its support saddle, and the wire pair would answer whether those requirements are met. This is not a demonstrated PCB defect.
