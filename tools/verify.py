"""Offline verification for the DroneFlames PC 0.33.5.41 simplified Chinese patch."""
import argparse
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "override.cfg": "631d819f47721ae3fd88144a6c229384652f05774613807c28d9805b9d87b01b",
    "df_zh/boot.gd": "1b35c918a8cb9e12992de6206b6968f3376af8f062e83dbbf7d5313036d40f80",
    "df_zh/texts.zip": "35da2d4451ba1c5b3bad96b68e888582d353c5815fabe0613fcc8dc0f682e3bf",
}
RESOURCES = {
    "core/loc.gd", "core/loc.gd.remap",
    "ui/lang_picker.gd", "ui/lang_picker.gd.remap",
    "translations/zh.po", "df_zh/names.json", "df_zh/ui_zh.gd",
    "df_zh/subs.gd", "df_zh/subtitles.json", "assets/video/tutorial/tutorial_clips.json",
}


def check(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def verify_zip(z, names):
    check(sorted(z.namelist()) == sorted(names), "unexpected or duplicate archive paths")
    check(z.testzip() is None, "CRC error")


def verify(archive=None):
    tree = ROOT / "patch"
    paths = {f.relative_to(tree).as_posix() for f in tree.rglob("*") if f.is_file()}
    check(paths == set(FILES), "patch file list")
    for name, signature in FILES.items():
        data = (tree / name).read_bytes()
        check(hashlib.sha256(data).hexdigest() == signature, name)
    with ZipFile(tree / "df_zh/texts.zip") as z:
        verify_zip(z, RESOURCES)
        names = json.loads(z.read("df_zh/names.json"))
        notes = json.loads(z.read("df_zh/subtitles.json"))
        clips = json.loads(z.read("assets/video/tutorial/tutorial_clips.json"))["clips"]
        check(len(names) == len(set(names.values())) == 23478, "name map")
        check(set(notes) == {c["id"] for c in clips} and len(notes) == len(clips) == 22, "clips")
        check(sum(len(t[2]) for t in notes.values()) == 139, "number of cues")
        for clip in clips:
            title, section, cues = notes[clip["id"]]
            zh = clip["l10n"]["zh"]
            check((title, section) == (zh["title"], zh["section"]), clip["id"])
            times = [c[0] for c in cues]
            check(times == sorted(set(times)) and times[0] == 0 and times[-1] < clip["duration"],
                  "cue timing for " + clip["id"])
    print("OK: 3 patch files, 23,478 names, 22 tutorial clips, 139 cues")
    if archive:
        expected = (ROOT / "SHA256SUMS.txt").read_text("utf-8").split()[0]
        data = archive.read_bytes()
        check(hashlib.sha256(data).hexdigest() == expected, "release SHA-256")
        with ZipFile(io.BytesIO(data)) as z:
            verify_zip(z, [*FILES, "CREDITS.txt"])
            check(z.read("CREDITS.txt") == (ROOT / "CREDITS.txt").read_bytes(), "CREDITS.txt")
            for name in FILES:
                check(z.read(name) == (tree / name).read_bytes(), name)
        print("OK: release SHA-256, three patch files and CREDITS.txt match")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", help="Optional release ZIP")
    verify(parser.parse_args().archive)
