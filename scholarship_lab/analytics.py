import pandas as pd
from .db import ROOT,validate


def read(db,query,args=()):
    return pd.read_sql_query(query,db,params=args)


def views(db):
    validate(db)
    for name in ['01_gpa','02_eligibility','03_ranking','04_awards']:
        db.executescript((ROOT/f'sql/{name}.sql').read_text(encoding='utf8'))


def frames(db):
    views(db)
    # A notebook may keep its connection open between cells.
    with db:
        db.execute('BEGIN')
        return _snapshot(db)


def _snapshot(db):
    return {
        'marks':read(db,"""SELECT student,course,subject,credits,qt1/100.0 qt1,qt2/100.0 qt2,
        mid/100.0 mid,final/100.0 final,milli/1000.0 score FROM marks ORDER BY 1,2"""),
        'students':read(db,'SELECT * FROM results ORDER BY id'),
        'ranking':read(db,'SELECT * FROM results WHERE position IS NOT NULL ORDER BY faculty,display_no'),
        'awards':read(db,"""SELECT *,sum(vnd) OVER(PARTITION BY faculty ORDER BY display_no) running_vnd
        FROM results WHERE vnd>0 ORDER BY faculty,display_no"""),
        'pending':read(db,"SELECT * FROM results WHERE decision='Chờ xét thủ công' ORDER BY faculty,id"),
        'budgets':read(db,'SELECT * FROM budgets ORDER BY faculty')
    }
