"""Current-state coherence checks, not host behavior or directory qualification."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

def data(path):
    return json.loads(read(path))

class MaturitySnapshot(unittest.TestCase):
    def test_release_tracks_are_independent(self):
        self.assertEqual(data("package.json")["version"], "0.4.0")
        self.assertEqual(data("plugins/cs-navigator/plugin.json")["version"], "0.17.0")
        baseline = data("plugins/cs-navigator-web-labs-current/QUALIFICATION-MANIFEST.json")
        self.assertEqual(baseline["version"], "0.20.0-beta.9")
        self.assertEqual(baseline["skill_count"], 6)
        stable = data("plugins/cs-navigator-web-stable/QUALIFICATION-MANIFEST.json")
        self.assertEqual(stable["version"], "0.21.0")
        self.assertEqual(stable["humanizer_skills_reviewed"], 6)
        self.assertIs(stable["candidate_host_accepted"], False)
        self.assertIs(baseline["candidate_host_accepted"], False)
        self.assertEqual(baseline["umnoo_integration"], "disabled_not_integrated")

    def test_current_documentation_distinguishes_three_tracks(self):
        for p in (
            "README.md", "README.pt-BR.md", "EXECUTIVE_SUMMARY.md", "CHANGELOG.md",
            "ROADMAP.md", "RELEASING.md", "docs/CS_CURRENT_STATE.md",
            "docs/GETTING_STARTED.md", "docs/GETTING_STARTED.pt-BR.md",
            "docs/CS_NAVIGATOR.md", "docs/PLUGIN_MAINTENANCE.md",
            "docs/PLUGIN_MAINTENANCE.pt-BR.md", "docs/GITHUB_PLUGIN_DISTRIBUTION.md",
            "docs/CHATGPT_UPLOAD.md", "docs/PUBLIC_PLUGIN_SUBMISSION.md"
        ):
            with self.subTest(path=p):
                s = read(p)
                for version in ("0.17.0", "0.20.0-beta.9", "0.20.0-beta.10", "0.21.0"):
                    self.assertIn(version, s)
                self.assertIn("CS_CURRENT_STATE.md", s) if p != "docs/CS_CURRENT_STATE.md" else None
        self.assertNotIn("Current candidate: **CS Navigator 0.9.2", read("docs/PLUGIN_MAINTENANCE.md"))
        self.assertNotIn("Candidato atual: **CS Navigator 0.9.2", read("docs/PLUGIN_MAINTENANCE.pt-BR.md"))
        self.assertNotIn("No 0.17.0 production MCP endpoint", read("docs/PUBLIC_PLUGIN_SUBMISSION.md"))
        self.assertIn("original_publication_commit_verified=false", read("docs/CS_CURRENT_STATE.md"))
        self.assertIn("original publication commit unknown", read("ROADMAP.md"))
        self.assertIn("WEB01–12", read("docs/CS_CURRENT_STATE.md"))

    def test_catalog_denominators_preserved(self):
        quality = data("catalog.json")["entries"]
        editorial = data("catalog/skills.json")["entries"]
        registry = data("registry/public-capabilities-v1.json")["entries"]
        self.assertEqual(len(quality), 79)
        self.assertEqual(sum(e["status"] == "draft" for e in quality), 48)
        self.assertEqual(len(editorial), 80)
        self.assertEqual(sum(e["provenance"] == "regenerative-core" for e in editorial), 63)
        self.assertEqual(len(registry), 63)
        self.assertEqual(data("trust/qualification/registry/live-provenance-checkpoint-2026-11-23.json")["checked_fields"]["capability_count"], 61)

if __name__ == "__main__":
    unittest.main()
