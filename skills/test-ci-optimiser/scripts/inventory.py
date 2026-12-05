#!/usr/bin/env python3
"""Read engineering metadata only; never run a project's test/build/install code."""
import argparse
import datetime
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess

LIMIT = 1024 * 1024
CONFIGS = (
    'vite.config.ts', 'vitest.config.ts', 'vitest.server.config.ts',
    'playwright.config.ts', 'pytest.ini', 'pyproject.toml', 'Package.swift',
    'Cargo.toml', 'go.mod', 'Makefile', '.nvmrc', '.node-version',
)


def git(root, *args):
    # Hook-local Git variables and fsmonitor must not redirect a sibling census
    # or execute a project-configured monitor while claiming a read-only audit.
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    return subprocess.check_output(
        ['git', '--no-optional-locks', '-c', 'core.fsmonitor=false', '-C', str(root), *args],
        env=env, text=True, stderr=subprocess.DEVNULL, timeout=10,
    ).strip()


def metadata(root, name, errors):
    file = root / name
    if not file.exists() and not file.is_symlink():
        return None
    if file.is_symlink() or not file.is_file() or file.stat().st_size > LIMIT:
        errors.append(f'{name}: non-regular, linked or oversized metadata')
        return None
    try:
        return file.read_text(encoding='utf-8')
    except (OSError, UnicodeError):
        errors.append(f'{name}: unreadable metadata')
        return None


def inspect(root, trusted_status=False):
    record = {'path': str(root), 'name': root.name, 'errors': []}
    errors = record['errors']
    if root.is_symlink():
        return {**record, 'kind': 'skipped-symlink'}
    if (root / '.git').exists():
        try:
            top = Path(git(root, 'rev-parse', '--show-toplevel')).resolve()
            if top != root.resolve():
                raise ValueError('not an independent checkout root')
            common = git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')
            try:
                head = git(root, 'rev-parse', '--verify', 'HEAD')
            except subprocess.CalledProcessError:
                if git(root, 'rev-list', '--all', '--count') != '0':
                    raise
                head = None
            record.update(kind='git', gitCommonDir=common,
                          repositoryId=hashlib.sha256(common.encode()).hexdigest()[:16],
                          head=head,
                          branch=git(root, 'branch', '--show-current'),
                          dirtyEntries=(len(git(root, 'status', '--porcelain=v1', '--untracked-files=normal').splitlines())
                                        if trusted_status else None),
                          trackedWorkflows=git(root, 'ls-files', '--', '.github/workflows').splitlines())
        except (subprocess.SubprocessError, OSError, ValueError):
            record['kind'] = 'git-unknown'
            errors.append('Git metadata unavailable; inspect manually')
    else:
        record['kind'] = 'area'
    runner_config = re.compile(r'^(?:vite|vitest|jest|playwright)(?:\.[A-Za-z0-9_-]+)*\.(?:[cm]?[jt]s|json)$')
    record['configs'] = sorted({name for name in CONFIGS if (root / name).is_file()} |
                               {p.name for p in root.iterdir() if p.is_file() and runner_config.fullmatch(p.name)})
    record['instructionFiles'] = [name for name in ('AGENTS.md', 'CLAUDE.md') if (root / name).is_file()]
    record['workingWorkflowFiles'] = sorted(p.name for p in (root / '.github/workflows').glob('*') if p.is_file())
    package = metadata(root, 'package.json', errors)
    if package is not None:
        try:
            value = json.loads(package)
            scripts = value.get('scripts', {})
            deps = {**value.get('dependencies', {}), **value.get('devDependencies', {})}
            if not isinstance(scripts, dict) or not all(isinstance(v, str) for v in scripts.values()):
                raise ValueError('invalid scripts')
            record['scriptNames'] = sorted(scripts)
            record['runners'] = sorted(name for name in ('vitest', 'jest', '@playwright/test', 'mocha') if name in deps)
            record['deployingScriptSignals'] = sorted(name for name, text in scripts.items()
                if any(word in text for word in ('wrangler deploy', 'vercel --prod', 'vercel deploy', 'fly deploy')))
        except (ValueError, TypeError, AttributeError):
            errors.append('package.json: invalid engineering metadata')
    return record


def inventory(root, workspace=False, trusted_status=False):
    root = Path(root).expanduser().absolute()
    if not root.is_dir():
        raise ValueError('target must be an existing directory')
    paths = sorted((p for p in root.iterdir() if p.is_dir() and not p.name.startswith('.')), key=lambda p: p.name) if workspace else [root]
    areas = [inspect(p, trusted_status=trusted_status) for p in paths]
    grouped = {}
    for area in areas:
        if area.get('kind') == 'git':
            grouped.setdefault(area['repositoryId'], []).append(area['path'])
    return {'version': 1, 'capturedAt': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'root': str(root), 'readOnly': not trusted_status, 'workingTreeStatusRequested': trusted_status,
            'limits': ['Top-level conventional metadata only; manually map custom/nested configurations and script-indirected runners.'],
            'areas': areas,
            'repositories': [{'id': key, 'checkouts': paths} for key, paths in sorted(grouped.items())]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--project')
    group.add_argument('--workspace')
    parser.add_argument('--trusted-status', action='store_true',
                        help='Include Git working-tree status only for trusted repositories. Git may run configured filters.')
    args = parser.parse_args()
    try:
        result = inventory(args.workspace or args.project, workspace=bool(args.workspace), trusted_status=args.trusted_status)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=True))


if __name__ == '__main__':
    main()
