"""PyBullet ragdoll demo (headless).

Builds a simple jointed humanoid from boxes/spheres, drops it from 1.2 m,
simulates 240 steps (1 s at 240 Hz), and prints final body positions.
Run: python pybullet_ragdoll_demo.py
"""
import pybullet as p

p.connect(p.DIRECT)
p.setGravity(0, 0, -9.81)
p.setTimeStep(1.0 / 240.0)

# Ground plane.
p.createMultiBody(0, p.createCollisionShape(p.GEOM_PLANE))

# --- Humanoid parts (collision shapes) ---
torso = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.20, 0.125, 0.30])
head = p.createCollisionShape(p.GEOM_SPHERE, radius=0.15)
upper_arm = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.06, 0.06, 0.16])
forearm = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.05, 0.05, 0.14])
thigh = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.08, 0.08, 0.20])
shin = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.06, 0.06, 0.18])

#            head, uArmL, uArmR, fArmL, fArmR, thighL, thighR, shinL, shinR
masses =    [3.0,  1.5,   1.5,   1.0,   1.0,   3.0,    3.0,    2.0,   2.0]
shapes =    [head, upper_arm, upper_arm, forearm, forearm, thigh, thigh, shin, shin]
parents =   [0,    0,     0,     1,     2,     0,      0,      5,     6]
# Joint anchor relative to parent link frame (torso center at origin).
joint_pos = [
    [0, 0, 0.42],      # neck
    [-0.27, 0, 0.24],  # shoulder L
    [0.27, 0, 0.24],   # shoulder R
    [0, 0, -0.18],     # elbow L (rel. upper arm)
    [0, 0, -0.18],     # elbow R
    [-0.11, 0, -0.32], # hip L
    [0.11, 0, -0.32],  # hip R
    [0, 0, -0.22],     # knee L (rel. thigh)
    [0, 0, -0.22],     # knee R
]
# Child link origin relative to the joint (half the segment length down).
link_pos = [
    [0, 0, 0.12],
    [0, 0, -0.10], [0, 0, -0.10],
    [0, 0, -0.09], [0, 0, -0.09],
    [0, 0, -0.12], [0, 0, -0.12],
    [0, 0, -0.11], [0, 0, -0.11],
]

n = len(masses)
humanoid = p.createMultiBody(
    baseMass=10.0,
    baseCollisionShapeIndex=torso,
    basePosition=[0, 0, 1.2],
    linkMasses=masses,
    linkCollisionShapeIndices=shapes,
    linkVisualShapeIndices=[-1] * n,
    linkPositions=link_pos,
    linkOrientations=[[0, 0, 0, 1]] * n,
    linkInertialFramePositions=[[0, 0, 0]] * n,
    linkInertialFrameOrientations=[[0, 0, 0, 1]] * n,
    linkParentIndices=parents,
    linkJointTypes=[p.JOINT_SPHERICAL] * n,
    linkJointAxis=[[0, 0, 1]] * n,
)

for _ in range(240):
    p.stepSimulation()

print("final base (torso) position:", [round(v, 3) for v in p.getBasePositionAndOrientation(humanoid)[0]])
for i, name in enumerate(["head", "uArmL", "uArmR", "fArmL", "fArmR",
                          "thighL", "thighR", "shinL", "shinR"]):
    pos = p.getLinkState(humanoid, i)[0]
    print(f"final {name:7s} position:", [round(v, 3) for v in pos])

# Sanity: the torso should have fallen to roughly rest height, not exploded.
z = p.getBasePositionAndOrientation(humanoid)[0][2]
print("SETTLED" if 0.1 < z < 0.9 else "SUSPICIOUS", f"(torso z={z:.3f})")
p.disconnect()
