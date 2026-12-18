"""Offline tests for the unified pipeline CLI."""
from __future__ import annotations

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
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
        self.assertIn('--follow-public-articles', seen[1][1])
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

    def test_labs_capture_passes_options_to_the_stage(self):
        seen = []

        def fake_runner(script, args):
            seen.append((script, args))
            return 3

        args = cli.build_parser().parse_args(['labs', 'capture', '--out', 'custom_out', '--force', '--headless'])
        self.assertEqual(cli.dispatch(args, runner=fake_runner), 3)
        script, flags = seen[0]
        self.assertEqual(script, 'lab_guides.py')
        self.assertEqual(flags[:3], ['capture', '--out', 'custom_out'])
        self.assertIn('--force', flags)
        self.assertIn('--headless', flags)

    def test_labs_build_needs_no_browser_options(self):
        seen = []
        args = cli.build_parser().parse_args(['labs', 'build', '--out', 'custom_out'])
        cli.dispatch(args, runner=lambda script, flags: seen.append(flags) or 0)
        self.assertEqual(seen, [['build', '--out', 'custom_out']])

    def test_labs_rejects_unknown_action(self):
        with self.assertRaises(SystemExit) as ctx:
            cli.main(['labs', 'start'])
        self.assertEqual(ctx.exception.code, 2)

    def test_run_stage_missing_script_returns_one(self):
        rc = cli.run_stage('nonexistent_module.py')
        self.assertEqual(rc, 1)

    def test_all_continues_after_partial_stage(self):
        seen = []

        def fake_runner(script, args):
            seen.append(script)
            return 3 if script == 'complete_hq.py' else 0

        args = cli.build_parser().parse_args(['all', '--out', 'custom_out'])
        rc = cli.dispatch(args, runner=fake_runner)
        self.assertEqual(rc, 3)
        self.assertEqual(
            seen,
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

    def test_run_stage_keeps_partial_code(self):
        with patch.object(Path, 'is_file', return_value=True), \
                patch.object(cli.subprocess, 'run', side_effect=[
                    subprocess.CompletedProcess([], 3),
                    subprocess.CompletedProcess([], 5),
                ]):
            self.assertEqual(cli.run_stage('complete_hq.py'), 3)
            self.assertEqual(cli.run_stage('complete_hq.py'), 1)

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


    def _registry(self, td: str) -> Path:
        registry = Path(td) / 'certifications.json'
        registry.write_text(json.dumps({'certifications': [
            {'slug': 'pde', 'name': 'PDE', 'path_url': 'https://www.skills.google/paths/16', 'out_dir': 'certifications/pde_path_16'},
            {'slug': 'pcd', 'name': 'PCD', 'path_url': 'https://partner.skills.google/paths/82',
             'out_dir': 'certifications/pcd_path_82'},
        ]}), encoding='utf-8')
        return registry

    def test_cert_sets_path_url_and_out_for_crawl(self):
        seen = []
        with tempfile.TemporaryDirectory() as td:
            args = cli.build_parser().parse_args(
                ['crawl', '--cert', 'pcd', '--registry', str(self._registry(td))])
            rc = cli.dispatch(args, runner=lambda script, flags: seen.append((script, flags)) or 0)
        self.assertEqual(rc, 0)
        script, flags = seen[0]
        self.assertEqual(script, 'extractor.py')
        self.assertEqual(flags[flags.index('--path-url') + 1], 'https://partner.skills.google/paths/82')
        self.assertEqual(flags[flags.index('--out') + 1], 'certifications/pcd_path_82')

    def test_crawl_follows_public_articles(self):
        seen = []
        with tempfile.TemporaryDirectory() as td:
            args = cli.build_parser().parse_args(['crawl', '--registry', str(self._registry(td))])
            cli.dispatch(args, runner=lambda script, flags: seen.append((script, flags)) or 0)
        self.assertIn('--follow-public-articles', seen[0][1])

    def test_crawl_without_cert_defaults_to_pde_folder(self):
        with tempfile.TemporaryDirectory() as td:
            args = cli.build_parser().parse_args(['crawl', '--registry', str(self._registry(td))])
            rc = cli.dispatch(args, runner=lambda script, flags: 0)
        self.assertEqual(rc, 0)
        self.assertEqual(args.out, 'certifications/pde_path_16')
        self.assertEqual(args.path_url, 'https://www.skills.google/paths/16')

    def test_registered_path_url_uses_its_out_dir(self):
        with tempfile.TemporaryDirectory() as td:
            args = cli.build_parser().parse_args(
                ['crawl', '--path-url', 'https://partner.skills.google/paths/82/',
                 '--registry', str(self._registry(td))])
            cli.dispatch(args, runner=lambda script, flags: 0)
        self.assertEqual(args.out, 'certifications/pcd_path_82')

    def test_cert_only_sets_out_for_later_stages(self):
        seen = []
        with tempfile.TemporaryDirectory() as td:
            args = cli.build_parser().parse_args(
                ['build-ai', '--cert', 'pcd', '--registry', str(self._registry(td))])
            cli.dispatch(args, runner=lambda script, flags: seen.append(flags) or 0)
        self.assertEqual(seen, [['--out', 'certifications/pcd_path_82']])

    def test_watchdog_receives_path_out_and_profile(self):
        seen = []
        with tempfile.TemporaryDirectory() as td:
            args = cli.build_parser().parse_args(
                ['crawl', '--cert', 'pcd', '--watchdog', '--registry', str(self._registry(td))])
            cli.dispatch(args, runner=lambda script, flags: seen.append((script, flags)) or 0)
        self.assertEqual(seen, [('watchdog_runner.py', [
            '--out', 'certifications/pcd_path_82',
            '--path-url', 'https://partner.skills.google/paths/82',
            '--profile-dir', '.google_skills_browser',
        ])])

    def test_unknown_cert_or_mismatched_url_exits_two(self):
        with tempfile.TemporaryDirectory() as td:
            registry = str(self._registry(td))
            for argv in (
                ['crawl', '--cert', 'nope', '--registry', registry],
                ['crawl', '--cert', 'pcd', '--path-url', 'https://www.skills.google/paths/16', '--registry', registry],
            ):
                with self.subTest(argv=argv), self.assertRaises(SystemExit) as ctx:
                    cli.main(argv)
                self.assertEqual(ctx.exception.code, 2)

    def test_add_cert_then_list_certs(self):
        with tempfile.TemporaryDirectory() as td:
            registry = Path(td) / 'certifications.json'
            paths_txt = Path(td) / 'paths.txt'
            rc = cli.main(['add-cert', '--slug', 'pca', '--name', 'Cloud Architect',
                           '--path-url', 'https://partner.skills.google/paths/12',
                           '--registry', str(registry), '--paths-file', str(paths_txt)])
            self.assertEqual(rc, 0)
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(cli.main(['list-certs', '--registry', str(registry)]), 0)
            self.assertIn('pca\tCloud Architect\thttps://partner.skills.google/paths/12\tcertifications/pca_path_12',
                          out.getvalue())
            self.assertEqual(paths_txt.read_text(encoding='utf-8'), 'https://partner.skills.google/paths/12\n')

if __name__ == '__main__':
    unittest.main()
