# -*- mode: python ; coding: utf-8 -*-
# Manuscript Humanizer — one-file Windows build
# Embeds the DETAILED voiced tutorial: Manuscript_Humanizer_Tutorial_5min_Voiced.mp4
from pathlib import Path

block_cipher = None
ROOT = Path(SPECPATH).resolve()

datas = []
# Prefer the detailed voiced video
video_candidates = [
    ROOT / "Manuscript_Humanizer_Tutorial_5min_Voiced.mp4",
    ROOT / "Manuscript_Humanizer_Tutorial.mp4",
]
video = None
for c in video_candidates:
    if c.is_file() and c.stat().st_size > 1000:
        video = c
        break

if video:
    # Embed under BOTH names so Help finder always hits
    datas.append((str(video), "."))
    # If source is the Voiced file, also register destination alias via duplicate copy name in datas:
    # PyInstaller datas: (src, dest_dir) — file keeps its source basename inside dest_dir.
    # So we copy to a temp canonical name if needed is handled by build_exe.bat.
    print(f"[spec] Embedding DETAILED tutorial: {video.name} ({video.stat().st_size} bytes)")
else:
    print("[spec] ERROR: no tutorial mp4 found")
    raise SystemExit("Missing Manuscript_Humanizer_Tutorial_5min_Voiced.mp4")

a = Analysis(
    ["manuscript_humanizer.py"],
    pathex=[str(ROOT)],
    binaries=[],
    datas=datas,
    hiddenimports=["customtkinter", "PIL", "openai", "docx", "fitz", "pypdf", "duckduckgo_search"],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="ManuscriptHumanizer",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
