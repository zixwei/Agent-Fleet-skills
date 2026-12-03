#!/usr/bin/env python
"""CLI: call one function from a SKILL.md-embedded library and print JSON/CSV.

  python skill_call.py <SKILL.md> <function> [positional ...] [key=value ...] [--csv out.csv] [--list]
Values are parsed as JSON when possible (e.g. count=5, codes='["600519"]'), else kept as strings.
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from skill_loader import load_skill


def _val(v):
    # keep stock codes like 600519 / 000001 / 00700 as strings
    if v.isdigit() and (len(v) >= 5 or v.startswith("0")):
        return v
    try:
        return json.loads(v)
    except Exception:
        return v


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    path, fn, rest = argv[0], argv[1], argv[2:]
    s = load_skill(path)
    if fn == "--list":
        import inspect
        for k, v in sorted(vars(s).items()):
            if inspect.isfunction(v) and not k.startswith("_"):
                doc = (inspect.getdoc(v) or "").splitlines()[:1]
                print(f"{k}{inspect.signature(v)}  # {doc[0] if doc else ''}")
        return 0
    csv_out = None
    if "--csv" in rest:
        i = rest.index("--csv"); csv_out = rest[i + 1]; rest = rest[:i] + rest[i + 2:]
    args = [_val(a) for a in rest if "=" not in a]
    kwargs = {a.split("=", 1)[0]: _val(a.split("=", 1)[1]) for a in rest if "=" in a}
    res = getattr(s, fn)(*args, **kwargs)
    try:
        import pandas as pd
        if isinstance(res, pd.DataFrame):
            if csv_out:
                res.to_csv(csv_out, index=False); print(f"saved {len(res)} rows -> {csv_out}")
            else:
                with pd.option_context("display.max_columns", 50, "display.width", 200):
                    print(res.to_string(max_rows=60))
            return 0
    except ImportError:
        pass
    print(json.dumps(res, ensure_ascii=False, indent=1, default=str)[:20000])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
