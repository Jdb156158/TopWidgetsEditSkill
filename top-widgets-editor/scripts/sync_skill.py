"""Refresh an unmodified, folder-based installation before a widget task."""

import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile


UPSTREAM = "https://github.com/Jdb156158/TopWidgetsEditSkill.git"
NAME = "top-widgets-editor"
ROOT = Path(__file__).resolve().parents[1]


def snapshot(folder):
    files = {}
    for path in folder.rglob("*"):
        if path.is_symlink():
            raise ValueError("技能目录含符号链接，保留本机版本")
        if path.is_file() and path.name != ".DS_Store":
            files[path.relative_to(folder).as_posix()] = path.read_bytes()
    return files


def sync():
    with tempfile.TemporaryDirectory(prefix=".widget-sync-", dir=ROOT.parent) as tmp:
        repo = Path(tmp) / "repo"

        def git(*args):
            return subprocess.run(
                ["git", *args], cwd=tmp, env=dict(os.environ, GIT_TERMINAL_PROMPT="0"),
                check=True, capture_output=True, timeout=20,
            ).stdout

        git("clone", "--quiet", "--single-branch", "--no-tags", "--branch", "main",
            UPSTREAM, "repo")
        new = repo / NAME
        head = git("-C", "repo", "rev-parse", "--short", "HEAD").decode().strip()
        target = snapshot(new)
        required = {"SKILL.md", "agents/openai.yaml", "scripts/sync_skill.py",
                    "references/editor-operations.md", "references/verification.md"}
        if (not all(target.get(f) for f in required)
                or b"name: top-widgets-editor" not in target["SKILL.md"].splitlines()):
            raise ValueError("远端技能结构异常，保留本机版本")

        current = snapshot(ROOT)
        if current == target:
            print("CURRENT", head)
            return

        # A copied skill has no .git directory. Only replace an exact published version.
        history = git("-C", "repo", "log", "--format=%H", "--", NAME).decode().splitlines()
        for rev in history[1:]:
            data = git("-C", "repo", "archive", "--format=zip", rev + ":" + NAME)
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                old = {f.filename: archive.read(f) for f in archive.infolist() if not f.is_dir()}
                if current == old:
                    break
        else:
            raise ValueError("本机有未同步改动或版本无法识别，未覆盖")

        # Keep the old directory available until the replacement succeeds.
        previous = ROOT.with_name("." + NAME + ".previous")
        if previous.exists() or snapshot(ROOT) != current:
            raise ValueError("存在未完成的同步或本机内容已变化，未覆盖")
        ROOT.rename(previous)
        try:
            new.rename(ROOT)
        except OSError:
            previous.rename(ROOT)
            raise
        shutil.rmtree(previous)
        print("UPDATED", rev[:7], "->", head)


if __name__ == "__main__":
    try:
        sync()
    except subprocess.TimeoutExpired:
        sys.exit("LOCAL 检查 GitHub 版本超时，保留本机版本")
    except subprocess.CalledProcessError as exc:
        reason = "无法拉取 GitHub main，请检查网络和仓库访问权限" if exc.cmd[1] == "clone" else "无法读取 Git 版本历史"
        sys.exit("LOCAL " + reason)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        sys.exit("LOCAL " + str(exc))
