#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
#
# HiTechCloud Mail rebrand tool.
#
# This program is part of HiTechCloud Mail, a modified version of Nimbra
# (https://github.com/nimbra-mail), Copyright (c) Luan Gjokaj and the Nimbra
# contributors, licensed under the GNU General Public License v3.0 or later.
# The modifications (this tool included) are Copyright (c) 2026 Pho Tue Software
# Solutions JSC (HiTechCloud) and are released under the same license.
#
# Turns a checkout of an upstream Nimbra repository into HiTechCloud Mail: it
# renames paths, replaces names, identifiers, package ids and URLs in text files,
# applies the repository-specific changes listed in PATCHES below and, with
# --icons, writes every app icon from the HiTechCloud logo files in brand/.
#
# It is idempotent: run it again after merging upstream (git merge upstream/main)
# and it only touches what the merge brought back.
#
#   python3 tools/rebrand/rebrand.py <core|desktop|android|ios|tap> [--icons] [--check]
#
# --check renames nothing and exits 1 when anything still needs rebranding.
#
# Files that carry the upstream authors' legal notices are never changed (KEEP).

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# --------------------------------------------------------------------------------------
# What is never touched: licences, the upstream authors' notices and this tool.
KEEP = [
    re.compile(p)
    for p in [
        r"(^|/)LICENSE[^/]*$",
        r"(^|/)LICENCE[^/]*$",
        r"(^|/)COPYING[^/]*$",
        r"(^|/)NOTICE[^/]*$",
        r"(^|/)APP_STORE_EXCEPTION\.md$",
        r"(^|/)CHANGES-HITECHCLOUD\.md$",
        r"(^|/)docs/license-history/",
        r"(^|/)licenses/",
        r"^tools/rebrand/",
        r"(^|/)OFL[^/]*\.txt$",
    ]
]

# --------------------------------------------------------------------------------------
# The names.
DISPLAY = "HiTechCloud Mail"  # what people read
IDENT = "HiTechCloudMail"  # CamelCase identifiers, bundle and file names
SNAKE = "hitechcloud_mail"  # snake_case identifiers (crates: hitechcloud_mail_core)
KEBAB = "hitechcloud-mail"  # binaries, packages, folders, URL schemes
FLAT = "hitechcloudmail"  # a lone lowercase identifier (enum keys, JS objects)
UPPER = "HITECHCLOUD_MAIL"  # environment variables

ORG = "hitechcloudvn"
REPOS = {
    "core": "hitechcloud-mail-desktop-core",
    "desktop": "hitechcloud-mail-desktop",
    "android": "hitechcloud-mail-android",
    "ios": "hitechcloud-mail-ios",
    "homebrew-tap": "homebrew-tap",
    "push": "hitechcloud-mail-push",
}
HOME = "https://hitechcloud.vn"
SUPPORT = "https://support.hitechcloud.vn"
PRIVACY = "https://hitechcloud.vn/chinh-sach-bao-mat/"
TERMS = "https://hitechcloud.vn/tos/"
RELEASES = f"https://github.com/{ORG}/{REPOS['desktop']}/releases"
# No push server is run for HiTechCloud Mail yet: this host does not resolve, so push
# stays off until one is deployed there (see CHANGES-HITECHCLOUD.md).
PUSH_HOST = "push-mail.hitechcloud.vn"
BUNDLE = "vn.hitechcloud.mail"

