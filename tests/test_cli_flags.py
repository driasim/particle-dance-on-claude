"""Tests for CLI argument parsing in particle-dance-on-claude."""
from __future__ import annotations

from pathlib import Path


class TestCliFlags:
    """Placeholder for CLI flag tests (argparse will be added in enhance PRs)."""

    def test_main_module_imports(self):
        """Verify that main module can be imported."""
        import importlib
        import sys

        src = Path(__file__).resolve().parents[1] / "src"
        if str(src) not in sys.path:
            sys.path.insert(0, str(src))

        mod = importlib.import_module("main")
        assert hasattr(mod, "main")
        assert hasattr(mod, "GestureFlow")

    def test_run_script_exists(self):
        """Verify run.py entry point exists."""
        run_py = Path(__file__).resolve().parents[1] / "run.py"
        assert run_py.exists()
        content = run_py.read_text()
        assert "main" in content
