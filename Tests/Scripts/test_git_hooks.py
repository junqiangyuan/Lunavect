"""本仓库 pre-commit Hook 在隔离 Git 仓库中的行为（Issue #1）。"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
FILES = ('.githooks/pre-commit', 'scripts/install-git-hooks.sh', 'scripts/check-source-hygiene.py')


class GitHookTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        # 不读用户和系统的 Git 配置，结果只取决于本仓库的 Hook。
        self.env = {**os.environ, 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1',
                    'GIT_AUTHOR_NAME': 'Fixture', 'GIT_AUTHOR_EMAIL': 'fixture@example.invalid',
                    'GIT_COMMITTER_NAME': 'Fixture', 'GIT_COMMITTER_EMAIL': 'fixture@example.invalid'}
        self.git('init', '-q', '-b', 'main')
        for name in FILES:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, target)
        (self.root / 'Sources').mkdir()
        (self.root / 'Sources/App.swift').write_text('let value = 1\n')
        installed = subprocess.run(['sh', 'scripts/install-git-hooks.sh'], cwd=self.root, env=self.env,
                                   capture_output=True, text=True)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        self.assertEqual(self.git('config', '--local', 'core.hooksPath').stdout.strip(), '.githooks')
        self.assertEqual(self.commit('初始提交').returncode, 0)

    def git(self, *arguments):
        return subprocess.run(['git', *arguments], cwd=self.root, env=self.env, capture_output=True, text=True)

    def commit(self, message):
        self.git('add', '-A')
        return self.git('commit', '-q', '-m', message)

    def test_clean_change_is_committed(self):
        (self.root / 'Sources/App.swift').write_text('let value = 2\n')
        result = self.commit('正常修改')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_staged_whitespace_error_is_refused(self):
        (self.root / 'Sources/App.swift').write_text('let value = 2   \n')
        result = self.commit('行尾空白')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('trailing whitespace', result.stdout + result.stderr)

    def test_staged_conflict_marker_is_refused(self):
        (self.root / 'Sources/App.swift').write_text('<<<<<<< HEAD\nlet value = 2\n=======\nlet value = 3\n>>>>>>> other\n')
        result = self.commit('冲突标记')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('conflict marker', result.stdout + result.stderr)

    def test_unstaged_sync_copy_in_the_work_tree_is_refused(self):
        (self.root / 'Sources/App.swift').write_text('let value = 2\n')
        self.git('add', 'Sources/App.swift')
        (self.root / 'Sources/App 2.swift').write_text('let value = 1\n')
        result = self.git('commit', '-q', '-m', '工作区有同步副本')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Sources/App 2.swift', result.stderr)


if __name__ == '__main__':
    unittest.main()
