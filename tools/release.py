"""Package or check the two v2.0.0 downloads. Verification never launches an EXE."""

import argparse
import json
import re
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pc-0.42"
GAME = "DroneFlames-ZH-CN-PC-0.42.13.11-v2.0.0.zip"
LAUNCHER = "DroneFlames-ZH-CN-Launcher-1.1.20-v2.0.0.zip"
TOOL = "Launcher-ZH.exe"
TOOL_HASH = "a2fd92f06916ee177203735b167eb6c05fc34c0f2e002cf32d817a892563d892"
COMMON = {"CREDITS.txt": ROOT / "CREDITS.txt", "Guide.html": SOURCE / "guide.html"}
GAME_FILES = [
    "bin/override.cfg",
    "bin/dfzh_ui/main.gd",
    "bin/dfzh_ui/names.json",
    "bin/dfzh_ui/zh.json",
    "README.txt",
]
LAUNCHER_FILES = [
    "data/appearance.json",
    "data/ui/assets/fonts/Rubik-Variable.ttf",
    "data/ui/assets/fonts/RussoOne-Regular.ttf",
    "data/ui/assets/banners/banners.json",
    "data/ui/assets/videos/videos.json",
    "LauncherPatch.cs",
    "OFL.txt",
    "README.txt",
]
# Pin the tested display assets independently of the ZIP and its internal manifest.
PINNED = {
    "bin/override.cfg": "c933a248c1f89ce943c3cbf481670975ab5e3e08355372c58f4f3ae2457f2b16",
    "bin/dfzh_ui/main.gd": "15c56b8034e512f2082fa532d369a2420316d8ed739fd51cb0c65ba5956d85ce",
    "bin/dfzh_ui/names.json": "e2dccc2d54da07f49f9b71fd23d4bc78b83adcbd8e8a59a05114d4583aeed5a7",
    "bin/dfzh_ui/zh.json": "cacda96fb06261ec34f74b9997b9a62771e25164301641274447254563d26836",
    "data/appearance.json": "3814ace1afaf9108841eb0809b6ecd47b96f2822e41355d05e6468cee87560f1",
    "data/ui/assets/fonts/Rubik-Variable.ttf": "e14ab3358ba5c328c0378f7716088abaafcf9e9de292575cb5038defc95c40d7",
    "data/ui/assets/fonts/RussoOne-Regular.ttf": "c97f9378ebac9ec0878eb985cebb6ada348418b0b0526c94ee4d7f7352300b6b",
    "data/ui/assets/banners/banners.json": "ebfe82b24b3fa9f85452c34179d43d25c8c0864a8e50674e13ffdca25e1c3f33",
    "data/ui/assets/videos/videos.json": "b3d41cd7f70102cc7c70090d014339e9ac58260ddf723de40e91ec02791cc9c9",
}


def check(ok, what):
    if not ok:
        raise SystemExit("FAIL: " + what)


def digest(data):
    return sha256(data).hexdigest()


def manifest(files):
    return "".join(f"{digest(files[k])}  {k}\n" for k in sorted(files)).encode("utf-8")


def records(name):
    check(name in (GAME, LAUNCHER), "unknown release archive")
    folder, names = (
        ("game", GAME_FILES) if name == GAME else ("launcher", LAUNCHER_FILES)
    )
    paths = {k: SOURCE / folder / k for k in names}
    paths.update(COMMON)
    files = {}
    for key, f in paths.items():
        check(f.resolve() == f and f.is_file(), "missing file or link: " + key)
        files[key] = f.read_bytes()
        if key in PINNED:
            check(digest(files[key]) == PINNED[key], "changed resource: " + key)
    return files


