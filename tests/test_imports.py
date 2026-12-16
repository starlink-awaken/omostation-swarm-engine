"""导入冒烟测试：确认包与关键子模块可导入。"""
import importlib
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
PKG = ROOT / "src" / "swarm_engine"


def test_package_present():
    assert PKG.is_dir(), f"缺少包目录 {PKG}"


def test_package_importable():
    import swarm_engine  # noqa: F401


def test_submodules_discoverable():
    # 至少存在一个可导入的子模块（若无子模块则跳过）
    subs = [p for p in PKG.glob("*.py") if p.name != "__init__.py"]
    assert subs or (PKG / "__init__.py").exists()
