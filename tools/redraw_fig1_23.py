"""重绘图 1-23（洗井液速度对铁屑颗粒运移速度时间演变的影响）。

原图 figure/chapter1/iron-wire-mean-velocity-evolution-incoming-velocity.png
只有 354x266 像素，插入报告后发糊。这里用从原图像素数字化得到的 39 个数据点
（0.25~9.75 s，步长 0.25 s）重新绘制，输出 600 dpi 的清晰 PNG。
数据文件：同目录 fig1_23_data.csv
用法（在仓库任意位置）：python tools/redraw_fig1_23.py
"""
import csv, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FormatStrFormatter

TOOLS = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(TOOLS, '..', 'figure', 'chapter1',
                                    'iron-wire-mean-velocity-evolution-incoming-velocity.png'))

with open(os.path.join(TOOLS, 'fig1_23_data.csv'), encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
t = np.array([float(r['t_s']) for r in rows])
gray = np.array([float(r['V_in_0.17_mean_speed_m_s']) for r in rows])
red = np.array([float(r['V_in_0.27_mean_speed_m_s']) for r in rows])

plt.rcParams.update({
    'font.family': ['Times New Roman', 'SimSun'],
    'mathtext.fontset': 'stix',
    'axes.unicode_minus': False,
})

RED_CURVE = '#F14040'; RED_LINE = '#FF2020'
GRAY_CURVE = '#515151'; GRAY_LINE = '#3A3A3A'

fig, ax = plt.subplots(figsize=(3.54, 2.66))
fig.subplots_adjust(left=0.151, right=0.973, top=0.962, bottom=0.169)

ax.axhline(0.27, color=RED_LINE, lw=1.15, ls=(0, (5, 4)), zorder=1)
ax.axhline(0.17, color=GRAY_LINE, lw=1.15, ls=(0, (5, 4)), zorder=1)

ax.plot(t, gray, color=GRAY_CURVE, lw=1.15, marker='s', ms=3.8,
        markerfacecolor=GRAY_CURVE, markeredgecolor=GRAY_CURVE,
        label=r'$V_{\mathrm{in}} = 0.17\mathrm{m/s}$', zorder=3, clip_on=True)
ax.plot(t, red, color=RED_CURVE, lw=1.15, marker='o', ms=4.0,
        markerfacecolor=RED_CURVE, markeredgecolor=RED_CURVE,
        label=r'$V_{\mathrm{in}} = 0.27\mathrm{m/s}$', zorder=4, clip_on=True)

ax.set_xlim(0, 10); ax.set_ylim(0, 0.3)
ax.xaxis.set_major_locator(MultipleLocator(2))
ax.yaxis.set_major_locator(MultipleLocator(0.1))
ax.yaxis.set_major_formatter(FormatStrFormatter('%.1f'))
ax.set_xlabel('时间 （s）', fontsize=12, labelpad=1.5)
ax.set_ylabel('沉积域平均速度（m/s）', fontsize=11.5, labelpad=4.5)

ax.tick_params(axis='both', which='major', direction='in', length=3.0, width=1.0,
               top=False, right=False, labelsize=11.5, pad=3.2)
for s in ax.spines.values():
    s.set_linewidth(1.1)

# 左侧红色参考值标注（0.27 / 0.17）
ax.text(-0.0155, 0.27, '0.27', transform=ax.get_yaxis_transform(), ha='right', va='center',
        color=RED_LINE, fontsize=10.5, clip_on=False)
ax.text(-0.0155, 0.17, '0.17', transform=ax.get_yaxis_transform(), ha='right', va='center',
        color=RED_LINE, fontsize=10.5, clip_on=False)

leg = ax.legend(loc='lower right', bbox_to_anchor=(0.952, 0.105), fontsize=11.5,
                frameon=True, fancybox=False, edgecolor='#D9D9D9', facecolor='white',
                framealpha=1.0, handlelength=2.7, handletextpad=0.45,
                borderpad=0.4, labelspacing=0.3, borderaxespad=0.0)
leg.get_frame().set_linewidth(0.8)

fig.savefig(OUT, dpi=600, facecolor='white')
print('saved', OUT)
