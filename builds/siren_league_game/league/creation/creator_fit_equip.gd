class_name CreatorFitEquip
extends RefCounted
## Creator-slot equip for permanently fitted pieces (Dec 16 fix list).
## DEFAULT BASE FIT first per body, wear variants labeled, default always
## gettable back to. Equip = fitted shell worn on the model (remapped to
## her skeleton, exact weights) + body-hide swap (her own body minus the
## garment region, her own materials copied on). Remove restores body.
## No side-preview-only equip, no primitives, no unfitted piece equips.
const SpawnWiringLib := preload("res://league/systems/spawn_wiring.gd")

var holder: Node3D
var inst: Node3D
var skel: Skeleton3D
var girl: String
var registry: Dictionary = {}
var equipped: Dictionary = {}  # slot -> {id, fit, node, hide_node}
var body_meshes: Array = []    # original body MeshInstance3D list
var body_mats: Array = []      # their materials, copied onto hide mesh
var body_mat_by_name: Dictionary = {}  # name -> material (index copy broke
                                       # when a hide slot emptied: white patch)

func setup(p_holder: Node3D, p_inst: Node3D, p_skel: Skeleton3D,
		p_girl: String, registry_path: String) -> void:
	holder = p_holder; inst = p_inst; skel = p_skel; girl = p_girl
	var f := FileAccess.open(registry_path, FileAccess.READ)
	if f: registry = JSON.parse_string(f.get_as_text())
	_find_body(inst)
	for mi in body_meshes:
		var mats := []
		for si in mi.mesh.get_surface_count():
			mats.append(mi.get_active_material(si))
		body_mats.append(mats)
		for m in mats:
			if m != null and m.resource_name != "":
				body_mat_by_name[m.resource_name] = m

func _find_body(node: Node) -> void:
	if node is MeshInstance3D:
		var n := String(node.name).to_lower()
		if "body" in n and not ("hair" in n or "lash" in n):
			body_meshes.append(node)
	for c in node.get_children(): _find_body(c)

func _find_meshes(node: Node, out: Array) -> void:
	if node is MeshInstance3D: out.append(node)
	for c in node.get_children(): _find_meshes(c, out)

func _load_glb(path: String) -> Node3D:
	var doc := GLTFDocument.new(); var state := GLTFState.new()
	if doc.append_from_file(path, state) != OK: return null
	return doc.generate_scene(state) as Node3D

## Items for a slot, DEFAULT BASE FIT first, variants after, labeled.
func slot_items(slot: String) -> Array:
	var items: Array = []
	var slots: Dictionary = registry.get("creator_slots", {})
	if slots.has(slot):
		for it in slots[slot].get("items", []):
			if String(it.get("girl", "")) == girl: items.append(it)
	items.sort_custom(func(a, b): return String(a.get("fit", "")).begins_with("DEFAULT") and not String(b.get("fit", "")).begins_with("DEFAULT"))
	return items

func equip(slot: String, item: Dictionary) -> bool:
	if equipped.has(slot): remove(slot)
	var glb := String(item.get("glb", ""))
	var node := _load_glb(glb)
	if node == null: return false
	holder.add_child(node)
	SpawnWiringLib.remap_gear(node, skel, glb)
	equipped[slot] = {"id": item.get("id", ""), "fit": item.get("fit", ""),
		"node": node, "item": item}
	_refresh_hide()
	print("EQUIP ", slot, " ", item.get("id", ""), " fit=", item.get("fit", ""),
		" body_hide=", hide_node != null)
	return true

var hide_node: Node3D = null
## One shared body-hide for the whole equipped set (union region), so
## pieces never stack overlapping bodies. Registry key: sorted slots.
func _refresh_hide() -> void:
	if hide_node != null:
		hide_node.queue_free(); hide_node = null
	if equipped.is_empty():
		for mi in body_meshes: mi.visible = true
		return
	var slots: Array = equipped.keys(); slots.sort()
	var key := "+".join(slots)
	var unions: Dictionary = registry.get("body_hide_unions", {})
	var path := ""
	# cut-aware union: equipped top/bottom items carry their own cut union
	var ukey := "union_" + key.replace("+", "_")
	for slot in slots:
		var cand := String(equipped[slot].item.get(ukey, ""))
		if cand != "": path = cand
	if path == "":
		path = String(unions.get(girl + ":" + key, ""))
	if path == "" and equipped.size() == 1:
		path = String(equipped[slots[0]].item.get("body_hide_glb", ""))
	if path == "":
		for mi in body_meshes: mi.visible = true
		return
	hide_node = _load_glb(path)
	if hide_node == null: return
	holder.add_child(hide_node)
	SpawnWiringLib.remap_gear(hide_node, skel, path)
	_apply_body_mats(hide_node)
	for mi in body_meshes: mi.visible = false

func _apply_body_mats(hide_node: Node) -> void:
	var meshes: Array = []; _find_meshes(hide_node, meshes)
	for mi in meshes:
		# copy her own body materials BY NAME (hide GLBs keep original
		# material names; surface-index copy shifted when a slot emptied
		# and painted the butt white). Index fallback only if unnamed.
		var src: Array = body_mats[0] if body_mats.size() > 0 else []
		for si in mi.mesh.get_surface_count():
			var cur: Material = mi.get_active_material(si)
			var nm: String = cur.resource_name if cur != null else ""
			# glTF import may suffix duplicates; strip trailing _<n>
			var base: String = nm
			var us: int = base.rfind("_")
			if us > 0 and base.substr(us + 1).is_valid_int():
				base = base.substr(0, us)
			if body_mat_by_name.has(nm):
				mi.set_surface_override_material(si, body_mat_by_name[nm])
			elif body_mat_by_name.has(base):
				mi.set_surface_override_material(si, body_mat_by_name[base])
			elif si < src.size() and src[si] != null:
				mi.set_surface_override_material(si, src[si])

func remove(slot: String) -> void:
	if not equipped.has(slot): return
	var e: Dictionary = equipped[slot]
	if e.node: e.node.queue_free()
	equipped.erase(slot)
	_refresh_hide()
	print("REMOVE ", slot)

func equipped_label() -> String:
	var parts: Array = []
	for slot in equipped:
		parts.append(slot + ": " + String(equipped[slot].fit))
	return " | ".join(parts) if parts.size() > 0 else "bare body default"
