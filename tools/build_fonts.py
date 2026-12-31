"""Build the two local display fonts from the user's OFL Noto Sans SC variable font."""

import argparse
import json
import string
from pathlib import Path

from fontTools import subset
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph
from fontTools.varLib.instancer import instantiateVariableFont

SOURCE = Path(__file__).resolve().parents[1] / "pc-0.42/font-source"


def source(name):
    return json.loads((SOURCE / name).read_text(encoding="utf-8"))


def fontbase(path, text):
    f = TTFont(path, recalcTimestamp=False)
    if (
        "Open Font License" not in (f["name"].getDebugName(13) or "")
        or "Noto Sans SC" not in (f["name"].getDebugName(1) or "")
        or "fvar" not in f
    ):
        raise ValueError(
            "Expected the variable Noto Sans SC typeface, licensed under SIL OFL 1.1."
        )
    o = subset.Options()
    o.layout_features = []
    o.recommended_glyphs = True
    o.name_IDs = ["*"]
    o.name_languages = ["*"]
    sub = subset.Subsetter(options=o)
    sub.populate(text=text)
    sub.subset(f)
    for t in ["GSUB", "GPOS", "GDEF", "BASE", "vmtx", "vhea", "VORG", "STAT", "DSIG"]:
        if t in f:
            del f[t]
    return f


def rename(f, name):
    values = {
        1: name,
        2: "Regular",
        3: "DFZH 1.000 " + name,
        4: name,
        5: "Version 1.000",
        6: name.replace(" ", ""),
        16: name,
        17: "Regular",
        0: "Copyright 2014-2021 Adobe (http://www.adobe.com/), with Reserved Font Name 'Source'. Chinese UI layout additions by YunShan_You.",
        13: "This Font Software is licensed under the SIL Open Font License, Version 1.1. See OFL.txt.",
        14: "https://openfontlicense.org",
    }
    for id, val in values.items():
        f["name"].removeNames(nameID=id)
        f["name"].setName(val, id, 3, 1, 0x409)
    for id in [18, 21, 22, 25]:
        f["name"].removeNames(nameID=id)


def article_words():
    result = {}
    for word, translated in source("article-words.json").items():
        for k in [word, word.capitalize()]:
            result[k] = translated
    return result


