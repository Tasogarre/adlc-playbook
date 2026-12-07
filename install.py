"""Link the public playbook into the selected tool's default user skills folder."""
import argparse
import os
from pathlib import Path

NAMES = ("adlc-project-setup", "adlc-project-audit", "adlc-instruction-audit", "test-ci-optimiser")


def install(tool, source, home):
    folders = {"codex": home / ".agents/skills", "claude": home / ".claude/skills"}
    sources = [("adlc-playbook", source)] + [(n, source / "skills" / n) for n in NAMES]
    targets = [d for k, d in folders.items() if tool in (k, "both")]
    pending = []
    for name, src in sources:
        if not (src / "SKILL.md").is_file():
            raise ValueError(f"Missing skill at {src}. Keep the checkout together.")
        for d in targets:
            dst = d / name
            if os.path.lexists(dst):
                if dst.is_symlink() and dst.exists() and dst.samefile(src):
                    continue
                raise ValueError(f"Existing skill at {dst}. Left it in place. You can use the checkout directly.")
            pending.append((dst, src))
    for dst, src in pending:
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.symlink_to(src, target_is_directory=True)
    for d in targets:
        for name, src in sources:
            if not (d / name).samefile(src) or not (d / name / "SKILL.md").is_file():
                raise ValueError(f"Could not verify {d / name}.")
        print(f"Verified {len(sources)} skill links in {d}.")
    print("Open a fresh chat in the project you want to work on.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", choices=("codex", "claude", "both"))
    args = parser.parse_args()
    try:
        install(args.tool, Path(__file__).resolve().parent, Path.home())
    except (OSError, ValueError) as error:
        parser.exit(1, f"Install stopped. {error}\n")