# --------------------------------------------------------------------------------------
# Rules applied everywhere, in order, before the name rules: repositories, domains, ids.
URL_RULES = [
    # Upstream's repositories, by their old and new names.
    (r"github\.com/luangjokaj/nimbra\b", f"github.com/{ORG}/{REPOS['desktop']}"),
    (r"\bluangjokaj/nimbra\b", f"{ORG}/{REPOS['desktop']}"),
    (r"\bnimbra-mail/homebrew-tap\b", f"{ORG}/homebrew-tap"),
    (r"\bnimbra-mail/tap\b", f"{ORG}/tap"),
    (r"\bnimbra-mail/core\b", f"{ORG}/{REPOS['core']}"),
    (r"\bnimbra-mail/desktop\b", f"{ORG}/{REPOS['desktop']}"),
    (r"\bnimbra-mail/android\b", f"{ORG}/{REPOS['android']}"),
    (r"\bnimbra-mail/ios\b", f"{ORG}/{REPOS['ios']}"),
    (r"\bnimbra-mail/push\b", f"{ORG}/{REPOS['push']}"),
    (r"\|nimbra-mail\|desktop\|", f"|{ORG}|{REPOS['desktop']}|"),
    (r"(?<=[`'\" ])nimbra-mail(?=[`'\" ,.)])", ORG),
    (r"github\.com/nimbra-mail\b", f"github.com/{ORG}"),
    (r"\bnimbra-mail/", f"{ORG}/"),
    # Pictures upstream serves for its READMEs: dropped, not pointed elsewhere.
    (r"[ \t]*<img\b[^>]*nimbra\.me/readme/[^>]*>\n?", ""),
    (r"[ \t]*<source\b[^>]*nimbra\.me/readme/[^>]*>\n?", ""),
    (r"!\[[^\]]*\]\(https?://nimbra\.me/readme/[^)]*\)", ""),
    # Upstream's servers.
    (r"push\.nimbra\.me", PUSH_HOST),
    (r"https?://themes\.nimbra\.me/?", f"{HOME}/"),
    (r"themes\.nimbra\.me", "hitechcloud.vn"),
    (r"https?://nimbra\.me/(?:releases/)?latest(-[a-z]+)?\.json", RELEASES + r"/latest/download/latest\1.json"),
    (r"https?://nimbra\.me/apt\b", RELEASES + "/latest/download"),
    (r"https?://nimbra\.me/downloads?\b/?", RELEASES + "/latest"),
    (r"\[Discord\]\(https?://nimbra\.me/discord/?\)", f"[HiTechCloud Support]({SUPPORT})"),
    (r"https?://nimbra\.me/discord\b/?", SUPPORT),
    # App passwords: each provider's own help page.
    (r"https?://nimbra\.me/help/app-passwords#gmail", "https://support.google.com/accounts/answer/185833"),
    (r"https?://nimbra\.me/help/app-passwords#yahoo", "https://help.yahoo.com/kb/SLN15241.html"),
    (r"https?://nimbra\.me/help/app-passwords#aol", "https://help.aol.com/articles/Create-and-manage-app-password"),
    (r"https?://nimbra\.me/help/app-passwords#icloud", "https://support.apple.com/102654"),
    (r"https?://nimbra\.me/help\b[\w/.#?=-]*", SUPPORT),
    (r"https?://nimbra\.me/privacy\b/?", PRIVACY),
    (r"https?://nimbra\.me/terms\b/?", TERMS),
    (r"https?://nimbra\.me(?![A-Za-z0-9_])/[\w\-./#?=&%]*", HOME + "/"),
    (r"https?://nimbra\.me(?![A-Za-z0-9_])", HOME),
    (r"\b(?:hello|info|support|security)@nimbra\.me(?![A-Za-z0-9_])", "support@hitechcloud.vn"),
    (r"\b([\w.+-]+)@nimbra\.me(?![A-Za-z0-9_])", r"\1@example.com"),
    (r"nimbra\.me/apt\b", "github.com/" + ORG + "/" + REPOS["desktop"] + "/releases"),
    (r"nimbra\.me/downloads?\b", "github.com/" + ORG + "/" + REPOS["desktop"] + "/releases/latest"),
    (r"nimbra\.me(?![A-Za-z0-9_])(?:/[\w\-./#?=&%]*)?", "hitechcloud.vn"),
    (r"\b([\w.+-]+)@nimbra\.(invalid|sample|example|test)\b", r"\1@hitechcloudmail.\2"),
    (r"\b([\w.+-]+)@nimbra\b", r"\1@hitechcloudmail"),
    # Discord was upstream's chat: HiTechCloud's support site instead.
    (r'(?<=href="https://support\.hitechcloud\.vn">)Discord(?=</a>)', "Support"),
    (r'chat-Discord-5865F2\?style=flat&logo=discord&logoColor=white" alt="Discord"',
     'support-HiTechCloud-0b6fb8?style=flat" alt="HiTechCloud Support"'),
    # Package and bundle ids.
    (r"\bcom\.riangle\.nimbra\b", BUNDLE),
    (r"\bcom/riangle/nimbra\b", "vn/hitechcloud/mail"),
    (r"\bcom_riangle_nimbra\b", "vn_hitechcloud_mail"),
    (r"\bmsauth\.me\.nimbra\.", "msauth." + BUNDLE + "."),
    (r"\bme\.nimbra\.ios\b", BUNDLE),
    (r"\bme\.nimbra\b", BUNDLE),
    (r"\b([\w.+-]+)@riangle\.com\b", r"\1@example.com"),
    (r"\briangle\.com\b", "hitechcloud.vn"),
    (r"\bcom\.riangle\b", "vn.hitechcloud"),
    (r"\bcom/riangle\b", "vn/hitechcloud"),
]

