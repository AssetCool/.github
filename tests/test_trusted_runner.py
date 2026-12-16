"""Test reservation identity and isolation without requesting AWS credentials."""
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1] / ".github/workflows"


class TrustedRunnerTests(unittest.TestCase):
    def test_trusted_scripts_are_pinned(self):
        for path in ROOT.glob("_auto*.yml"):
            step = next(iter(yaml.safe_load(path.read_text())["jobs"].values()))["steps"][0]
            self.assertRegex(step["uses"], r"^actions/github-script@[a-f0-9]{40}$")