def verify_source():
    game, launcher = records(GAME), records(LAUNCHER)
    for name, files in ((GAME, game), (LAUNCHER, launcher)):
        for path in ("CREDITS.txt", "README.txt", "Guide.html"):
            txt = files[path].decode("utf-8-sig")
            for credit in (
                "YunShan_You（悠云山）",
                "Wizard-CY",
                "SNAIPIX STUDIO",
                "@droneflamesmod",
            ):
                check(credit in txt, f"{name} / {path}: {credit}")
        for path, data in files.items():
            for marker in (
                b"\\users\\",
                b":/users/",
                b"account.json",
                b"refresh_token",
                b"access_token",
                b"begin private key",
            ):
                check(marker not in data.lower(), "local profile reference in " + path)
    credits = game["CREDITS.txt"].decode("utf-8-sig")
    for word in (
        "Oleksandr Kolesnyk",
        "Oleksandr Posmarenko",
        "Mykyta Povar",
        "@good_boy_irl",
        "@nufxa",
        "makkaX2",
        "zxw0627",
        "@CryptoAngelazaz",
        "@tokio_drifter",
        "@witching1",
        "Noto Sans SC",
        "Adobe",
    ):
        check(word in credits, "missing attribution " + word)
    names = json.loads(game["bin/dfzh_ui/names.json"])
    check(len(names) == 49061 and len(set(names.values())) == 23478, "name counts")
    check(
        all(
            x == x.lower() and re.fullmatch(r"[\u3400-\u9fff·]+", y)
            for x, y in names.items()
        ),
        "name substitutions",
    )
    translations = json.loads(game["bin/dfzh_ui/zh.json"])
    check(
        [len(translations[k]) for k in ("labels", "units", "contextTerms", "fragments")]
        == [290, 56, 68, 95],
        "game dictionary",
    )
    check(
        b'DFChineseSupplement="*res://dfzh_ui/main.gd"' in game["bin/override.cfg"],
        "registration",
    )
    check(b'const SUPPORTED := "0.42.13.11"' in game["bin/dfzh_ui/main.gd"], "version")
    cfg = json.loads(launcher["data/appearance.json"])
    check(set(cfg) == {"mcp_custom_css", "mcp_element_overrides"}, "appearance fields")
    labels = cfg["mcp_element_overrides"]
    check(
        len(labels) == 340 and all(set(v) == {"text"} for v in labels.values()),
        "labels",
    )
    check(
        not re.search(
            r"@import|url\s*\(|javascript:|expression\s*\(|<script",
            cfg["mcp_custom_css"],
            re.IGNORECASE,
        ),
        "unexpected CSS",
    )
    check(labels["#btn-crossplay-login"]["text"] == "登录并联机", "online button")
    code = launcher["LauncherPatch.cs"].decode("utf-8-sig")
    check(
        all(h in code for n, h in PINNED.items() if n.startswith("data/")),
        "installer checksums",
    )
    for kind, size, sub in [("videos", 8, "subtitle"), ("banners", 10, "desc")]:
        items = json.loads(launcher[f"data/ui/assets/{kind}/{kind}.json"])
        check(len(items) == len({i["id"] for i in items}) == size, "media IDs")
        check(
            all(
                re.search("[\u3400-\u9fff]", item[k])
                for item in items
                for k in ("title", sub)
            ),
            "media text",
        )
    check(b"SIL OPEN FONT LICENSE Version 1.1" in launcher["OFL.txt"], "OFL license")
    guide = game["Guide.html"].decode("utf-8")
    row = next(s for s in guide.splitlines() if s.startswith("const entries="))
    keys = json.loads(row.split("=", 1)[1].rstrip(";"))
    check(
        len(keys) == 1151 and all(len(x) == 3 and x[0] for x in keys),
        "offline glossary",
    )
    check(
        "开始联机.exe" not in guide and "Launcher-ZH.exe" in guide,
        "public instructions",
    )
    print(
        "OK: verified both patches, credits, font license, 49,061 spellings, 340 labels and 1,151 glossary entries."
    )


def verify_archive(path, published=True, local_tool=None):
    files = records(path.name)
    if published:
        sums = (ROOT / "SHA256SUMS.txt").read_text("utf-8").splitlines()
        targets = [s.split("  ", 1)[0] for s in sums if s.endswith("  " + path.name)]
        check(targets == [digest(path.read_bytes())], "published SHA-256: " + path.name)
    with ZipFile(path) as z:
        wanted = list(files) + ["SHA256SUMS.txt"]
        if path.name == LAUNCHER:
            wanted.append(TOOL)
        check(
            sorted(z.namelist()) == sorted(wanted),
            "unexpected, missing or duplicate path",
        )
        check(
            all(0 < item.file_size <= 4 * 1024 * 1024 for item in z.infolist()),
            "entry size",
        )
        check(z.testzip() is None, "CRC")
        for key, expected in files.items():
            check(z.read(key) == expected, "file mismatch: " + key)
        if path.name == LAUNCHER:
            files[TOOL] = z.read(TOOL)
            if local_tool is None:
                check(digest(files[TOOL]) == TOOL_HASH, "published tool binary")
            else:
                check(files[TOOL] == local_tool, "local binary mismatch")
        check(z.read("SHA256SUMS.txt") == manifest(files), "archive manifest")
    print("OK:", path.name, len(wanted), "entries including manifest")


def pack(directory, tool, local):
    directory.mkdir(parents=True, exist_ok=True)
    binary = tool.read_bytes()
    check(
        binary.startswith(b"MZ") and len(binary) < 1048576,
        "unexpected installer format",
    )
    if not local:
        check(
            digest(binary) == TOOL_HASH, "tool changed: use --local for a private build"
        )
    check(
        not any((directory / n).exists() for n in (GAME, LAUNCHER)),
        "choose an empty output directory",
    )
    checksums = {}
    for name in (GAME, LAUNCHER):
        destination = directory / name
        files = records(name)
        if name == LAUNCHER:
            files[TOOL] = binary
        files["SHA256SUMS.txt"] = manifest(files)
        with ZipFile(destination, "x") as z:
            for member in sorted(files):
                info = ZipInfo(member, date_time=(2026, 12, 31, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(
                    info, files[member], compress_type=ZIP_DEFLATED, compresslevel=9
                )
        verify_archive(
            destination, published=False, local_tool=binary if local else None
        )
        checksums[name] = destination.read_bytes()
    print(manifest(checksums).decode("utf-8"), end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "archives",
        type=Path,
        nargs="*",
        help="Official ZIP(s) to check against SHA256SUMS.txt",
    )
    parser.add_argument(
        "--build",
        type=Path,
        metavar="DIR",
        help="Create patch ZIPs in an empty directory",
    )
    parser.add_argument(
        "--tool", type=Path, help="Path to compiled Launcher-ZH.exe for packaging"
    )
    parser.add_argument(
        "--local",
        action="store_true",
        help="Build with a self-compiled tool (hash will differ)",
    )
    args = parser.parse_args()
    if bool(args.tool) != bool(args.build) or (args.local and not args.build):
        parser.error(
            "--build and --tool must be used together. --local applies only when building."
        )
    verify_source()
    for path in args.archives:
        verify_archive(path)
    if args.build:
        pack(args.build, args.tool, args.local)
