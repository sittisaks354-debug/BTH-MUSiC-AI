"""Act 3 of "ขีด ภารกิจโพสต์อิท" — real 3D (animated-feature look) rendered with Blender's Cycles on CPU.

Free: Blender 5.x as a Python module (`pip install bpy`, Python 3.13).  Run after `make_video_v4.py --timeline`:

    python3 -m venv ~/bpyenv && ~/bpyenv/bin/pip install bpy
    ~/bpyenv/bin/python blender_v4.py                    # all shots -> build_v4/r3d/<shot>/0000.png ...
    ~/bpyenv/bin/python blender_v4.py --stills           # 1 test still per line -> build_v4/r3d_test/
    ~/bpyenv/bin/python blender_v4.py --shots land,vac --samples 12

Everything (characters, set, lights, cameras, animation, lip sync) is built procedurally here — no downloaded assets.
Lip sync comes from the voice envelopes in build_v4/timeline.json, so mouths move with the actual dialogue.
"""
import bpy, json, math, os, sys, time
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build_v4")
TL = json.load(open(os.path.join(BUILD, "timeline.json")))
SC = {s["name"]: s for s in TL["scenes"]}
FPS = TL["fps"]
argv = sys.argv[1:]
def arg(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default
SHOTS = arg("--shots", "land,vac,chase,ride,phone,call").split(",")
SAMPLES = int(arg("--samples", "10"))
RES = int(arg("--res", "540"))
STILLS = "--stills" in argv
FPS3D = int(arg("--fps", "24"))          # 3D is rendered at film rate (24) and placed on the 30 fps timeline
THREADS = int(arg("--threads", "0"))

# ------------------------------------------------------------------ math helpers
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b != a else float(t >= a)
def lerp(a, b, u): return a + (b - a) * u
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def ease_out(u): u = clamp(u); return 1 - (1 - u) ** 3
def ease_in(u): u = clamp(u); return u ** 3
def back_out(u, s=1.7): u = clamp(u) - 1; return 1 + u * u * ((s + 1) * u + s)
def vlerp(a, b, u): return Vector(a).lerp(Vector(b), u)
def hexc(h): h = h.lstrip("#"); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))  # srgb->linear

# ------------------------------------------------------------------ scene / render setup
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene
scn.render.engine = "CYCLES"
scn.cycles.device = "CPU"
scn.cycles.samples = SAMPLES
scn.cycles.use_adaptive_sampling = True
scn.cycles.adaptive_threshold = 0.03
scn.cycles.use_denoising = True
scn.cycles.max_bounces = 4; scn.cycles.diffuse_bounces = 2; scn.cycles.glossy_bounces = 2
scn.cycles.transmission_bounces = 2; scn.cycles.transparent_max_bounces = 4
scn.cycles.caustics_reflective = False; scn.cycles.caustics_refractive = False
scn.cycles.blur_glossy = 1.0
scn.render.use_persistent_data = True
scn.render.resolution_x, scn.render.resolution_y = RES, RES * 16 // 9
scn.render.resolution_percentage = 100
scn.render.image_settings.file_format = "PNG"
try:
    scn.view_settings.view_transform = "AgX"; scn.view_settings.look = "AgX - Medium High Contrast"
except Exception:
    pass
scn.render.fps = FPS3D
if THREADS: scn.render.threads_mode = "FIXED"; scn.render.threads = THREADS
COL = bpy.context.scene.collection


def link(ob):
    COL.objects.link(ob); return ob


