# B77 fixed-boundary surface replacement test

User intent: preserve current outer silhouette; directly reconstruct arm-root and leg-root transition faces. Do not merely change smoothing span, add circular fillets, or cut cylindrical windows.

Current delivered geometry remains B77, unchanged in this query.

## Test outcomes
- Same-domain consolidation with edge and face unification: valid, but unchanged 174 faces / 471 edges. Rejected as no improvement.
- Direct filling of existing transition face boundaries: right/left shoulder candidates about 118.43/117.46 mm² with 19 edges; right/left leg candidates about 174.94/174.78 mm² with 14 edges. C0 boundary fills built, but assembled replacement surfaces did not form a single shell; SolidFromShell received a compound. Not installed.
- G1 support constraints from adjacent faces, tighter boundary tolerance: shoulder reconstruction exceeded the 120-second sandbox call limit. No model build was committed.
- Reduced-complexity G1 leg trial: fill built; sewing at 0.001 mm returned zero free edges but TWO shells. Single-shell assertion failed. Zero free edges alone is insufficient to prove a usable replacement solid. Not installed.

No silhouette-preservation or smoothness success is claimed. No source, parameters, STEP, or design brief changed. Existing B77 remains the usable exported appearance model.

Further work requires a different local boundary partition and removal of the residual subfaces together with the large transition face; replacing only the large face is not a viable validated method. This is a modeling limitation, not missing user input. Do not repeat smoothing-span experiments or request permission for the same already-authorized operation as if that resolved the limitation.
