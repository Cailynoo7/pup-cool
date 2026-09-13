# 80 mm nominal mug used only as shared-scene fit reference.
# It is a separate visual_review design and is not part of the product manufacturing STEP.
reference_mug_inner_diameter = param("reference_mug_inner_diameter", 80.0)
reference_mug_wall = param("reference_mug_wall", 3.5)
reference_mug_height = param("reference_mug_height", 65.0)
reference_mug_base = param("reference_mug_base", 4.0)
reference_mug_center_y = param("reference_mug_center_y", -40.0)
reference_mug_handle_width = param("reference_mug_handle_width", 24.0)
reference_mug_handle_height = param("reference_mug_handle_height", 36.0)
reference_mug_handle_thickness = param("reference_mug_handle_thickness", 5.0)
reference_mug_handle_depth = param("reference_mug_handle_depth", 8.0)

r = reference_mug_inner_diameter / 2
h = reference_mug_height
outer = Pos(0, reference_mug_center_y, -h / 2) * Cylinder(r + reference_mug_wall, h)
inner = Pos(0, reference_mug_center_y, (-h + reference_mug_base + 2) / 2) * Cylinder(r, h - reference_mug_base + 2)
handle_plane = Plane(
    origin=(r + 8, reference_mug_center_y + reference_mug_handle_depth / 2, -h / 2),
    x_dir=(1, 0, 0),
    z_dir=(0, -1, 0),
)
handle_profile = handle_plane * (
    SlotOverall(reference_mug_handle_height, reference_mug_handle_width, rotation=90)
    - SlotOverall(
        reference_mug_handle_height - 2 * reference_mug_handle_thickness,
        reference_mug_handle_width - 2 * reference_mug_handle_thickness,
        rotation=90,
    )
)
handle = extrude(handle_profile, amount=reference_mug_handle_depth)
mug = (outer + handle) - inner
assert len(mug.solids()) == 1
publish("reference_mug", mug, "80 mm reference mug")