def new_mat(name, col, rough=0.5, metal=0.0, emit=None, estr=0.0, coat=0.0, bump=0.0, bump_scale=60.0, sheen=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat
    if sheen: b.inputs["Sheen Weight"].default_value = sheen
    if emit is not None:
        b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = estr
    if bump:
        tex = nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value = bump_scale
        tex.inputs["Detail"].default_value = 8
        bn = nt.nodes.new("ShaderNodeBump"); bn.inputs["Strength"].default_value = bump
        nt.links.new(tex.outputs["Fac"], bn.inputs["Height"]); nt.links.new(bn.outputs["Normal"], b.inputs["Normal"])
    return m


def obj_mesh(op, name, mat=None, smooth=True, **kw):
    op(**kw); ob = bpy.context.active_object; ob.name = name
    if smooth: bpy.ops.object.shade_smooth()
    if mat: ob.data.materials.append(mat)
    return ob


def sphere(name, r, loc, mat, scale=(1, 1, 1), parent=None, seg=40):
    ob = obj_mesh(bpy.ops.mesh.primitive_uv_sphere_add, name, mat, radius=r, location=loc, segments=seg, ring_count=seg // 2)
    ob.scale = scale
    if parent: ob.parent = parent
    return ob


def empty(name, loc=(0, 0, 0), parent=None):
    ob = bpy.data.objects.new(name, None); ob.location = loc; link(ob)
    if parent: ob.parent = parent
    return ob


def curve_obj(name, pts, bevel, mat, parent=None, cyclic=False, caps=True, res=10):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"
    cu.bevel_depth = bevel; cu.bevel_resolution = 4; cu.use_fill_caps = caps; cu.resolution_u = res
    sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1); sp.use_cyclic_u = cyclic
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p; bp.handle_left_type = bp.handle_right_type = "AUTO"
    ob = bpy.data.objects.new(name, cu); link(ob); ob.data.materials.append(mat)
    if parent: ob.parent = parent
    return ob


def set_curve(ob, pts):
    for bp, p in zip(ob.data.splines[0].bezier_points, pts): bp.co = p


def add_bevel(ob, w, segs=5):
    m = ob.modifiers.new("bev", "BEVEL"); m.width = w; m.segments = segs; m.limit_method = "ANGLE"


# ------------------------------------------------------------------ materials (designer palette)
M = {}
M["paper"] = new_mat("paper", hexc("FFD84D"), 0.78, bump=0.12, bump_scale=90, sheen=0.3)   # sticky-note yellow
M["ink"] = new_mat("ink", hexc("2338A6"), 0.32, coat=0.3)                                      # ballpoint blue
M["ink_dark"] = new_mat("ink_dark", hexc("1A2770"), 0.4)
M["white"] = new_mat("eye_white", (0.92, 0.92, 0.92), 0.25, coat=0.6)
M["iris"] = new_mat("iris", hexc("3A6FD8"), 0.3, coat=0.8)
M["pupil"] = new_mat("pupil", (0.005, 0.005, 0.01), 0.2, coat=1)
M["spec"] = new_mat("spec", (1, 1, 1), 0.2, emit=(1, 1, 1), estr=6)
M["mouth"] = new_mat("mouth", hexc("6E1423"), 0.6)
M["cheek"] = new_mat("cheek", hexc("FF8A8A"), 0.7)
M["heart"] = new_mat("heart", hexc("E8304A"), 0.35, emit=hexc("FF3355"), estr=0.0, coat=0.5)
M["metal"] = new_mat("metal", (0.80, 0.82, 0.86), 0.18, metal=1.0)
M["floor"] = None
M["vac_body"] = new_mat("vac_body", hexc("2B2F36"), 0.28, coat=0.8)
M["vac_top"] = new_mat("vac_top", hexc("C9CED6"), 0.35, metal=0.2, coat=0.5)
M["rubber"] = new_mat("rubber", hexc("111214"), 0.7)
M["led"] = new_mat("led", hexc("FF2A2A"), 0.3, emit=hexc("FF2A2A"), estr=0.0)
M["led_ring"] = new_mat("led_ring", hexc("2AE0FF"), 0.3, emit=hexc("2AE0FF"), estr=0.0)
M["phone"] = new_mat("phone", hexc("15161A"), 0.2, coat=1.0)
M["wall"] = new_mat("wall", hexc("CFE3DA"), 0.9)
M["base"] = new_mat("baseboard", hexc("F4F1EA"), 0.5)
M["cable_w"] = new_mat("cable_w", hexc("EEEEEE"), 0.45)
M["cable_b"] = new_mat("cable_b", hexc("26272B"), 0.45)
M["cable_o"] = new_mat("cable_o", hexc("FF8C42"), 0.45)
M["wood_desk"] = new_mat("desk", hexc("8A5A3B"), 0.5)
M["bin"] = new_mat("bin", hexc("7D8A99"), 0.35, metal=0.6)
M["crumple"] = new_mat("crumple", hexc("FFE27A"), 0.8, bump=0.3, bump_scale=40)

# floor: long wooden planks (brick texture for plank seams + wave texture for grain)
fm = bpy.data.materials.new("floor"); fm.use_nodes = True; nt = fm.node_tree; b = nt.nodes["Principled BSDF"]
b.inputs["Roughness"].default_value = 0.42; b.inputs["Coat Weight"].default_value = 0.25
tc = nt.nodes.new("ShaderNodeTexCoord")
brick = nt.nodes.new("ShaderNodeTexBrick"); brick.inputs["Scale"].default_value = 0.09
brick.inputs["Mortar Size"].default_value = 0.004; brick.inputs["Brick Width"].default_value = 4.0; brick.inputs["Row Height"].default_value = 0.5
brick.inputs["Color1"].default_value = (*hexc("B07A4F"), 1); brick.inputs["Color2"].default_value = (*hexc("9C6842"), 1)
brick.inputs["Mortar"].default_value = (*hexc("5A3A26"), 1)
wave = nt.nodes.new("ShaderNodeTexNoise"); wave.inputs["Scale"].default_value = 1.2; wave.inputs["Distortion"].default_value = 1.5
wave.inputs["Detail"].default_value = 6
mixn = nt.nodes.new("ShaderNodeMix"); mixn.data_type = "RGBA"; mixn.blend_type = "MULTIPLY"; mixn.inputs["Factor"].default_value = 0.22
mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.25, 7, 1)
nt.links.new(tc.outputs["Object"], brick.inputs["Vector"]); nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
nt.links.new(mp.outputs["Vector"], wave.inputs["Vector"])
nt.links.new(brick.outputs["Color"], mixn.inputs["A"]); nt.links.new(wave.outputs["Color"], mixn.inputs["B"])
nt.links.new(mixn.outputs["Result"], b.inputs["Base Color"])
bn = nt.nodes.new("ShaderNodeBump"); bn.inputs["Strength"].default_value = 0.25
nt.links.new(brick.outputs["Fac"], bn.inputs["Height"]); nt.links.new(bn.outputs["Normal"], b.inputs["Normal"])
M["floor"] = fm

# ------------------------------------------------------------------ world + set
world = bpy.data.worlds.new("w"); scn.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (*hexc("9FB4D6"), 1); bg.inputs["Strength"].default_value = 0.8

floor = obj_mesh(bpy.ops.mesh.primitive_plane_add, "floor", M["floor"], smooth=False, size=120, location=(0, 0, 0))
wall = obj_mesh(bpy.ops.mesh.primitive_plane_add, "wall", M["wall"], smooth=False, size=120, location=(0, 13, 30))
wall.rotation_euler = (math.pi / 2, 0, 0)
obj_mesh(bpy.ops.mesh.primitive_cube_add, "baseboard", M["base"], smooth=False, size=1, location=(0, 12.85, 0.6)).scale = (120, 0.3, 1.2)
obj_mesh(bpy.ops.mesh.primitive_cube_add, "desk_leg", M["wood_desk"], smooth=False, size=1, location=(-4.5, 8, 15)).scale = (1.6, 1.6, 30)
obj_mesh(bpy.ops.mesh.primitive_cube_add, "desk_leg2", M["wood_desk"], smooth=False, size=1, location=(-24, 8, 15)).scale = (1.6, 1.6, 30)
for i, (x, y) in enumerate(((7.5, 5.5), (5.2, 7.5), (-20, 5.5))):   # crumpled post-it balls (the fate he escapes)
    c = obj_mesh(bpy.ops.mesh.primitive_ico_sphere_add, f"crumple{i}", M["crumple"], smooth=False, radius=0.45, subdivisions=3, location=(x, y, 0.4))
    d = c.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new(f"cr{i}", "VORONOI"); tx.noise_scale = 0.25; d.texture = tx; d.strength = 0.25
# socket + charging cables: arches over the chase path ("forest of cables")
obj_mesh(bpy.ops.mesh.primitive_cube_add, "socket", M["base"], smooth=False, size=1, location=(-8, 12.8, 2.2)).scale = (1.4, 0.2, 2)
CABLES = []
for i, (x0, mat) in enumerate(((-2.6, "cable_w"), (-5.6, "cable_b"), (-8.4, "cable_o"), (-11.2, "cable_w"))):
    pts = [(x0 + 2.5, 12.5, 0.12), (x0 + 1.2, 7, 0.12), (x0 + 0.4, 3.2, 0.12), (x0, 1.8, 0.4), (x0 - 0.15, 0, 1.6 + 0.2 * i % 2),
           (x0 - 0.3, -1.8, 0.4), (x0 - 0.6, -3.4, 0.12), (x0 - 1.8, -8, 0.12)]
    CABLES.append(curve_obj(f"cable{i}", pts, 0.085, M[mat], caps=True))
