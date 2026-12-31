setup:
    uv sync --locked --dev

lint:
    uv run --locked ruff check .
    uv run --locked mypy .

style:
    uv run --locked python -c "import subprocess, sys; files = [f for f in subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], text=True).splitlines() if f != 'scripts/check_plain_text_style.py']; sys.exit(subprocess.call([sys.executable, 'scripts/check_plain_text_style.py', *files]))"

fmt:
    uv run --locked ruff format .

test:
    uv run --locked pytest -q

build:
    uv run --locked python -c "import shutil; shutil.rmtree('dist', ignore_errors=True)"
    uv build
    uv run --locked twine check dist/*

check-changed: lint style test

check-all: check-changed build

clean:
    uv run --locked python -c "import shutil; [shutil.rmtree(p, ignore_errors=True) for p in ('dist', 'build', '.pytest_cache', '.mypy_cache', '.ruff_cache')]"
