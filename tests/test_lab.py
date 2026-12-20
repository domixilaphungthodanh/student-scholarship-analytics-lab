import unittest,sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from scholarship_lab.db import connect,closing
from scholarship_lab.sample import prepare
from scholarship_lab.analytics import frames,views
from scholarship_lab.check import compare
from scholarship_lab.edit import add,score,grades,conduct


class Scholarship(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name)/'Thư mục mẫu'/'data.db'
        prepare(self.path)

    def row(self,sid):
        with closing(connect(self.path)) as db:
            views(db)
            db.row_factory = sqlite3.Row
            return db.execute('SELECT * FROM results WHERE id=?',(sid,)).fetchone()

    def test_scores(self):
        self.assertIsNone(score(''))
        self.assertEqual(score('0'),0)
        self.assertEqual(score('8,75'),875)
        for v in ['-1','10.01','8.001','nan','1e1']:
            with self.assertRaises(ValueError):
                score(v)

    def test_tie_and_reopen(self):
        for sid in ['SV010','SV011']:
            r = self.row(sid)
            self.assertEqual((r['position'],r['vnd'],r['decision']),(10,0,'Chờ xét thủ công'))
        conduct('SV010',91,self.path)
        prepare(self.path)
        self.assertEqual(self.row('SV010')['vnd'],5000000)
        self.assertEqual(self.row('SV011')['decision'],'Ngoài chỉ tiêu')

    def test_example(self):
        self.assertEqual(self.row('SV012')['gpa'],8.44)
        grades('SV012','M2',[700,800,700,800],True,self.path)
        self.assertEqual(self.row('SV012')['gpa'],8.34)

    def test_input_and_keys(self):
        add('TEST','Mẫu','K2',self.path)
        self.assertEqual(self.row('TEST')['decision'],'Chờ bổ sung')
        grades('TEST','M1',[None,0,100,900],path=self.path)
        self.assertIsNone(self.row('TEST')['gpa'])
        for course in ['M1','M99']:
            with self.assertRaises(sqlite3.IntegrityError):
                grades('TEST',course,[500]*4,path=self.path)
        with self.assertRaises(ValueError):
            conduct('TEST',101,self.path)

    def test_boundaries(self):
        with closing(connect(self.path,True)) as db,db:
            db.execute("DELETE FROM grades WHERE student IN (SELECT id FROM students WHERE faculty='K1')")
        sid = 'SV001'
        for n in range(1,6):
            grades(sid,f'M{n}',[800]*4,path=self.path)
        conduct(sid,79,self.path)
        self.assertEqual(self.row(sid)['vnd'],0)
        conduct(sid,80,self.path)
        for val,vnd in [(800,2000000),(849,2000000),(850,3000000),(899,3000000),(900,5000000)]:
            for n in range(1,6):
                grades(sid,f'M{n}',[val]*4,True,self.path)
            self.assertEqual(self.row(sid)['vnd'],vnd)
        grades(sid,'M6',[499]*4,path=self.path)
        self.assertEqual(self.row(sid)['failed'],1)
        grades(sid,'M6',[500]*4,True,self.path)
        self.assertEqual(self.row(sid)['failed'],0)

    def test_unrounded(self):
        for n in range(1,6):
            grades('SV012',f'M{n}',[800]*4,True,self.path)
        grades('SV012','M1',[799,800,800,800],True,self.path)
        r = self.row('SV012')
        self.assertEqual(round(r['gpa'],2),8)
        self.assertEqual(r['eligibility'],'Không đủ')

    def test_crosscheck(self):
        with closing(connect(self.path)) as db:
            t = frames(db)
            compare(db,t)
            self.assertEqual(len(t['students']),500)
            self.assertEqual(t['awards'].vnd.sum(),215000000)
            self.assertTrue((t['budgets'].awarded<=10).all())
            t['students'].loc[0,'vnd'] += 1
            with self.assertRaises(AssertionError):
                compare(db,t)
