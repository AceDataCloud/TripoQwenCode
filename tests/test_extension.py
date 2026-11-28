import json
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]
class ExtensionTests(unittest.TestCase):
    def test_scoped_pinned_service(self):
        manifest = json.loads((ROOT / "qwen-extension.json").read_text())
        self.assertEqual(manifest["name"], "tripo")
        self.assertEqual(manifest["displayName"], "Tripo 3D")
        self.assertEqual(set(manifest["mcpServers"]), {"tripo"})
        mcp = manifest["mcpServers"]["tripo"]
        self.assertEqual(mcp["command"], "uvx")
        self.assertEqual(mcp["args"], ["mcp-tripo==2026.11.28.0"])
        self.assertEqual(mcp["env"], {"ACEDATACLOUD_API_TOKEN": "${ACEDATACLOUD_TRIPO_TOKEN}"})
        self.assertEqual(mcp["includeTools"], ['tripo_generate_model', 'tripo_texture_model', 'tripo_convert_model', 'tripo_get_task', 'tripo_get_tasks'])

    def test_guides_and_referral_sources(self):
        self.assertTrue((ROOT / "assets/icon.png").read_bytes().startswith(b"\x89PNG"))
        for file in ("README.md", "readme/README_zh_Hans.md", "QWEN.md", "commands/first-use.md"):
            doc = (ROOT / file).read_text()
            expected = "github" if "README" in file else "qwen-code"
            urls = re.findall(r"\]\((https://platform[.]acedata[.]cloud/[^)]+)\)", doc)
            self.assertTrue(urls)
            for url in urls:
                self.assertEqual(parse_qs(urlsplit(url).query), {"utm_source": [expected], "utm_medium": ["referral"], "utm_campaign": ["evergreen"]})