# Names in every kind of file, after URL_RULES. {D} is the display name or the identifier,
# by context (see rewrite()); {L} is the lone lowercase name (FLAT).
NAME_RULES = [
    # Header names, matched without case: X-Nimbra-Device and x-nimbra-device alike.
    (r"\b([Xx])-Nimbra-", r"\1-HiTechCloud-Mail-"),
    (r"\b([Xx])-nimbra-", r"\1-hitechcloud-mail-"),
    (r"\b([Xx])-NIMBRA-", r"\1-HITECHCLOUD-MAIL-"),
    # The URL scheme, nimbra:message/... and NIMBRA:... as people type it.
    (r"Nimbra:(?=//)", "HiTechCloud-Mail:"),
    (r"nimbra:(?![: ])", KEBAB + ":"),
    (r"NIMBRA:(?![: ])", KEBAB.upper() + ":"),
    (r"Nimbra\.app\b", IDENT + ".app"),
    # Compounds in translations (Nimbra-Link, Nimbra-Neuigkeiten) are read: {T}.
    (r"Nimbra(?=-[A-Za-z]*[a-z][A-Za-z]*(?![A-Za-z0-9.]*\.[a-z]{2,4}\b))", "{T}"),
    (r"Nimbra(?=[-.][A-Za-z0-9])", IDENT),  # file names, Swift module paths
    (r"\bNIMBRA_", UPPER + "_"),
    (r"_NIMBRA\b", "_" + UPPER),
    (r"\bNIMBRA\b", UPPER),
    (r"NIMBRA", UPPER),
    (r"Nimbra(?=[A-Za-z0-9_])", IDENT),
    (r"(?<=[A-Za-z0-9_])(?<!\\[ntr0])Nimbra", IDENT),
    (r"(?<=[A-Za-z0-9_]\.)Nimbra\b", IDENT),  # Theme.Nimbra (Android styles)
    (r"Nimbra", "{D}"),
    (r"\bnimbra://", KEBAB + "://"),
    (r"\bnimbra::", SNAKE + "::"),
    (r"\bnimbra\.exe\b", KEBAB + ".exe"),
    (r'(?<=["\'`])nimbra(?=: )', KEBAB),  # log prefixes
    (r"(?<=/)nimbra\b(?![_])", KEBAB),  # paths: target/release/nimbra, .config/nimbra
    # The binary and package name.
    (r'(?<=name = ")nimbra(?=")', KEBAB),
    (r'(?<=default-run = ")nimbra(?=")', KEBAB),
    (r"(?<=Exec=)nimbra\b", KEBAB),
    (r"(?<=<string>)nimbra(?=</string>)", KEBAB),
    (r'(?<=scheme=")nimbra(?=")', KEBAB),
    (r"(?<=Package: )nimbra\b", KEBAB),
    (r"(?<=Name: )nimbra\b", KEBAB),
    (r"(?<=pkgname=)nimbra\b", KEBAB),
    (r"nimbra-", KEBAB + "-"),
    (r"-nimbra\b", "-" + KEBAB),
    (r"nimbra_", SNAKE + "_"),
    (r"_nimbra", "_" + SNAKE),
    (r"\bnimbra\b", "{L}"),
    (r"nimbra", FLAT),
    # Inflected forms in translations (Nimbry, Nimbru, Nimbrës, ...).
    (r"Nimbr\w*", "{D}"),
    (r"nimbr\w*", "{L}"),
]

