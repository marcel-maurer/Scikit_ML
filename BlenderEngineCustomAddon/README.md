# BlenderEngineCustomAddon

This folder contains a source snapshot of the Blender 5.x add-on from the current development install.

- BlenderEngineCustomAddon-portfolio.zip includes the add-on package, runtime assets, documentation and tests.
- Backups, cached bytecode, local configuration, design drafts and example .blend projects are excluded from this snapshot.
- The add-on runs inside Blender's Python environment; Blender supplies bpy.

## One-time installer

You need Python 3 and Blender 5.x. Download [install_once.py](install_once.py) and [BlenderEngineCustomAddon-portfolio.zip](BlenderEngineCustomAddon-portfolio.zip) into the same folder. Close all Blender windows so they do not overwrite the updated preferences on exit. From that folder run:

```sh
python3 install_once.py
```

On Windows, run `py install_once.py` instead. If Blender is not on your PATH, pass its executable path:

```sh
python3 install_once.py --blender "/path/to/blender"
```

The installer uses your Blender user add-ons folder, enables the add-on and saves the preference. It does not need admin rights or download anything. If this installer already installed the package, a second run makes no duplicate. It refuses to overwrite an existing manual or development installation. If Blender is open again, restart it to see the add-on.

### Manual alternative

Extract the ZIP, copy the `BlenderEngineCustomAddon` folder into your Blender user add-ons folder, and enable the add-on under **Edit → Preferences → Add-ons**.

The snapshot is intended as a portfolio copy. For dependency details and feature notes, see the package documentation and tests directory.
