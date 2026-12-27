import base64
import copy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

import journal as j


@patch.dict("os.environ", GITHUB_REPOSITORY=j.REPO, GITHUB_EVENT_NAME="workflow_dispatch",
            GITHUB_REF="refs/heads/main")
class Journal(unittest.TestCase):
    def setUp(self):
        self.md = Path("README.md").read_text(encoding="utf-8")
        self.raw = Path("module.json").read_bytes()
        self.m = json.loads(self.raw)
        self.stamp, self.entry = j.notes(self.md, self.m)
        self.tag = "v" + self.m["version"]
        self.tag_raw = self.raw
        self.manual = "**Installation**\n\nConserver le [guide](https://example.org).\n\n## Crédits\n\nLaurent"
        zipname = self.m["download"].split("/")[-1]
        sums = f"{j.digest(b'zip')[7:]}  {zipname}\n{j.digest(self.raw)[7:]}  module.json\n"
        assets = [dict(id=i, name=n, state="uploaded", size=len(data), digest=j.digest(data),
                       browser_download_url=f"{j.URL}/releases/download/{self.tag}/{n}")
                  for i, (n, data) in enumerate([(zipname, b"zip"), ("module.json", self.raw),
                                               (j.NAME + "-SHA256SUMS.txt", sums.encode())])]
        self.r = dict(id=45, tag_name=self.tag, html_url=self.m["changelog"],
                      draft=False, prerelease=False, body=self.manual, assets=assets,
                      published_at=self.stamp.isoformat() + "T19:00:00Z")
        self.calls = []
        self.reads = 0

    def fake(self, path, body=None):
        if body is not None:
            self.assertEqual(path, "releases/45")
            self.calls.append(body)
            self.r["body"] = body
        if path.startswith("git/ref/"):
            return {"ref": "refs/tags/" + self.tag}
        if path.startswith("contents/"):
            return {"content": base64.b64encode(self.tag_raw)}
        if path == "releases/latest":
            self.reads += 1
        return copy.deepcopy(self.r)

    def sync(self, write=True):
        with patch.object(j, "api", self.fake):
            j.sync(self.m, self.raw, self.stamp, self.entry, write)

    def test_extract(self):
        self.assertTrue(self.entry.startswith("## " + self.m["version"] + " — "))
        self.assertNotIn("\n### ", self.entry)
        self.assertNotIn("\n## Crédits", self.entry)
        self.assertEqual(self.md.count("Github-Stats-Bubu/main/badges/dices-"), 3)
        self.assertEqual(self.md.count("Github-Stats-Bubu#classement-des-modules"), 3)

    def test_dsn_dependency(self):
        for compat in [dict(minimum="6.4.6", maximum="7.0.0"), dict(minimum="7.0.1"), {}]:
            m = copy.deepcopy(self.m)
            m["relationships"]["requires"][0]["compatibility"] = compat
            with self.subTest(compat=compat), self.assertRaises(ValueError):
                j.notes(self.md, m)

    def test_embedded_journal(self):
        for key in ("esmodules", "styles"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                j.notes(self.md, {**self.m, key: self.m[key][:-1]})

    def test_bad_metadata(self):
        for key in ["id", "title", "version", "url", "download", "changelog", "manifest", "readme", "bugs"]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                j.notes(self.md, {**self.m, key: "invalid"})

    def test_missing_duplicate_empty(self):
        for md in [self.md.replace(j.TITLE, "## Autre"),
                   self.md.replace("### 1.0.0 —", "### 1.0.1 —"),
                   self.md.replace("### " + self.m["version"] + " —", "### 9.9.9 —"),
                   self.md.replace("**🔄 Migration et mise à jour**", ""),
                   self.md.replace("**⚙️ Compatibilité**", "**⚙️ Compatibilité**\n\n**⚠️ Problèmes connus**")]:
            with self.assertRaises(ValueError):
                j.notes(md, self.m)

    def test_manual_both_sides(self):
        original = "Avant\n" + j.START + "\nAncien\n" + j.END + "\n" + self.manual
        new = j.merge(original, self.entry)
        self.assertTrue(new.startswith("Avant\n"))
        self.assertTrue(new.endswith(self.manual))
        self.assertNotIn("Ancien", new)
        self.assertEqual(j.merge(new, self.entry), new)
        for text in [j.START, j.END, j.END + j.START, new + new, self.entry]:
            with self.assertRaises(ValueError):
                j.merge(text, self.entry)

    def test_dry_run_and_repeat(self):
        assets = copy.deepcopy(self.r["assets"])
        self.sync(False)
        self.assertFalse(self.calls)
        self.sync()
        self.sync()
        self.assertEqual(len(self.calls), 1)
        self.assertTrue(self.r["body"].endswith(self.manual))
        self.assertEqual(self.r["body"].count(j.START), 1)
        self.assertEqual(self.r["assets"], assets)

    def test_assets_and_release_protected(self):
        initial = self.r
        for key, value in [("tag_name", "v0.0.0"), ("draft", True), ("prerelease", True),
                           ("assets", []), ("published_at", "2000-01-01"), ("html_url", "wrong")]:
            self.r = {**initial, key: value}
            with self.assertRaises(ValueError):
                self.sync()
        for i in range(3):
            self.r = copy.deepcopy(initial)
            self.r["assets"][i]["digest"] = j.digest(b"other")
            with self.assertRaises(ValueError):
                self.sync()
        self.r = initial
        self.tag_raw = b"{}"
        with self.assertRaises(ValueError):
            self.sync()
        self.assertFalse(self.calls)

    def test_ref(self):
        with patch.dict("os.environ", GITHUB_EVENT_NAME="release", GITHUB_REF="refs/tags/v0.0.0"):
            with self.assertRaises(ValueError):
                self.sync()
        self.assertFalse(self.calls)

    def test_race(self):
        fetch = self.fake

        def concurrent(path, body=None):
            if self.reads and path == "releases/latest":
                self.r["body"] += "\nUne modification"
            return fetch(path, body)

        self.fake = concurrent
        with self.assertRaises(ValueError):
            self.sync()
        self.assertFalse(self.calls)

    def test_body_only(self):
        with patch("subprocess.check_output", return_value="{}") as run:
            j.api("releases/45", self.entry)
            self.assertEqual(json.loads(run.call_args.kwargs["input"]), {"body": self.entry})
            with self.assertRaises(ValueError):
                j.api("releases/assets/45", self.entry)
            self.assertEqual(run.call_count, 1)


if __name__ == "__main__":
    unittest.main()
