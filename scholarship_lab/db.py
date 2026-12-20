import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT/'database/scholarship.db'


def connect(path=DB, write=False):
    uri = Path(path).resolve().as_uri()+('?mode=rwc' if write else '?mode=ro')
    db = sqlite3.connect(uri,uri=True)
    db.execute('PRAGMA foreign_keys=ON')
    return db


def validate(db):
    if db.execute('PRAGMA foreign_key_check').fetchall() or db.execute('PRAGMA integrity_check').fetchone()[0]!='ok':
        raise ValueError('Kiểm tra lại khóa và cấu trúc dữ liệu')
    if db.execute('SELECT count(*) FROM faculties').fetchone()[0]!=5:
        raise ValueError('Cần đủ 5 khoa')
