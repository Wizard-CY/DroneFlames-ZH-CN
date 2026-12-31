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
    "df_zh/texts.zip": "1dbd89da4612f000e90eda005f3afb8c1d5cd4d0cd83f9daaaca64aceb9f1f9a",
}
RESOURCES = {
    "core/loc.gd", "core/loc.gd.remap",
    "ui/lang_picker.gd", "ui/lang_picker.gd.remap",
    "translations/zh.po", "df_zh/names.json", "df_zh/ui_zh.gd",
    "df_zh/dynamic.gd", "df_zh/formats.json",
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
        rules = json.loads(z.read("df_zh/formats.json"))
        check(sum(len(group) for group in rules.values()) == 2172, "dynamic text rule count")
        for group in rules.values():
            scores = [item[2] for item in group]
            check(scores == sorted(scores, reverse=True), "rule precedence")
            for pattern, fragments, _ in group:
                check(pattern.startswith(r"\A") and pattern.endswith(r"\z"), "rule boundaries")
                check(2 <= len(fragments) <= 8 and all(isinstance(x, str) for x in fragments),
                      "format arguments")
        po = z.read("translations/zh.po").decode("utf-8")
        check(sum(ln.startswith("msgid ") for ln in po.splitlines()) == 13225,
              "13,224 PO messages plus header")
        check(all(s in po for s in ("空降部队与特种兵", "第 %d 舰队", "国家与城市..",
                                    "限时请求", "电网警报", "互不侵犯条约")), "sample strings")
        for name in z.namelist():
            content = z.read(name)
            check(all(marker not in content for marker in (
                b"LocalisedQA", b"res://qa.gd", b'ZH_OUTPUT', b'DroneFlames-CN-QA-41')),
                  "test reference in " + name)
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
    print("OK: 3 patch files, 13,224 messages, 2,172 rules, 23,478 names, 22 tutorial clips, 139 cues")
    if archive:
        lines = (ROOT / "SHA256SUMS.txt").read_text("utf-8").splitlines()
        lines = [line for line in lines if line.endswith("  DroneFlames-ZH-CN-PC-0.33.5.41-v1.1.0.zip")]
        check(len(lines) == 1, "release manifest")
        expected = lines[0].split()[0]
        data = archive.read_bytes()
        check(hashlib.sha256(data).hexdigest() == expected, "release SHA-256")
        with ZipFile(io.BytesIO(data)) as z:
            verify_zip(z, [*FILES, "CREDITS.txt"])
            check(z.read("CREDITS.txt") == (ROOT / "docs/credits-0.33.5.41.txt").read_bytes(), "CREDITS.txt")
            for name in FILES:
                check(z.read(name) == (tree / name).read_bytes(), name)
        print("OK: release SHA-256, three patch files and CREDITS.txt match")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", help="Optional release ZIP")
    verify(parser.parse_args().archive)
