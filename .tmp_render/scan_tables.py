import io, re, glob

pat = re.compile(r'\\begin\{(tabularx|tabular\*?)\}(?:\{[^}]*\})?\{([^}]*)\}')
for f in sorted(glob.glob('**/*.tex', recursive=True)):
    if '.bak' in f:
        continue
    s = io.open(f, encoding='utf-8', errors='ignore').read()
    for m in pat.finditer(s):
        spec = m.group(2).strip()
        if not spec.startswith('l'):
            continue
        tail = s[m.end():m.end() + 400]
        first = tail.split('\\\\')[0]
        first = re.sub(r'\\(toprule|midrule|hline|cmidrule\([^)]*\)\{[^}]*\}|cmidrule\{[^}]*\}|multicolumn\{[^}]*\}\{[^}]*\})', '', first)
        first = re.sub(r'\s+', ' ', first).strip()[:50]
        line = s[:m.start()].count('\n') + 1
        print(f'{f}:{line} [{spec}] {first}')