# --------------------------------------------------------------------------------------
# How each kind of file is read.
C_LIKE = {
    ".rs", ".kt", ".kts", ".swift", ".java", ".js", ".mjs", ".cjs", ".ts", ".c", ".h",
    ".m", ".mm", ".gradle", ".css", ".scss", ".go",
}
HASH_LIKE = {
    ".sh", ".bash", ".py", ".rb", ".toml", ".yml", ".yaml", ".ps1", ".cmake", ".pro",
    ".properties", ".cfg", ".conf", ".spec", ".gitignore", ".gitattributes", ".iss",
    ".xcconfig", ".nsi", ".in", ".service",
}
HASH_NAMES = {"Makefile", "PKGBUILD", "AppRun", "release", "gradlew", "CODEOWNERS",
              "Brewfile", "Dockerfile"}
# Markup and text: everything else that decodes as UTF-8.
# Files whose values are identifiers more than prose.
IDENT_TEXT = {".plist", ".entitlements", ".pbxproj", ".xcscheme", ".modulemap"}


def kind_of(path: Path) -> str:
    if path.suffix in C_LIKE:
        return "c"
    if path.suffix in HASH_LIKE or path.name in HASH_NAMES:
        return "hash"
    if path.suffix in IDENT_TEXT:
        return "ident"
    return "text"


def is_binary(data: bytes) -> bool:
    if b"\0" in data[:8192]:
        return True
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return True
    return False


COMPILED_URL = [(re.compile(p), r) for p, r in URL_RULES]
COMPILED_NAME = [(re.compile(p), r) for p, r in NAME_RULES]


def rename_text(text: str, display: bool, lone: str, translation: bool = False) -> str:
    for pat, rep in COMPILED_URL:
        text = pat.sub(rep, text)
    d = DISPLAY if display else IDENT
    t = DISPLAY if translation else IDENT
    for pat, rep in COMPILED_NAME:
        if "nimbr" not in text.lower():
            break
        text = pat.sub(rep.replace("{D}", d).replace("{L}", lone).replace("{T}", t), text)
    return text


def is_translation(path: Path) -> bool:
    """Strings people read in their language: Fluent, Android strings, Apple strings."""
    if path.suffix in {".ftl", ".xcstrings", ".strings", ".stringsdict"}:
        return True
    return path.suffix == ".xml" and path.parent.name.startswith("values")


# --------------------------------------------------------------------------------------
# Segmenting code into code, strings and comments, so a display name only lands where
# people read it and code keeps valid identifiers.

