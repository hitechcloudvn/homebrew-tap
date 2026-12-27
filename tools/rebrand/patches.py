# SPDX-License-Identifier: GPL-3.0-or-later
#
# HiTechCloud Mail: the repository-specific part of the rebrand (see rebrand.py).
# Each change is a plain text replacement or a small edit that is skipped, with a
# warning, when upstream has changed the spot it applies to, so a rerun after an
# upstream merge never breaks silently: read the warnings.

import re
import shutil
from pathlib import Path

WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    print(f"warning: {msg}")


def edit(root: Path, rel: str, old: str, new: str, regex=False, count=0, optional=False):
    """Replaces `old` by `new` in `rel`. Quiet when `new` is already there (a rerun)."""
    path = root / rel
    if not path.exists():
        if not optional:
            warn(f"{rel}: missing")
        return
    text = path.read_text(encoding="utf-8")
    if regex:
        out, n = re.subn(old, new, text, count=count, flags=re.M)
    else:
        n = text.count(old)
        out = text.replace(old, new) if n else text
    if n == 0:
        if (regex or new not in text) and not optional:
            warn(f"{rel}: not found: {old[:70]!r}")
        return
    path.write_text(out, encoding="utf-8")


def remove(root: Path, rel: str):
    path = root / rel
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


# --------------------------------------------------------------------------------------
# Every repository.

RUNNERS = [
    (r"blacksmith-\d+vcpu-ubuntu-(\d{2})(\d{2})-arm", r"ubuntu-\1.\2-arm"),
    (r"blacksmith-\d+vcpu-ubuntu-(\d{2})(\d{2})", r"ubuntu-\1.\2"),
    (r"blacksmith-\d+vcpu-macos-(\d+)", r"macos-\1"),
    (r"blacksmith-\d+vcpu-windows-(\d{4})", r"windows-\1"),
]

BOT_NAME = "github-actions[bot]"
BOT_EMAIL = "41898828+github-actions[bot]@users.noreply.github.com"


def workflows(root: Path):
    wf = root / ".github" / "workflows"
    if not wf.is_dir():
        return
    for p in sorted(wf.glob("*.yml")):
        text = p.read_text(encoding="utf-8")
        out = text
        for pat, rep in RUNNERS:
            out = re.sub(pat, rep, out)
        # Upstream's maintainer identity on release commits: the Actions bot instead.
        out = out.replace('git config user.name "Luan Gjokaj"', f'git config user.name "{BOT_NAME}"')
        out = re.sub(r'git config user\.email "[^"]*luangjokaj[^"]*"',
                     f'git config user.email "{BOT_EMAIL}"', out)
        if out != text:
            p.write_text(out, encoding="utf-8")


def fork_notice(root: Path, upstream: str, label: str):
    """The fork notice at the top of README.md, kept by the rebrand (hitechcloud:keep)."""
    readme = root / "README.md"
    if not readme.exists():
        return
    text = readme.read_text(encoding="utf-8")
    if "CHANGES-HITECHCLOUD.md" in text:
        return
    banner = (
        "<!-- hitechcloud:keep -->\n"
        f"> **HiTechCloud Mail** is a modified version of [{label}](https://github.com/nimbra-mail/{upstream}) "
        "by Luan Gjokaj and the Nimbra contributors, rebranded by [HiTechCloud](https://hitechcloud.vn). "
        "It keeps upstream's license (GPL-3.0-or-later, [LICENSE](LICENSE)) and full history; what "
        "changed is in [CHANGES-HITECHCLOUD.md](CHANGES-HITECHCLOUD.md) and [NOTICE](NOTICE).\n"
        "<!-- /hitechcloud:keep -->\n\n"
    )
    if text.startswith("# "):
        i = text.index("\n") + 1
        text = text[:i] + "\n" + banner + text[i:].lstrip("\n")
    else:
        text = banner + text
    readme.write_text(text, encoding="utf-8")


def before(repo: str, root: Path):
    pass


def after(repo: str, root: Path):
    workflows(root)
    {"core": core, "desktop": desktop, "android": android, "ios": ios, "tap": tap,
     "push": push}[repo](root)
    if WARNINGS:
        print(f"{len(WARNINGS)} warnings: check the patches in tools/rebrand/patches.py")


# --------------------------------------------------------------------------------------
# hitechcloud-mail-desktop-core (from nimbra-mail/core)

