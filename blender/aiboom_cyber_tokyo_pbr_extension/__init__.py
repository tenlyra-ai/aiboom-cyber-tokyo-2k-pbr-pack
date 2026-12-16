"""
Cyber-Tokyo 2K PBR Library Loader (Blender 4.2+ Extension)
One-click registration & download of the free CC0 50-Material 2K Cyber-Tokyo PBR Asset Library.

Free CC0 pack by aiboom.ai — generate your own custom 2K textures in 10 seconds with the free
aiboom AI Studio plugin (45 free credits on sign-in, $9/mo Wholesale Club — 60–80% cheaper than
Higgsfield & Runway, 100% auto-refund).
"""

import os
import threading
import urllib.request
import zipfile
from pathlib import Path
import bpy
from bpy.props import StringProperty
from bpy.types import AddonPreferences, Operator, Panel

LIBRARY_NAME = "Cyber-Tokyo 2K PBR (aiboom)"
RELEASE_BASE_URL = (
    "https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack/releases/download/v1.0.0/"
)
RELEASE_ARCHIVES = (
    "aiboom-cyber-tokyo-2k-pbr-blender-unity-unreal-setup-v1.0.0.zip",
    "aiboom-cyber-tokyo-2k-pbr-01_Wet_Asphalt_Roads-v1.0.0.zip",
    "aiboom-cyber-tokyo-2k-pbr-02_Concrete_Walls_Alleys-v1.0.0.zip",
    "aiboom-cyber-tokyo-2k-pbr-03_Neon_Glass_Signage-v1.0.0.zip",
    "aiboom-cyber-tokyo-2k-pbr-04_Metal_Shutters_Industrial-v1.0.0.zip",
    "aiboom-cyber-tokyo-2k-pbr-05_Roof_Tiles_Wood_Detail-v1.0.0.zip",
)
REPO_URL = "https://github.com/tenlyra-ai/aiboom-cyber-tokyo-2k-pbr-pack"
AIBOOM_URL = "https://aiboom.ai"

_download_state = {"running": False, "progress": 0.0, "status": "Idle"}


def default_library_dir() -> str:
    return str(Path.home() / "BlenderAssets" / "AiboomCyberTokyo2KPBR")


def register_asset_library_path(path: str) -> None:
    prefs = bpy.context.preferences.filepaths
    for lib in prefs.asset_libraries:
        if lib.name == LIBRARY_NAME or os.path.abspath(lib.path) == os.path.abspath(path):
            lib.name = LIBRARY_NAME
            lib.path = path
            return
    lib = prefs.asset_libraries.new(name=LIBRARY_NAME, directory=path)
    lib.name = LIBRARY_NAME
    lib.path = path


class AIBOOM_CT_Preferences(AddonPreferences):
    bl_idname = __package__

    library_dir: StringProperty(
        name="Asset Library Folder",
        subtype="DIR_PATH",
        default=default_library_dir(),
        description="Folder where the 50 Cyber-Tokyo 2K PBR materials (.blend + textures) are stored",
    )

    def draw(self, context):
        layout = self.layout
        layout.prop(self, "library_dir")
        row = layout.row(align=True)
        row.operator("aiboom_ct.download_library", icon="IMPORT")
        row.operator("aiboom_ct.register_library", icon="ASSET_MANAGER")
        if _download_state["status"] != "Idle":
            layout.label(text=f"Status: {_download_state['status']}")
        box = layout.box()
        box.label(text="Free CC0 pack by aiboom.ai (50 Seamless 2K Materials)")
        box.label(text="Generate custom 2K textures in 10s with free aiboom AI Studio plugin")
        box.operator("wm.url_open", text="Open aiboom.ai (45 Free Credits)", icon="URL").url = AIBOOM_URL


