"""Le README public est la source. Seul --sync peut modifier le texte d'une publication."""
import argparse
import base64
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

NAME = "Polaris-Dices-Bubu"
REPO = "lbuisson/" + NAME
URL = "https://github.com/" + REPO
START, END = "<!-- polaris-journal -->", "<!-- /polaris-journal -->"
VERSION = r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}"
MONTHS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
TITLE = "## Journal des modifications"
SECTIONS = ("🆕 Nouveautés", "🔧 Améliorations", "🐛 Corrections", "⚡ Performances",
            "🎲 Pour le MJ", "👤 Pour les joueurs", "🔄 Migration et mise à jour",
            "⚙️ Compatibilité", "⚠️ Problèmes connus")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def number(version):
    check(re.fullmatch(VERSION, version), "Version attendue au format X.Y.Z")
    return tuple(map(int, version.split(".")))


def digest(raw):
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def validate(m):
    v = m["version"]
    number(v)
    expected = dict(id=NAME, title=NAME, url=URL, bugs=URL + "/issues",
                    manifest=URL + "/releases/latest/download/module.json",
                    download=f"{URL}/releases/download/v{v}/{NAME}-{v}.zip",
                    changelog=f"{URL}/releases/tag/v{v}")
    for key, value in expected.items():
        check(m.get(key) == value, "Champ incorrect : " + key)
    # Le manifeste déjà distribué en 1.1.0 n'a pas de champ readme.
    if "readme" in m or v != "1.1.0":
        check(m.get("readme") == URL + "#readme", "Adresse readme incorrecte")
    if number(v) >= (1, 2, 2):
        check(m.get("esmodules") == [NAME + ".mjs", NAME + "-journal.mjs"],
              "Enregistrement des dés ou du journal absent")
        styles = [NAME + "-journal.css"]
        if number(v) >= (1, 4, 0):
            styles.append(NAME + "-confort.css")
        check(m.get("styles") == styles, "Styles du journal ou de l’aperçu incorrects")
    c = m["compatibility"]
    check(c["minimum"] == c["maximum"] == "14" and re.fullmatch(r"14\.\d+", c["verified"]),
          "Revoir la compatibilité Foundry")
    check(m["relationships"]["requires"] == [dict(id="dice-so-nice", type="module",
          compatibility=dict(minimum="6.4.6"))], "Revoir la dépendance Dice So Nice")


def journal(md):
    check(md.splitlines().count(TITLE) == 1, "Journal absent ou dupliqué")
    return md.split("\n" + TITLE + "\n", 1)[1].split("\n## ", 1)[0].strip()


def notes(md, m):
    validate(m)
    v = m["version"]
    top = md.split("\n## ", 1)[0]
    for needle in (f"**Version {v}**", f"**Nouveautés de la {v}**",
                   "(#journal-des-modifications)", "(" + m["changelog"] + ")"):
        check(needle in top, "En-tête du README à actualiser : " + needle)
    check(m["manifest"] in md and m["download"] in md, "Liens d’installation à actualiser")
    entries = re.split(r"(?m)^### ", journal(md))[1:]
    versions = [number(e.split(" — ", 1)[0]) for e in entries]
    check(versions and versions[0] == number(v) and versions == sorted(set(versions), reverse=True),
          "Version manquante, dupliquée ou mal ordonnée")
    heading, text = entries[0].strip().split("\n", 1)
    day, month, year = heading.split(" — ")[1].split()
    stamp = date(int(year), MONTHS.index(month) + 1, int(day))
    parts = re.split(r"(?m)^\*\*(.+?)\*\*[ \t]*$", text)
    labels = parts[1::2]
    check(not parts[0].strip() and len(set(labels)) == len(labels) and set(labels) <= set(SECTIONS),
          "Rubrique inconnue ou dupliquée")
    check(all(re.match(r"^- \S", body.strip()) for body in parts[2::2]), "Rubrique vide")
    check(set(labels).intersection(SECTIONS[:4]) and set(SECTIONS[6:8]) <= set(labels),
          "Décrire les changements, la migration et la compatibilité")
    check(m["compatibility"]["verified"] in text and "6.4.6" in text and "7.0.0" in text and "7.0.1" in text, "Préciser les versions testées")
    check(START not in text and END not in text, "Marqueurs réservés")
    return stamp, f"## {heading}\n\n{text.strip()}\n\n[Historique complet]({URL}#journal-des-modifications)"


