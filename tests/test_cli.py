"""Offline tests for the unified pipeline CLI."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
import cli


class CliTests(unittest.TestCase):
    def test_cli_help_exits_zero(self):
        proc = subprocess.run(
            [sys.executable, str(Path(__file__).resolve().parents[1] / 'src' / 'cli.py'), '--help'],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertIn('all', proc.stdout)
        self.assertIn('build-ai', proc.stdout)

    def test_invalid_command_exits_two(self):
        with self.assertRaises(SystemExit) as ctx:
            cli.main(['unknown-stage'])
        self.assertEqual(ctx.exception.code, 2)

    def test_all_runs_stages_in_order(self):
        seen = []

        def fake_runner(script, args):
            seen.append((script, args))
            return 0

        args = cli.build_parser().parse_args(['all', '--out', 'custom_out', '--headless'])
        rc = cli.dispatch(args, runner=fake_runner)
        self.assertEqual(rc, 0)
        self.assertEqual(
            [s for s, _ in seen],
            [
                'bootstrap_deno.py',
                'extractor.py',
                'recover_path_resources.py',
                'deep_capture_path16.py',
                'complete_hq.py',
                'audit_complete_path.py',
                'auditar_rise_deep.py',
                'build_ai_corpus.py',
                'package_full_export.py',
            ],
        )
        self.assertIn('--headless', seen[1][1])
        self.assertIn('custom_out', seen[7][1])

    def test_all_stops_with_nonzero_on_stage_failure(self):
        seen = []

        def failing_runner(script, args):
            seen.append(script)
            return 1 if script == 'recover_path_resources.py' else 0

        args = cli.build_parser().parse_args(['all'])
        rc = cli.dispatch(args, runner=failing_runner)
        self.assertEqual(rc, 1)
        self.assertEqual(seen, ['bootstrap_deno.py', 'extractor.py', 'recover_path_resources.py'])

    def test_run_stage_missing_script_returns_one(self):
        rc = cli.run_stage('nonexistent_module.py')
        self.assertEqual(rc, 1)

    def test_audit_runs_rise_audit_only_when_manifest_exists(self):
        seen = []

        def fake_runner(script, args):
            seen.append(script)
            return 0

        args = cli.build_parser().parse_args(['audit', '--out', 'missing_dir'])
        with patch.object(Path, 'is_file', return_value=False):
            rc = cli.dispatch(args, runner=fake_runner)
        self.assertEqual(rc, 0)
        self.assertEqual(seen, ['audit_complete_path.py'])


if __name__ == '__main__':
    unittest.main()
