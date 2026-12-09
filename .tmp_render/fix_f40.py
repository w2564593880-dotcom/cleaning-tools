import io

bs = chr(92)
nl = chr(10)
p = 'chapters/chapter3/part2-4in1.tex'
s = io.open(p, encoding='utf-8').read()
reps = [
    ('    ' + bs + 'hfill' + nl + '    % 子图 (b)',
     '    ' + bs + 'hspace{0.5cm}' + nl + '    % 子图 (b)'),
    ('    ' + bs * 2 + '[1.2em]',
     '    ' + bs * 2 + '[0.2em]'),
    ('    ' + bs + 'hfill' + nl + '    % 子图 (d)',
     '    ' + bs + 'hspace{0.5cm}' + nl + '    % 子图 (d)'),
]
for a, b in reps:
    assert s.count(a) == 1, (repr(a), s.count(a))
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('ok')