for i, (x, y) in enumerate(((-1.5, 4), (-13, 3), (3.5, -4))):   # dust bunnies
    d = obj_mesh(bpy.ops.mesh.primitive_ico_sphere_add, f"dust{i}", new_mat(f"dust{i}", (0.55, 0.55, 0.58), 1.0, bump=0.6, bump_scale=30),
                 radius=0.25, subdivisions=3, location=(x, y, 0.15))
    d.scale = (1.3, 1, 0.6)

# lights: golden-hour sun from the window + soft key/rim area lights (moved per shot)
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); link(sun)
sun.data.energy = 3.2; sun.data.color = (1.0, 0.72, 0.48); sun.data.angle = math.radians(4)
sun.rotation_euler = Euler((math.radians(62), 0, math.radians(-135)))
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "AREA")); link(key)
key.data.energy = 520; key.data.size = 5; key.data.color = (1.0, 0.92, 0.85)
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "AREA")); link(rim)
rim.data.energy = 260; rim.data.size = 3; rim.data.color = (0.6, 0.78, 1.0)
top = bpy.data.objects.new("top", bpy.data.lights.new("top", "AREA")); link(top)   # "owner leans over" light
top.data.energy = 0; top.data.size = 8; top.data.color = (1.0, 0.85, 0.7)


def aim(ob, at):
    ob.rotation_euler = (Vector(at) - ob.location).to_track_quat("-Z", "Y").to_euler()


# camera
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); link(cam); scn.camera = cam
cam.data.sensor_width = 36; cam.data.dof.use_dof = True; cam.data.dof.aperture_blades = 6


def set_cam(loc, at, lens=35, fstop=2.0, focus=None, shake=0.0, t=0.0):
    cam.location = Vector(loc) + Vector((math.sin(t * 37) * shake, 0, math.cos(t * 43) * shake))
    aim(cam, at); cam.data.lens = lens
    cam.data.dof.aperture_fstop = fstop
    cam.data.dof.focus_distance = (Vector(focus if focus else at) - cam.location).length


def place_lights(subject, cam_loc):
    s = Vector(subject); c = Vector(cam_loc)
    side = (s - c).cross(Vector((0, 0, 1))).normalized()
    key.location = s + (c - s).normalized() * 6 - side * 4 + Vector((0, 0, 5)); aim(key, s)
    rim.location = s - (c - s).normalized() * 5 + side * 3 + Vector((0, 0, 3)); aim(rim, s + Vector((0, 0, 0.6)))


# ------------------------------------------------------------------ ขีด (Kheed): pen-ink stickman with a sticky-note head
HIP, TORSO, NECK_TO_HEAD, HEAD_R = 0.34, 0.24, 0.22, 0.24
TH, SH, UA, LA = 0.17, 0.16, 0.15, 0.14
K = {}
K["root"] = empty("K_root")
K["head"] = empty("K_head", parent=K["root"])
head = sphere("K_skull", HEAD_R, (0, 0, 0), M["paper"], parent=K["head"], seg=48)
for side, x in (("L", 0.085), ("R", -0.085)):
    e = empty(f"K_eye{side}", (x, -0.19, 0.035), K["head"])
    sphere(f"K_white{side}", 0.068, (0, 0, 0), M["white"], (1, 0.65, 1.18), e)
    ir = empty(f"K_iris{side}", (0, -0.035, 0), e)
    sphere(f"K_irisball{side}", 0.042, (0, 0, 0), M["iris"], (1, 0.45, 1.1), ir)
    sphere(f"K_pupil{side}", 0.024, (0, -0.012, 0), M["pupil"], (1, 0.5, 1.1), ir)
    sphere(f"K_spec{side}", 0.011, (0.014, -0.025, 0.022), M["spec"], parent=ir, seg=12)
    K["eye" + side] = e; K["iris" + side] = ir
    K["brow" + side] = curve_obj(f"K_brow{side}", [(-0.04, 0, 0), (0, 0, 0.012), (0.04, 0, 0)], 0.011, M["ink"], K["head"])
    K["brow" + side].location = (x, -0.2, 0.13)
    sphere(f"K_cheek{side}", 0.034, (x * 1.75, -0.19, -0.065), M["cheek"], (1, 0.4, 0.75), K["head"])
K["mouth"] = sphere("K_mouth", 0.05, (0, -0.222, -0.085), M["mouth"], (1, 0.45, 0.4), K["head"])
K["smile"] = curve_obj("K_smile", [(-0.05, -0.226, -0.06), (0, -0.236, -0.095), (0.05, -0.226, -0.06)], 0.009, M["mouth"], K["head"])
for i, (dx, h, c) in enumerate(((-0.05, 0.16, -0.06), (0.0, 0.2, 0.0), (0.06, 0.15, 0.07))):   # 3 ink "ขีด" strokes = his hair
    curve_obj(f"K_hair{i}", [(dx, 0, HEAD_R - 0.03), (dx + c * 0.5, 0, HEAD_R + h * 0.55), (dx + c + 0.03, 0.02, HEAD_R + h)],
              0.016, M["ink"], K["head"])
K["torso"] = curve_obj("K_torso", [(0, 0, HIP), (0, 0, HIP + 0.12), (0, 0, HIP + TORSO)], 0.05, M["ink"], K["root"])
for limb in ("armL", "armR", "legL", "legR"):
    K[limb] = curve_obj(f"K_{limb}", [(0, 0, 0), (0, 0, 0.1), (0, 0, 0.2)], 0.03, M["ink"], K["root"])
    K[limb + "_end"] = sphere(f"K_{limb}_end", 0.046 if "arm" in limb else 0.05, (0, 0, 0), M["ink"] if "arm" in limb else M["ink_dark"],
                              (1, 1, 1) if "arm" in limb else (0.9, 1.5, 0.75), K["root"], seg=20)
# heart on the chest (the owner drew it) — glows when the mission matters
hv = [(0.0, -0.35)]
for i in range(1, 40):
    a = i / 40 * 2 * math.pi; hv.append((16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17))
me = bpy.data.meshes.new("heart"); me.from_pydata([(x, 0, z) for x, z in hv], [], [list(range(len(hv)))])
K["heart"] = bpy.data.objects.new("K_heart", me); link(K["heart"]); K["heart"].data.materials.append(M["heart"])
sol = K["heart"].modifiers.new("s", "SOLIDIFY"); sol.thickness = 0.35; K["heart"].modifiers.new("b", "BEVEL").width = 0.08
K["heart"].parent = K["root"]; K["heart"].scale = (0.07, 0.07, 0.07)

