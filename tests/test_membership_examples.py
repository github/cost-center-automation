"""Check the documented commands using the CLI parser without running a sync."""

import shlex
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from main import parse_arguments


class MembershipExamplesTest(unittest.TestCase):
    def test_membership_checks_are_opt_in(self):
        with patch.object(sys, "argv", ["main.py", "--teams-mode", "--assign-cost-centers"]):
            self.assertFalse(parse_arguments().check_current_cost_center)

    def test_membership_examples_enable_the_check(self):
        root = Path(__file__).resolve().parents[1]
        for guide in ("README.md", "TEAMS_QUICKSTART.md"):
            commands = [
                line.strip()
                for line in (root / guide).read_text(encoding="utf-8").splitlines()
                if line.strip().startswith("python main.py ") and "current-cost-center" in line
            ]
            self.assertTrue(commands, guide)
            for command in commands:
                with self.subTest(guide=guide, command=command):
                    with patch.object(sys, "argv", shlex.split(command)[1:]):
                        self.assertTrue(parse_arguments().check_current_cost_center)
