from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from .db import ROOT,DB,closing,connect,validate


def seed(db):
    rng = Random(42)
    names = ['Công nghệ thông tin','Quản trị kinh doanh','Kế toán','Marketing','Tài chính ngân hàng']
    db.executemany('INSERT INTO faculties VALUES (?,?)',[(f'K{i}',n) for i,n in enumerate(names,1)])
    db.executemany('INSERT INTO courses VALUES (?,?,?)',[
        ('M1','Cơ sở dữ liệu',3),('M2','Python',3),('M3','Thống kê',3),
        ('M4','Tiếng Anh',3),('M5','Kinh tế',3),('M6','Dự án',4),('M7','Kỹ năng',2)])
    for i in range(1,501):
        sid = f'SV{i:03}'
        conduct = rng.randint(65,100)
        base = rng.randint(560,960)
        n = rng.choices([4,5,6,7],[5,45,35,15])[0]
        if i<=11:
            base,conduct,n = (970-i,95,5) if i<=9 else (930,90,5)
        elif i<=100:
            base = min(base,840)
        if i>400:
            base = min(base,845)
        if i==12:
            conduct,n = 85,5
        db.execute('INSERT INTO students VALUES (?,?,?,?)',
                   (sid,f'Sinh viên {i:03}',f'K{(i-1)//100+1}',conduct))
        for j in range(1,n+1):
            scores = [min(1000,base+rng.randint(-85,85)) for _ in range(4)]
            if i<=11:
                scores = [base]*4
            elif i==12:
                scores = [[800,900,800,900],[700,800,700,900],[900,800,900,800],
                          [800]*4,[900]*4][j-1]
            elif j==1 and i%33==0:
                scores = [450]*4
            elif j==1 and i%47==0:
                scores[-1] = None
            db.execute('INSERT INTO grades VALUES(?,?,?,?,?,?)',(sid,f'M{j}',*scores))


def prepare(path=DB):
    path.parent.mkdir(parents=True,exist_ok=True)
    if not path.exists():
        with TemporaryDirectory(dir=path.parent) as folder:
            tmp = Path(folder)/'new.db'
            with closing(connect(tmp,True)) as db, db:
                db.executescript((ROOT/'sql/schema.sql').read_text(encoding='utf8'))
                seed(db)
                validate(db)
            path.hardlink_to(tmp)
    with closing(connect(path)) as db:
        validate(db)
