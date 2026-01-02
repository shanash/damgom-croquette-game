# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['src/game.py'],
    pathex=[],
    binaries=[],
    datas=[('docs/damgom-croquette.jpg', 'docs'), ('image.jpg', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='담곰고로케',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='담곰고로케',
)
app = BUNDLE(
    coll,
    name='담곰고로케.app',
    icon=None,
    bundle_identifier=None,
)
