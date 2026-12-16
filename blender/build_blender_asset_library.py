#!/usr/bin/env python3
"""
Run inside Blender 4.2+ / 5.2+ headless:
  blender --background --factory-startup --python build_blender_asset_library.py -- <out_dir>

Builds:
  - <out_dir>/blender_assets.cats.txt (5 clean catalogs under Cyber-Tokyo PBR/)
  - <out_dir>/cyber_tokyo_2k_pbr.blend (50 Principled BSDF materials marked as Assets with previews + relative //textures/ paths)
"""
import json
import os
import sys
import uuid
from pathlib import Path
import bpy

PACK_ROOT = Path("/Users/ilyapetrovi4/Projects/aiboom-assets/packs/cyber-tokyo-2k-pbr-v1")
MANIFEST_PATH = PACK_ROOT / "manifest.json"

CAT_MAP = {
    "01_Wet_Asphalt_Roads": ("Cyber-Tokyo PBR/01 Wet Asphalt & Roads", "01 Wet Asphalt & Roads"),
    "02_Concrete_Walls_Alleys": ("Cyber-Tokyo PBR/02 Concrete Walls & Alleys", "02 Concrete Walls & Alleys"),
    "03_Neon_Glass_Signage": ("Cyber-Tokyo PBR/03 Neon Glass & Signage", "03 Neon Glass & Signage"),
    "04_Metal_Shutters_Industrial": ("Cyber-Tokyo PBR/04 Metal Shutters & Industrial", "04 Metal Shutters & Industrial"),
    "05_Roof_Tiles_Wood_Detail": ("Cyber-Tokyo PBR/05 Roof Tiles, Wood & Detail", "05 Roof Tiles, Wood & Detail"),
}


def deterministic_uuid(name: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"aiboom.ai/cyber-tokyo-2k-pbr/{name}"))


