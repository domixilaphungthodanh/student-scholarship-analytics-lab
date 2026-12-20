import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import setup
setup()
from scholarship_lab.sample import prepare
from scholarship_lab.db import connect,closing
import pandas as pd

prepare()
Path('data/raw').mkdir(parents=True,exist_ok=True)
with closing(connect()) as db:
    db.execute('BEGIN')
    for table in ['faculties','courses','students','grades']:
        d = pd.read_sql_query('SELECT * FROM '+table,db)
        d.to_csv(f'data/raw/{table}.csv',index=False,encoding='utf-8-sig')
        print(table,len(d))
