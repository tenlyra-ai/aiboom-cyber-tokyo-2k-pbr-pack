"""
Unreal Engine 5 Auto-Importer for 50 Seamless 2K Cyber-Tokyo Rain & Neon PBR Materials (CC0).
Run via: Tools -> Execute Python Script inside Unreal Engine 5.3 / 5.4 / 5.5+.

Automatically:
  1. Imports all 150 2K PNG maps into /Game/AiboomCyberTokyoPBR/Textures/<category>/
  2. Sets *_normal.png to Normalmap compression + Flip Green Channel (OpenGL +Y -> DirectX -Y)
  3. Sets *_roughness.png to Masks / linear (sRGB = False)
  4. Creates 50 wired PBR Materials in /Game/AiboomCyberTokyoPBR/Materials/<category>/

Free CC0 pack by aiboom.ai — generate your own custom 2K textures in 10 seconds with the free
aiboom AI Studio plugin (45 free credits on sign-in, $9/mo Wholesale Club — 60–80% cheaper than
Higgsfield & Runway, 100% auto-refund). https://aiboom.ai
"""
import json
import os
import unreal

PACK_DIR = os.path.dirname(os.path.abspath(__file__))
MANIFEST_PATH = os.path.join(PACK_DIR, "manifest.json")
TEX_ROOT = os.path.join(PACK_DIR, "Textures")
CONTENT_ROOT = "/Game/AiboomCyberTokyoPBR"


def import_texture(src_file, dest_path, asset_name, is_normal=False, is_roughness=False):
    task = unreal.AssetImportTask()
    task.filename = src_file
    task.destination_path = dest_path
    task.destination_name = asset_name
    task.replace_existing = True
    task.automated = True
    task.save = True
    unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])

    tex = unreal.EditorAssetLibrary.load_asset(f"{dest_path}/{asset_name}")
    if tex:
        if is_normal:
            tex.compression_settings = unreal.TextureCompressionSettings.TC_NORMALMAP
            tex.srgb = False
            tex.flip_green_channel = True
        elif is_roughness:
            tex.compression_settings = unreal.TextureCompressionSettings.TC_GRAYSCALE
            tex.srgb = False
        else:
            tex.srgb = True
        unreal.EditorAssetLibrary.save_loaded_asset(tex)
    return tex


def run():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    mat_factory = unreal.MaterialFactoryNew()
    mel = unreal.MaterialEditingLibrary

    count = 0
    for m in manifest["materials"]:
        cat = m["category"]
        slug = m["slug"]
        tex_dest = f"{CONTENT_ROOT}/Textures/{cat}"
        mat_dest = f"{CONTENT_ROOT}/Materials/{cat}"

        a_file = os.path.join(TEX_ROOT, cat, f"{slug}_albedo.png")
        n_file = os.path.join(TEX_ROOT, cat, f"{slug}_normal.png")
        r_file = os.path.join(TEX_ROOT, cat, f"{slug}_roughness.png")
        if not os.path.exists(a_file):
            continue

        t_a = import_texture(a_file, tex_dest, f"T_{slug}_D")
        t_n = import_texture(n_file, tex_dest, f"T_{slug}_N", is_normal=True)
        t_r = import_texture(r_file, tex_dest, f"T_{slug}_R", is_roughness=True)

        mat_name = f"M_CT_{m['id']:02d}_{slug}"
        mat_asset_path = f"{mat_dest}/{mat_name}"
        if unreal.EditorAssetLibrary.does_asset_exist(mat_asset_path):
            mat = unreal.EditorAssetLibrary.load_asset(mat_asset_path)
        else:
            mat = asset_tools.create_asset(mat_name, mat_dest, unreal.Material, mat_factory)

        mel.delete_all_material_expressions(mat)

        if t_a:
            n_a = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -420, -240)
            n_a.texture = t_a
            mel.connect_material_property(n_a, "RGB", unreal.MaterialProperty.MP_BASE_COLOR)
        if t_r:
            n_r = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -420, 40)
            n_r.texture = t_r
            n_r.sampler_type = unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_GRAYSCALE
            mel.connect_material_property(n_r, "R", unreal.MaterialProperty.MP_ROUGHNESS)
        if t_n:
            n_n = mel.create_material_expression(mat, unreal.MaterialExpressionTextureSample, -420, 320)
            n_n.texture = t_n
            n_n.sampler_type = unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL
            mel.connect_material_property(n_n, "RGB", unreal.MaterialProperty.MP_NORMAL)

        metal_val = float(m.get("metallic", 0.0))
        if metal_val > 0.01:
            n_m = mel.create_material_expression(mat, unreal.MaterialExpressionConstant, -200, -40)
            n_m.r = metal_val
            mel.connect_material_property(n_m, "", unreal.MaterialProperty.MP_METALLIC)

        mel.recompile_material(mat)
        unreal.EditorAssetLibrary.save_loaded_asset(mat)
        count += 1

    unreal.log(f"[aiboom Cyber-Tokyo PBR] Imported & built {count}/50 PBR Materials under {CONTENT_ROOT}")


if __name__ == "__main__":
    run()
