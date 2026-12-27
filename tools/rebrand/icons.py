# SPDX-License-Identifier: GPL-3.0-or-later
#
# HiTechCloud Mail: every app icon, made from HiTechCloud's own logo files in
# tools/rebrand/brand/ (downloaded unchanged from https://hitechcloud.vn; see
# brand/SOURCE.txt). Nothing is drawn here: the logo is only scaled and placed on a
# plain square (white, or transparent where the platform wants that).
#
# Needs Pillow (pip install pillow). Called by rebrand.py --icons.

import io
import json
import shutil
import struct
from pathlib import Path

from PIL import Image

WHITE = (255, 255, 255, 255)


def master(brand: Path) -> Image.Image:
    """The square site icon, hitechcloud500.png (the logo mark, 250 px, transparent)."""
    return Image.open(brand / "hitechcloud500.png").convert("RGBA")


def placed(logo: Image.Image, size: int, scale: float, bg=None) -> Image.Image:
    """The logo `scale` of `size` wide, centred on a `size` square of `bg` (None: clear)."""
    canvas = Image.new("RGBA", (size, size), bg or (0, 0, 0, 0))
    inner = max(1, round(size * scale))
    mark = logo.resize((inner, inner), Image.LANCZOS)
    off = (size - inner) // 2
    canvas.alpha_composite(mark, (off, off))
    return canvas


def png_bytes(img: Image.Image) -> bytes:
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def save(img: Image.Image, path: Path, opaque=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    if opaque:
        img = img.convert("RGB")
    img.save(path, "PNG", optimize=True)


def write_ico(logo: Image.Image, path: Path, scale=0.92):
    """A Windows .ico with PNG images from 16 to 256 px."""
    sizes = [16, 20, 24, 32, 40, 48, 64, 96, 128, 256]
    images = [png_bytes(placed(logo, s, scale)) for s in sizes]
    header = struct.pack("<HHH", 0, 1, len(images))
    entries, data = b"", b""
    offset = 6 + 16 * len(images)
    for s, blob in zip(sizes, images):
        entries += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(blob), offset)
        offset += len(blob)
        data += blob
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(header + entries + data)


def write_icns(logo: Image.Image, path: Path, scale=0.8, bg=WHITE):
    """A macOS .icns with PNG images (ic07 to ic10, and the @2x ones)."""
    kinds = [("icp4", 16), ("icp5", 32), ("icp6", 64), ("ic07", 128), ("ic08", 256),
             ("ic09", 512), ("ic10", 1024), ("ic11", 32), ("ic12", 64), ("ic13", 256),
             ("ic14", 512)]
    body = b""
    for kind, s in kinds:
        blob = png_bytes(placed(logo, s, scale, bg))
        body += kind.encode() + struct.pack(">I", len(blob) + 8) + blob
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"icns" + struct.pack(">I", len(body) + 8) + body)


def icon_composer(logo: Image.Image, folder: Path):
    """An Icon Composer document (.icon) holding the logo on a white square."""
    if folder.exists():
        shutil.rmtree(folder)
    (folder / "Assets").mkdir(parents=True)
    save(placed(logo, 1024, 0.72), folder / "Assets" / "hitechcloud.png")
    doc = {
        "fill": {"solid": "srgb:1.00000,1.00000,1.00000,1.00000"},
        "groups": [
            {
                "name": "HiTechCloud",
                "layers": [
                    {"name": "hitechcloud", "image-name": "hitechcloud.png", "glass": False}
                ],
                "shadow": {"kind": "none", "opacity": 0.5},
                "translucency": {"enabled": False, "value": 0.5},
            }
        ],
        "supported-platforms": {"squares": "shared"},
    }
    (folder / "icon.json").write_text(json.dumps(doc, indent=2) + "\n")


def appiconset(logo: Image.Image, folder: Path):
    """An asset catalog app icon: one opaque 1024 px picture (Xcode 14 and newer)."""
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    save(placed(logo, 1024, 0.72, WHITE), folder / "AppIcon-1024.png", opaque=True)
    doc = {
        "images": [
            {"filename": "AppIcon-1024.png", "idiom": "universal", "platform": "ios",
             "size": "1024x1024"}
        ],
        "info": {"author": "xcode", "version": 1},
    }
    (folder / "Contents.json").write_text(json.dumps(doc, indent=2) + "\n")