def core(root: Path):
    fork_notice(root, "core", "Nimbra core")
    # The URL scheme is hitechcloud-mail: (a lone lowercase name would be hitechcloudmail).
    edit(root, "crates/hitechcloud-mail-core/src/links.rs",
         'pub const SCHEME: &str = "hitechcloudmail";', 'pub const SCHEME: &str = "hitechcloud-mail";')
    # Upstream's showcase picture carries Nimbra's icon and name: dropped.
    remove(root, ".github/assets/showcase.png")
    edit(root, "README.md", r'<p align="center">\s*<img src="\.github/assets/showcase\.png"[^>]*>\s*</p>\n\n?',
         "", regex=True, optional=True)
    # The phone setup file's 8-byte magic (it was the old name and "/1").
    edit(root, "crates/hitechcloud-mail-core/src/phone_setup.rs",
         'const MAGIC: &[u8; 8] = b"HITECHCLOUD_MAIL/1";', 'const MAGIC: &[u8; 8] = b"HITECH/1";')
    # Releases: versions may carry a suffix (0.1.132-hitechcloud.1), and the release
    # runs with the workflow's own token unless a RELEASE_TOKEN is given.
    rel = "scripts/release"
    edit(root, rel,
         r'[[ "$VERSION" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$ ]]',
         r'[[ "$VERSION" =~ ^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$ ]]')
    edit(root, rel,
         'new = tuple(int(x) for x in sys.argv[1].split("."))\n'
         'last = tuple(int(x) for x in sys.argv[2].split(".")) if sys.argv[2] else None\n'
         'sys.exit(0 if last is None or new > last else 1)',
         '# Semantic versions: 0.1.132-hitechcloud.2 is newer than 0.1.132-hitechcloud.1, and\n'
         '# a first 0.1.132-hitechcloud.1 is newer than the upstream 0.1.132 it is built on.\n'
         'def key(v):\n'
         '    base, _, pre = v.partition("-")\n'
         '    nums = tuple(int(x) for x in base.split("."))\n'
         '    if not pre:\n'
         '        return nums, (1,)\n'
         '    parts = tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre.split("."))\n'
         '    return nums, (0,) + parts\n'
         'new = key(sys.argv[1])\n'
         'last = key(sys.argv[2]) if sys.argv[2] else None\n'
         'if last and "-" not in sys.argv[2] and "-" in sys.argv[1] and new[0] == last[0]:\n'
         '    sys.exit(0)\n'
         'sys.exit(0 if last is None or new > last else 1)')
    wf = ".github/workflows/release.yml"
    edit(root, wf,
         '''      - name: RELEASE_TOKEN is set
        env:
          RELEASE_TOKEN: ${{ secrets.RELEASE_TOKEN }}
        run: |
          if [ -z "$RELEASE_TOKEN" ]; then
            echo "::error::Add the RELEASE_TOKEN secret to the release environment (docs/releasing.md)."
            exit 1
          fi
''',
         '''      - name: RELEASE_TOKEN or the workflow's token
        env:
          RELEASE_TOKEN: ${{ secrets.RELEASE_TOKEN }}
        run: |
          if [ -z "$RELEASE_TOKEN" ]; then
            echo "::notice::No RELEASE_TOKEN: the workflow's own token pushes the release commit and tag."
          fi
''')
    edit(root, wf, "token: ${{ secrets.RELEASE_TOKEN }}",
         "token: ${{ secrets.RELEASE_TOKEN || github.token }}")
    edit(root, wf, "GH_TOKEN: ${{ secrets.RELEASE_TOKEN }}",
         "GH_TOKEN: ${{ secrets.RELEASE_TOKEN || github.token }}")
    edit(root, wf, '''if [[ ! "$VERSION" =~ ^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)$ ]]; then
            echo "::error::The version must be X.Y.Z, like 0.2.0 (no v)."''',
         '''if [[ ! "$VERSION" =~ ^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)(-[0-9A-Za-z.-]+)?$ ]]; then
            echo "::error::The version must be X.Y.Z or X.Y.Z-suffix, like 0.1.132-hitechcloud.1 (no v)."''')
    edit(root, wf, "description: Version to release, X.Y.Z (no v)",
         "description: Version to release, X.Y.Z or X.Y.Z-hitechcloud.N (no v)")


# --------------------------------------------------------------------------------------
# hitechcloud-mail-desktop (from nimbra-mail/desktop)

def desktop(root: Path):
    pass


# --------------------------------------------------------------------------------------
# hitechcloud-mail-android (from nimbra-mail/android)

def android(root: Path):
    pass


# --------------------------------------------------------------------------------------
# hitechcloud-mail-ios (from nimbra-mail/ios)

def ios(root: Path):
    pass


# --------------------------------------------------------------------------------------
# homebrew-tap

def tap(root: Path):
    pass


# --------------------------------------------------------------------------------------
# hitechcloud-mail-push (from nimbra-mail/push, AGPL-3.0-or-later)

def push(root: Path):
    fork_notice(root, "push", "Nimbra push")
    # The README's banner is AGPL here, not GPL.
    edit(root, "README.md", "It keeps upstream's license (GPL-3.0-or-later, [LICENSE](LICENSE))",
         "It keeps upstream's license (AGPL-3.0-or-later, [LICENSE](LICENSE))", optional=True)
    # A service account address the test reads back lowercased.
    edit(root, "test/fcm.test.ts", "'HiTechCloudMail-Push-Fcm@", "'HiTechCloud-Mail-Push-Fcm@")
