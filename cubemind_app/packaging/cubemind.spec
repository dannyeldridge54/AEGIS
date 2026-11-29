# PyInstaller recipe for CubeMind. Build from the repository root:  pyinstaller cubemind_app/packaging/cubemind.spec --noconfirm
# One folder (not one file): starts faster and is less likely to be flagged by antivirus than a self-unpacking single file.
import os
root = os.path.abspath(os.getcwd())
a = Analysis([os.path.join(root, 'cubemind_app', 'run.py')], pathex=[root],
             datas=[(os.path.join(root, 'cubemind_app', 'ui', 'index.html'), 'cubemind_app/ui'),
                    (os.path.join(root, 'cubemind_app', 'core', 'field_pack.json'), 'cubemind_app/core'),
                    (os.path.join(root, 'cubemind_app', 'core', 'plan.json'), 'cubemind_app/core')],
             hiddenimports=[], excludes=['tkinter', 'numpy', 'scipy', 'matplotlib', 'pytest'])
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='CubeMind', console=True)
coll = COLLECT(exe, a.binaries, a.datas, name='CubeMind')