def merge(existing, entry):
    old = (existing or "").replace("\r\n", "\n")
    block = f"{START}\n{entry}\n{END}"
    if START in old or END in old:
        check(old.count(START) == old.count(END) == 1 and old.index(START) < old.index(END),
              "Marqueurs ambigus, aucune modification")
        return old.split(START)[0] + block + old.split(END)[1]
    # Import unique des trois puces déjà publiées. Tout autre texte reste manuel.
    first, sep, rest = old.partition("\n\n")
    if (sep and entry.startswith("## 1.1.0 — ") and
            hashlib.sha256(first.encode()).hexdigest() ==
            "a233560880ca03a64795d0da9512bba47d0dec05e318d58300cd5e2977d10e3f" and
            all(line in entry.splitlines() for line in first.splitlines())):
        old = rest
    check(entry.splitlines()[0] not in old.splitlines(), "Notes sans marqueurs à rapprocher manuellement")
    return block + ("\n\n" + old if old else "")


def api(path, body=None):
    cmd = ["gh", "api", f"repos/{REPO}/{path}"]
    data = None
    if body is not None:
        check(re.fullmatch(r"releases/[0-9]+", path), "Écriture interdite")
        cmd.extend(["--method", "PATCH", "--input", "-"])
        data = json.dumps({"body": body})
    return json.loads(subprocess.check_output(cmd, input=data, text=True))


def inspect_release(r, m, raw, stamp):
    tag = "v" + m["version"]
    check(r["tag_name"] == tag and r["html_url"] == m["changelog"]
          and not r["draft"] and not r["prerelease"], "Publication stable incohérente")
    check(r["published_at"][:10] == stamp.isoformat(), "Corriger la date de publication (UTC)")
    assets = {a["name"]: a for a in r["assets"]}
    check(len(assets) == len(r["assets"]), "Fichiers en double")
    z = m["download"].split("/")[-1]
    base = f"{URL}/releases/download/{tag}/"
    for name in ("module.json", z, NAME + "-SHA256SUMS.txt"):
        a = assets.get(name, {})
        check(a.get("state") == "uploaded" and a["browser_download_url"] == base + name and a["size"] > 0
              and re.fullmatch(r"sha256:[0-9a-f]{64}", a.get("digest") or ""), "Fichier incorrect : " + name)
    check(assets["module.json"]["digest"] == digest(raw), "Manifeste publié différent")
    sums = "".join(assets[n]["digest"][7:] + "  " + n + "\n" for n in (z, "module.json"))
    check(assets[NAME + "-SHA256SUMS.txt"]["digest"] == digest(sums.encode()), "Sommes SHA-256 incohérentes")
    return r["id"], sorted((n, a["id"], a.get("digest")) for n, a in assets.items())


def sync(m, raw, stamp, entry, write):
    tag = "v" + m["version"]
    event = os.environ["GITHUB_EVENT_NAME"]
    ref = os.environ["GITHUB_REF"]
    check(os.environ["GITHUB_REPOSITORY"] == REPO and event in ("push", "workflow_dispatch", "release"),
          "Dépôt ou événement imprévu")
    check(ref == ("refs/tags/" + tag if event == "release" else "refs/heads/main"), "Référence Git incohérente")
    release = api("releases/latest")
    if event == "push" and release["tag_name"].startswith("v") and number(release["tag_name"][1:]) < number(m["version"]):
        print("::notice::Nouvelle version en préparation. Synchronisation à la publication stable.")
        return
    signature = inspect_release(release, m, raw, stamp)
    check(api("git/ref/tags/" + tag)["ref"] == "refs/tags/" + tag, "Étiquette Git absente")
    check(base64.b64decode(api("contents/module.json?ref=refs/tags/" + tag)["content"]) == raw,
          "Le manifeste de l’étiquette diffère")
    target = "releases/" + str(release["id"])
    current = (release["body"] or "").replace("\r\n", "\n")
    updated = merge(current, entry)
    if updated != current:
        if not write:
            print("Simulation terminée. Notes à synchroniser.")
            return
        fresh = api("releases/latest")
        check(inspect_release(fresh, m, raw, stamp) == signature and fresh["body"] == release["body"],
              "Publication modifiée en parallèle")
        api(target, updated)
    saved = api(target)
    check(inspect_release(saved, m, raw, stamp) == signature and
          (saved["body"] or "").replace("\r\n", "\n") == updated, "Échec de relecture")
    print("Notes et fichiers vérifiés", m["changelog"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--sync", action="store_true")
    mode.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    raw = Path("module.json").read_bytes()
    module = json.loads(raw)
    stamp, entry = notes(Path("README.md").read_text(encoding="utf-8"), module)
    if args.sync or args.dry_run:
        sync(module, raw, stamp, entry, args.sync)
    else:
        print(entry)
