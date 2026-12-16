"""Test reservation identity and isolation without requesting AWS credentials."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1] / ".github/workflows"


class TrustedRunnerTests(unittest.TestCase):
    def test_trusted_scripts_are_pinned(self):
        for path in ROOT.glob("_auto*.yml"):
            step = next(iter(yaml.safe_load(path.read_text())["jobs"].values()))[
                "steps"
            ][0]
            self.assertRegex(step["uses"], r"^actions/github-script@[a-f0-9]{40}$")

    def test_power_never_checks_out_a_candidate_or_inherits_secrets(self):
        doc = yaml.safe_load((ROOT / "_trustedec2-power.yml").read_text())
        self.assertEqual(set(doc[True]), {"workflow_call"})
        job = doc["jobs"]["power"]
        self.assertEqual(job["environment"], "trustedec2-power")
        self.assertEqual(job["permissions"], {"id-token": "write"})
        self.assertFalse(any("checkout" in s.get("uses", "") for s in job["steps"]))
        self.assertNotIn("secrets.", str(job))
        self.assertEqual(job["runs-on"], "ubuntu-24.04")
        self.assertNotIn("container", job)
        script = job["steps"][0]["run"]
        for action, lease, valid in (
            ("start", "", True),
            ("release", "123-1", True),
            ("release", "", False),
            ("release", "456-2", False),
            ("release", "123-3", False),
            ("stop", "", False),
            ("start", "123-1", False),
        ):
            with (
                self.subTest(action=action, lease=lease),
                tempfile.NamedTemporaryFile() as output,
            ):
                env = dict(
                    os.environ,
                    GITHUB_OUTPUT=output.name,
                    GITHUB_RUN_ID="123",
                    GITHUB_RUN_ATTEMPT="2",
                    OPERATION=action,
                    RESERVATION=lease,
                )
                result = subprocess.run(
                    ["bash", "-c", script], env=env, capture_output=True
                )
                self.assertEqual(result.returncode == 0, valid)
                if valid:
                    self.assertIn(
                        "lease_id=" + (lease or "123-2"), output.read().decode()
                    )
