import io

p = 'chapters/chapter3/part1-3in1-fatigue.tex'
lines = io.open(p, encoding='utf-8').read().split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('表~\\ref{tab:fatigue_3in1} 中每一行')]
assert len(idx) == 1, idx
new = r"""表~\ref{tab:fatigue_3in1} 中每一行均可由本节的计算流程逐列复核，以毛刷刮管器拉伸工况为例：
\begin{gather*}
\sigma_a = \sigma_m = 196.13\ \mathrm{MPa},\qquad
\sigma_{a,\mathrm{eq}} = \frac{196.13}{1-196.13/965} = 246.2\ \mathrm{MPa},\\
N = \Bigl(\frac{3\,840}{246.2}\Bigr)^{1/0.2227} = 2.3\times10^{5}\ \text{次},\qquad
D = \frac{200}{2.3\times10^{5}} = 8.8\times10^{-4},\\
n_f = \frac{1}{196.13/825+196.13/965} = 2.27,\qquad
n_s = \frac{825}{392.26} = 2.10.
\end{gather*}
静强度安全系数 $n_s$ 与疲劳安全系数 $n_f$ 数值接近而含义不同：前者仅为峰值应力与屈服强度之比，后者将应力幅与平均应力同时放大至许用边界，故 $n_f$ 恒不小于 $n_s$。"""
lines[idx[0]] = new
io.open(p, 'w', encoding='utf-8').write('\n'.join(lines))
print('replaced line', idx[0] + 1)
