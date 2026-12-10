"""Keep tracked developer artifacts out of the public repository root."""

import ast
from pathlib import Path, PurePosixPath
import subprocess


ROOT = Path(__file__).resolve().parents[1]
SOURCE_PREFIX = 'src/blatero/'
COMPATIBILITY = frozenset({
    'call_watch', 'config', 'copilot', 'install_blatero', 'knowledge_cli',
    'knowledge_worker', 'meet', 'panel', 'project_agent_hook', 'project_cli',
    'project_hooks_install', 'project_server', 'report', 'sparring', 'startup',
})
ROOT_FILES = frozenset({
    '.gitignore', 'CHANGELOG.md', 'LICENSE', 'PRIVACY.md', 'README.en.md', 'README.md',
    'THIRD_PARTY_NOTICES.md', 'blatero_cli.py', 'install_blatero.cmd',
    'project-agent-event.schema.json', 'pyproject.toml', 'questions.md', 'release_public_key.pem',
    'requirements-chatterbox.txt', 'requirements-portable.txt', 'requirements-video.txt',
    'requirements.lock', 'rubric.md', 'start_blatero.cmd',
}) | {f'{name}.py' for name in COMPATIBILITY}
ROOT_DIRECTORIES = frozenset({'.github', 'assets', 'ci', 'docs', 'src', 'templates', 'tests'})


def check_paths(root: Path, names: list[str]) -> list[str]:
    findings = []
    for name in sorted(set(names)):
        parts = PurePosixPath(name).parts
        if len(parts) == 1:
            if name not in ROOT_FILES:
                findings.append(f'{name}: move this file out of the repository root')
                continue
            module = Path(name).stem
            if name.endswith('.py') and module in COMPATIBILITY:
                expected = ast.parse(f'from blatero_cli import run\nif __name__ == "__main__":\n    run("{module}")')
                try:
                    actual = ast.parse((root / name).read_text(encoding='utf-8-sig'))
                except (OSError, SyntaxError, UnicodeError):
                    findings.append(f'{name}: compatibility entry point cannot be read')
                    continue
                if ast.get_docstring(actual, clean=False) is not None:
                    actual.body.pop(0)
                if ast.dump(actual) != ast.dump(expected):
                    findings.append(f'{name}: application code belongs in {SOURCE_PREFIX}{name}')
        elif parts[0] not in ROOT_DIRECTORIES:
            findings.append(f'{name}: unsupported top-level directory {parts[0]}')
        elif parts[0] == 'src' and not name.startswith(SOURCE_PREFIX):
            findings.append(f'{name}: application sources belong under {SOURCE_PREFIX}')
    return findings


def main() -> int:
    tracked = subprocess.check_output(['git', 'ls-files', '-z', '--cached'], cwd=ROOT)
    names = [name.decode('utf-8') for name in tracked.split(b'\0') if name]
    findings = check_paths(ROOT, names)
    if findings:
        print('\n'.join(findings))
        return 1
    print('Repository layout check passed')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
