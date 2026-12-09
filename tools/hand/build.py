"""Builds assets/learn/hand.json from the rule files in tools/hand (A2_14_0.py → "A2.14.0")."""
import importlib.util, json, pathlib, re
here = pathlib.Path(__file__).parent
out = {}
import sys; sys.path.insert(0, str(here))
for f in sorted(here.glob("A*_*_*.py")):
    spec = importlib.util.spec_from_file_location(f.stem, f)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out[f.stem.replace('_', '.')] = m.RULE
p = here.parent.parent / 'assets/learn/hand.json'
p.write_text(json.dumps(out, ensure_ascii=False, indent=1))
print(p, {k: len(v['tasks']) for k, v in out.items()})
