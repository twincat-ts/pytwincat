"""Turn the generated comtypes wrappers into slim .pyi stubs, and type library constants into IntEnum classes."""

from __future__ import annotations

import ast
from pathlib import Path
from types import ModuleType

from pytc.interop import GEN_DIR
from pytc.log import logger


WRAPPER_PREFIX = "comtypes.gen._"

# Meanings seen in the IDE that the type library's names don't convey.
TREE_ITEM_TYPE_NOTES = {
    14: "Also the PLC Configuration (TIPC) root.",
    56: "PLC project (TIPC^<name>); its code is the ITcProjectRoot.NestedProject, not a child.",
    57: "PLC Instance.",
    600: "PLC project code (TIPC^<name>^<name> Project).",
}

NAME_OF_METHOD = [
    "",
    "    @classmethod",
    "    def name_of(cls, value: int) -> str:",
    "        try:",
    "            return cls(value).name",
    "        except ValueError:",
    '            return f"UNDOCUMENTED_{value}"',
]


def _is_runtime_only(node: ast.stmt) -> bool:
    """Module-level vtable tables (`X._methods_ = ...`), asserts and bare calls such as `_check_version(...)`."""
    if isinstance(node, ast.Assign):
        return any(isinstance(t, ast.Attribute) for t in node.targets)

    return isinstance(node, (ast.Assert, ast.Expr))


def _hoist_type_checking(body: list[ast.stmt]) -> list[ast.stmt]:
    hoisted: list[ast.stmt] = []
    for node in body:
        if isinstance(node, ast.If) and isinstance(node.test, ast.Name) and node.test.id == "TYPE_CHECKING":
            hoisted.extend(node.body)
        else:
            hoisted.append(node)
    return hoisted


def _reexported(name: str) -> ast.alias:
    """`name as name`, which a stub file re-exports; a plain `from x import name` stays private to the stub."""
    return ast.alias(name, name)


class _FlattenWrapperReferences(ast.NodeTransformer):
    """Rewrites `comtypes.gen._X.Name` as `_X.Name`, which basedpyright can follow across stub files, and re-exports every import."""

    def visit_Import(self, node: ast.Import) -> ast.stmt:
        if len(node.names) == 1 and node.names[0].asname is None and node.names[0].name.startswith(WRAPPER_PREFIX):
            return ast.ImportFrom(module="comtypes.gen", names=[_reexported(node.names[0].name.removeprefix("comtypes.gen."))], level=0)

        return node

    def visit_ImportFrom(self, node: ast.ImportFrom) -> ast.stmt:
        node.names = [alias if alias.name == "*" or alias.asname else _reexported(alias.name) for alias in node.names]
        return node

    def visit_Attribute(self, node: ast.Attribute) -> ast.expr:
        value = node.value
        if isinstance(value, ast.Attribute) and value.attr == "gen" and isinstance(value.value, ast.Name) and value.value.id == "comtypes" and node.attr.startswith("_"):
            return ast.Name(node.attr, ast.Load())

        self.generic_visit(node)
        return node


def stub_source(source: str | bytes) -> str:
    """The parts of a generated wrapper that type checkers read, with wrapper references flattened."""
    tree = ast.parse(source)
    body = [node for node in _hoist_type_checking(tree.body) if not _is_runtime_only(node)]
    for node in body:
        if isinstance(node, ast.ClassDef):
            node.body = _hoist_type_checking(node.body)
    tree.body = body
    return ast.unparse(ast.fix_missing_locations(_FlattenWrapperReferences().visit(tree))) + "\n"


def enum_class_source(module: ModuleType, prefix: str, class_name: str, notes: dict[int, str] | None = None, extra: list[str] | None = None) -> str:
    """An IntEnum class built from the constants in `module` that start with `prefix`."""
    names: dict[int, list[str]] = {}
    for name in sorted(dir(module)):
        if name.startswith(prefix):
            names.setdefault(getattr(module, name), []).append(name.removeprefix(prefix))

    lines = [f"class {class_name}(IntEnum):"]
    for value in sorted(names):
        for name in names[value]:
            lines.append(f"    {name} = {value}")
            if notes and name == names[value][0] and value in notes:
                lines.append(f'    """{notes[value]}"""')
    return "\n".join([*lines, *(extra or [])])


def replace_class(source: str, class_source: str) -> str:
    """`source` with its top-level class of the same name as `class_source` replaced by `class_source`."""
    new_class = ast.parse(class_source).body[0]
    assert isinstance(new_class, ast.ClassDef)
    old_class = next(node for node in ast.parse(source).body if isinstance(node, ast.ClassDef) and node.name == new_class.name)
    lines = source.splitlines()
    return "\n".join([*lines[: old_class.lineno - 1], class_source, *lines[old_class.end_lineno :]]) + "\n"


def generate(stub_dir: Path) -> None:
    """Write stubs for every wrapper in GEN_DIR into `stub_dir`, and regenerate the TreeItemType and IecLanguage enums."""
    import comtypes.gen.TCatSysManagerLib as TC

    package = Path(__file__).parents[1]
    for path, class_source in [
        (
            package / "sysman" / "constants.py",
            enum_class_source(
                TC,
                "TREEITEMTYPE_",
                "TreeItemType",
                TREE_ITEM_TYPE_NOTES,
                NAME_OF_METHOD,
            ),
        ),
        (package / "plc" / "constants.py", enum_class_source(TC, "IECLANGUAGE_", "IecLanguage")),
    ]:
        path.write_text(replace_class(path.read_text(encoding="utf-8"), class_source), encoding="utf-8", newline="\n")

    stub_dir.mkdir(parents=True, exist_ok=True)
    for stale in stub_dir.glob("*.pyi"):
        stale.unlink()
    for source in sorted(GEN_DIR.glob("*.py")):
        stub = stub_dir / source.with_suffix(".pyi").name
        stub.write_text(stub_source(source.read_bytes()), encoding="utf-8", newline="\n")
        logger.info(f"{stub.name}: {source.stat().st_size // 1024} KB -> {stub.stat().st_size // 1024} KB")
