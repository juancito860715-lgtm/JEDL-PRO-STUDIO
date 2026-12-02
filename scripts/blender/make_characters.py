#!/usr/bin/env python3
"""Build two fully procedural, skinned Blender characters and save a render-ready scene."""
from __future__ import annotations
import argparse
import json
import math
import pathlib
import sys

import bpy
from mathutils import Euler

FPS = 30
ACTION_FRAMES = 60
CHARACTERS = (
    {"id": "EMBER", "x": -1.25, "scale": 1.0, "height": 2.25,
     "body": (0.12, 0.36, 0.62, 1), "accent": (0.95, 0.32, 0.08, 1), "skin": (0.72, 0.39, 0.22, 1)},
    {"id": "MINT", "x": 1.25, "scale": 0.88, "height": 1.95,
     "body": (0.08, 0.52, 0.40, 1), "accent": (0.98, 0.72, 0.12, 1), "skin": (0.48, 0.27, 0.16, 1)},
)
BONE_NAMES = ("root", "spine", "head", "upper_arm.L", "forearm.L",
              "upper_arm.R", "forearm.R", "thigh.L", "shin.L", "thigh.R", "shin.R")


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    return parser.parse_args(argv)


def material(name, color, metallic=0.0, roughness=0.65):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = color
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = color
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def add_sphere_part(parts, name, location, scale, bone, mat, segments=16, rings=8):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, radius=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    group = obj.vertex_groups.new(name=bone)
    group.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    parts.append(obj)


def build_rig(spec):
    x, s = spec["x"], spec["scale"]
    arm_data = bpy.data.armatures.new(f'{spec["id"]}_Skeleton')
    rig = bpy.data.objects.new(f'{spec["id"]}_RIG', arm_data)
    bpy.context.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    positions = {
        "root": ((x, 0, 0.08*s), (x, 0, 0.48*s), None),
        "spine": ((x, 0, 0.48*s), (x, 0, 1.34*s), "root"),
        "head": ((x, 0, 1.34*s), (x, 0, 1.83*s), "spine"),
        "upper_arm.L": ((x-0.25*s, 0, 1.25*s), (x-0.55*s, 0, 0.88*s), "spine"),
        "forearm.L": ((x-0.55*s, 0, 0.88*s), (x-0.70*s, 0, 0.56*s), "upper_arm.L"),
        "upper_arm.R": ((x+0.25*s, 0, 1.25*s), (x+0.55*s, 0, 0.88*s), "spine"),
        "forearm.R": ((x+0.55*s, 0, 0.88*s), (x+0.70*s, 0, 0.56*s), "upper_arm.R"),
        "thigh.L": ((x-0.16*s, 0, 0.52*s), (x-0.18*s, 0, 0.27*s), "root"),
        "shin.L": ((x-0.18*s, 0, 0.27*s), (x-0.18*s, 0, 0.06*s), "thigh.L"),
        "thigh.R": ((x+0.16*s, 0, 0.52*s), (x+0.18*s, 0, 0.27*s), "root"),
        "shin.R": ((x+0.18*s, 0, 0.27*s), (x+0.18*s, 0, 0.06*s), "thigh.R"),
    }
    for name in BONE_NAMES:
        head, tail, parent = positions[name]
        bone = arm_data.edit_bones.new(name)
        bone.head, bone.tail = head, tail
        if parent:
            bone.parent = arm_data.edit_bones[parent]
            bone.use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")
    rig.select_set(False)

    body_mat = material(f'{spec["id"]}_Body', spec["body"])
    accent_mat = material(f'{spec["id"]}_Accent', spec["accent"], 0.05)
    skin_mat = material(f'{spec["id"]}_Skin', spec["skin"])
    parts = []
    add_sphere_part(parts, f'{spec["id"]}_Torso', (x, 0, 0.91*s), (0.34*s, 0.22*s, 0.48*s), "spine", body_mat)
    add_sphere_part(parts, f'{spec["id"]}_Head', (x, 0, 1.62*s), (0.25*s, 0.23*s, 0.28*s), "head", skin_mat)
    for side, sign in (("L", -1), ("R", 1)):
        add_sphere_part(parts, f'{spec["id"]}_UpperArm_{side}', (x+sign*0.42*s, 0, 1.12*s), (0.14*s, 0.15*s, 0.34*s), f"upper_arm.{side}", body_mat)
        add_sphere_part(parts, f'{spec["id"]}_Forearm_{side}', (x+sign*0.62*s, 0, 0.72*s), (0.12*s, 0.13*s, 0.27*s), f"forearm.{side}", skin_mat)
        add_sphere_part(parts, f'{spec["id"]}_Thigh_{side}', (x+sign*0.16*s, 0, 0.40*s), (0.16*s, 0.17*s, 0.24*s), f"thigh.{side}", accent_mat)
        add_sphere_part(parts, f'{spec["id"]}_Shin_{side}', (x+sign*0.18*s, 0, 0.16*s), (0.12*s, 0.13*s, 0.16*s), f"shin.{side}", body_mat)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    mesh = bpy.context.object
    mesh.name = f'{spec["id"]}_SkinnedMesh'
    modifier = mesh.modifiers.new("CharacterSkin", "ARMATURE")
    modifier.object = rig
    mesh.parent = rig
    mesh.matrix_parent_inverse = rig.matrix_world.inverted()
    rig.select_set(True)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = rig

    actions = []
    for action_name in ("idle", "gesture", "walk"):
        action = bpy.data.actions.new(f'{spec["id"]}_{action_name}')
        rig.animation_data_create()
        rig.animation_data.action = action
        for pose_bone in rig.pose.bones:
            pose_bone.rotation_mode = "XYZ"
        for frame in (1, ACTION_FRAMES // 2, ACTION_FRAMES):
            bpy.context.scene.frame_set(frame)
            for pose_bone in rig.pose.bones:
                pose_bone.rotation_euler = (0.0, 0.0, 0.0)
            if action_name == "idle":
                rig.pose.bones["spine"].rotation_euler[1] = 0.035 * math.sin(frame*math.pi/14)
                rig.pose.bones["head"].rotation_euler[1] = -0.02 * math.sin(frame*math.pi/14)
            elif action_name == "gesture":
                pulse = math.sin((frame-1)/(ACTION_FRAMES-1)*math.pi)
                rig.pose.bones["upper_arm.R"].rotation_euler[1] = -0.85*pulse
                rig.pose.bones["forearm.R"].rotation_euler[1] = -0.45*pulse
                rig.pose.bones["spine"].rotation_euler[1] = 0.12*pulse
            else:
                phase = (frame-1)/(ACTION_FRAMES-1)*2*math.pi
                rig.pose.bones["thigh.L"].rotation_euler[1] = 0.42*math.sin(phase)
                rig.pose.bones["thigh.R"].rotation_euler[1] = -0.42*math.sin(phase)
                rig.pose.bones["upper_arm.L"].rotation_euler[1] = -0.25*math.sin(phase)
                rig.pose.bones["upper_arm.R"].rotation_euler[1] = 0.25*math.sin(phase)
            for bone in rig.pose.bones:
                bone.keyframe_insert(data_path="rotation_euler", frame=frame, group=bone.name)
        if action.fcurves:
            for curve in action.fcurves:
                for key in curve.keyframe_points:
                    key.interpolation = "BEZIER"
        actions.append(action.name)
        track = rig.animation_data.nla_tracks.new()
        track.name = action.name
        strip = track.strips.new(action.name, 1, action)
        strip.action_frame_start = 1
        strip.action_frame_end = ACTION_FRAMES
        rig.animation_data.action = None
    return {"id": spec["id"], "rig": rig.name, "mesh": mesh.name, "actions": actions}


def setup_scene():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.frame_start, scene.frame_end = 1, 60
    scene.render.image_settings.file_format = "PNG"
    if scene.world is None:
        scene.world = bpy.data.worlds.new("ProceduralWorld")
    scene.world.color = (0.025, 0.035, 0.08)
    floor_mat = material("Stage_Navy", (0.025, 0.045, 0.10, 1), roughness=0.9)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.03))
    bpy.context.object.name = "ProceduralStage"
    bpy.context.object.data.materials.append(floor_mat)
    bpy.ops.object.camera_add(location=(0, -8.8, 2.5), rotation=(math.radians(78), 0, 0))
    camera = bpy.context.object
    camera.name = "StudioCamera"
    camera.data.lens = 48
    scene.camera = camera
    bpy.ops.object.light_add(type="AREA", location=(-3, -4, 6))
    key = bpy.context.object
    key.name = "KeyLight"
    key.data.energy = 850
    key.data.shape = "DISK"
    key.data.size = 5
    key.rotation_euler = (math.radians(25), 0, math.radians(-25))
    bpy.ops.object.light_add(type="AREA", location=(4, 1, 4))
    fill = bpy.context.object
    fill.name = "FillLight"
    fill.data.energy = 500
    fill.data.size = 4
    fill.rotation_euler = (math.radians(35), 0, math.radians(145))
    scene.view_settings.view_transform = "Standard"


