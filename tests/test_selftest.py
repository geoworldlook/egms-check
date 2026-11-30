"""pytest entry point for the EGMS Check offline tests (Polish summary: testy bez sieci przez pytest).

Every module `step_0N_*.py` carries its own offline test (`python step_0N.py --selftest`); `python -m egmscheck
selftest` runs them one by one. Here each module is a separate pytest test, so a failure names the module.
The same rules apply: synthetic data only, no network, no token.
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

CODE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE_DIR))

import step_09_local  # noqa: E402  (modules step_0N live in the repository root)


@pytest.mark.parametrize("module", step_09_local.SELFTEST_MODULES)
def test_module_selftest(module: str) -> None:
    if module == "step_08_hyp3_mintpy" and not step_09_local.long_paths_enabled():
        pytest.skip("Windows without long paths (HyP3 product paths exceed 260 characters)")
    r = subprocess.run([sys.executable, str(CODE_DIR / f"{module}.py"), "--selftest"], cwd=CODE_DIR,
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env={**os.environ, "MPLBACKEND": "Agg"})
    assert r.returncode == 0, (r.stderr or r.stdout)[-3000:]


def test_local_runner() -> None:
    step_09_local._selftest()


def test_publish() -> None:
    from egmscheck import publish
    publish._selftest()
