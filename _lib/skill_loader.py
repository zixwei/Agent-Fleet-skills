"""Load the Python code embedded in a SKILL.md (a-stock-data / global-stock-data) as a namespace.

Only top-level imports, function/class definitions and simple assignments are executed.
Usage examples (print(...), calls to the skill's own functions at top level, loops) are skipped,
so loading makes no network calls except module-level session setup.

    from skill_loader import load_skill
    s = load_skill("/workspace/stock-skills/a-stock-data/SKILL.md")
    df = s.tencent_kline("600519", count=5)
"""
import ast, re, sys, types, warnings

_BLOCK = re.compile(r"```python\n(.*?)```", re.S)


def _defined_names(trees):
    names = set()
    for t in trees:
        for n in t.body:
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                names.add(n.name)  # classes excluded: module-level instances (rate limiters) are setup
    return names


def _calls_any(node, names):
    for sub in ast.walk(node):
        if isinstance(sub, ast.Call):
            f = sub.func
            if isinstance(f, ast.Name) and f.id in names:
                return True
    return False


def load_skill(path, name=None, verbose=False):
    text = open(path, encoding="utf-8").read()
    trees = []
    for code in _BLOCK.findall(text):
        try:
            trees.append(ast.parse(code))
        except SyntaxError:
            continue
    own = _defined_names(trees)
    mod = types.ModuleType(name or "skill_" + re.sub(r"\W", "_", path))
    mod.__file__ = path
    sys.modules[mod.__name__] = mod
    ns = mod.__dict__
    errors = []
    for t in trees:
        for n in t.body:
            keep = isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef,
                                  ast.AsyncFunctionDef, ast.ClassDef))
            if isinstance(n, (ast.Assign, ast.AnnAssign)) and n.value is not None:
                keep = not _calls_any(n.value, own)
            if isinstance(n, ast.Try):  # optional-import guards
                keep = all(isinstance(x, (ast.Import, ast.ImportFrom, ast.Assign))
                           for x in n.body)
            if not keep:
                continue
            m = ast.Module(body=[n], type_ignores=[])
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    exec(compile(m, path, "exec"), ns)
            except Exception as e:  # keep loading other definitions
                errors.append(f"line {getattr(n, 'lineno', '?')}: {type(e).__name__}: {e}")
    # allow env overrides for config constants (e.g. SEC_CONTACT for global-stock-data)
    import os
    for key in ("SEC_CONTACT",):
        if os.environ.get(key) and key in ns:
            ns[key] = os.environ[key]
    mod._load_errors = errors
    if verbose and errors:
        print(f"[skill_loader] {len(errors)} statements skipped:", *errors[:20], sep="\n  ")
    return mod
