# Pose-D removable fan mount shown in its installed/compressed CAD state.
# A rigid right/top L-carrier and a one-piece TPU L-liner follow the roomy
# sides of the real official STEP. Axial retention belongs to the future cover.
fan_carrier_depth=param('fan_carrier_depth',5.6)
fan_carrier_right_inner_x=param('fan_carrier_right_inner_x',10.0)
fan_carrier_top_inner_z=param('fan_carrier_top_inner_z',9.9)
fan_carrier_wall_clearance=param('fan_carrier_wall_clearance',0.3)
fan_isolator_installed_gap=param('fan_isolator_installed_gap',0.03)
fan_isolator_depth=param('fan_isolator_depth',5.0)
fan_isolator_right_z_min=param('fan_isolator_right_z_min',-10.2)
fan_isolator_top_x_min=param('fan_isolator_top_x_min',-4.5)
FAN_X_MAX=8.884712
FAN_Y_MIN=-2.3625; FAN_Y_MAX=2.6375
FAN_Z_MAX=8.771285
CAVITY_HALF=11.6
FAN_FRAME=Pos(0.0,16.5810107580242,29.645123771972028)*Rot(X=-35.0)
rail_outer=CAVITY_HALF-fan_carrier_wall_clearance
# Rigid carrier uses only the roomy right and top sides. Bottom outlet,
# central broad-face inlets, and upper-left supplier wire corner stay open.
right_mid=(fan_carrier_right_inner_x+rail_outer)/2
right=Pos(right_mid,0,0.55)*Box(rail_outer-fan_carrier_right_inner_x,fan_carrier_depth,21.5)
top_mid=(fan_carrier_top_inner_z+rail_outer)/2
top=Pos(3.075,0,top_mid)*Box(15.15,fan_carrier_depth,rail_outer-fan_carrier_top_inner_z)
carrier=(right+top).moved(FAN_FRAME)
assert carrier.is_valid and len(carrier.solids())==1
# Installed TPU liner has a small explicit fan-side CAD gap so the exported
# assembly contains no undeclared collision. Prototype free-state oversize is
# specified in product/fan-mount-design.json and tuned after the first print.
liner_x_inner=FAN_X_MAX+fan_isolator_installed_gap
liner_z_inner=FAN_Z_MAX+fan_isolator_installed_gap
right_liner=Pos((liner_x_inner+fan_carrier_right_inner_x)/2,(FAN_Y_MIN+FAN_Y_MAX)/2,(fan_isolator_right_z_min+fan_carrier_top_inner_z)/2)*Box(fan_carrier_right_inner_x-liner_x_inner,fan_isolator_depth,fan_carrier_top_inner_z-fan_isolator_right_z_min)
top_liner=Pos((fan_isolator_top_x_min+fan_carrier_right_inner_x)/2,(FAN_Y_MIN+FAN_Y_MAX)/2,(liner_z_inner+fan_carrier_top_inner_z)/2)*Box(fan_carrier_right_inner_x-fan_isolator_top_x_min,fan_isolator_depth,fan_carrier_top_inner_z-liner_z_inner)
isolator=right_liner+top_liner
assert isolator.is_valid and len(isolator.solids())==1
isolator=isolator.moved(FAN_FRAME)
publish('fan_carrier',carrier,'Fan carrier')
publish('fan_isolators',isolator,'TPU L-liner')