def addlayout(f, pairs):
    cmap = f.getBestCmap()

    def glyphs(st):
        return " ".join(cmap[ord(c)] for c in st)

    rules = [
        "languagesystem DFLT dflt;",
        "languagesystem latn dflt;",
        "languagesystem cyrl dflt;",
    ]
    single = []
    b = []
    undo = []
    order = list(f.getGlyphOrder())
    start = []
    end = []
    # Replace only complete words. The second lookup undoes any match adjacent to a letter.
    letters = (
        string.ascii_letters + "Ёё" + "".join(chr(i) for i in range(1040, 1104)) + "_"
    )
    groups = {}
    for i, (key, to) in enumerate(
        sorted(pairs.items(), key=lambda e: (e[0][0], -len(e[0]), e[0]))
    ):
        if any(ord(c) not in cmap for c in key + to):
            continue
        name = f"df{i:05d}"
        order.append(name)
        f["glyf"].glyphs[name] = Glyph()
        f["hmtx"].metrics[name] = (500, 0)
        if "gvar" in f:
            f["gvar"].variations[name] = []
        s = glyphs(key)
        if key[0] in letters:
            start.append(name)
        if key[-1] in letters:
            end.append(name)
        (groups.setdefault(key[0], []) if len(key) > 1 else single).append(
            "sub " + s + " by " + name + ";"
        )
        b.append("sub " + name + " by " + glyphs(to) + ";")
        undo.append("sub " + name + " by " + s + ";")
    f.setGlyphOrder(order)
    # Preserve technical codes such as [DF-LAUNCH], addresses and file paths.
    rules += [
        "@word = [" + glyphs(letters + "-/@\\") + "];",
        "@first = [" + " ".join(start) + "];",
        "@last = [" + " ".join(end) + "];",
    ]

    def lookup(name, arr):
        rules.extend(["lookup " + name + " useExtension {"] + arr + ["} " + name + ";"])

    lookup("restore", undo)
    rules.append("feature rlig {")
    # Small subtables keep 16-bit OpenType offsets valid even with long labels.
    combined = []
    n = 0
    for vals in groups.values():
        if n + len(vals) > 245:
            combined.append("subtable;")
            n = 0
        combined.extend(vals)
        n += len(vals)
    lookup("phrases", combined)
    if single:
        lookup("specials", single)
    lookup(
        "boundary",
        [
            "sub @word @first' lookup restore;",
            "sub @last' lookup restore @word;",
            "sub @last' lookup restore @first;",
        ],
    )
    lookup("chinese", b)
    rules += ["} rlig;"]
    # Optional fallback for line breaks in the long articles only. No word substitution in editable fields.
    ww = article_words()
    start = []
    single = []
    aa = []
    bb = []
    undo = []
    for i, (word, to) in enumerate(
        sorted(ww.items(), key=lambda x: (x[0][0], -len(x[0]), x[0]))
    ):
        if any(ord(c) not in cmap for c in word + to):
            continue
        name = f"wb{i:05d}"
        order.append(name)
        start.append(name)
        f["glyf"].glyphs[name] = Glyph()
        f["hmtx"].metrics[name] = (500, 0)
        if "gvar" in f:
            f["gvar"].variations[name] = []
        s = glyphs(word)
        (aa if len(word) > 1 else single).append("sub " + s + " by " + name + ";")
        bb.append("sub " + name + " by " + glyphs(to) + ";")
        undo.append("sub " + name + " by " + s + ";")
    f.setGlyphOrder(order)
    rules += ["@tokens = [" + " ".join(start) + "];"]
    lookup("tokRestore", undo)
    rules += ["feature ss01 {"]
    lookup("tokRead", aa)
    lookup("tokMini", single)
    lookup(
        "tokGuard",
        [
            "sub @word @tokens' lookup tokRestore;",
            "sub @tokens' lookup tokRestore @word;",
            "sub @tokens' lookup tokRestore @tokens;",
        ],
    )
    lookup("tokShown", bb)
    rules += ["} ss01;"]
    addOpenTypeFeaturesFromString(f, "\n".join(rules))
    print("GSUB", len(b), "groups", len(groups), flush=True)


def build_fonts(path, build):
    if build.resolve() == SOURCE.parent / "launcher/data/ui/assets/fonts":
        raise ValueError(
            "Build into a separate directory and compare before replacing any distribution files."
        )
    build.mkdir(exist_ok=True, parents=True)
    pairs = source("phrases.json")
    original = TTFont(path)
    whitelist = original.getBestCmap()
    missing = {c for a, b in pairs.items() for c in a + b if ord(c) not in whitelist}
    if missing:
        raise ValueError(
            "Source font lacks required characters: " + str(sorted(missing))[:80]
        )
    chars = set(
        "".join(article_words().values())
        + "".join(pairs)
        + "".join(pairs.values())
        + source("extra-characters.json")
    )
    for l, h in [
        (32, 591),
        (0x400, 0x52F),
        (0x2000, 0x206F),
        (0x2190, 0x21FF),
        (0x20A0, 0x20BE),
        (0x2100, 0x214F),
        (0x3000, 0x303F),
        (0xFF00, 0xFF65),
    ]:
        chars.update(map(chr, range(l, h + 1)))
    base = fontbase(path, "".join(sorted(chars)))
    addlayout(base, pairs)
    for name, weight, file in [
        ("DF Han UI", None, "Rubik-Variable.ttf"),
        ("DF Han Head", 690, "RussoOne-Regular.ttf"),
    ]:
        if weight:
            f = instantiateVariableFont(base, {"wght": weight}, inplace=True)
        else:
            f = base
        rename(f, name)
        f.save(build / file)
        check = TTFont(build / file)
        print(
            file, (build / file).stat().st_size, len(check.getGlyphOrder()), flush=True
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "font", type=Path, help="Path to the original NotoSansSC-VF.ttf"
    )
    parser.add_argument(
        "output", type=Path, help="Local output folder, e.g. dist/fonts"
    )
    args = parser.parse_args()
    build_fonts(args.font, args.output)