# ------------------------------------------------------------------ คลิป (Klip): a paperclip with googly eyes
C = {}
C["root"] = empty("C_root")
C["body"] = empty("C_body", parent=C["root"])
clip_pts = [(0.07, 0, 0.24), (0.07, 0, 0.70), (0.0, 0, 0.79), (-0.07, 0, 0.70), (-0.07, 0, 0.13), (0.0, 0, 0.045),
            (0.11, 0, 0.13), (0.11, 0, 0.81), (0.0, 0, 0.93), (-0.11, 0, 0.81), (-0.11, 0, 0.32)]
curve_obj("C_wire", clip_pts, 0.024, M["metal"], C["body"])
for side, x in (("L", 0.06), ("R", -0.06)):
    e = empty(f"C_eye{side}", (x, -0.06, 0.66), C["body"])
    sphere(f"C_white{side}", 0.06, (0, 0, 0), M["white"], (1, 0.5, 1), e)
    C["pup" + side] = sphere(f"C_pupil{side}", 0.03, (0, -0.03, 0), M["pupil"], (1, 0.4, 1), e)
    C["eye" + side] = e
C["mouth"] = sphere("C_mouth", 0.04, (0, -0.05, 0.5), M["mouth"], (1, 0.4, 0.35), C["body"])

# ------------------------------------------------------------------ robot vacuum
VC = {}
VC["root"] = empty("V_root")
vb = obj_mesh(bpy.ops.mesh.primitive_cylinder_add, "V_body", M["vac_body"], radius=2.0, depth=0.6, location=(0, 0, 0.38), vertices=96)
add_bevel(vb, 0.18, 6); vb.parent = VC["root"]
vt = obj_mesh(bpy.ops.mesh.primitive_cylinder_add, "V_top", M["vac_top"], radius=1.55, depth=0.08, location=(0, 0.15, 0.7), vertices=96)
add_bevel(vt, 0.03, 3); vt.parent = VC["root"]
VC["ring"] = obj_mesh(bpy.ops.mesh.primitive_torus_add, "V_ring", M["led_ring"], major_radius=0.32, minor_radius=0.04, location=(0, 0.6, 0.75))
VC["ring"].parent = VC["root"]
bump = obj_mesh(bpy.ops.mesh.primitive_torus_add, "V_bumper", M["rubber"], major_radius=2.0, minor_radius=0.13, location=(0, 0, 0.3))
bump.scale = (1, 1, 1.4); bump.parent = VC["root"]
for side, x in (("L", 0.45), ("R", -0.45)):   # LED eyes on the front face
    e = obj_mesh(bpy.ops.mesh.primitive_cube_add, f"V_eye{side}", M["led"], size=1, location=(x, -1.93, 0.48))
    e.scale = (0.34, 0.08, 0.13); add_bevel(e, 0.05, 3); e.parent = VC["root"]; VC["eye" + side] = e
VC["brush"] = empty("V_brush", (1.2, -1.6, 0.05), VC["root"])
for k in range(3):
    br = curve_obj(f"V_bristle{k}", [(0, 0, 0), (0.35 * math.cos(k * 2.09), 0.35 * math.sin(k * 2.09), 0.02),
                                     (0.7 * math.cos(k * 2.09 + 0.3), 0.7 * math.sin(k * 2.09 + 0.3), 0.0)], 0.02, M["rubber"], VC["brush"])

# ------------------------------------------------------------------ phone
PH = {}
PH["root"] = empty("P_root")
pb = obj_mesh(bpy.ops.mesh.primitive_cube_add, "P_body", M["phone"], size=1, location=(0, 0, 0.13)); pb.scale = (2.5, 5.0, 0.26)
add_bevel(pb, 0.3, 6); pb.parent = PH["root"]
scr_mat = bpy.data.materials.new("screen"); scr_mat.use_nodes = True; snt = scr_mat.node_tree
for n in list(snt.nodes): snt.nodes.remove(n)
out = snt.nodes.new("ShaderNodeOutputMaterial"); em = snt.nodes.new("ShaderNodeEmission"); img = snt.nodes.new("ShaderNodeTexImage")
mixs = snt.nodes.new("ShaderNodeMixShader"); gl = snt.nodes.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.05
fres = snt.nodes.new("ShaderNodeFresnel"); fres.inputs["IOR"].default_value = 1.5
snt.links.new(img.outputs["Color"], em.inputs["Color"]); snt.links.new(fres.outputs["Fac"], mixs.inputs["Fac"])
snt.links.new(em.outputs["Emission"], mixs.inputs[1]); snt.links.new(gl.outputs["BSDF"], mixs.inputs[2])
snt.links.new(mixs.outputs["Shader"], out.inputs["Surface"])
SCREENS = {k: bpy.data.images.load(os.path.join(BUILD, f"phone_{k}.png")) for k in ("lock", "notify", "call", "talk")}
img.image = SCREENS["lock"]; em.inputs["Strength"].default_value = 0.0
PH["img"], PH["em"] = img, em
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0.265)); scr = bpy.context.active_object; scr.name = "P_screen"
scr.scale = (2.05, 4.35, 1); scr.data.materials.append(scr_mat); scr.parent = PH["root"]


# ------------------------------------------------------------------ posing
POSE0 = dict(lean=0.0, nod=0.0, tilt=0.0, turn=0.0, hipL=0.0, hipR=0.0, kneeL=0.12, kneeR=0.12, spread=0.06,
             shL=0.0, shR=0.0, raiseL=0.25, raiseR=0.25, elbL=0.2, elbR=0.2, dz=0.0)


def P(**kw):
    p = dict(POSE0); p.update(kw); return p


def p_blend(a, b, u): return {k: lerp(a[k], b[k], u) for k in a}


def p_idle(t): return P(dz=0.008 * math.sin(t * 3), raiseL=0.25 + 0.03 * math.sin(t * 2), raiseR=0.25 + 0.03 * math.sin(t * 2 + 1),
                        nod=0.03 * math.sin(t * 1.7))


def p_run(t, f=3.0, amp=1.0):
    ph = t * f * 2 * math.pi; s = math.sin(ph)
    return P(lean=0.28 * amp, hipL=0.9 * s * amp, hipR=-0.9 * s * amp, kneeL=0.3 + 1.1 * max(0, -s) * amp, kneeR=0.3 + 1.1 * max(0, s) * amp,
             shL=-0.9 * s * amp, shR=0.9 * s * amp, raiseL=0.3, raiseR=0.3, elbL=1.3, elbR=1.3, dz=0.06 * abs(math.cos(ph)) * amp, nod=-0.1)


