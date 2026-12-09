import io, re

src = io.open('chapters/chapter3/part3-magntictool.tex', encoding='utf-8').read()

def block(label):
    i = src.index('\\label{' + label + '}')
    start = src.rindex('\\begin{table}', 0, i)
    end = src.index('\\end{table}', i) + len('\\end{table}')
    return src[start:end]

doc = r'''\documentclass[12pt]{ctexart}
\usepackage{amsmath,amssymb,booktabs,tabularx}
\newcolumntype{C}{>{\centering\arraybackslash}X}
\pagestyle{empty}
\begin{document}
\noindent 正文宽度参照文字正文正文正文正文正文正文正文正文正文正文正文正文正文正文。

''' + block('tab:magnetic_intensity') + '\n\n' + block('tab:strong_magnet_data') + r'''
\end{document}
'''
io.open('.tmp_render/tabtest.tex', 'w', encoding='utf-8').write(doc)
print(doc[:200])
