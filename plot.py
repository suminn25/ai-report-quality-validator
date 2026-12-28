import csv
from files import ROOT
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def read(name):
    with (ROOT/'results'/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


dark, light, accent = '#5032B9', '#B7ACEA', '#DD663F'
fig, ax = plt.subplots(figsize=(9,4.5),layout='constrained')
ax.spines[['top','right']].set_visible(False)
ax.set_axisbelow(True)
ax.grid(axis='y',alpha=.16)
rows = [r for r in read('audit.csv') if r['metric'] in ('positive','negative','neutral')]
for offset,key,color in [(-.19,'source',dark),(.19,'report',accent)]:
    bars = ax.bar([i+offset for i in range(3)],[int(r[key]) for r in rows],.38,label=key,color=color)
    ax.bar_label(bars,padding=3)
ax.set_xticks(range(3),[r['metric'] for r in rows])
ax.set_ylabel('Review count')
ax.set_ylim(0,80)
ax.legend()
ax.set_title('Source vs. generated report',loc='left',pad=13,weight='bold',fontsize=15)
fig.savefig(ROOT/'results/overview.png',dpi=145)
