import bpy
op = bpy.context.active_operator

op.useImproveIk = False
op.useFingerIk = False
op.tongueControl = 'NONE'
op.shaftControl = 'NONE'
op.addNondeformExtras = True
op.keepRig = True
op.useTweakBones = False
op.showLinks = True
op.usePoleTargets = True
op.useStretch = False
op.useSplitShin = False
op.useSpineIk = False
op.useAnkleIk = False
op.keepG9Twist = True
