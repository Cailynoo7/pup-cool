# Smooth sealed transition from the pose-D blower outlet edge to the existing mouth slot.
# Delta drawing page 7 identifies the outlet edge but does not certify the effective aperture.
duct_entry_width=param('rigid_shell_duct_entry_width',12.4)
duct_entry_height=param('rigid_shell_duct_entry_height',6.2)
duct_mid_width=param('rigid_shell_duct_mid_width',12.6)
duct_mid_height=param('rigid_shell_duct_mid_height',6.2)
duct_entry_overlap=param('rigid_shell_duct_entry_overlap',0.8)
duct_mouth_overlap=param('rigid_shell_duct_mouth_overlap',3.0)
assert duct_entry_width<cavity_width-5.0 and duct_entry_height<cavity_depth
fan_outlet_center=(fan_frame*Vertex(0,0,-(cavity_height/2-duct_entry_overlap))).center()
fan_outlet_axis=Vector(0,sin(radians(FAN_RELATIVE_PITCH_DEG)),-cos(radians(FAN_RELATIVE_PITCH_DEG))).normalized()
mouth_axis=Vector(0,-1,0)
mouth_join=Vector(0,11-duct_mouth_overlap,shell_mouth_z)
duct_path=Bezier(fan_outlet_center,fan_outlet_center+fan_outlet_axis*1.0,mouth_join-mouth_axis*1.2,mouth_join)
duct_sections=[]
for t,w,h in [(0,duct_entry_width,duct_entry_height),(.52,duct_mid_width,duct_mid_height),(1,outlet_width*rigid_shell_outlet_width_factor,outlet_height)]:
 pt=duct_path.position_at(t); tangent=duct_path.tangent_at(t)
 duct_sections.append(Plane(origin=pt,x_dir=(1,0,0),z_dir=tangent)*SlotOverall(w,h))
duct_void=loft(duct_sections)
assert duct_void.is_valid and len(duct_void.solids())==1
mouth_plane=Plane(origin=(0,-12,shell_mouth_z),x_dir=(1,0,0),z_dir=(0,1,0))
mouth_tunnel=extrude(mouth_plane*SlotOverall(outlet_width*rigid_shell_outlet_width_factor,outlet_height),amount=23)
fan_join=duct_void.intersect(fan_void); mouth_link=duct_void.intersect(mouth_tunnel)
fan_join_volume=sum(s.volume for s in fan_join.solids()) if fan_join else 0
mouth_link_volume=sum(s.volume for s in mouth_link.solids()) if mouth_link else 0
assert fan_join_volume>1 and mouth_link_volume>1
before_duct=shell.volume
duct_shell=shell-duct_void
new_duct_cut=before_duct-duct_shell.volume
assert duct_shell.is_valid and len(duct_shell.solids())==1 and new_duct_cut>0.1
print('MOUTH_DUCT','ENTRY',duct_entry_width,duct_entry_height,'MID',duct_mid_width,duct_mid_height,'EXIT',outlet_width*rigid_shell_outlet_width_factor,outlet_height,'FAN_JOIN_MM3',fan_join_volume,'MOUTH_JOIN_MM3',mouth_link_volume,'NEW_CUT_MM3',new_duct_cut)
shell.wrapped=duct_shell.wrapped