def main():
    argv = sys.argv
    if "--" in argv:
        out_dir = Path(argv[argv.index("--") + 1]).resolve()
    else:
        out_dir = (PACK_ROOT / "blender_asset_library").resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    tex_root = out_dir / "textures"
    thumbs_dir = out_dir / "_thumbs_tmp"

    manifest = json.loads(MANIFEST_PATH.read_text())

    # 1. Write blender_assets.cats.txt
    cat_uuids = {}
    root_uuid = deterministic_uuid("root")
    lines = [
        "VERSION 1",
        "",
        f"{root_uuid}:Cyber-Tokyo PBR:Cyber-Tokyo PBR",
    ]
    for cat_key, (cat_path, simple_name) in CAT_MAP.items():
        u = deterministic_uuid(cat_key)
        cat_uuids[cat_key] = u
        lines.append(f"{u}:{cat_path}:{simple_name}")
    (out_dir / "blender_assets.cats.txt").write_text("\n".join(lines) + "\n")

    # 2. Clean default scene
    bpy.ops.wm.read_factory_settings(use_empty=True)
    blend_path = out_dir / "cyber_tokyo_2k_pbr.blend"

    # Save empty blend first so bpy.path.relpath resolves cleanly to out_dir
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path))

    created = 0
    for m in manifest["materials"]:
        cat = m["category"]
        slug = m["slug"]
        mat_name = f"CT_{m['id']:02d}_{m['name']}"

        albedo_p = tex_root / cat / f"{slug}_albedo.png"
        normal_p = tex_root / cat / f"{slug}_normal.png"
        rough_p = tex_root / cat / f"{slug}_roughness.png"
        if not albedo_p.exists():
            print(f"SKIP missing: {albedo_p}")
            continue

        mat = bpy.data.materials.new(name=mat_name)
        mat.use_nodes = True
        mat.use_fake_user = True
        nt = mat.node_tree
        nt.nodes.clear()

        out_node = nt.nodes.new("ShaderNodeOutputMaterial")
        out_node.location = (600, 0)

        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.location = (260, 0)
        bsdf.inputs["Metallic"].default_value = float(m.get("metallic", 0.0))
        wetness = float(m.get("wetness", 0.7))
        if "Coat Weight" in bsdf.inputs:
            bsdf.inputs["Coat Weight"].default_value = round(max(0.0, (wetness - 0.45) * 0.65), 3)
        if "Coat Roughness" in bsdf.inputs:
            bsdf.inputs["Coat Roughness"].default_value = 0.08
        nt.links.new(bsdf.outputs["BSDF"], out_node.inputs["Surface"])

        tex_coord = nt.nodes.new("ShaderNodeTexCoord")
        tex_coord.location = (-860, 0)
        mapping = nt.nodes.new("ShaderNodeMapping")
        mapping.location = (-640, 0)
        nt.links.new(tex_coord.outputs["UV"], mapping.inputs["Vector"])

        # Albedo
        tex_albedo = nt.nodes.new("ShaderNodeTexImage")
        tex_albedo.location = (-360, 280)
        img_a = bpy.data.images.load(str(albedo_p), check_existing=True)
        img_a.colorspace_settings.name = "sRGB"
        img_a.filepath = f"//textures/{cat}/{slug}_albedo.png"
        tex_albedo.image = img_a
        nt.links.new(mapping.outputs["Vector"], tex_albedo.inputs["Vector"])
        nt.links.new(tex_albedo.outputs["Color"], bsdf.inputs["Base Color"])

        # Roughness
        if rough_p.exists():
            tex_rough = nt.nodes.new("ShaderNodeTexImage")
            tex_rough.location = (-360, 0)
            img_r = bpy.data.images.load(str(rough_p), check_existing=True)
            img_r.colorspace_settings.name = "Non-Color"
            img_r.filepath = f"//textures/{cat}/{slug}_roughness.png"
            tex_rough.image = img_r
            nt.links.new(mapping.outputs["Vector"], tex_rough.inputs["Vector"])
            nt.links.new(tex_rough.outputs["Color"], bsdf.inputs["Roughness"])

        # Normal
        if normal_p.exists():
            tex_norm = nt.nodes.new("ShaderNodeTexImage")
            tex_norm.location = (-360, -280)
            img_n = bpy.data.images.load(str(normal_p), check_existing=True)
            img_n.colorspace_settings.name = "Non-Color"
            img_n.filepath = f"//textures/{cat}/{slug}_normal.png"
            tex_norm.image = img_n
            nt.links.new(mapping.outputs["Vector"], tex_norm.inputs["Vector"])

            norm_map = nt.nodes.new("ShaderNodeNormalMap")
            norm_map.location = (-40, -280)
            norm_map.inputs["Strength"].default_value = 1.0
            nt.links.new(tex_norm.outputs["Color"], norm_map.inputs["Color"])
            nt.links.new(norm_map.outputs["Normal"], bsdf.inputs["Normal"])

        # Mark as Blender Asset with rich metadata
        mat.asset_mark()
        ad = mat.asset_data
        ad.catalog_id = cat_uuids[cat]
        ad.author = "aiboom AI Studio (https://aiboom.ai)"
        ad.license = "CC0-1.0"
        ad.copyright = "CC0-1.0 Public Domain — Free pack by aiboom.ai"
        ad.description = (
            f"{m['name']} — Seamless 2K Cyber-Tokyo PBR Material (Albedo + Normal + Roughness). "
            "Free CC0 pack by aiboom.ai — generate your own custom 2K textures in 10 seconds with the free aiboom AI Studio plugin."
        )
        for tag in ["Cyber-Tokyo", "PBR", "2K", "Seamless", "CC0", "Rain", "aiboom", cat.split("_", 1)[1]]:
            ad.tags.new(tag)

        # Load crisp 256x256 custom preview thumbnail if prepared
        thumb_p = thumbs_dir / f"{slug}.png"
        if thumb_p.exists():
            try:
                with bpy.context.temp_override(id=mat):
                    bpy.ops.ed.lib_id_load_custom_preview(filepath=str(thumb_p))
            except Exception as exc:
                print(f"Preview load note for {slug}: {exc}")

        created += 1

    bpy.ops.wm.save_as_mainfile(filepath=str(blend_path), compress=True)
    print(f"SUCCESS: Built {blend_path} with {created} marked Asset materials!")


if __name__ == "__main__":
    main()
