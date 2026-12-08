import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / "versions.lock.json"
BUDGET = ROOT / "docs" / "faz-01" / "butce.json"
REQUIREMENTS = ROOT / "docs" / "faz-01" / "gereksinimler.md"
PERF = ROOT / "docs" / "faz-01" / "performans-kontrol.md"

SECRET_NAMES = {".env", "id_rsa", "id_ed25519"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".kdbx"}
FORBIDDEN = ("BEGIN " + "PRIVATE KEY", "BEGIN RSA " + "PRIVATE KEY", "AK" + "IA")


class Phase01SecurityAndPerformance(unittest.TestCase):
    def test_locked_versions_are_patched_pins(self):
        data = json.loads(LOCK.read_text(encoding="utf-8"))
        pins = {item["name"]: item for item in data["pins"]}
        expected = {
            "Flutter": "3.50.2",
            "Dart": "3.14.2",
            "Python": "3.14.10",
            "FastAPI": "0.165.2",
            "PostgreSQL": "17.12",
            "PostGIS": "3.7.0",
            "Node.js": "24.23.0",
            "Locust": "2.48.0",
            "SQLite": "3.55.0",
            "SQLCipher": "4.21.0",
            "Redis": "7.4.12",
            "Next.js": "16.5.0",
            "TypeScript": "7.0.2",
            "Tailwind CSS": "4.3.5",
            "Docker": "29.10.1",
            "Pytest": "9.2.0",
            "OWASP ZAP": "2.17.1",
            "Git": "2.56.1.windows.2",
            "protobuf": "7.36.2",
            "MapLibre GL JS": "6.21.0",
            "maplibre_gl": "0.28.1",
        }
        floors = {"BLE": "4.2+", "Android minSdk": "24", "iOS": "15.5", "JDK": "21"}
        for name, version in floors.items():
            self.assertEqual(pins[name]["status"], "taban")
            self.assertEqual(pins[name]["version"], version)
            self.assertTrue(pins[name]["source"].startswith("https://"))
        stack = (ROOT / "TECH_STACK.md").read_text(encoding="utf-8")
        for version in (*expected.values(), *floors.values()):
            self.assertIn(version, stack)
        self.assertNotIn("sabitlenecek", stack)
        for name, version in expected.items():
            self.assertEqual(pins[name]["status"], "kilitli")
            self.assertEqual(pins[name]["version"], version)
            self.assertTrue(pins[name]["source"].startswith("https://"))
        for item in data["pins"]:
            if item["status"] == "aday":
                self.assertNotEqual(item["status"], "kilitli")

    def test_performance_budget_is_target_not_a_measurement(self):
        budget = json.loads(BUDGET.read_text(encoding="utf-8"))
        self.assertFalse(budget["measured"])
        self.assertLessEqual(budget["startup_sos_p95_ms"], 800)
        self.assertLessEqual(budget["local_read_p95_ms"], 50)
        self.assertLessEqual(budget["ui_isolate_max_ms"], 8)
        self.assertLessEqual(budget["outbound_queue_max"], 128)
        self.assertLessEqual(budget["inbound_queue_max"], 256)
        self.assertGreaterEqual(budget["idle_scan_seconds"], 30)
        self.assertLessEqual(budget["idle_scans_per_minute_max"], 5)
        self.assertLessEqual(budget["ram_ceiling_mb"], 180)
        self.assertLessEqual(budget["background_battery_percent_per_hour"], 2)
        text = PERF.read_text(encoding="utf-8")
        self.assertIn("ölçülmedi", text)

    def test_secrets_are_not_logged_or_stored(self):
        rules = REQUIREMENTS.read_text(encoding="utf-8")
        self.assertIn("Gizli veri loglanmaz", rules)
        for rule_path in (ROOT / "AGENTS.md", ROOT / ".cursor" / "rules" / "security.mdc"):
            rule_text = rule_path.read_text(encoding="utf-8")
            self.assertIn("Gizli veriyi loglama.", rule_text)
            self.assertNotIn("Gizli veri loglama.", rule_text)
        self.assertIn("AI modeli veya AI API yok", rules)
        self.assertNotIn("sk-live-", rules)
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            if ".git" in path.parts or "__pycache__" in path.parts:
                continue
            self.assertNotIn(path.name, SECRET_NAMES)
            self.assertNotIn(path.suffix.lower(), SECRET_SUFFIXES)
            if path.suffix.lower() in {".md", ".json", ".py", ".mdc"}:
                sample = path.read_text(encoding="utf-8", errors="ignore")
                for marker in FORBIDDEN:
                    self.assertNotIn(marker, sample)

    def test_four_principles_are_detailed_in_rules_and_phases(self):
        roadmap = (ROOT / "ROADMAP.md").read_text(encoding="utf-8")
        labels = (
            "(i) Güvenlik",
            "(ii) Performans",
            "(iii) Kullanıcı Deneyimi",
            "(iv) Front-End Tasarım Kalitesi",
        )
        for label in labels:
            self.assertIn(label, roadmap)
        rule_files = {
            "security.mdc": "Güvenlik",
            "performance.mdc": "Performans ve hız",
            "ux.mdc": "Kullanıcı Deneyimi (UX)",
            "frontend.mdc": "Front-End Tasarım Kalitesi",
        }
        for name, label in rule_files.items():
            text = (ROOT / ".cursor" / "rules" / name).read_text(encoding="utf-8")
            self.assertIn(label, text)
            self.assertGreater(len(text), 800)
        phase_labels = (
            "(i) Güvenlik",
            "(ii) Performans",
            "(iii) Kullanıcı Deneyimi",
            "(iv) Front-End Tasarım Kalitesi",
        )
        phases = list((ROOT / "roadmap").glob("faz-*.md"))
        self.assertEqual(len(phases), 20)
        for path in phases:
            text = path.read_text(encoding="utf-8")
            for label in phase_labels:
                self.assertIn(label, text, path.name)


if __name__ == "__main__":
    unittest.main()
