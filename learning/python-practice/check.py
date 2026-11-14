"""Run:  python check.py            (checks my_answers.py)
        python check.py answers    (checks the reference answers)"""
import importlib
import sys
import tempfile
from pathlib import Path

mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "my_answers")
tmp = Path(tempfile.mkdtemp()) / "t.csv"
tmp.write_text("a,b,c\n1,2,3\n4,5\n6,7,8,9\n10,11,12\n", encoding="utf-8")

checks = [
    ("count_rows", lambda: mod.count_rows(tmp) == 4),
    ("conversion_rate", lambda: mod.conversion_rate(100, 20) == 20.0 and mod.conversion_rate(20, 10) == 50.0),
    ("conversion_rate zero", lambda: mod.conversion_rate(0, 5) == 0.0),
    ("bad_rows", lambda: mod.bad_rows(tmp) == [3, 4]),
    ("normalize_company", lambda: mod.normalize_company("Northstar Labs, Inc.") == "northstarlabsinc"),
    ("normalize_company None", lambda: mod.normalize_company(None) == ""),
]
passed = 0
for name, fn in checks:
    try:
        ok = fn()
    except NotImplementedError:
        print(f"TODO  {name}")
        continue
    except Exception as e:
        print(f"FAIL  {name}: {e!r}")
        continue
    print(("PASS  " if ok else "FAIL  ") + name)
    passed += ok
print(f"\n{passed}/{len(checks)} passed")
if hasattr(mod, "LEADS") and mod.LEADS.exists() and passed == len(checks):
    print("Rows in day-01/leads.csv with the wrong column count:", mod.bad_rows(mod.LEADS))
    print("(An empty list does not prove the data is right. Day 1 shows why.)")
