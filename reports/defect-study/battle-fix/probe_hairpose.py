import bpy, sys
from mathutils import Matrix

for path in sys.argv[sys.argv.index('--') + 1:]:
    bpy.ops.wm.open_mainfile(filepath=path)
    hair = bpy.data.objects['Hair_Rig']
    lucia = bpy.data.objects['Lucia']
    dev_h = max((pb.matrix_basis - Matrix.Identity(4)).__abs__().max()
                if hasattr((pb.matrix_basis - Matrix.Identity(4)), '__abs__') else 0
                for pb in hair.pose.bones) if hair.pose.bones else 0
    import numpy as np
    def maxdev(arm):
        m = 0.0
        for pb in arm.pose.bones:
            a = np.array(pb.matrix_basis) - np.eye(4)
            m = max(m, float(np.abs(a).max()))
        return m
    print(path.split('/')[-1],
          "| Hair_Rig pose_position:", hair.data.pose_position,
          "max basis dev:", round(maxdev(hair), 5),
          "| Lucia pose_position:", lucia.data.pose_position,
          "max basis dev:", round(maxdev(lucia), 5))
