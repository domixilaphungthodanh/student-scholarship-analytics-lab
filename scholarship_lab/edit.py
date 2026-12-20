import re
from decimal import Decimal
from .db import DB,connect,closing


def score(text):
    text = text.strip().replace(',','.')
    if not text:
        return None
    if not re.fullmatch(r'[0-9]{1,2}(?:\.[0-9]{1,2})?',text) or Decimal(text)>10:
        raise ValueError('Điểm từ 0 đến 10, tối đa hai chữ số thập phân.')
    return int(Decimal(text)*100)


def write(query,params,path):
    with closing(connect(path,True)) as db, db:
        db.execute('BEGIN IMMEDIATE')
        if db.execute(query,params).rowcount!=1:
            raise ValueError('Không tìm thấy mã sinh viên')


def add(sid,name,faculty,path=DB):
    if not re.fullmatch('[A-Z0-9_-]{1,20}',sid) or not name.strip() or name.strip()[0] in '=+-@':
        raise ValueError('Kiểm tra mã hoặc tên.')
    write('INSERT INTO students VALUES (?,?,?,NULL)',(sid,name.strip(),faculty),path)


def conduct(sid,value,path=DB):
    if not 0<=value<=100 or type(value)!=int:
        raise ValueError('Điểm rèn luyện nguyên từ 0 đến 100')
    write('UPDATE students SET conduct=? WHERE id=?',(value,sid),path)


def grades(sid,course,values,edit=False,path=DB):
    if len(values)!=4:
        raise ValueError('Cần bốn đầu điểm')
    if edit:
        write('UPDATE grades SET qt1=?,qt2=?,mid=?,final=? WHERE student=? AND course=?',
              (*values,sid,course),path)
    else:
        write('INSERT INTO grades VALUES(?,?,?,?,?,?)',(sid,course,*values),path)
