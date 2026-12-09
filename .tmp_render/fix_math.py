import io, re

p = 'chapters/chapter3/part1-3in1-hydraulic-model.tex'
s = io.open(p, encoding='utf-8').read()
orig = s

reps = [
    (r'C_{dh}', r'C_\mathrm{dh}'),
    (r'C_d', r'C_\mathrm{d}'),
    (r'C_D', r'C_\mathrm{D}'),
    (r'A_n', r'A_\mathrm{n}'),
    (r'A_h', r'A_\mathrm{h}'),
    (r'\rho_w', r'\rho_\mathrm{w}'),
    (r'\rho_f', r'\rho_\mathrm{f}'),
]
for a, b in reps:
    n = s.count(a)
    print(n, a)
    s = s.replace(a, b)

# 联立方程组里的斜体微分算子
s = s.replace(r'\frac{d^2 x}{dt^2}', r'\frac{\mathrm{d}^2 x}{\mathrm{d}t^2}')
s = s.replace(r'\frac{dx}{dt}', r'\frac{\mathrm{d}x}{\mathrm{d}t}')
print('diff d replaced:', orig.count(r'\frac{d^2 x}{dt^2}'))

io.open(p, 'w', encoding='utf-8').write(s)
print('changed', s != orig)