def main():
    args = parse_args()
    out = pathlib.Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    setup_scene()
    characters = [build_rig(spec) for spec in CHARACTERS]
    scene = bpy.context.scene
    scene.frame_set(1)
    # Export only the two rigged characters; keep stage/camera/lights in the .blend.
    bpy.ops.object.select_all(action="DESELECT")
    for obj in bpy.data.objects:
        if obj.name.endswith("_RIG") or obj.name.endswith("_SkinnedMesh"):
            obj.select_set(True)
    bpy.context.view_layer.objects.active = bpy.data.objects["EMBER_RIG"]
    operator_props = set(bpy.ops.export_scene.gltf.get_rna_type().properties.keys())
    export_options = {
        "filepath": str(out / "characters.glb"),
        "export_format": "GLB",
        "export_animations": True,
        "export_skins": True,
        "export_nla_strips": True,
        "export_force_sampling": True,
        "export_frame_step": 1,
        "export_apply": True,
        "export_materials": "EXPORT",
        "export_yup": True,
        "use_selection": True,
    }
    missing_options = sorted(set(export_options) - operator_props)
    if missing_options:
        raise RuntimeError(f"GLTF_EXPORT_OPTIONS_UNAVAILABLE:{missing_options}")
    bpy.ops.export_scene.gltf(**export_options)
    # Keep the .blend preview neutral; the GLB already contains the three exported NLA clips.
    for rig_obj in (bpy.data.objects["EMBER_RIG"], bpy.data.objects["MINT_RIG"]):
        if rig_obj.animation_data:
            for track in rig_obj.animation_data.nla_tracks:
                track.mute = True
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "characters.blend"))
    report = {
        "schema_version": "1.0.0",
        "blender_version": bpy.app.version_string,
        "fps": FPS,
        "characters": characters,
        "actions_per_character": 3,
        "action_duration_frames": ACTION_FRAMES,
        "scene_file": "characters.blend",
    }
    (out / "characters-build.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print("BLENDER_CHARACTERS_BUILD_OK")
    print(json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
