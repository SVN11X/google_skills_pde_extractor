"""Unified CLI for the Google Skills PDE extraction-to-AI pipeline.

Exit codes:
  0  Requested stage or full pipeline completed successfully.
  1  A pipeline stage returned a non-zero exit code or failed at runtime.
  2  Invalid CLI arguments or missing configuration.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Callable

SRC_DIR = Path(__file__).resolve().parent
REPO_ROOT = SRC_DIR.parent

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


def run_stage(
    script_name: str,
    stage_args: list[str] | None = None,
    *,
    python_exe: str = sys.executable,
) -> int:
    """Execute a pipeline module in src/ as a subprocess and return its exit code."""
    script_path = SRC_DIR / script_name
    if not script_path.is_file():
        print(f'ERROR: Missing pipeline module: {script_path}', file=sys.stderr)
        return 1
    env = os.environ.copy()
    existing_pythonpath = env.get('PYTHONPATH', '')
    env['PYTHONPATH'] = (
        f'{SRC_DIR}{os.pathsep}{existing_pythonpath}' if existing_pythonpath else str(SRC_DIR)
    )
    cmd = [python_exe, '-u', str(script_path), *(stage_args or [])]
    proc = subprocess.run(cmd, cwd=str(REPO_ROOT), env=env, check=False)
    return 0 if proc.returncode == 0 else 1


def _add_common_io(parser: argparse.ArgumentParser) -> None:
    parser.add_argument('--out', default='export_pde', help='Output directory (default: export_pde)')


def _add_browser_args(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        '--profile-dir',
        default='.google_skills_browser',
        help='Local Playwright profile directory (never commit)',
    )
    parser.add_argument('--headless', action='store_true', help='Run browser in headless mode')
    parser.add_argument('--delay', type=float, default=2.0, help='Delay in seconds between pages')


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='google-skills-pde',
        description=(
            'End-to-end Google Skills PDE extractor, verifier, and AI corpus builder. '
            'Exit codes: 0=success, 1=stage/runtime error, 2=invalid arguments.'
        ),
    )
    sub = parser.add_subparsers(dest='command', required=True)

    sub.add_parser('setup', help='Verify or install local Deno runtime for yt-dlp')

    p_crawl = sub.add_parser('crawl', help='Stage 1: crawl path pages, media, and base transcripts')
    _add_common_io(p_crawl)
    _add_browser_args(p_crawl)
    p_crawl.add_argument('--path-url', default='https://www.skills.google/paths/16')
    p_crawl.add_argument('--max-pages', type=int, default=2000)
    p_crawl.add_argument('--login-only', action='store_true', help='Open browser to sign in and exit')
    p_crawl.add_argument('--offline-seed-only', action='store_true', help='Export seed catalog only')
    p_crawl.add_argument('--all', action='store_true', help='Capture text, images, screenshots, frames, and Whisper')
    p_crawl.add_argument('--retry-failed', action='store_true', help='Retry previously failed URLs')
    p_crawl.add_argument('--watchdog', action='store_true', help='Run Path 16 crawl under watchdog supervisor')

    p_rec = sub.add_parser('recover', help='Stage 2a: recover documents, HTML bundles, and quizzes')
    _add_common_io(p_rec)
    _add_browser_args(p_rec)
    p_rec.add_argument('--only', choices=['quiz', 'document', 'html_bundle'], default=None)
    p_rec.add_argument('--retry-partial', action='store_true')
    p_rec.add_argument('--audit-only', action='store_true')
    p_rec.add_argument('--enter-quizzes', action='store_true')
    p_rec.add_argument('--limit', type=int, default=0)

    p_rise = sub.add_parser('deep-rise', help='Stage 2b: deep Articulate Rise and quiz evidence capture')
    _add_common_io(p_rise)
    _add_browser_args(p_rise)
    p_rise.add_argument('--kind', choices=['rise', 'quiz'], default='rise')
    p_rise.add_argument('--repair-screenshots', action='store_true')
    p_rise.add_argument('--limit', type=int, default=0)
    p_rise.add_argument('--max-controls', type=int, default=60)
    p_rise.add_argument('--max-screenshots', type=int, default=64)
    p_rise.add_argument('--max-images', type=int, default=24)

    p_tr = sub.add_parser('transcribe', help='Stage 3: local Whisper transcription & HQ completion')
    _add_common_io(p_tr)
    p_tr.add_argument(
        '--mode',
        choices=['recover', 'upgrade', 'complete-hq'],
        default='complete-hq',
        help='recover (small), upgrade (parallel HQ), or complete-hq (fill missing HQ)',
    )
    p_tr.add_argument('--model', default='large-v3')
    p_tr.add_argument('--workers', default='auto')
    p_tr.add_argument('--cpu-threads', default='auto')
    p_tr.add_argument('--limit', type=int, default=0)
    p_tr.add_argument('--fetch-missing', action='store_true')
    p_tr.add_argument('--max-downloads', type=int, default=3)

    p_aud = sub.add_parser('audit', help='Stage 4: offline integrity and Rise gap audits')
    _add_common_io(p_aud)
    p_aud.add_argument('--skip-rise', action='store_true', help='Skip Rise deep gap audit')

    p_ai = sub.add_parser('build-ai', help='Stage 5a: build source-grounded AI corpus')
    _add_common_io(p_ai)
    p_ai.add_argument('--combine', type=Path, default=None, help='Combine multi-path exports directory')
    p_ai.add_argument('--legacy-out', type=Path, default=None, help='Include legacy export_pde in combine')

    p_pkg = sub.add_parser('package', help='Stage 5b: package sanitized export ZIP')
    _add_common_io(p_pkg)
    p_pkg.add_argument('--include-source-media', action='store_true')
    p_pkg.add_argument('--max-file-mb', type=int, default=400)

    p_mp = sub.add_parser('multi-path', help='Sequential extraction across multiple paths in paths.txt')
    p_mp.add_argument('--paths-file', type=Path, default=Path('config/paths.txt'))
    p_mp.add_argument('--root', type=Path, default=Path('export_paths'))
    p_mp.add_argument('--profile-dir', default='.google_skills_browser')
    p_mp.add_argument('--mode', choices=['crawl', 'ai-only'], default='crawl')
    p_mp.add_argument('--legacy-dir', type=Path, default=Path('export_pde'))
    p_mp.add_argument('--whisper-model', default='large-v3')

    p_all = sub.add_parser('all', help='Run complete 5-stage pipeline end-to-end')
    _add_common_io(p_all)
    _add_browser_args(p_all)
    p_all.add_argument('--path-url', default='https://www.skills.google/paths/16')
    p_all.add_argument('--max-pages', type=int, default=2000)
    p_all.add_argument('--whisper-model', default='large-v3')
    p_all.add_argument('--watchdog', action='store_true', help='Use watchdog supervisor for crawl stage')
    p_all.add_argument('--skip-rise', action='store_true', help='Skip Rise deep capture & Rise audit')
    p_all.add_argument('--fetch-missing-audio', action='store_true', help='Allow bounded audio-only downloads for missing HQ')
    p_all.add_argument('--include-source-media', action='store_true')

    return parser


def _crawl_args(args: argparse.Namespace) -> tuple[str, list[str]]:
    if getattr(args, 'watchdog', False):
        return 'watchdog_runner.py', []
    flags = [
        '--out', str(args.out),
        '--path-url', args.path_url,
        '--profile-dir', args.profile_dir,
        '--max-pages', str(args.max_pages),
        '--delay', str(args.delay),
    ]
    if args.headless:
        flags.append('--headless')
    if getattr(args, 'login_only', False):
        flags.append('--login-only')
    if getattr(args, 'offline_seed_only', False):
        flags.append('--offline-seed-only')
    if getattr(args, 'all', False):
        flags.append('--all')
    if getattr(args, 'retry_failed', False):
        flags.append('--retry-failed')
    return 'extractor.py', flags


def _recover_args(args: argparse.Namespace) -> list[str]:
    flags = [
        '--out', str(args.out),
        '--profile-dir', args.profile_dir,
        '--delay', str(args.delay),
    ]
    if args.headless:
        flags.append('--headless')
    if getattr(args, 'only', None):
        flags.extend(['--only', args.only])
    if getattr(args, 'retry_partial', False):
        flags.append('--retry-partial')
    if getattr(args, 'audit_only', False):
        flags.append('--audit-only')
    if getattr(args, 'enter_quizzes', False):
        flags.append('--enter-quizzes')
    if getattr(args, 'limit', 0) > 0:
        flags.extend(['--limit', str(args.limit)])
    return flags


def _deep_rise_args(args: argparse.Namespace) -> list[str]:
    flags = [
        '--out', str(args.out),
        '--profile-dir', args.profile_dir,
        '--kind', getattr(args, 'kind', 'rise'),
        '--delay', str(args.delay),
        '--max-controls', str(getattr(args, 'max_controls', 60)),
        '--max-screenshots', str(getattr(args, 'max_screenshots', 64)),
        '--max-images', str(getattr(args, 'max_images', 24)),
    ]
    if args.headless:
        flags.append('--headless')
    if getattr(args, 'repair_screenshots', False):
        flags.append('--repair-screenshots')
    if getattr(args, 'limit', 0) > 0:
        flags.extend(['--limit', str(args.limit)])
    return flags


def _transcribe_args(args: argparse.Namespace) -> tuple[str, list[str]]:
    mode = getattr(args, 'mode', 'complete-hq')
    if mode == 'recover':
        return 'recover_transcripts.py', ['--out', str(args.out), '--model', args.model]
    if mode == 'upgrade':
        return 'upgrade_transcripts.py', [
            '--out', str(args.out),
            '--model', args.model,
            '--workers', str(args.workers),
            '--cpu-threads', str(args.cpu_threads),
            '--limit', str(args.limit),
        ]
    flags = [
        '--out', str(args.out),
        '--model', args.model,
        '--workers', str(args.workers),
        '--cpu-threads', str(args.cpu_threads),
        '--max-downloads', str(args.max_downloads),
    ]
    if args.fetch_missing:
        flags.append('--fetch-missing')
    return 'complete_hq.py', flags


def dispatch(args: argparse.Namespace, runner: Callable[[str, list[str]], int] = run_stage) -> int:
    cmd = args.command
    if cmd == 'setup':
        return runner('bootstrap_deno.py', [])
    if cmd == 'crawl':
        script, flags = _crawl_args(args)
        return runner(script, flags)
    if cmd == 'recover':
        return runner('recover_path_resources.py', _recover_args(args))
    if cmd == 'deep-rise':
        return runner('deep_capture_path16.py', _deep_rise_args(args))
    if cmd == 'transcribe':
        script, flags = _transcribe_args(args)
        return runner(script, flags)
    if cmd == 'audit':
        rc = runner('audit_complete_path.py', ['--out', str(args.out)])
        if rc != 0:
            return rc
        if not args.skip_rise and (Path(args.out) / 'rise_deep_manifest.json').is_file():
            return runner('auditar_rise_deep.py', ['--out', str(args.out)])
        return 0
    if cmd == 'build-ai':
        if args.combine:
            flags = ['--combine', str(args.combine)]
            if args.legacy_out:
                flags.extend(['--legacy-out', str(args.legacy_out)])
        else:
            flags = ['--out', str(args.out)]
        return runner('build_ai_corpus.py', flags)
    if cmd == 'package':
        flags = ['--out', str(args.out), '--max-file-mb', str(args.max_file_mb)]
        if args.include_source_media:
            flags.append('--include-source-media')
        return runner('package_full_export.py', flags)
    if cmd == 'multi-path':
        flags = [
            '--paths-file', str(args.paths_file),
            '--root', str(args.root),
            '--profile-dir', args.profile_dir,
            '--mode', args.mode,
            '--legacy-dir', str(args.legacy_dir),
            '--whisper-model', args.whisper_model,
        ]
        return runner('multi_path.py', flags)
    if cmd == 'all':
        stages: list[tuple[str, list[str]]] = [
            ('bootstrap_deno.py', []),
            (
                'watchdog_runner.py' if args.watchdog else 'extractor.py',
                [] if args.watchdog else [
                    '--out', str(args.out),
                    '--path-url', args.path_url,
                    '--profile-dir', args.profile_dir,
                    '--max-pages', str(args.max_pages),
                    '--delay', str(args.delay),
                    '--all', '--retry-failed',
                    '--whisper-model', args.whisper_model,
                    *(['--headless'] if args.headless else []),
                ],
            ),
            (
                'recover_path_resources.py',
                [
                    '--out', str(args.out),
                    '--profile-dir', args.profile_dir,
                    '--delay', str(args.delay),
                    *(['--headless'] if args.headless else []),
                ],
            ),
        ]
        if not args.skip_rise:
            stages.append((
                'deep_capture_path16.py',
                [
                    '--out', str(args.out),
                    '--profile-dir', args.profile_dir,
                    '--kind', 'rise',
                    '--delay', str(args.delay),
                    *(['--headless'] if args.headless else []),
                ],
            ))
        stages.append((
            'complete_hq.py',
            [
                '--out', str(args.out),
                '--model', args.whisper_model,
                *(['--fetch-missing'] if args.fetch_missing_audio else []),
            ],
        ))
        stages.append(('audit_complete_path.py', ['--out', str(args.out)]))
        if not args.skip_rise:
            stages.append(('auditar_rise_deep.py', ['--out', str(args.out)]))
        stages.append(('build_ai_corpus.py', ['--out', str(args.out)]))
        stages.append((
            'package_full_export.py',
            [
                '--out', str(args.out),
                *(['--include-source-media'] if args.include_source_media else []),
            ],
        ))
        for script, flags in stages:
            rc = runner(script, flags)
            if rc != 0:
                print(f'ERROR: Stage {script} failed with exit code {rc}.', file=sys.stderr)
                return rc
        return 0
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return dispatch(args)


if __name__ == '__main__':
    raise SystemExit(main())
