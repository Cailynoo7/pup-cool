rigid_shell_muzzle_blend=param('rigid_shell_muzzle_blend',1.5)
muzzle_head_edges=[e for e in shell.edges() if on_surface(e,neck) and on_surface(e,muzzle)]
assert len(muzzle_head_edges)==20
soft_shell=fillet(muzzle_head_edges,rigid_shell_muzzle_blend)
assert soft_shell.is_valid and len(soft_shell.solids())==1
shell.wrapped=soft_shell.wrapped