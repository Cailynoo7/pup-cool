# Integrated serviceable guides for the Build313 battery and control-board cavities.
# Guides are fused to the front shell; a separate removable yoke closes the service side.
battery_guide_length=param('battery_guide_length',11.0)
battery_guide_width=param('battery_guide_width',1.2)
battery_guide_height=param('battery_guide_height',5.0)
battery_edge_clearance=param('battery_edge_clearance',0.2)
battery_end_stop_depth=param('battery_end_stop_depth',1.2)
pcb_guide_length=param('pcb_guide_length',11.0)
pcb_guide_wall=param('pcb_guide_wall',1.2)
pcb_slot_clearance=param('pcb_slot_clearance',0.3)
pcb_edge_strip=param('pcb_edge_strip',1.5)
retainer_pocket_clearance=param('retainer_pocket_clearance',0.25)
retainer_pocket_z=param('retainer_pocket_z',6.0)
PCB_STOCK=1.6
battery_frame=Pos(electronics_cavity_battery_x,electronics_cavity_battery_y,electronics_cavity_battery_z)*Rot(X=electronics_cavity_battery_pitch)
pcb_frame=Pos(electronics_cavity_pcb_x,electronics_cavity_pcb_y,electronics_cavity_pcb_z)
battery_part=battery_frame*Box(BATTERY_T,BATTERY_W,BATTERY_L)
pcb_part=pcb_frame*Box(PCB_STOCK,PCB_W,PCB_L)
batt_side_center=BATTERY_T/2+battery_edge_clearance+battery_guide_width/2
battery_guides=[]
for sx in (-1,1):
 for sz in (-1,1):
  battery_guides.append(battery_frame*(Pos(sx*batt_side_center,-2.0,sz*14.0)*Box(battery_guide_width,battery_guide_length,battery_guide_height)))
batt_front_y=-(BATTERY_W/2+battery_edge_clearance+battery_end_stop_depth/2)
for sz in (-1,1):
 battery_guides.append(battery_frame*(Pos(0,batt_front_y,sz*12.0)*Box(BATTERY_T+2*battery_edge_clearance,battery_end_stop_depth,3.0)))
battery_rail_set=Compound(battery_guides)
pcb_slot=PCB_STOCK+pcb_slot_clearance
pcb_cavity_half_x=(PCB_T+2*electronics_cavity_clearance)/2
pcb_block_width=pcb_cavity_half_x+0.35-pcb_slot/2
pcb_block_center=pcb_slot/2+pcb_block_width/2
pcb_rail_z=PCB_L/2-pcb_edge_strip/2
pcb_guides=[]
for sx in (-1,1):
 for sz in (-1,1):
  pcb_guides.append(pcb_frame*(Pos(sx*pcb_block_center,-2.0,sz*pcb_rail_z)*Box(pcb_block_width,pcb_guide_length,pcb_edge_strip)))
shelf_z=PCB_L/2+0.2+pcb_guide_wall/2
for sz in (-1,1):
 pcb_guides.extend([pcb_frame*(Pos(0,-2.0,sz*shelf_z)*Box(PCB_T+2*electronics_cavity_clearance+0.7,pcb_guide_length,pcb_guide_wall)),pcb_frame*(Pos(0,-(PCB_W/2+0.2+pcb_guide_wall/2),sz*pcb_rail_z)*Box(PCB_T+2*electronics_cavity_clearance,pcb_guide_wall,pcb_edge_strip))])
pcb_rail_set=Compound(pcb_guides)
battery_guide_overlap=volume_of(battery_rail_set.intersect(battery_part))
pcb_guide_overlap=volume_of(pcb_rail_set.intersect(pcb_part))
assert battery_guide_overlap<0.001 and pcb_guide_overlap<0.001
assert volume_of(battery_rail_set-battery_wall_guard)<0.001
assert volume_of(pcb_rail_set-pcb_wall_guard)<0.001
all_guides=battery_rail_set+pcb_rail_set
# Pocket is clipped to the already-proven 2 mm guards, so no exterior wall is weakened.
pocket_w=11.9+2*retainer_pocket_clearance
pocket_d=2.35+2*retainer_pocket_clearance
pocket_h=8.5+2*retainer_pocket_clearance
raw_retainer_pocket=Pos(-1.55,27.1,retainer_pocket_z)*rounded(pocket_w,pocket_d,pocket_h,0.7)
protected_region=battery_wall_guard+pcb_wall_guard
retainer_pocket=raw_retainer_pocket.intersect(protected_region)
assert volume_of(retainer_pocket-protected_region)<0.001
retained_shell=(service_shell+all_guides)-retainer_pocket
assert retained_shell.is_valid and len(retained_shell.solids())==1
service_shell.wrapped=retained_shell.wrapped
shell.wrapped=retained_shell.wrapped
print('ELECTRONICS_GUIDES','BATTERY_GAP',battery_edge_clearance,'PCB_SLOT',pcb_slot,'BATTERY_OVERLAP',battery_guide_overlap,'PCB_OVERLAP',pcb_guide_overlap,'POCKET_REMOVED',volume_of(retainer_pocket),'SHELL_SOLIDS',len(retained_shell.solids()))