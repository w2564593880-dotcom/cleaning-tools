import io

src = 'chapters/chapter3/part4-filter-fatigue.tex'
lines = io.open(src, encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('\\begin{table}'))
end = next(i for i, l in enumerate(lines[start:], start) if l.startswith('\\end{table}'))
block = '\n'.join(lines[start:end + 1])

head = r'''\documentclass[12pt]{ctexart}
\usepackage{amsmath,amssymb,booktabs,tabularx}
\usepackage[left=3cm,right=3cm,top=2.5cm,bottom=2.5cm]{geometry}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\newcolumntype{L}{>{\raggedright\arraybackslash}X}
\begin{document}
\noindent 正文宽度参照：这一行文字用于标出版心的左右边界，便于比对表格宽度是否与正文一致。\par
\vspace{1em}
'''
tail = '\n\\end{document}\n'
io.open('.tmp_render/tab49.tex', 'w', encoding='utf-8').write(head + block + tail)
print('ok')
