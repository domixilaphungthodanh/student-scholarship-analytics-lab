from .db import ROOT,connect,closing
from .analytics import views, _snapshot
from .check import compare


def export():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import seaborn as sns
    with closing(connect()) as db:
        views(db)
        db.execute('BEGIN')
        t = _snapshot(db)
        compare(db,t)
    out = ROOT/'outputs'
    for folder in ['figures','tables']:
        (out/folder).mkdir(parents=True,exist_ok=True)
    for name,d in t.items():
        d.to_csv(out/f'tables/{name}.csv',index=False,encoding='utf-8-sig')
    b,s,w = t['budgets'],t['students'],t['awards']
    sns.set_theme(style='whitegrid')
    def figure(file,title,labels=None,values=None):
        fig,ax = plt.subplots(figsize=(10,5))
        if labels is None:
            sns.histplot(s.gpa.dropna(),bins=20,color='#106d70',ax=ax)
            ax.set(xlabel='GPA trên thang 10',ylabel='Số sinh viên')
        else:
            bars = ax.bar(labels,values,color='#206965')
            ax.bar_label(bars,fmt='%.1f' if file=='eligible' else '%g',padding=4)
            ax.margins(y=.18)
            ax.tick_params(axis='x',labelsize=9)
        ax.set_title(title,loc='left',pad=15,fontweight='bold')
        fig.tight_layout()
        fig.savefig(out/f'figures/{file}.png',dpi=150)
        plt.close(fig)
    figure('gpa',f'Phân phối GPA · {s.gpa.count()} sinh viên đủ điểm môn')
    figure('eligible','Tỷ lệ đủ điều kiện trên toàn bộ sinh viên từng khoa (%)',b.name,
           100*b.eligible/b.students)
    levels = ['Xuất sắc','Giỏi','Khá']
    figure('tiers','Số sinh viên được cấp theo mức',levels,w.tier.value_counts().reindex(levels,fill_value=0))
    figure('budget','Ngân sách đã phân bổ theo khoa (triệu đồng)',b.name,b.total_vnd/1000000)
    report = f"""# Xét học bổng · Một học kỳ giả lập

1. Có {b.eligible.sum()}/{len(s)} sinh viên đủ điều kiện. Còn {(s.decision=='Chờ bổ sung').sum()} hồ sơ thiếu dữ liệu.
2. Đã cấp {len(w)}/50 suất. Có {len(t['pending'])} người đồng hạng tại ranh giới, chưa cộng vào ngân sách.
3. Tổng ngân sách đã phân bổ là {w.vnd.sum():,} VND. Có {(w.tier=='Xuất sắc').sum()} suất xuất sắc.

Mỗi khoa tối đa 10 suất. Không chuyển suất giữa các khoa. Điểm và mức tiền chỉ để học SQL.
"""
    (out/'report.md').write_text(report,encoding='utf8')
    print(report)
