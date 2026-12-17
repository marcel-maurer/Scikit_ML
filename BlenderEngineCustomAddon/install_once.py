"""Install the adjacent PanoramaEngine portfolio ZIP into Blender 5.x once."""

import argparse
import os
from pathlib import Path, PurePosixPath
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile


MODULE = "BlenderEngineCustomAddon"
ARCHIVE = f"{MODULE}-portfolio.zip"
MARKER = ".portfolio-install"
STAGE_FLAG = "--install-portfolio-in-blender"
MAX_UNPACKED = 4 * 1024**3


def locate_blender(explicit):
    if explicit:
        return shutil.which(explicit) or str(Path(explicit).expanduser().resolve(strict=True))
    found = shutil.which("blender")
    if found:
        return found
    if sys.platform == "darwin":
        candidate = Path("/Applications/Blender.app/Contents/MacOS/Blender")
        if candidate.is_file():
            return str(candidate)
    if os.name == "nt":
        program_files = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        choices = sorted((program_files / "Blender Foundation").glob("Blender 5*/blender.exe"),
                         reverse=True)
        if choices:
            return str(choices[0])
    raise RuntimeError("Blender not found. Use --blender with the path to Blender 5.x.")


def unpack_package(archive, staging):
    with zipfile.ZipFile(archive) as source:
        entries = {}
        for member in source.infolist():
            name = member.filename
            parts = PurePosixPath(name).parts
            if (not parts or name.startswith("/") or "\\" in name
                    or any(p in (".", "..") or ":" in p for p in parts)
                    or stat.S_ISLNK(member.external_attr >> 16)):
                raise RuntimeError(f"Unsafe ZIP entry: {name!r}")
            if parts in entries:
                raise RuntimeError(f"Duplicate ZIP entry: {name!r}")
            entries[parts] = member

        roots = [parts[:-1] for parts, member in entries.items()
                 if parts[-2:] == (MODULE, "__init__.py") and not member.is_dir()]
        if len(roots) != 1:
            raise RuntimeError(f"The ZIP must contain exactly one {MODULE} package.")
        root = roots[0]
        members = [(parts[len(root):], member) for parts, member in entries.items()
                   if parts[:len(root)] == root and len(parts) > len(root)]
        if sum(member.file_size for _, member in members) > MAX_UNPACKED:
            raise RuntimeError("The package is larger than the installer allows.")
        for parts, member in members:
            if parts[0] == MARKER:
                raise RuntimeError("The archive contains an installer-owned filename.")
            output = staging.joinpath(*parts)
            if member.is_dir():
                output.mkdir(parents=True, exist_ok=True)
            else:
                output.parent.mkdir(parents=True, exist_ok=True)
                with source.open(member) as original, output.open("xb") as target:
                    shutil.copyfileobj(original, target)


def enable_and_save(bpy, addon_utils, target):
    expected = (target / "__init__.py").resolve()
    for module in addon_utils.modules(refresh=True):
        if module.__name__ == MODULE and Path(module.__file__).resolve() != expected:
            raise RuntimeError("Another copy is installed elsewhere. No preferences were changed.")
    already_enabled, already_loaded = addon_utils.check(MODULE)
    if already_enabled and already_loaded:
        loaded = sys.modules.get(MODULE)
        if loaded and Path(loaded.__file__).resolve() == expected:
            return False
    module = addon_utils.enable(MODULE, default_set=True)
    if module is None or Path(module.__file__).resolve() != expected:
        raise RuntimeError("Blender could not activate the installed add-on.")
    if "FINISHED" not in bpy.ops.wm.save_userpref():
        raise RuntimeError("Blender could not save its preferences.")
    return True


def install_in_blender(archive):
    import addon_utils
    import bpy

    if bpy.app.version[0] != 5:
        raise RuntimeError(f"Blender 5.x is required (found {bpy.app.version_string}).")
    addons = Path(bpy.utils.user_resource("SCRIPTS", path="addons", create=True))
    target = addons / MODULE
    marker = target / MARKER
    if target.exists() or target.is_symlink():
        if target.is_symlink() or not marker.is_file() or marker.read_text(encoding="utf-8") != MODULE:
            raise RuntimeError(f"An existing installation was left untouched: {target}")
        changed = enable_and_save(bpy, addon_utils, target)
        print(f"PORTFOLIO_INSTALL_OK: {'Enabled existing installation' if changed else 'Already installed'}: {target}", flush=True)
        return
    if any(module.__name__ == MODULE for module in addon_utils.modules(refresh=True)):
        raise RuntimeError("An existing installation was found in another Blender add-ons folder; it was left untouched.")

    with tempfile.TemporaryDirectory(prefix=".portfolio-stage-", dir=addons) as temp:
        staging = Path(temp)
        unpack_package(archive, staging)
        (staging / MARKER).write_text(MODULE, encoding="utf-8")
        if target.exists() or target.is_symlink():
            raise RuntimeError("An installation appeared while extracting; nothing was overwritten.")
        staging.rename(target)
    try:
        # Blender may not have had a user add-ons directory when it started.
        if str(addons) not in sys.path:
            sys.path.append(str(addons))
        enable_and_save(bpy, addon_utils, target)
    except Exception:
        if addon_utils.check(MODULE)[1]:
            addon_utils.disable(MODULE, default_set=True)
        shutil.rmtree(target)
        raise
    print(f"PORTFOLIO_INSTALL_OK: Installed and enabled: {target}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", help="Path to the Blender 5.x executable")
    parser.add_argument("--zip", type=Path, default=Path(__file__).with_name(ARCHIVE),
                        help=f"ZIP path (default: adjacent {ARCHIVE})")
    args = parser.parse_args()
    archive = args.zip.expanduser().resolve()
    if not archive.is_file():
        parser.exit(1, f"ZIP not found: {archive}\n")
    try:
        blender = locate_blender(args.blender)
        result = subprocess.run([
            blender, "--background", "--disable-autoexec", "--python-exit-code", "1",
            "--python", str(Path(__file__).resolve()), "--", STAGE_FLAG, str(archive),
        ], check=False)
        return result.returncode
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    child = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if len(child) == 2 and child[0] == STAGE_FLAG:
        install_in_blender(Path(child[1]))
    else:
        sys.exit(main())
