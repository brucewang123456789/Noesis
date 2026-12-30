"""Read-only selection and strict validation of known accelerator environments.

This module does not install dependencies or modify a reused environment.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from dataclasses import dataclass

ROOT = Path(__file__).resolve().parents[1]


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def dump_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


@dataclass(frozen=True)
class Runtime:
    python: Path
    overlay: Path | None
    extra_paths: tuple[Path, ...]
    model_lock: Path | None
    origin: str

    def environment(self, base=None):
        env = dict(os.environ if base is None else base)
        old = env.get("PYTHONPATH", "")
        paths = ([self.overlay] if self.overlay is not None else []) + list(self.extra_paths)
        existing = [str(p) for p in paths]
        if old:
            existing.append(old)
        env["PYTHONPATH"] = os.pathsep.join(existing)
        env["PATH"] = str(self.python.parent) + os.pathsep + env.get("PATH", "")
        env["PYTHONNOUSERSITE"] = "1"
        env["PYTHONUNBUFFERED"] = "1"
        env["TOKENIZERS_PARALLELISM"] = "false"
        env["ASCEND_RT_VISIBLE_DEVICES"] = env.get("ASCEND_RT_VISIBLE_DEVICES", "0")
        env["HF_HUB_OFFLINE"] = "1"
        env["TRANSFORMERS_OFFLINE"] = "1"
        env["MODEL_OFFLINE"] = "1"
        env["PYTHON"] = str(self.python)
        return env


def require(condition, text):
    if not condition:
        raise RuntimeError(text)


def verified_reuse(project):
    """Select exactly the latest successful, still-present runtime overlay.

    Preserve the original successful execution path: original venv executable,
    first successful historical overlay in reverse lexicographic order, then
    that venv's Python 3.11 site-packages. Never select a failed run.
    """
    project = Path(project).expanduser().resolve()
    py = project / ".venv-trl/bin/python"
    packages = project / ".venv-trl/lib/python3.11/site-packages"
    lock = project / "models/models.lock.json"
    require(py.is_file() and os.access(py, os.X_OK), "Reused Python executable is absent")
    require(packages.is_dir(), "Reused Python package directory is absent")
    require(lock.is_file(), "Reused model lock is absent")
    for metadata in sorted(project.glob("runs/cann-preflight-*/runtime.json"), reverse=True):
        status = metadata.parent / "status.json"
        if not status.is_file():
            continue
        try:
            if load_json(status).get("status") != "PASSED":
                continue
            overlay = Path(load_json(metadata)["overlay"])
            if not overlay.is_absolute() or not overlay.is_dir():
                continue
        except (ValueError, KeyError, TypeError, OSError):
            continue
        return Runtime(py, overlay, (packages,), lock, "verified-existing")
    raise RuntimeError("No successful existing CANN overlay found; specify a verified environment or bootstrap a new one")


def from_profile(profile):
    p = Path(profile).expanduser().resolve()
    d = load_json(p)
    require(d.get("status") == "PASSED", "Runtime profile has not passed accelerator checks")
    py = Path(d["python"])
    overlay = Path(d["overlay"]) if d.get("overlay") else None
    extra = tuple(Path(x) for x in d.get("extra_paths", []))
    lock = Path(d["model_lock"]) if d.get("model_lock") else None
    require(py.is_absolute() and py.is_file() and os.access(py, os.X_OK), "Invalid runtime Python")
    require(overlay is None or (overlay.is_absolute() and overlay.is_dir()), "Missing overlay")
    require(all(x.is_absolute() and x.is_dir() for x in extra), "Missing package path")
    return Runtime(py, overlay, extra, lock, "prepared-profile")


def direct_python(python, model_lock=None):
    from shutil import which
    exe = which(str(python))
    require(exe is not None, "Python executable not found")
    # Preserve lexical venv path: resolve() would select the host interpreter.
    py = Path(exe).absolute()
    return Runtime(py, None, (), Path(model_lock).absolute() if model_lock else None, "explicit")
