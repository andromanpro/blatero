"""Run Blatero from a checkout or its self-contained release directory."""

from pathlib import Path
import runpy
import sys


COMMANDS = frozenset({
    'audio_echo', 'call_watch', 'chatterbox_worker', 'config', 'copilot',
    'evidence', 'install_blatero', 'knowledge_cli', 'knowledge_worker', 'live',
    'meet', 'native_aec', 'panel', 'project_agent_hook', 'project_alias',
    'project_cli', 'project_hooks_install', 'project_import', 'project_server',
    'project_session_catalog', 'question_bank', 'release_manager', 'report',
    'sparring', 'speaker_diarization', 'startup', 'stt_probe',
    'transcript_backfill', 'transcript_eval', 'transcript_events', 'tts', 'video_worker',
})


def run(command: str | None = None) -> None:
    if command is None:
        if len(sys.argv) < 2 or sys.argv[1] in {'-h', '--help'}:
            print('Usage: python blatero_cli.py COMMAND [ARGS]')
            print('Commands: ' + ', '.join(sorted(COMMANDS)))
            return
        command = sys.argv.pop(1)
    if command not in COMMANDS:
        raise SystemExit(f'Unknown Blatero command: {command}. See --help.')
    source = Path(__file__).resolve().parent / 'src'
    sys.path.insert(0, str(source))
    runpy.run_module(f'blatero.{command}', run_name='__main__', alter_sys=True)


if __name__ == '__main__':
    run()