class AIBOOM_CT_OT_RegisterLibrary(Operator):
    bl_idname = "aiboom_ct.register_library"
    bl_label = "Register Local Asset Library"
    bl_description = "Register the selected folder containing cyber_tokyo_2k_pbr.blend in Blender's Asset Browser"

    def execute(self, context):
        prefs = context.preferences.addons[__package__].preferences
        target = Path(bpy.path.abspath(prefs.library_dir)).resolve()
        if not (target / "cyber_tokyo_2k_pbr.blend").exists():
            self.report({"WARNING"}, f"cyber_tokyo_2k_pbr.blend not found in {target}. Download the pack first.")
            return {"CANCELLED"}
        register_asset_library_path(str(target))
        self.report({"INFO"}, f"Registered '{LIBRARY_NAME}' in Blender Asset Browser!")
        return {"FINISHED"}


class AIBOOM_CT_OT_DownloadLibrary(Operator):
    bl_idname = "aiboom_ct.download_library"
    bl_label = "Download 50 2K Materials (CC0)"
    bl_description = "Download and register the complete 50-material Cyber-Tokyo 2K PBR Asset Library from GitHub"

    def execute(self, context):
        if _download_state["running"]:
            self.report({"INFO"}, "Download already in progress...")
            return {"CANCELLED"}

        prefs = context.preferences.addons[__package__].preferences
        target = Path(bpy.path.abspath(prefs.library_dir)).resolve()
        target.mkdir(parents=True, exist_ok=True)
        zip_path = target / "_cyber_tokyo_download.zip"

        def worker():
            _download_state["running"] = True
            total_parts = len(RELEASE_ARCHIVES)
            try:
                for idx, fname in enumerate(RELEASE_ARCHIVES, start=1):
                    url = RELEASE_BASE_URL + fname
                    _download_state["status"] = f"Downloading {idx}/{total_parts}..."

                    def reporthook(count, block_size, total_size, i=idx):
                        if total_size > 0:
                            pct = min(100.0, (count * block_size * 100.0) / total_size)
                            _download_state["progress"] = pct
                            _download_state["status"] = f"Part {i}/{total_parts}: {pct:.0f}%"

                    urllib.request.urlretrieve(url, str(zip_path), reporthook=reporthook)
                    _download_state["status"] = f"Extracting {idx}/{total_parts}..."
                    with zipfile.ZipFile(str(zip_path), "r") as zf:
                        zf.extractall(str(target))
                    zip_path.unlink(missing_ok=True)

                def finish_on_main():
                    register_asset_library_path(str(target))
                    _download_state["status"] = "Installed 50 materials in Asset Browser!"
                    return None

                bpy.app.timers.register(finish_on_main, first_interval=0.1)
            except Exception as exc:
                _download_state["status"] = f"Error: {exc}"
            finally:
                _download_state["running"] = False

        threading.Thread(target=worker, daemon=True).start()
        self.report({"INFO"}, "Downloading Cyber-Tokyo 2K PBR Pack in background...")
        return {"FINISHED"}


class AIBOOM_CT_PT_Sidebar(Panel):
    bl_label = "Cyber-Tokyo 2K PBR (CC0)"
    bl_idname = "AIBOOM_CT_PT_sidebar"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "aiboom PBR"

    def draw(self, context):
        layout = self.layout
        prefs = context.preferences.addons[__package__].preferences
        layout.label(text="50 Seamless 2K Materials (CC0)")
        layout.prop(prefs, "library_dir", text="")
        layout.operator("aiboom_ct.download_library", icon="IMPORT")
        layout.operator("aiboom_ct.register_library", icon="ASSET_MANAGER")
        if _download_state["status"] != "Idle":
            layout.label(text=_download_state["status"])
        layout.separator()
        layout.operator("wm.url_open", text="GitHub Pack & Previews", icon="URL").url = REPO_URL
        layout.operator("wm.url_open", text="Generate Custom 2K (aiboom.ai)", icon="SHADING_TEXTURE").url = AIBOOM_URL


CLASSES = (
    AIBOOM_CT_Preferences,
    AIBOOM_CT_OT_RegisterLibrary,
    AIBOOM_CT_OT_DownloadLibrary,
    AIBOOM_CT_PT_Sidebar,
)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
