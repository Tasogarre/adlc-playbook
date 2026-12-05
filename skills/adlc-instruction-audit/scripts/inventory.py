#!/usr/bin/env python3
"""Report names and stored sizes at one local Git revision. Output to stdout."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import subprocess


def candidate(name):
    p = PurePosixPath(name)
    base = p.name.lower()
    if base in {'agents.md', 'agents.override.md', 'claude.md', 'gemini.md',
                '.cursorrules', '.windsurfrules', 'copilot-instructions.md'}:
        return 'instruction entry candidate'
    if base == 'skill.md':
        return 'skill entry candidate'
    if p.parts[:2] in {('.cursor', 'rules'), ('.claude', 'rules'), ('.github', 'instructions')}:
        return 'scoped rule candidate'
    if p.suffix.lower() in {'.md', '.mdx', '.markdown', '.mdc', '.rst', '.adoc'}:
        return 'reference candidate'
    return None


def inventory(project, ref='HEAD'):
    # Ignore caller Git redirection. Ask Git for tree metadata at a fixed commit.
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0', GIT_ALLOW_PROTOCOL='')
    def git(*args):
        return subprocess.check_output(['git', '--no-optional-locks', '--no-replace-objects',
                                        '-C', str(project), *args], env=env)
    commit = git('rev-parse', '--verify', '--end-of-options', ref + '^{commit}').decode().strip()
    rows = []
    for entry in git('ls-tree', '--full-tree', '-r', '-l', '-z', commit).split(b'\0'):
        if not entry:
            continue
        header, raw = entry.split(b'\t', 1)
        mode, kind, _, size = header.split()
        path = os.fsdecode(raw)
        role = candidate(path)
        if role and kind == b'blob':
            rows.append(dict(path=path, kind='symlink (not followed)' if mode == b'120000' else role,
                             storedBytes=int(size)))
    return dict(commit=commit, scope='Committed candidate paths only. Loading, readership and token use are unmeasured.',
                files=rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path, help='local Git checkout')
    parser.add_argument('--ref', default='HEAD')
    args = parser.parse_args()
    try:
        print(json.dumps(inventory(args.project, args.ref), indent=2))
    except (OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'Inventory unavailable: {error}\n')
