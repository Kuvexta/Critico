"""Build hook: ship the CLI data files at the wheel root.

The frozen validator resolves schemas as ``parents[1] / "05_schema"``. When the
modules are installed at the root of site-packages, copying the data files to
the same root keeps the frozen code unchanged and the CLI self-contained.

This hook does not publish to PyPI.
"""
from pathlib import Path
import shutil

from setuptools import setup
from setuptools.command.build_py import build_py

ROOT = Path(__file__).resolve().parent
DATA_FILES = (
    "03_rubric.yaml",
    "04_critic.config.yaml",
    "README.md",
    "LICENSE",
    "NOTICE",
    "USO_RESPONSABLE.md",
    "THIRD_PARTY_NOTICES.md",
    "AUTORIA.md",
    "AUTHORS",
)
DATA_DIRS = ("05_schema", "templates", "locales", "prompts")


class BuildPy(build_py):
    def run(self):
        super().run()
        target = Path(self.build_lib)
        for name in DATA_FILES:
            shutil.copy2(ROOT / name, target / name)
        for name in DATA_DIRS:
            shutil.copytree(ROOT / name, target / name, dirs_exist_ok=True)
        scripts = target / "scripts"
        scripts.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / "scripts" / "autopopulate_v1_angle.py", scripts / "autopopulate_v1_angle.py")


setup(cmdclass={"build_py": BuildPy})
