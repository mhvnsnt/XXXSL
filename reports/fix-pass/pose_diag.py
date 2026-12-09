import bpy, sys, math
for ob in bpy.data.objects:
    if ob.type == 'ARMATURE':
        print('ARMATURE', ob.name, 'bones', len(ob.data.bones), 'pose_position', ob.data.pose_position)
        diffs = []
        for pb in ob.pose.bones:
            rest = pb.bone.matrix_local
            pm = ob.convert_space(pose_bone=pb, matrix=pb.matrix, from_space='POSE', to_space='LOCAL')
            # compare rotation parts via quaternion of matrix_basis
            q = pb.matrix_basis.to_quaternion()
            ang = 2 * math.degrees(math.acos(min(1.0, abs(q.w))))
            if ang > 1.0:
                diffs.append((pb.name, round(ang, 1)))
        print('POSED_BONES (matrix_basis angle deg):', diffs[:40], 'total', len(diffs))
        print('ACTION:', ob.animation_data.action.name if ob.animation_data and ob.animation_data.action else None)
