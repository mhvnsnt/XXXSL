"""Pymunk 2D ragdoll-chain demo (headless).

Builds a 5-segment ragdoll chain pinned at the top, lets it swing and
settle under gravity for 240 steps, and prints final segment positions.
Run: python pymunk_2d_demo.py
"""
import math
import pymunk

space = pymunk.Space()
space.gravity = (0, -981)  # pixels/s^2, y-up

# Static anchor bar.
static = space.static_body
static.position = (300, 500)
floor = pymunk.Segment(static, (-400, -490), (400, -490), 5)
floor.friction = 0.8
space.add(floor)

segments = []
prev_body = static
anchor = (300, 500)
for i in range(5):
    mass, length = 2.0, 70.0
    moment = pymunk.moment_for_segment(mass, (0, 0), (0, -length), 8)
    body = pymunk.Body(mass, moment)
    body.position = (anchor[0], anchor[1] - length / 2)
    shape = pymunk.Segment(body, (0, 0), (0, -length), 8)
    shape.friction = 0.6
    space.add(body, shape)
    # Pin joint: top of this segment to bottom of previous.
    pivot_prev = (0, 0) if prev_body is static else (0, -70)
    joint = pymunk.PinJoint(prev_body, body, pivot_prev, (0, 0))
    space.add(joint)
    segments.append((body, f"seg{i}"))
    prev_body, anchor = body, body.position

for _ in range(240):
    space.step(1.0 / 60.0)

for body, name in segments:
    x, y = body.position
    print(f"final {name} position: ({x:.1f}, {y:.1f}) angle: {math.degrees(body.angle):.1f} deg")

# Sanity: chain should hang mostly downward, last segment below the anchor.
last_y = segments[-1][0].position.y
print("SETTLED" if last_y < 480 else "SUSPICIOUS", f"(last seg y={last_y:.1f})")
