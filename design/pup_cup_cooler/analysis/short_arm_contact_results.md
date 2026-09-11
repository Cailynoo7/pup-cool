# Short lower-arm contact study — B77 baseline

Status: calculated candidates only; no Workbench edit, new CAD build, or STEP export. Existing B77 remains unchanged. Geometry trials run in the sandbox using the current editable source. These are not independently reviewed CAD deliveries or physical stability tests.

## Request and definition
Both lower arms shortened 15%, then rigid whole-dog negative-X rotation while both feet remain on the mug wall and both hooks engage the rim. Default interpretation: shorten the straight hook-side centerline from 11 to 9.35 mm, preserving its wrist endpoint, upper arm, hook bend, cross-sectional radius, mirror symmetry, and all other anatomy. Shortening changes bend onset by 1.65 mm along the straight path, not global XYZ scaling.

Reference mug: inner radius 40, outer radius 43.5, center Y=-40, rim Z=0. B77 pose: X rotation 25 degrees, position (0,1.3366960414304963,3) mm. Feet remain original capsules R7.5; forward end-center in dog coordinates (±13.5,-6.5,-32.5).

## Method
For each tested X angle a, solve Y translation from sphere-cylinder foot tangency. Solve Z translation from a selected tip depth h:

- Y = -40 + sqrt((43.5+7.5)^2 - 13.5^2) - (-6.5 cos(a) + 32.5 sin(a)).
- Z = r_hook - h - (tip_y sin(a) + tip_z cos(a)).
- Minimize distance of the shortened hook centerline to the solid annular rim/wall in 20 path intervals. Subtract tube radius; solve the residual equal to zero using Brent's method.
- Verify full B-rep against actual reference mug: entire dog, each forelimb, each foot separately. Full shortened shell is valid and one solid before assembly.

The angle is not uniquely fixed by contact alone: varying the allowed hook-tip depth gives a family of contact configurations. A numerical root is not evidence of static equilibrium, frictional retention, or anti-slip performance.

## Results
| Case | Absolute X angle | Delta from 25° | Tip below rim | Position Y,Z (mm) | Full-body shared volume with cup |
|---|---:|---:|---:|---|---:|
| Preserve original depth | 27.094376831943116° | +2.094376831943116° | 5.5 mm | 0.1650927846846173, 2.70140729937381 | 0.358943485409335 mm³ — reject as-is |
| Diagnostic negative rotation | 23° | −2° | 1.7029771471358552 mm | 2.465308803804467, 5.922808130170426 | 1.2073404150477912e−10 mm³ — numerical noise |
| Intermediate depth | 25.16662598872778° | +0.16662598872778° | 3.5 mm | 1.2430803219486402, 4.43211856330401 | 2.474687282080513e−11 mm³ — numerical noise |

For original-depth case each forelimb had zero shared volume and distance 0; feet distances about 7.2e−10 and 8.4e−11 mm, zero shared volume. The full-body collision therefore belongs to another portion of the anatomy/fairings, not a claw/foot contact; its exact location has not been localized.
For the −2° diagnostic each forelimb distance is about 2e−14 mm and each foot about 2e−11 mm. Each forelimb overlap about 6e−11 mm³ is numerical noise. The −2° angle is a diagnostic example, NOT an optimized stability angle.

## Decision still needed
User asks for inverse X rotation. Retaining the previous 5.5 mm depth does not produce that direction under this straight-segment-shortening interpretation. Do not silently choose a weaker/shallow engagement configuration and call it more stable. Options: prioritize inverse rotation and accept shallower tip engagement; permit positive rotation while preserving depth and addressing body clearance; or permit hook-profile redesign while keeping negative rotation. Actual installed masses, friction, pad behavior, vibration and full cup-range fit remain unverified.

No user-owned requirement has been relaxed. No existing dog contour was changed in a committed model. The geometry-dependent solver is saved alongside this report and checks the baseline source digest.