# --------------------------------------------------------------------------------------

def write(repo: str, root: Path, brand: Path):
    logo = master(brand)
    fn = {"core": core, "desktop": desktop, "android": android, "ios": ios, "tap": tap, "push": tap}[repo]
    fn(logo, root)
    readme_icons(logo, root)


def readme_icons(logo, root: Path):
    gh = root / ".github" / "assets"
    for name in ("icon-light.png", "icon-dark.png"):
        if (gh / name).exists():
            save(placed(logo, 256, 0.9), gh / name)


def core(logo, root: Path):
    assets = next((root / "crates").glob("*-core")) / "assets"
    for name in ("app-icon.png", "app-icon-dark.png"):
        if (assets / name).exists():
            save(placed(logo, 192, 0.9), assets / name)


def desktop(logo, root: Path):
    a = root / "assets"
    icon_composer(logo, a / "AppIcon.icon")
    for name, size in [("app-icon.png", 192), ("app-icon-dark.png", 192),
                       ("app-icon-36.png", 36), ("app-icon-dark-36.png", 36),
                       ("app-icon-56.png", 56), ("app-icon-dark-56.png", 56)]:
        save(placed(logo, size, 0.9), a / name)
    # The Dock's pictures: 512 px, the icon 412 px (the Dock's margin).
    for p in (a / "app-icons").glob("*.png"):
        save(placed(logo, 512, 0.8), p)
    write_ico(logo, a / "windows" / "hitechcloud-mail.ico")
    write_icns(logo, a / "AppIcon.icns")
    save(placed(logo, 512, 0.8), root / ".github" / "assets" / "app-icon-512.png")
    for d in (root / "linux" / "icons").glob("*x*"):
        size = int(d.name.split("x")[0])
        for p in d.glob("*.png"):
            save(placed(logo, size, 0.92), p)


def android(logo, root: Path):
    res = root / "app" / "src" / "main" / "res"
    # Legacy launcher icons (mdpi to xxxhdpi), the logo on white.
    for dpi, size in [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144),
                      ("xxxhdpi", 192)]:
        save(placed(logo, size, 0.78, WHITE), res / f"mipmap-{dpi}" / "ic_launcher.png")
        save(placed(logo, size, 0.78, WHITE), res / f"mipmap-{dpi}" / "ic_launcher_round.png")
        # Adaptive icon foreground: 108 dp, the logo inside the 66 dp safe zone.
        fg = round(size * 108 / 48)
        save(placed(logo, fg, 0.58), res / f"mipmap-{dpi}" / "ic_launcher_foreground.png")
    anydpi = res / "mipmap-anydpi-v26"
    anydpi.mkdir(parents=True, exist_ok=True)
    adaptive = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
        '    <background android:drawable="@color/ic_launcher_background" />\n'
        '    <foreground android:drawable="@mipmap/ic_launcher_foreground" />\n'
        '    <monochrome android:drawable="@mipmap/ic_launcher_foreground" />\n'
        "</adaptive-icon>\n"
    )
    (anydpi / "ic_launcher.xml").write_text(adaptive)
    (anydpi / "ic_launcher_round.xml").write_text(adaptive)
    colors = res / "values" / "ic_launcher_background.xml"
    colors.write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        '    <color name="ic_launcher_background">#FFFFFF</color>\n</resources>\n'
    )
    for d in ("drawable-nodpi", "drawable-night-nodpi"):
        p = res / d / "app_icon_preview.png"
        if p.exists():
            save(placed(logo, 512, 0.78, WHITE), p)
    play = root / "app" / "src" / "main" / "ic_launcher-playstore.png"
    save(placed(logo, 512, 0.78, WHITE), play, opaque=True)


def ios(logo, root: Path):
    app = next(p for p in root.iterdir() if p.is_dir() and (p / "Resources").is_dir()
               and (p / "Resources" / "Assets.xcassets").is_dir())
    res = app / "Resources"
    icon_composer(logo, res / "AppIcon.icon")
    appiconset(logo, res / "Assets.xcassets" / "AppIcon.appiconset")
    preview = res / "Assets.xcassets" / "AppIconPreview.imageset"
    for name in ("icon-light.png", "icon-dark.png"):
        if (preview / name).exists():
            save(placed(logo, 512, 0.72, WHITE), preview / name)


def tap(logo, root: Path):
    pass
