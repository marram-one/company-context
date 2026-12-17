"""Validoi ja paketoi company-context-skills.

Ajo paketin juuresta:  python3 tools/package.py
- kopioi shared/glossary.md jokaisen skillin references/glossary.md:ksi ja shared/approval.md niille skilleille, jotka kirjoittavat otsakkeita
- synkronoi shared/safety.md jokaisen SKILL.md:n turvasääntöjen kohdalle (merkit safety:start ja safety:end)
- tarkistaa jokaisen skillin Agent Skills -määrittelyn (agentskills.io/specification) ja Marramin skillistandardin mukaan
- tekee dist/<skilli>.zip (SKILL.md zipin juuressa) ja dist/company-context-skills.zip (kaikki skillit ja README:t)

Virallinen tarkistin on skills-ref (github.com/agentskills/agentskills). Tämä skripti tarkistaa samat
määrittelyn säännöt sekä Marramin omat lisäsäännöt.
"""
import re, sys, shutil, zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ["agent-inventory", "context-folder-setup", "write-for-agents",
          "shared-context-test", "agent-intake", "vendor-check"]
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BANNED_FI = ["hyödyntää", "mahdollistaa", "toteuttaa", "kokonaisvaltai", "pelinvaihtaja", "mullistava"]


def check(skill: str) -> list[str]:
    errs, d = [], ROOT / skill
    md = (d / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    if not m:
        return [f"{skill}: SKILL.md: otsake puuttuu"]
    fm = yaml.safe_load(m.group(1))
    extra = set(fm) - ALLOWED
    if extra:
        errs.append(f"{skill}: tuntemattomat otsakekentät {sorted(extra)}")
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not (1 <= len(name) <= 64 and NAME_RE.match(name)):
        errs.append(f"{skill}: name ei kelpaa: {name!r}")
    if name != d.name:
        errs.append(f"{skill}: name {name!r} ei vastaa kansion nimeä")
    if not (1 <= len(desc) <= 1024):
        errs.append(f"{skill}: description {len(desc)} merkkiä (1–1024)")
    if "<" in desc or ">" in desc:
        errs.append(f"{skill}: description sisältää kulmasulkeita")
    if "compatibility" in fm and not (1 <= len(fm["compatibility"]) <= 500):
        errs.append(f"{skill}: compatibility yli 500 merkkiä")
    meta = fm.get("metadata", {})
    if not all(isinstance(k, str) and isinstance(v, str) for k, v in meta.items()):
        errs.append(f"{skill}: metadata ei ole merkkijono→merkkijono")
    for k in ("author", "version", "package", "source-book", "source-chapter"):
        if k not in meta:
            errs.append(f"{skill}: metadata.{k} puuttuu (Marramin standardi)")
    if fm.get("license") != "CC-BY-4.0":
        errs.append(f"{skill}: license ei ole CC-BY-4.0")
    lines = md.count("\n") + 1
    if lines >= 500:
        errs.append(f"{skill}: SKILL.md {lines} riviä (raja 500)")
    words = len(md.split())
    if words > 3500:  # karkea arvio: 3500 sanaa ≈ 5000 tokenia
        errs.append(f"{skill}: SKILL.md {words} sanaa, yli suosituksen")
    for f in ("README.md", "assets/output-template.md", "references/examples.md", "references/glossary.md"):
        if not (d / f).exists():
            errs.append(f"{skill}: {f} puuttuu")
    for link in re.findall(r"\]\(([^)#]+)\)", md):
        if link.startswith("http"):
            continue
        if "\\" in link or link.count("/") > 1:
            errs.append(f"{skill}: viittaus {link} ei ole yhden tason suhteellinen polku")
        elif not (d / link).exists():
            errs.append(f"{skill}: viittaus {link} ei osoita olemassa olevaan tiedostoon")
    for f in d.rglob("*"):
        if f.suffix in {".py", ".sh", ".js"}:
            errs.append(f"{skill}: skripti {f.name} (Marramin standardi: ei skriptejä)")
    body = md[m.end():].lower()
    for w in BANNED_FI:
        if w in body and "avoid" not in body[max(0, body.find(w) - 200):body.find(w)]:
            errs.append(f"{skill}: kieltosana {w} SKILL.md:ssä")
    return errs


APPROVAL_SKILLS = ["context-folder-setup", "write-for-agents"]
SAFETY_RE = re.compile(r"<!-- safety:start -->\n.*?\n<!-- safety:end -->", re.S)


def sync_shared() -> list[str]:
    errs = []
    glossary = ROOT / "shared" / "glossary.md"
    safety = (ROOT / "shared" / "safety.md").read_text(encoding="utf-8").strip()
    block = "<!-- safety:start -->\n" + safety + "\n<!-- safety:end -->"
    for s in SKILLS:
        shutil.copyfile(glossary, ROOT / s / "references" / "glossary.md")
        if s in APPROVAL_SKILLS:
            shutil.copyfile(ROOT / "shared" / "approval.md", ROOT / s / "references" / "approval.md")
        p = ROOT / s / "SKILL.md"
        md = p.read_text(encoding="utf-8")
        if len(SAFETY_RE.findall(md)) != 1:
            errs.append(f"{s}: turvasääntöjen merkit puuttuvat tai toistuvat")
            continue
        p.write_text(SAFETY_RE.sub(lambda _: block, md), encoding="utf-8")
        head = md[:md.find("## Workflow")]
        if "<!-- safety:start -->" not in head:
            errs.append(f"{s}: turvasäännöt eivät ole ennen työnkulkua")
        tpl = (ROOT / s / "assets" / "output-template.md").read_text(encoding="utf-8")
        if "## Seuraavaksi" not in tpl:
            errs.append(f"{s}: tulospohjasta puuttuu Seuraavaksi")
    return errs


def main() -> int:
    errs = sync_shared()
    errs += [e for s in SKILLS for e in check(s)]
    for e in errs:
        print("VIRHE", e)
    if errs:
        return 1
    dist = ROOT / "dist"
    shutil.rmtree(dist, ignore_errors=True)
    dist.mkdir()
    (dist / "claude-chatgpt").mkdir()
    (dist / "copilot").mkdir()
    # Jakelupaketti: Claude ja ChatGPT vaativat skillikansion zipin sisälle,
    # Microsoft Copilot vaatii SKILL.md:n zipin juureen.
    top = "company-context-skills-1.1"
    bundle = zipfile.ZipFile(dist / "company-context-skills-1.1.zip", "w", zipfile.ZIP_DEFLATED)
    for f in ("LUEMINUT.md", "README.md", "NAIN-RAKENNETTU.md", "CHANGELOG.md", "LICENSE"):
        bundle.write(ROOT / f, f"{top}/{f}")
    for f in sorted((ROOT / "esimerkkiajot").glob("*.md")):
        bundle.write(f, f"{top}/esimerkkiajot/{f.name}")
    for s in SKILLS:
        files = [f for f in sorted((ROOT / s).rglob("*")) if f.is_file()]
        with zipfile.ZipFile(dist / "claude-chatgpt" / f"{s}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in files:
                z.write(f, f"{s}/{f.relative_to(ROOT / s).as_posix()}")
        with zipfile.ZipFile(dist / "copilot" / f"{s}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in files:
                z.write(f, f.relative_to(ROOT / s).as_posix())
        bundle.write(dist / "claude-chatgpt" / f"{s}.zip", f"{top}/claude-chatgpt/{s}.zip")
        bundle.write(dist / "copilot" / f"{s}.zip", f"{top}/copilot/{s}.zip")
        for f in files:
            bundle.write(f, f"{top}/lahde/{s}/{f.relative_to(ROOT / s).as_posix()}")
    bundle.close()
    for s in SKILLS:
        md = (ROOT / s / "SKILL.md").read_text(encoding="utf-8")
        d = re.search(r"description: (.*)", md).group(1)
        print(f"OK  {s:22} {md.count(chr(10)) + 1:4} riviä  {len(md.split()):5} sanaa  kuvaus {len(d)} merkkiä")
    print("dist/:", ", ".join(sorted(p.relative_to(dist).as_posix() for p in dist.rglob("*.zip"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
