"""Renumber slide references. Usage: python3 -I renum.py MAPJSON (--dry|--apply) FILES...
MAP: {"old": new or null, "_shift": k}; numbers above the largest key shift by k."""
import json, re, sys
m = json.loads(sys.argv[1]); apply = sys.argv[2] == '--apply'; files = sys.argv[3:]
shift = m.pop('_shift'); top = max(int(k) for k in m)
def f(n):
    n = int(n)
    if n > top: return str(n + shift)
    v = m.get(str(n), n)
    return '??%d??' % n if v is None else str(v)
NUM = r'(?<![\d,.S/#-])\d{1,2}(?![\d%x]|,\d|\.\d|h\b| ?min| ?ms| ?s\b| users| documents)'
LIST = rf'{NUM}(?:(?: ?[–-] ?|, and |, | and | or ){NUM})*'
pat = re.compile(rf'(\b[Ss]lides? |\breuses? |\bon |\bfrom |\bsee |\bafter |\bbefore |(?<![A-Za-z])\(|^## )({LIST})', re.M)
for fn in files:
    s = open(fn).read()
    def rep(mo):
        new = re.sub(NUM, lambda x: f(x.group(0)), mo.group(2))
        if new != mo.group(2) and not apply:
            a = mo.start(); print(f'{fn}: …{s[max(0,a-30):a].replace(chr(10)," ")}[{mo.group(1)}{mo.group(2)} → {new}]')
        return mo.group(1) + new
    out = pat.sub(rep, s)
    if apply: open(fn, 'w').write(out)
