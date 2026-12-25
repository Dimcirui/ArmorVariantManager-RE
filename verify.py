import hashlib
import json
import os
import re
import shutil
from pathlib import Path
from zipfile import ZipFile

version = os.environ["VERSION"]
tag = os.environ["SOURCE_TAG"]
sha = os.environ["SOURCE_SHA"]
if not re.fullmatch(r"\d+\.\d+\.\d+", version) or tag != f"re-v{version}":
    raise ValueError("Invalid release version")
archive = Path(f"release/ArmorVariantManager-RE-v{version}.zip")
core = "reframework/autorun/ArmorVariantManager_Core/"
plugin = "reframework/reff/plugins/monkeysama.avm/"
native = "natives/STM/ArmorVariantManager/"
entry = "reframework/autorun/ArmorVariantManager.lua"
required = {
    entry, core + "Game.lua", core + "UI/Reff/Bridge.lua",
    core + "Games/RE4/Main.lua", core + "Games/RE9/Main.lua",
    "reframework/plugins/ArmorVariantManager_Portrait.dll",
    plugin + "manifest.json", plugin + "ui/dist/index.html",
    native + "Portrait/portrait.rtex.5",
    *(native + f"Dissolve/Dissolve_{shape}_NoiseMap.tex.143221013"
      for shape in ("Hex", "Rect", "Square")),
}
games = ["RE4", "RE9"]
version_tuple = tuple(map(int, version.split(".")))
if version_tuple >= (4, 4, 17):
    games.append("ONIMUSHA_WOTS")
    required.update(core + f"Games/Onimusha/{module}.lua"
                    for module in ("Main", "Targets", "Conditions", "Morph"))
if version_tuple >= (4, 4, 18):
    required.add("reframework/plugins/ArmorVariantManager_Native.dll")
    required.update(core + f"Games/Onimusha/{module}.lua"
                    for module in ("CameraGuard", "Direct", "EventScene", "LooseIndex",
                                   "Migration", "Native"))

with ZipFile(archive) as z:
    names = z.namelist()
    if len(set(n.lower() for n in names)) != len(names) or required.difference(names):
        raise ValueError(f"Duplicate or missing files: {required.difference(names)}")
    for name in names:
        if name in required:
            continue
        if re.fullmatch(core + r"Games/RE[49]/(?:[\w-]+/)*[\w-]+\.lua", name):
            continue
        if re.fullmatch(re.escape(plugin) + r"ui/dist/assets/[\w-]+\.(js|css)", name):
            continue
        raise ValueError(f"Unexpected file: {name}")
    manifest = json.loads(z.read(plugin + "manifest.json"))
    if manifest["games"] != games or manifest["version"] != version + "-re":
        raise ValueError("Wrong games or manifest version")
    if f'local version = "{version}-re"' not in z.read(entry).decode():
        raise ValueError("Wrong Lua version")
    if b'avm-notices' not in z.read(plugin + "ui/dist/index.html"):
        raise ValueError("Missing notices")
    z.extractall("../checked")

digest = hashlib.sha256(archive.read_bytes()).hexdigest()
output = Path("../output")
output.mkdir()
shutil.copyfile(archive, output / archive.name)
(output / "SHA256SUMS").write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
repo = "https://github.com/Monkeysama/ArmorVariantManager"
notes = Path("release/notes.md").read_text(encoding="utf-8").strip()
notes += f'''

请下载 **{archive.name}**，解压到游戏根目录。需要 REFramework。GitHub 自动生成的 Source code 包仅包含发布流程和文档。

- 上游源码 [标签 {tag}]({repo}/tree/{tag}) · [提交 {sha[:12]}]({repo}/commit/{sha})
- SHA-256 {digest}
'''
(output / "notes.md").write_text(notes, encoding="utf-8")
print(f"Verified {len(names)} files: {digest}")
