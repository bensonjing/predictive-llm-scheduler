"""Check static dependencies without importing the model."""

import ast
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[2] / "src"
PACKAGE = "predictive_scheduler"


def violations(path: Path, source: str) -> list[str]:
    problems: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            prefix = list(path.parts[: -node.level]) if node.level else []
            if node.module:
                prefix.extend(node.module.split("."))
            names = [".".join([*prefix, a.name]) for a in node.names]
        else:
            continue
        for name in names:
            parts = name.split(".")
            reason = ""
            if "tests" in parts:
                reason = "move test helpers into tests and invert the dependency"
            elif "predictor" in path.parts:
                if parts[0] == PACKAGE and parts[1:2] != ["predictor"]:
                    reason = "pass values into the predictor from the application edge"
                elif (
                    parts[0] not in {PACKAGE, "torch", "math", "typing", "__future__"}
                    or "__main__" in parts
                ):
                    reason = "keep entry points and training outside the model or review the dependency allowlist"
            if reason:
                problems.append(f"{path}:{node.lineno} imports {name} — {reason}")
    return problems


def test_source_dependencies() -> None:
    files = sorted(SRC.rglob("*.py"))
    assert (SRC / PACKAGE / "predictor/model.py") in files, (
        "Update the source map after moving the predictor"
    )
    errors = [
        error
        for file in files
        for error in violations(file.relative_to(SRC), file.read_text(encoding="utf-8"))
    ]
    assert not errors, "\n".join(errors)


@pytest.mark.parametrize(
    "statement",
    [
        "import torch, train as t",
        "from .. import training",
        "from scripts import inspect_model",
        "from predictive_scheduler import app",
        "from . import __main__",
        "from ..scheduling import policy",
        "import predictive_scheduler.runtime",
        "from predictive_scheduler.data import labels",
    ],
)
def test_forbidden_predictor_edges(statement: str) -> None:
    assert violations(Path(PACKAGE, "predictor/model.py"), statement)


def test_production_test_import() -> None:
    assert violations(Path(PACKAGE, "worker.py"), "from tests import fixture")
