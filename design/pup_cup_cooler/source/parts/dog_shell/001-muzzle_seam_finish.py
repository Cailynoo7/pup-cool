rigid_shell_muzzle_blend=param('rigid_shell_muzzle_blend',1.5)
muzzle_head_edges=[e for e in shell.edges() if on_surface(e,neck) and on_surface(e,muzzle)]
assert len(muzzle_head_edges)==20
soft_shell=fillet(muzzle_head_edges,rigid_shell_muzzle_blend)
assert soft_shell.is_valid and len(soft_shell.solids())==1

# Delta BSB0205HP-00EFG cavity, fixed to screened pose D.
# Purchased-part dimensions and pose are asset-derived constants, not user parameters.
FAN_MAX_WIDTH_MM=20.2
FAN_MAX_DEPTH_MM=5.38
FAN_MAX_HEIGHT_MM=20.2
FAN_CENTER_DOG_LOCAL=(0.0,16.5810107580242,29.645123771972028)
FAN_RELATIVE_PITCH_DEG=-35.0
fan_body_clearance=param('rigid_shell_fan_body_clearance',0.3)
fan_inlet_gap=param('rigid_shell_fan_inlet_gap',3.0)
fan_rear_overlap=param('rigid_shell_fan_rear_overlap',1.0)
fan_perimeter_bypass=param('rigid_shell_fan_perimeter_bypass',1.5)
fan_cavity_round=param('rigid_shell_fan_cavity_round',1.0)
fan_intake_link_extension=param('rigid_shell_fan_intake_link_extension',12.0)
assert fan_inlet_gap>=3.0 and fan_body_clearance>=0.25
front_gap=fan_inlet_gap
rear_gap=fan_inlet_gap+fan_rear_overlap
cavity_width=FAN_MAX_WIDTH_MM+2*fan_perimeter_bypass
cavity_height=FAN_MAX_HEIGHT_MM+2*fan_perimeter_bypass
body_depth=FAN_MAX_DEPTH_MM+2*fan_body_clearance
cavity_depth=body_depth+front_gap+rear_gap
cavity_y_shift=(rear_gap-front_gap)/2
fan_frame=Pos(*FAN_CENTER_DOG_LOCAL)*Rot(X=FAN_RELATIVE_PITCH_DEG)
fan_void_local=Pos(0,cavity_y_shift,0)*rounded(cavity_width,cavity_depth,cavity_height,fan_cavity_round)
fan_void=fan_frame*fan_void_local
removed=soft_shell.intersect(fan_void)
removed_volume=sum(s.volume for s in removed.solids()) if removed else 0
assert removed_volume>1000
# Extend each existing capsule inward along the same axis. This changes no
# exterior aperture, but guarantees all eight holes enter the rear plenum.
intake_link_tools=[]; intake_links=[]
for i in range(int(intake_count)):
 angle=intake_phase+i*360/intake_count; th=radians(angle)
 p=Plane(origin=(intake_center_x+intake_radius*cos(th),shell_head_y+head_depth/2+1,intake_center_z+intake_radius*sin(th)),x_dir=(1,0,0),z_dir=(0,-1,0))
 link_tool=extrude(p*SlotOverall(intake_length,intake_width,rotation=angle),amount=intake_depth+fan_intake_link_extension)
 link=fan_void.intersect(link_tool)
 intake_links.append(sum(s.volume for s in link.solids()) if link else 0)
 intake_link_tools.append(link_tool)
assert len(intake_links)==8 and min(intake_links)>0.01,intake_links
cavity_shell=soft_shell-fan_void
for link_tool in intake_link_tools: cavity_shell=cavity_shell-link_tool
assert cavity_shell.is_valid and len(cavity_shell.solids())==1
print('FAN_CAVITY','W_D_H',cavity_width,cavity_depth,cavity_height,'FRONT_GAP',front_gap,'REAR_GAP',rear_gap,'REMOVED_MM3',removed_volume)
print('FAN_INTAKE_LINKS_MM3',*[round(v,4) for v in intake_links])
shell.wrapped=cavity_shell.wrapped