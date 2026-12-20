import pandas as pd
from .analytics import read


def compare(db,t):
    people = read(db,'SELECT * FROM students').set_index('id')
    marks = read(db,'SELECT * FROM grades').merge(read(db,'SELECT * FROM courses'),
            left_on='course',right_on='id',validate='many_to_one')
    marks['score'] = marks[['qt1','qt2','mid','final']].astype(float).dot([1,2,2,5])
    marks['value'] = marks.score*marks.credits
    marks['earned'] = marks.credits.where(marks.score>=5000,0)
    marks['failed'] = marks.score<5000
    totals = marks.groupby('student').agg(value=('value','sum'),hours=('credits','sum'),
        earned=('earned','sum'),failed=('failed','sum'),n=('score','size'),known=('score','count'))
    a = people.join(totals)
    a['gpa'] = (a.value/(a.hours*1000)).where(a.n==a.known)
    a['decision'] = 'Không đủ'
    a.loc[a.gpa.isna()|a.conduct.isna(),'decision'] = 'Chờ bổ sung'
    ok = a[(a.gpa>=8)&(a.conduct>=80)&(a.earned>=15)&(a.failed==0)]
    a['money'] = 0
    a['pos'] = float('nan')
    for _,group in ok.groupby('faculty'):
        keys = ['gpa','conduct','earned']
        used = 0
        for (gpa,_,_),tie in group.sort_values(keys,ascending=False).groupby(keys,sort=False):
            a.loc[tie.index,'pos'] = used+1
            if used>=10:
                status = 'Ngoài chỉ tiêu'
            elif used+len(tie)>10:
                status = 'Chờ xét thủ công'
            else:
                status = 'Được cấp'
                a.loc[tie.index,'money'] = 5000000 if gpa>=9 else 3000000 if gpa>=8.5 else 2000000
            a.loc[tie.index,'decision'] = status
            used += len(tie)
    sql = t['students'].set_index('id').sort_index()
    a = a.sort_index()
    for x,y in [('money','vnd'),('decision','decision'),('pos','position'),('earned','earned'),('failed','failed')]:
        pd.testing.assert_series_equal(a[x].fillna(0),sql[y].fillna(0),check_dtype=False,check_names=False,check_exact=True)
    pd.testing.assert_series_equal(a.gpa,sql.gpa.astype(float),check_exact=False,atol=1e-8,rtol=0)
    budget = a.groupby('faculty').money.sum().reindex(t['budgets'].faculty,fill_value=0)
    pd.testing.assert_series_equal(budget,t['budgets'].set_index('faculty').total_vnd,check_names=False,check_exact=True)