def segments_c(text: str, multiline: bool = False, quotes: bool = False):
    """Yields (kind, chunk) with kind 'code', 'str' or 'comment' for C-like sources."""
    i, n, start = 0, len(text), 0
    out = []
    while i < n:
        c = text[i]
        if c == "/" and i + 1 < n and text[i + 1] == "/":
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(("code", text[start:i]))
            out.append(("comment", text[i:j]))
            i = start = j
            continue
        if c == "/" and i + 1 < n and text[i + 1] == "*":
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            out.append(("code", text[start:i]))
            out.append(("comment", text[i:j]))
            i = start = j
            continue
        if c == '"' and i > 0 and text[i - 1] == "'" and text.startswith("'", i + 1):
            i += 1  # the character literal '"'
            continue
        if quotes and c in "'`":
            out.append(("code", text[start:i]))
            j = i + 1
            while j < n and text[j] != c and (c == "`" or text[j] != "\n"):
                j += 2 if text[j] == "\\" else 1
            j = min(j + 1, n)
            out.append(("str", text[i:j]))
            i = start = j
            continue
        if c == '"':
            out.append(("code", text[start:i]))
            if text.startswith('"""', i):
                j = text.find('"""', i + 3)
                j = n if j < 0 else j + 3
            else:
                # Rust raw strings: r#"..."#
                hashes = 0
                k = i - 1
                while k >= 0 and text[k] == "#":
                    hashes += 1
                    k -= 1
                if hashes and k >= 0 and text[k] in "rb":
                    end = '"' + "#" * hashes
                    j = text.find(end, i + 1)
                    j = n if j < 0 else j + len(end)
                else:
                    j = i + 1
                    # Rust strings may span lines; Kotlin, Swift and C strings may not.
                    while j < n and text[j] != '"' and (multiline or text[j] != "\n"):
                        j += 2 if text[j] == "\\" else 1
                    j = min(j + 1, n)
            out.append(("str", text[i:j]))
            i = start = j
            continue
        i += 1
    out.append(("code", text[start:]))
    return out


def segments_hash(text: str):
    """Comments after #, double-quoted strings, the rest code (shell, YAML, TOML...)."""
    out = []
    for line in text.splitlines(keepends=True):
        i, n, start = 0, len(line), 0
        while i < n:
            c = line[i]
            if c == "#" and (i == 0 or line[i - 1] in " \t"):
                out.append(("code", line[start:i]))
                out.append(("comment", line[i:]))
                start = i = n
                break
            if c == '"':
                j = i + 1
                while j < n and line[j] != '"':
                    j += 2 if line[j] == "\\" else 1
                out.append(("code", line[start:i]))
                out.append(("str", line[i : j + 1]))
                i = start = j + 1
                continue
            i += 1
        if start < n:
            out.append(("code", line[start:]))
    return out


KEEP_BLOCK = re.compile(r"(hitechcloud:keep\b.*?/hitechcloud:keep\b)", re.S)


def rewrite(text: str, kind: str, path: Path) -> str:
    """Rewrites `text`, except between `hitechcloud:keep` and `/hitechcloud:keep` markers
    (in a comment: `<!-- hitechcloud:keep -->` ... `<!-- /hitechcloud:keep -->`), which hold
    what HiTechCloud wrote about upstream on purpose (credits, the fork notice)."""
    if "nimbr" not in text.lower() and "riangle" not in text.lower():
        return text
    if "hitechcloud:keep" in text:
        parts = KEEP_BLOCK.split(text)
        return "".join(p if i % 2 else rewrite_all(p, kind, path) for i, p in enumerate(parts))
    return rewrite_all(text, kind, path)


def rewrite_all(text: str, kind: str, path: Path) -> str:
    if "nimbr" not in text.lower() and "riangle" not in text.lower():
        return text
    if kind == "c":
        parts = []
        js = path.suffix in {".js", ".mjs", ".cjs", ".ts"}
        for k, chunk in segments_c(text, multiline=path.suffix == ".rs", quotes=js):
            parts.append(rename_text(chunk, display=(k != "code"), lone=FLAT))
        return "".join(parts)
    if kind == "hash":
        parts = []
        for k, chunk in segments_hash(text):
            display = k == "comment" or (k == "str" and " " in chunk.strip('"'))
            parts.append(rename_text(chunk, display=display, lone=FLAT))
        return "".join(parts)
    if kind == "ident":
        return rename_text(text, display=False, lone=FLAT)
    # Text and markup. The lone lowercase name stays one identifier-safe word everywhere,
    # so that keys written in one language and read in another still match.
    return rename_text(text, display=True, lone=FLAT, translation=is_translation(path))


