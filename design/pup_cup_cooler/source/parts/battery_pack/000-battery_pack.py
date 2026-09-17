# Adafruit 3898 / PKCELL LIPO 801735 protected pack.
# The product-level CAD maximum envelope is the frozen interface in product/constraints.json.
battery_pack_center_x=param('battery_pack_center_x',-5.0)
battery_pack_center_y=param('battery_pack_center_y',16.5)
battery_pack_center_z=param('battery_pack_center_z',-8.0)
battery_pack_pitch_deg=param('battery_pack_pitch_deg',-5.0)
battery_pack_edge_radius=param('battery_pack_edge_radius',2.0)
BATTERY_MAX_T=7.8
BATTERY_MAX_W=17.0
BATTERY_MAX_L=36.0
battery_blank=Box(BATTERY_MAX_T,BATTERY_MAX_W,BATTERY_MAX_L)
battery_body=fillet(battery_blank.edges(),battery_pack_edge_radius)
battery_body=Pos(battery_pack_center_x,battery_pack_center_y,battery_pack_center_z)*Rot(X=battery_pack_pitch_deg)*battery_body
assert battery_body.is_valid and len(battery_body.solids())==1
print('BATTERY_PACK','FROZEN_MAX',BATTERY_MAX_T,BATTERY_MAX_W,BATTERY_MAX_L,'CENTER',battery_pack_center_x,battery_pack_center_y,battery_pack_center_z,'PITCH',battery_pack_pitch_deg)
publish('battery_pack',battery_body,'Battery pack')