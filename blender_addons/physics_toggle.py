bl_info = {
    "name": "一鍵物理開關 (Physics One-Click Toggle)",
    "author": "skhuang",
    "version": (1, 0, 0),
    "blender": (2, 93, 0),
    "location": "3D 視圖 > 側邊欄 (N) > 物理開關 ；快捷鍵 Alt+Shift+P / Alt+Shift+O",
    "description": "一鍵開啟場景中所有物理效果並播放；一鍵關閉並回到物理模擬前的初始狀態",
    "category": "Physics",
}

import bpy

# 會被一鍵開關的物理類修改器
PHYSICS_MODIFIER_TYPES = {
    "CLOTH",
    "SOFT_BODY",
    "FLUID",
    "DYNAMIC_PAINT",
    "PARTICLE_SYSTEM",
    "COLLISION",
    "OCEAN",
    "EXPLODE",
}

SNAPSHOT_KEY = "_physics_toggle_init_matrix"
FORCE_KEY = "_physics_toggle_field_strength"


def _physics_modifiers(obj):
    return [m for m in getattr(obj, "modifiers", []) if m.type in PHYSICS_MODIFIER_TYPES]


def _has_physics(obj):
    return bool(
        _physics_modifiers(obj)
        or getattr(obj, "rigid_body", None)
        or (getattr(obj, "field", None) and obj.field.type != "NONE")
    )


def _is_playing(context):
    screen = context.screen
    return bool(screen and screen.is_animation_playing)


def _set_modifiers(obj, state):
    for mod in _physics_modifiers(obj):
        mod.show_viewport = state
        mod.show_render = state


def _set_force_field(obj, state):
    field = getattr(obj, "field", None)
    if not field or field.type == "NONE":
        return
    if state:
        if FORCE_KEY in obj:
            field.strength = obj[FORCE_KEY]
            del obj[FORCE_KEY]
    elif FORCE_KEY not in obj:
        obj[FORCE_KEY] = field.strength
        field.strength = 0.0


def take_snapshot(scene):
    """記錄所有物理物件的初始變換（在物理開始前）。"""
    for obj in scene.objects:
        if _has_physics(obj):
            obj[SNAPSHOT_KEY] = [v for row in obj.matrix_world for v in row]


def restore_snapshot(scene):
    """把物件變換還原成開啟物理前的狀態。"""
    from mathutils import Matrix

    for obj in scene.objects:
        if SNAPSHOT_KEY in obj:
            flat = list(obj[SNAPSHOT_KEY])
            obj.matrix_world = Matrix([flat[i:i + 4] for i in range(0, 16, 4)])
            del obj[SNAPSHOT_KEY]


def reset_caches(scene):
    """讓未烘焙的模擬快取失效，下次播放會從頭重新計算。"""
    rbw = scene.rigidbody_world
    if rbw and rbw.point_cache and not rbw.point_cache.is_baked:
        # 改變 frame_start 再改回來，會讓剛體快取標記為過期
        start = rbw.point_cache.frame_start
        rbw.point_cache.frame_start = start + 1
        rbw.point_cache.frame_start = start


def enable_physics(context):
    scene = context.scene
    if scene.physics_toggle_active:
        return 0

    # 先回到起始幀，確保快照是「模擬前」的狀態
    scene.frame_set(scene.frame_start)
    take_snapshot(scene)
    reset_caches(scene)

    count = 0
    if scene.rigidbody_world:
        scene.rigidbody_world.enabled = True
    for obj in scene.objects:
        if not _has_physics(obj):
            continue
        _set_modifiers(obj, True)
        _set_force_field(obj, True)
        count += 1

    scene.physics_toggle_active = True
    scene.frame_set(scene.frame_start)
    return count


def disable_physics(context):
    scene = context.scene

    # 1. 停止播放
    if _is_playing(context):
        bpy.ops.screen.animation_cancel(restore_frame=False)

    # 2. 回到起始幀（模擬會自動重置到第一幀的狀態）
    scene.frame_set(scene.frame_start)

    # 3. 關閉所有物理效果
    count = 0
    if scene.rigidbody_world:
        scene.rigidbody_world.enabled = False
    for obj in scene.objects:
        if not _has_physics(obj):
            continue
        _set_modifiers(obj, False)
        _set_force_field(obj, False)
        count += 1

    # 4. 還原初始變換並清掉未烘焙的快取
    restore_snapshot(scene)
    reset_caches(scene)

    scene.physics_toggle_active = False
    scene.frame_set(scene.frame_start)
    return count


class PHYSTOGGLE_OT_enable(bpy.types.Operator):
    """開啟場景中所有物理效果並開始播放"""
    bl_idname = "physics_toggle.enable"
    bl_label = "開啟所有物理"
    bl_options = {"REGISTER", "UNDO"}

    play: bpy.props.BoolProperty(name="自動播放", default=True)

    def execute(self, context):
        count = enable_physics(context)
        if self.play and context.screen and not _is_playing(context):
            bpy.ops.screen.animation_play()
        self.report({"INFO"}, f"已開啟物理效果（{count} 個物件）")
        return {"FINISHED"}


class PHYSTOGGLE_OT_disable(bpy.types.Operator):
    """停止並關閉所有物理效果，模型回到初始狀態"""
    bl_idname = "physics_toggle.disable"
    bl_label = "關閉物理並重置"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        count = disable_physics(context)
        self.report({"INFO"}, f"已關閉物理效果並重置（{count} 個物件）")
        return {"FINISHED"}


class PHYSTOGGLE_PT_panel(bpy.types.Panel):
    bl_label = "一鍵物理開關"
    bl_idname = "PHYSTOGGLE_PT_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "物理開關"

    def draw(self, context):
        layout = self.layout
        scene = context.scene
        active = scene.physics_toggle_active

        box = layout.box()
        box.label(
            text="狀態：物理運作中" if active else "狀態：已關閉（初始狀態）",
            icon="PLAY" if active else "PAUSE",
        )

        col = layout.column(align=True)
        col.scale_y = 1.6
        row = col.row(align=True)
        row.enabled = not active
        row.operator(PHYSTOGGLE_OT_enable.bl_idname, icon="PHYSICS")
        col.operator(PHYSTOGGLE_OT_disable.bl_idname, icon="LOOP_BACK")

        layout.label(text="快捷鍵：Alt+Shift+P 開 / Alt+Shift+O 關")


classes = (PHYSTOGGLE_OT_enable, PHYSTOGGLE_OT_disable, PHYSTOGGLE_PT_panel)
addon_keymaps = []


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.Scene.physics_toggle_active = bpy.props.BoolProperty(default=False)

    wm = bpy.context.window_manager
    kc = wm.keyconfigs.addon if wm else None
    if kc:
        km = kc.keymaps.new(name="3D View", space_type="VIEW_3D")
        kmi = km.keymap_items.new(PHYSTOGGLE_OT_enable.bl_idname, "P", "PRESS", alt=True, shift=True)
        addon_keymaps.append((km, kmi))
        kmi = km.keymap_items.new(PHYSTOGGLE_OT_disable.bl_idname, "O", "PRESS", alt=True, shift=True)
        addon_keymaps.append((km, kmi))


def unregister():
    for km, kmi in addon_keymaps:
        km.keymap_items.remove(kmi)
    addon_keymaps.clear()
    del bpy.types.Scene.physics_toggle_active
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
