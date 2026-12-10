import os
from pathlib import Path
import subprocess
import sys

import pytest

from blatero import app_paths
from ci import build_release, check_layout


@pytest.mark.parametrize('name', ['scratch.py', 'report-local.md', 'archive/manual.zip', 'src/scratch.py'])
def test_layout_rejects_stray_files(tmp_path, name):
    assert check_layout.check_paths(tmp_path, [name])


def test_legacy_entry_point_has_no_application_code(tmp_path):
    shim = tmp_path / 'panel.py'
    shim.write_text('from blatero_cli import run\nif __name__ == "__main__":\n    run("panel")\n', encoding='utf-8')
    assert not check_layout.check_paths(tmp_path, ['panel.py', 'install_blatero.cmd'])
    with shim.open('a', encoding='utf-8') as stream:
        stream.write('cache = dict()\n')
    assert check_layout.check_paths(tmp_path, ['panel.py'])


def test_release_requires_imported_module_in_source_inventory(tmp_path):
    package = tmp_path / 'src/blatero'
    package.mkdir(parents=True)
    initial = {
        'blatero_cli.py': '',
        'src/blatero/__init__.py': '',
        'src/blatero/app_paths.py': 'from blatero import feature\n',
    }
    for path, content in initial.items():
        (tmp_path / path).write_text(content, encoding='utf-8')
    (package / 'feature.py').touch()
    with pytest.raises(ValueError, match='src/blatero/feature.py'):
        build_release.validate_runtime_inventory(list(initial), root=tmp_path)
    assert 'src/blatero/feature.py' in build_release.validate_runtime_inventory(
        [*initial, 'src/blatero/feature.py'], root=tmp_path)


def test_launcher_and_legacy_entry_point_work_outside_checkout(tmp_path):
    env = {**os.environ, 'PYTHONPATH': '', 'BLATERO_DATA_DIR': str(tmp_path / 'data')}
    for command in ([str(app_paths.APP_ROOT / 'config.py')], app_paths.command('config')[1:]):
        result = subprocess.run([sys.executable, '-B', *command, '--help'], cwd=tmp_path,
                                env=env, encoding='utf-8', errors='replace', capture_output=True, timeout=30)
        assert result.returncode == 0, result.stderr
        assert '--ack-cloud' in result.stdout
    assert app_paths.APP_ROOT == Path(__file__).resolve().parents[1]