# --------------------------------------------------------------------------------------
# Paths.

def git(*args, check=True, capture=True):
    return subprocess.run(["git", "-C", str(ROOT), *args], check=check,
                          capture_output=capture, text=True)


def tracked_files():
    out = git("ls-files", "-z").stdout
    return [p for p in out.split("\0") if p]


def kept(rel: str) -> bool:
    return any(p.search(rel) for p in KEEP)


def new_path(rel: str) -> str:
    parts = rel.split("/")
    joined = "/".join(parts)
    joined = joined.replace("com/riangle/nimbra", "vn/hitechcloud/mail")
    out = []
    for part in joined.split("/"):
        if "nimbr" in part.lower() or "riangle" in part.lower():
            part = rename_text(part, display=False, lone=KEBAB)
        out.append(part)
    return "/".join(out)


def rename_paths(check: bool) -> list:
    moves = []
    for rel in tracked_files():
        # Kept files keep their contents, but move with a renamed folder.
        dest = new_path(rel)
        if dest != rel:
            moves.append((rel, dest))
    if check:
        return moves
    for src, dest in moves:
        (ROOT / dest).parent.mkdir(parents=True, exist_ok=True)
        git("mv", "-k", src, dest)
    # Drop folders the moves emptied.
    for dirpath, dirnames, filenames in os.walk(ROOT, topdown=False):
        if "/.git" in dirpath or dirpath.endswith("/.git"):
            continue
        if Path(dirpath) != ROOT and not os.listdir(dirpath):
            try:
                os.rmdir(dirpath)
            except OSError:
                pass
    return moves


def rewrite_files(check: bool) -> list:
    changed = []
    for rel in tracked_files():
        if kept(rel):
            continue
        path = ROOT / rel
        if not path.is_file() or path.is_symlink():
            continue
        data = path.read_bytes()
        if is_binary(data):
            continue
        text = data.decode("utf-8")
        new = rewrite(text, kind_of(path), path)
        if new != text:
            changed.append(rel)
            if not check:
                path.write_text(new, encoding="utf-8")
    return changed


# --------------------------------------------------------------------------------------
# Repository-specific changes (patches.py next to this file).

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", choices=["core", "desktop", "android", "ios", "tap", "push"])
    ap.add_argument("--icons", action="store_true", help="write the app icons too")
    ap.add_argument("--check", action="store_true", help="only report what is left")
    args = ap.parse_args()

    sys.path.insert(0, str(HERE))
    import patches  # noqa: E402

    if args.check:
        moves = rename_paths(True)
        changed = rewrite_files(True)
        for src, dest in moves:
            print(f"rename {src} -> {dest}")
        for rel in changed:
            print(f"rewrite {rel}")
        sys.exit(1 if moves or changed else 0)

    patches.before(args.repo, ROOT)
    moves = rename_paths(False)
    changed = rewrite_files(False)
    patches.after(args.repo, ROOT)
    if args.icons:
        import icons  # noqa: E402
        icons.write(args.repo, ROOT, HERE / "brand")
    # Longer names change how rustfmt lays lines out.
    if (ROOT / "Cargo.toml").exists():
        try:
            subprocess.run(["cargo", "fmt", "--all"], cwd=ROOT, check=False)
        except FileNotFoundError:
            print("cargo not found: run `cargo fmt --all` yourself")
    print(f"{len(moves)} paths renamed, {len(changed)} files rewritten")


if __name__ == "__main__":
    main()
