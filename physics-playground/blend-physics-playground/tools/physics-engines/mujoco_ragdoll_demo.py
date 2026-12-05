"""MuJoCo ragdoll demo (headless).

Builds a capsule humanoid from an MJCF string, drops it from 1.2 m,
steps 480 x 2 ms (0.96 s), and prints final joint positions.
Run: python mujoco_ragdoll_demo.py
"""
import mujoco

XML = """
<mujoco>
  <option timestep="0.002" gravity="0 0 -9.81"/>
  <worldbody>
    <geom name="floor" type="plane" size="5 5 0.1"/>
    <body name="torso" pos="0 0 1.2">
      <freejoint name="root"/>
      <geom name="torso_geom" type="capsule" size="0.14 0.30" mass="10"/>
      <body name="head" pos="0 0 0.45">
        <joint name="neck" type="ball"/>
        <geom name="head_geom" type="sphere" size="0.15" mass="3"/>
      </body>
      <body name="thighL" pos="-0.11 0 -0.32">
        <joint name="hipL" type="ball"/>
        <geom name="thighL_geom" type="capsule" size="0.08 0.16" mass="3"/>
        <body name="shinL" pos="0 0 -0.38">
          <joint name="kneeL" type="hinge" axis="0 1 0" range="-150 0"/>
          <geom name="shinL_geom" type="capsule" size="0.06 0.15" mass="2"/>
        </body>
      </body>
      <body name="thighR" pos="0.11 0 -0.32">
        <joint name="hipR" type="ball"/>
        <geom name="thighR_geom" type="capsule" size="0.08 0.16" mass="3"/>
        <body name="shinR" pos="0 0 -0.38">
          <joint name="kneeR" type="hinge" axis="0 1 0" range="-150 0"/>
          <geom name="shinR_geom" type="capsule" size="0.06 0.15" mass="2"/>
        </body>
      </body>
      <body name="uarmL" pos="-0.27 0 0.24">
        <joint name="shoulderL" type="ball"/>
        <geom name="uarmL_geom" type="capsule" size="0.06 0.13" mass="1.5"/>
      </body>
      <body name="uarmR" pos="0.27 0 0.24">
        <joint name="shoulderR" type="ball"/>
        <geom name="uarmR_geom" type="capsule" size="0.06 0.13" mass="1.5"/>
      </body>
    </body>
  </worldbody>
</mujoco>
"""

model = mujoco.MjModel.from_xml_string(XML)
data = mujoco.MjData(model)

for _ in range(480):
    mujoco.mj_step(model, data)

# qpos layout: 7 freejoint dofs (pos xyz + quat wxyz), then ball joints
# (quats, 4 each) and hinge joints (1 each), in XML order.
names = ["root", "neck", "hipL", "kneeL", "hipR", "kneeR",
         "shoulderL", "shoulderR"]
idx, out = 0, {}
for jname in ["root", "neck", "hipL", "kneeL", "hipR", "kneeR",
              "shoulderL", "shoulderR"]:
    jid = mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_JOINT, jname)
    adr = model.jnt_qposadr[jid]
    nq = 7 if jname == "root" else (4 if model.jnt_type[jid] == mujoco.mjtJoint.mjJNT_BALL else 1)
    out[jname] = [round(float(v), 3) for v in data.qpos[adr:adr + nq]]

print("final torso xyz:", out["root"][:3])
for jname in names[1:]:
    print(f"final {jname:9s}:", out[jname])

z = out["root"][2]
print("SETTLED" if 0.1 < z < 1.1 else "SUSPICIOUS", f"(torso z={z:.3f})")
