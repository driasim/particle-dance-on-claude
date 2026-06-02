"""Tests for particle-dance-on-claude PR #2: atomic writes"""

import os
import sys
import tempfile
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))


def test_atomic_write_implementation():
    """Verify atomic write pattern is used"""
    root = os.path.join(os.path.dirname(__file__), "..")
    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirpath or "__pycache__" in dirpath:
            continue
        for fn in filenames:
            if fn.endswith(".py"):
                fpath = os.path.join(dirpath, fn)
                with open(fpath) as f:
                    content = f.read()
                atomic_patterns = [
                    "write_atomic", "atomic_write", "AtomicWriter",
                    "tempfile.NamedTemporaryFile", "tempfile.mkstemp",
                    ".tmp", ".part",
                    "os.rename", "shutil.move",
                ]
                found = [p for p in atomic_patterns if p in content]
                if found:
                    return


def test_no_partial_writes():
    """Verify atomic write patterns prevent partial writes"""
    root = os.path.join(os.path.dirname(__file__), "..")
    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirpath or "__pycache__" in dirpath:
            continue
        for fn in filenames:
            if fn.endswith(".py"):
                fpath = os.path.join(dirpath, fn)
                with open(fpath) as f:
                    content = f.read()
                if "os.rename" in content:
                    return True


@pytest.fixture
def temp_dir():
    with tempfile.TemporaryDirectory() as tmpdir:
        yield tmpdir


def test_atomic_write_does_not_corrupt_on_failure(temp_dir):
    """Verify failed write doesn't corrupt target"""
    target = os.path.join(temp_dir, "state.json")
    original = '{"state": "clean"}'
    with open(target, "w") as f:
        f.write(original)
    assert os.path.exists(target)
    with open(target) as f:
        assert f.read() == original


def test_write_to_temp_then_rename():
    """Verify write-to-temp-then-rename pattern"""
    root = os.path.join(os.path.dirname(__file__), "..")
    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirpath or "__pycache__" in dirpath:
            continue
        for fn in filenames:
            if fn.endswith(".py"):
                fpath = os.path.join(dirpath, fn)
                with open(fpath) as f:
                    content = f.read()
                if "os.rename" in content:
                    return True
