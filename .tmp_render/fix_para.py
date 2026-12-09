import io

p = 'chapters/chapter3/part1-3in1-fatigue.tex'
s = io.open(p, encoding='utf-8').read()
before = s
s = s.replace('。\\par}', '。')
pairs = [
    ('MPa，$\\sigma_{a,\\mathrm{eq}}', 'MPa，\\allowbreak$\\sigma_{a,\\mathrm{eq}}'),
    ('MPa，$N=', 'MPa，\\allowbreak$N='),
    ('次，$D=', '次，\\allowbreak$D='),
    ('10^{-4}$，$n_f=', '10^{-4}$，\\allowbreak$n_f='),
    ('=2.27$，$n_s=', '=2.27$，\\allowbreak$n_s='),
]
for a, b in pairs:
    print(s.count(a), a[:24])
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('changed', before != s)