def p_wave(t, both=False):
    w = 0.35 * math.sin(t * 12)
    return P(raiseR=2.6 + w, elbR=0.3, raiseL=(2.6 - w) if both else 0.3, elbL=0.3 if both else 0.2, dz=0.03 * abs(math.sin(t * 6)))


def p_talk(t, e):
    return P(shR=0.6 + 0.2 * math.sin(t * 4), raiseR=0.5, elbR=1.0 + 0.3 * e, raiseL=0.3, nod=0.05 * math.sin(t * 5) + 0.06 * e,
             tilt=0.06 * math.sin(t * 2.3), dz=0.01 * e)


def kheed(pos, heading, pose, expr="happy", t=0.0, mouth=0.0, look=(0, 0), squash=0.0, heart=0.0, scale=1.0, blink=True):
    p = pose
    K["root"].location = Vector(pos) + Vector((0, 0, p["dz"]))
    K["root"].rotation_euler = (0, 0, heading)
    K["root"].scale = (scale * (1 + squash * 0.5), scale * (1 + squash * 0.5), scale * (1 - squash))
    Rl = Matrix.Rotation(p["lean"], 3, "X")
    hip = Vector((0, 0, HIP)); neck = hip + Rl @ Vector((0, 0, TORSO))
    set_curve(K["torso"], [hip, hip + Rl @ Vector((0, 0.0, TORSO * 0.5)), neck])
    down = Vector((0, 0, -1))
    for s, sg in (("L", 1), ("R", -1)):
        a, b = p["hip" + s], p["knee" + s]
        h0 = Vector((sg * p["spread"], 0, HIP))
        knee = h0 + Matrix.Rotation(a, 3, "X") @ (down * TH)
        foot = knee + Matrix.Rotation(a - b, 3, "X") @ (down * SH)
        set_curve(K["leg" + s], [h0, knee, foot]); K["leg" + s + "_end"].location = foot + Vector((0, -0.03, 0.0))
        K["leg" + s + "_end"].rotation_euler = (0, 0, 0)
        sh = hip + Rl @ Vector((sg * 0.06, 0, TORSO - 0.03))
        Ry = Matrix.Rotation(-sg * p["raise" + s], 3, "Y")
        up_d = Rl @ Matrix.Rotation(p["sh" + s], 3, "X") @ Ry @ down
        lo_d = Rl @ Matrix.Rotation(p["sh" + s] + p["elb" + s], 3, "X") @ Ry @ down
        elbow = sh + up_d * UA; hand = elbow + lo_d * LA
        set_curve(K["arm" + s], [sh, elbow, hand]); K["arm" + s + "_end"].location = hand
    K["head"].location = neck + Rl @ Vector((0, 0, NECK_TO_HEAD))
    K["head"].rotation_euler = (Rl @ Matrix.Rotation(p["nod"], 3, "X") @ Matrix.Rotation(p["tilt"], 3, "Y") @ Matrix.Rotation(p["turn"], 3, "Z")).to_euler()
    K["heart"].location = hip + Rl @ Vector((0, -0.06, TORSO * 0.62))
    K["heart"].rotation_euler = (p["lean"], 0, 0)
    hb = 1 + 0.12 * heart * max(0, math.sin(t * 9)) ** 8
    K["heart"].scale = (0.075 * hb,) * 3
    M["heart"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.2 * heart
    # face
    bl = blink and ((t % 3.2) < 0.09 or ((t + 1.3) % 5.1) < 0.08)
    eye_s = {"shock": 1.22, "determined": 0.82}.get(expr, 1.0)
    for s in ("L", "R"):
        K["eye" + s].scale = (eye_s, 1, 0.08 if bl else eye_s)
        K["iris" + s].location = (look[0] * 0.022, -0.035, look[1] * 0.02)
    by = {"shock": 0.165, "sad": 0.125, "determined": 0.112}.get(expr, 0.135)
    brot = {"sad": 0.35, "determined": -0.4}.get(expr, 0.0)
    K["browL"].location.z = K["browR"].location.z = by + 0.008 * math.sin(t * 7) * (mouth > 0.2)
    K["browL"].rotation_euler = (0, -brot, 0); K["browR"].rotation_euler = (0, brot, 0)
    open_ = mouth if mouth > 0.02 else (0.55 if expr == "shock" else 0)
    K["mouth"].hide_render = open_ <= 0.02; K["smile"].hide_render = open_ > 0.02
    K["mouth"].scale = (1.0 + 0.2 * open_, 0.45, 0.25 + 1.1 * open_)
    K["smile"].scale = (1, 1, -1 if expr == "sad" else 1)
    K["smile"].location.z = -0.155 if expr == "sad" else 0


def klip(pos, heading, t, hop=0.0, mouth=0.0, lean=0.0, squash=0.0, look=(0, 0)):
    C["root"].location = Vector(pos) + Vector((0, 0, max(0, hop)))
    C["root"].rotation_euler = (lean, 0, heading)
    C["body"].scale = (1 + squash * 0.4, 1 + squash * 0.4, 1 - squash)
    for s in ("L", "R"):
        j = 0.008 * math.sin(t * 23 + (s == "L"))   # googly jiggle
        C["pup" + s].location = (look[0] * 0.022 + j, -0.03, look[1] * 0.02 - abs(j))
    C["mouth"].hide_render = mouth < 0.03
    C["mouth"].scale = (1 + 0.2 * mouth, 0.4, 0.25 + 1.0 * mouth)


def hop_cycle(t, f=2.2, h=0.35):
    """paperclip hop (springy): returns height, squash."""
    ph = (t * f) % 1
    return h * math.sin(ph * math.pi), (0.25 * (1 - ph / 0.15) if ph < 0.15 else -0.12 * math.sin(ph * math.pi))


def vacuum(pos, heading, t, awake=0.0, angry=0.0, look_up=0.0):
    VC["root"].location = pos; VC["root"].rotation_euler = (0, 0, heading)
    M["led"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 18 * awake
    M["led_ring"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 6 * awake * (0.6 + 0.4 * math.sin(t * 6))
    for s, sg in (("L", 1), ("R", -1)):
        e = VC["eye" + s]
        e.rotation_euler = (0, sg * 0.35 * angry, 0)
        e.scale = (0.34, 0.08, 0.13 * (1 - 0.45 * angry) * max(0.15, awake) + 0.06 * look_up)
        e.location.z = 0.48 + 0.07 * look_up
    VC["brush"].rotation_euler = (0, 0, t * 14 * awake)


def phone(pos, screen="lock", bright=0.0):
    PH["root"].location = pos
    PH["img"].image = SCREENS[screen]; PH["em"].inputs["Strength"].default_value = bright


def lipsync(S, t, who):
    for ln in S["lines"]:
        if ln["spk"] == who and ln["a"] <= t < ln["z"]:
            e = ln["env"]; return e[min(int((t - ln["a"]) * FPS), len(e) - 1)]
    return 0.0


def talking(S, t, lid): return S["A"][lid] <= t < S["Z"][lid]


# ------------------------------------------------------------------ shots (director skill)
HEAD_Z = HIP + TORSO + NECK_TO_HEAD
PHONE_AT = Vector((-16.5, -1.0, 0))


def shot_land(t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    land, kland = 0.75, 1.0
    phone(PHONE_AT); vacuum((7, 4, 0), math.radians(-60), t, 0)
    if t < land:   # paper airplane (Kheed folded) glides in — rendered as Kheed curled, falling
        u = t / land
        pos = vlerp((-3.5, 2.5, 3.5), (0, 0, 0.6), ease_out(u))
        kheed(pos, -0.6, P(lean=0.9, raiseL=1.6, raiseR=1.6, elbL=0.2, elbR=0.2, hipL=1.4, hipR=1.4, kneeL=2.2, kneeR=2.2),
              "shock", t, squash=-0.15)
    else:
        u = seg(t, land, kland)
        z = (1 - u) ** 2 * 0.6
        sq = 0.3 * math.exp(-(t - kland) * 9) * math.sin((t - kland) * 25) if t > kland else -0.1
        if t < A["t2"]:
            pose = P(raiseL=1.2, raiseR=1.2, kneeL=0.7, kneeR=0.7, dz=0) if t < kland + 0.3 else p_idle(t)
            turn = 0.5 * math.sin((t - kland) * 2.2) * seg(t, kland + 0.4, kland + 0.8)
            pose["turn"] = turn
            kheed((0, 0, z), 0, pose, "shock" if t < kland + 0.4 else "happy", t, look=(math.sin(turn) * 3, 0.3), squash=sq)
        elif t < A["t3"]:
            u2 = seg(t, A["t2"], Z["t2"]); e = lipsync(S, t, "KHEED")
            if u2 < 0.45:   # looks at his hands
                pose = P(shL=1.3, shR=1.3, raiseL=0.35, raiseR=0.35, elbL=1.0 + 0.2 * math.sin(t * 8), elbR=1.0 + 0.2 * math.sin(t * 8 + 1), nod=0.35)
                kheed((0, 0, 0), 0, pose, "happy", t, mouth=e, look=(0, -1))
            else:          # little happy spin
                sp = smooth(seg(u2, 0.45, 0.95)) * 2 * math.pi
                kheed((0, 0, 0.12 * math.sin(seg(u2, 0.45, 0.95) * math.pi)), sp, p_wave(t, True), "happy", t, mouth=e, heart=0.3)
        else:
            u3 = seg(t, A["t3"], A["t3"] + 0.3)
            pose = p_idle(t); pose["turn"] = -0.7 * u3
            kheed((0, 0, 0), 0, pose, "shock" if t > Z["t3"] - 0.6 else "happy", t, look=(-2 * u3, 0))
    # Klip falls in, then hops
    ku = seg(t, 0.55, 1.25)
    if ku < 1:
        klip((lerp(-2.5, 0.85, ku), lerp(2.0, 0.35, ku), max(0, lerp(3, 0, ease_in(ku)))), lerp(-1.5, -0.3, ku), t, lean=1 - ku)
    else:
        h, sq = hop_cycle(t, 2.0, 0.25 if talking(S, t, "t3") else 0.0)
        e = lipsync(S, t, "KLIP")
        klip((0.85, 0.35, 0), -0.3 - (0.9 if t > A["t3"] else 0) * seg(t, A["t3"], A["t3"] + 0.3), t, h, e, squash=sq,
             look=(-1.5 if t < A["t3"] else 2, 0))
    # camera: high-ish wide as he lands -> push to a hero close-up on "I have hands!" -> two-shot
    if t < A["t2"]:
        u = smooth(seg(t, 0, A["t2"]))
        loc = vlerp((-2.2, -6.0, 2.2), (-0.9, -3.6, 0.9), u); at = vlerp((-0.5, 0, 0.9), (0.2, 0, 0.75), u); lens = 35
    elif t < A["t3"]:
        u = smooth(seg(t, A["t2"], A["t2"] + 1.2))
        loc = vlerp((-0.9, -3.6, 0.9), (-0.35, -2.3, 0.75), u); at = (0.05, 0, 0.72); lens = 40
    else:
        u = smooth(seg(t, A["t3"], A["t3"] + 0.6))
        loc = vlerp((-0.35, -2.3, 0.75), (0.2, -3.4, 0.8), u); at = vlerp((0.05, 0, 0.72), (0.5, 0.2, 0.6), u); lens = 38
    set_cam(loc, at, lens, 2.2, focus=(0.1, 0, 0.7), t=t)
    place_lights((0.3, 0, 0.6), loc)


def shot_vac(t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    wake = seg(t, 0.5, 1.1)
    hd = lerp(math.radians(10), math.radians(-60), smooth(seg(t, 1.0, 2.0)))   # turns to face the heroes
    jig = 0.04 * math.sin(t * 30) * seg(t, 0.5, 0.8) * (1 - seg(t, 0.8, 1.1))
    adv = smooth(seg(t, Z["t4b"] - 0.6, D)) * 1.2
    vpos = Vector((7 - adv * 0.87, 4 - adv * 0.5, jig))
    vacuum(vpos, hd, t, wake, angry=seg(t, A["t4b"], A["t4b"] + 0.4), look_up=0)
    phone(PHONE_AT)
    face_vac = math.radians(120)
    pose = p_idle(t); pose["lean"] = -0.08
    kheed((0, 0, 0), face_vac, pose, "shock", t, look=(0, 0.3))
    klip((-0.2, 0.75, 0), face_vac, t, 0, lipsync(S, t, "KLIP"), look=(0, 0.5))
    # over-the-shoulder: heroes soft in the foreground, the vacuum looms in focus
    u = smooth(seg(t, 0, D))
    loc = vlerp((-1.3, -1.3, 1.35), (-0.5, -0.9, 1.0), u)
    at = vlerp((6.2, 3.6, 0.35), (5.6, 3.2, 0.45), u)
    set_cam(loc, at, lerp(44, 52, u), 1.8, focus=vpos + Vector((0, 0, 0.5)), shake=0.01 * (t > Z["t4"]), t=t)
    place_lights((5, 3, 0.6), loc)


def chase_x(t, D):
    return lerp(0.0, -9.5, seg(t, 0.15, D)) if t > 0.15 else 0.0


def shot_chase(t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    kx = chase_x(t, D)
    start = seg(t, 0, 0.35)
    pose = p_blend(p_idle(t), p_run(t, 3.2), start)
    kheed((kx, 0, 0), lerp(0, -math.pi / 2, smooth(start)), pose, "shock", t, mouth=lipsync(S, t, "KHEED"), look=(0, 0))
    h, sq = hop_cycle(t, 3.4, 0.4)
    klip((kx + 0.9, 0.5, 0), -math.pi / 2, t, h, lipsync(S, t, "KLIP"), lean=-0.25, squash=sq, look=(1.5, 0))
    vx = lerp(5.2, kx + 3.4, smooth(seg(t, 0, 1.2)))
    vacuum((vx, 0.6, 0.02 * math.sin(t * 25)), -math.pi / 2, t, 1, angry=1)
    phone(PHONE_AT)
    # side tracking shot, low and fast, slight handheld shake
    loc = (kx + 1.4, -4.3, 1.0); at = (kx + 0.7, 0.3, 0.7)
    set_cam(loc, at, 30, 2.4, focus=(kx, 0, 0.6), shake=0.025, t=t)
    place_lights((kx, 0, 0.6), loc)


def shot_ride(t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    x0 = -9.5
    stop = seg(t, 0, 0.3)
    jump0 = A["t9"] - 0.5 if A["t9"] - 0.5 > Z["t8"] else Z["t8"]
    jump1 = jump0 + 0.55
    vx = lerp(x0 + 3.4, x0 + 1.2, smooth(seg(t, 0, jump0)))
    if t > jump1: vx = (x0 + 1.2) - (t - jump1) * 2.6
    vacuum((vx, 0.6, 0.01 * math.sin(t * 25)), -math.pi / 2, t, 1, angry=1 - seg(t, jump1, jump1 + 0.4), look_up=seg(t, jump1, jump1 + 0.4))
    top = Vector((vx + 0.2, 0.6, 0.74))
    if t < jump0:
        e = lipsync(S, t, "KHEED")
        pose = p_blend(p_run(t, 3.2, 1 - stop), p_talk(t, e), stop)
        pose["lean"] = -0.1 * stop
        kheed((x0, 0, 0), lerp(-math.pi / 2, math.pi / 2, smooth(seg(t, 0.1, 0.5))), pose, "determined", t, mouth=e, look=(0, 0))
        h, sq = hop_cycle(t, 3.0, 0.2)
        klip((x0 - 0.8, 0.2, 0), math.pi / 3, t, h, squash=sq, look=(1, 0))
    elif t < jump1:
        u = seg(t, jump0, jump1)
        pos = vlerp((x0, 0, 0), top, u) + Vector((0, 0, math.sin(u * math.pi) * 1.3))
        kheed(pos, math.pi / 2 - u * math.pi, P(**dict(P_JUMP)), "determined", t, squash=-0.1)
        klip(vlerp((x0 - 0.8, 0.2, 0), top + Vector((0.5, 0.3, 0)), u) + Vector((0, 0, math.sin(u * math.pi) * 1.0)), 0, t)
    else:
        surf = P(spread=0.13, hipL=0.4, hipR=-0.35, kneeL=0.7, kneeR=0.6, lean=0.15, raiseL=1.4 + 0.2 * math.sin(t * 5), raiseR=1.4 - 0.2 * math.sin(t * 5),
                 elbL=0.3, elbR=0.3, tilt=0.1 * math.sin(t * 3), dz=0.02 * math.sin(t * 9))
        kheed(top + Vector((0, 0, 0.05 * ease_out(seg(t, jump1, jump1 + 0.2)))), -math.pi / 2 + 0.25, surf, "happy", t, heart=0.4)
        klip(top + Vector((0.55, 0.35, 0)), -math.pi / 2, t, 0, lean=-0.2, look=(0, 1))
    # front three-quarter: vacuum charges toward camera
    if t < jump0:
        loc = (x0 + 1.0, -2.5, 0.95); at = (x0 + 0.2, 0.1, 0.7)
    else:
        cx = (x0 if t < jump1 else vx) - 3.4
        loc = (cx, -2.6, 1.5); at = ((x0 if t < jump1 else vx) + 0.2, 0.4, 1.0)
    set_cam(loc, at, 32, 2.6, focus=(x0 if t < jump1 else vx, 0.3, 0.8), shake=0.015 if t > jump1 else 0, t=t)
    place_lights(at, loc)


def shot_phone(t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    vx = PHONE_AT.x + 3.9
    vacuum((vx + 0.6 * math.exp(-t * 6) * math.cos(t * 20), 0.2, 0), -math.pi / 2 + 0.1, t, 1, 0, 1)
    scr_top = PHONE_AT + Vector((0, 0.2, 0.27))
    screen = "notify" if t > A["t11"] + 0.6 else "lock"
    phone(PHONE_AT, screen, 2.6 * seg(t, 0.4, 0.8))
    fl = seg(t, 0.1, 0.85)   # flip from vacuum onto phone screen
    if fl < 1:
        p0 = Vector((vx + 0.2, 0.6, 0.74))
        pos = vlerp(p0, scr_top, fl) + Vector((0, 0, math.sin(fl * math.pi) * 1.8))
        kheed(pos, -fl * 2 * math.pi, P(**dict(P_JUMP)), "shock", t)
    else:
        sq = 0.3 * math.exp(-(t - 0.85) * 8) * math.sin((t - 0.85) * 22)
        e = lipsync(S, t, "KHEED")
        if t < A["t11"]:
            pose = p_idle(t); pose["nod"] = -0.5    # looks UP at the owner
            kheed(scr_top, 0, pose, "happy", t, look=(0, 1.5), squash=sq)
        elif t < A["t12"]:
            jumpy = abs(math.sin((t - A["t11"]) * 7)) * 0.25
            kheed(scr_top + Vector((0, 0, jumpy)), 0, p_wave(t, True) if t < A["t11"] + 1.0 else
                  P(shL=0.9, raiseL=0.2, elbL=1.8, raiseR=2.9, elbR=0.2, nod=-0.45), "happy", t, mouth=e, look=(0, 1.5), heart=1.0)
        else:
            kheed(scr_top + Vector((0, 0, abs(math.sin(t * 6)) * 0.12)), 0, p_wave(t, True), "happy", t, look=(0, 1.5), heart=1.0)
    kl = seg(t, 0.4, 1.1)
    h, sq = hop_cycle(t, 2.5, 0.2)
    klip(vlerp((vx + 0.8, 0.95, 0.74), scr_top + Vector((0.75, -0.6, 0)), kl) + Vector((0, 0, math.sin(kl * math.pi) * 1.2)),
         0, t, h if kl >= 1 else 0, squash=sq if kl >= 1 else 0, look=(0, 1.5))
    # owner's POV from above: she leans down (camera descends), warm overhead light grows
    lean = smooth(seg(t, A["t12"] - 0.3, Z["t12"]))
    u = smooth(seg(t, 0, A["t11"]))
    loc = vlerp((PHONE_AT.x + 1.5, PHONE_AT.y - 6.5, 6.5), (PHONE_AT.x + 0.2, PHONE_AT.y - 3.6, 7.6), u)
    loc = loc.lerp(Vector((PHONE_AT.x + 0.1, PHONE_AT.y - 1.6, 4.2)), lean)
    at = scr_top + Vector((0, 0.3, 0.5))
    top.location = PHONE_AT + Vector((0, -3, 9)); aim(top, PHONE_AT); top.data.energy = 900 * seg(t, A["t11"], A["t12"])
    set_cam(loc, at, 35, 3.2, focus=scr_top + Vector((0, 0, 0.5)), shake=0.01 * (A["t12"] < t < A["t12"] + 0.5), t=t)
    place_lights(scr_top, loc)


def shot_call(t, S):
    A, Z, D = S["A"], S["Z"], S["D"]
    phone(PHONE_AT, "talk" if t > A["t14"] else "call", 2.6)
    vacuum((PHONE_AT.x + 5.5, 2.5, 0), -math.pi / 2 - 0.6, t, 0.25, 0, 1)   # tamed: just watching
    top.data.energy = 300
    kp = PHONE_AT + Vector((-0.65, -3.75, 0)); cp = PHONE_AT + Vector((0.65, -3.7, 0))
    hi5 = Z["t15"] - 0.1
    e = lipsync(S, t, "KHEED")
    if t < A["t15"]:   # sitting happily, swaying to the call
        pose = P(hipL=1.5, hipR=1.5, kneeL=1.5, kneeR=1.5, dz=-0.25, raiseL=0.5, raiseR=0.5, elbL=0.6, elbR=0.6,
                 tilt=0.12 * math.sin(t * 2.4), nod=-0.25)
        kheed(kp, -0.25, pose, "happy", t, look=(0.5, 1.5), heart=0.7)
    elif t < hi5 + 0.6:
        u = seg(t, hi5 - 0.3, hi5)
        pose = p_blend(p_idle(t), P(raiseL=2.6, elbL=0.2, raiseR=0.4, dz=0.05), u)
        kheed(kp, lerp(-0.25, 0.4, u), pose, "happy", t, look=(2, 0.5), heart=0.8)
    else:
        kheed(kp, lerp(0.4, 0, seg(t, hi5 + 0.6, hi5 + 1.0)), p_talk(t, e), "happy", t, mouth=e, look=(0, 0.2), heart=1.0)
    ke = lipsync(S, t, "KLIP")
    if t < A["t15"]:
        klip(cp, 0.3, t, 0, look=(-0.5, 1.5))
    else:
        u = seg(t, hi5 - 0.35, hi5)
        hh = math.sin(u * math.pi) * 0.7 if u < 1 else 0
        h, sq = hop_cycle(t, 2.0, 0.15)
        klip(cp + Vector((-0.25 * u, 0, 0)), lerp(0.3, -0.6, u), t, hh + (h if t < A["t15"] + 0.8 else 0), ke, squash=sq, look=(-2, 0.5))
    # three-quarter high shot with the glowing call screen behind them -> push-in close-up for the final line
    u = smooth(seg(t, A["t16"] - 0.3, A["t16"] + 1.2))
    loc = vlerp((PHONE_AT.x + 0.3, PHONE_AT.y - 7.0, 2.9), (kp.x - 0.15, kp.y - 2.2, 1.0), u)
    loc += Vector((math.sin(t * 0.4) * 0.3, 0, 0)) * (1 - u)
    at = vlerp(PHONE_AT + Vector((0, -2.2, 0.6)), kp + Vector((0, 0, HEAD_Z - 0.05)), u)
    set_cam(loc, at, lerp(32, 45, u), lerp(3.5, 1.8, u), focus=kp + Vector((0, 0, 0.6)), t=t)
    place_lights(kp + Vector((0.6, 0, 0.5)), loc)


SHOT_FN = dict(land=shot_land, vac=shot_vac, chase=shot_chase, ride=shot_ride, phone=shot_phone, call=shot_call)
P_JUMP = P(lean=0.15, hipL=1.2, hipR=0.6, kneeL=1.6, kneeR=1.3, raiseL=2.4, raiseR=2.3, elbL=0.3, elbR=0.3)


def render_to(path):
    scn.render.filepath = path
    bpy.ops.render.render(write_still=True)


def main():
    t0 = time.time()
    for name in SHOTS:
        S = SC[name]; fn = SHOT_FN[name]
        if STILLS:
            d = os.path.join(BUILD, "r3d_test"); os.makedirs(d, exist_ok=True)
            times = [(l["a"] + l["z"]) / 2 for l in S["lines"]] + [S["D"] - 0.1]
            for i, tt in enumerate(times):
                fn(tt, S); render_to(os.path.join(d, f"{name}_{i}.png"))
            print(name, "stills", time.time() - t0, flush=True)
            continue
        d = os.path.join(BUILD, "r3d", name); os.makedirs(d, exist_ok=True)
        n = int(math.ceil(S["D"] * FPS3D)) + 1
        for f in range(n):
            pth = os.path.join(d, f"{f:04d}.png")
            if os.path.exists(pth): continue
            fn(f / FPS3D, S); render_to(pth)
            if f % 15 == 0: print(f"{name} {f}/{n}  {time.time() - t0:.0f}s", flush=True)
    print("3D done", time.time() - t0)


main()
