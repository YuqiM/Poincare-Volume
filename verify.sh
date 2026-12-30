#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
lake build Volume
lake env lean -DwarningAsError=true Volume.lean | tee "$log"
diff -u axioms.txt "$log"
python3 - "$log" <<'PY'
import re, sys, pathlib
public=set(re.findall(r'^theorem (\w+)',pathlib.Path('Volume.lean').read_text(),re.M))
checked=set()
for row in pathlib.Path(sys.argv[1]).read_text().splitlines():
    m=re.fullmatch(r"'Room\.(\w+)' depends on axioms: \[([^\]]*)\]",row)
    if not m or set(m[2].split(', '))-{'propext','Classical.choice','Quot.sound'}:raise ValueError(row)
    checked.add(m[1])
if checked!=public or len(checked)!=9:raise RuntimeError((public,checked))
print('All 9 theorem audits passed.')
PY
node test.cjs
