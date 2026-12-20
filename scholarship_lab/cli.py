import sqlite3
from .analytics import views,read
from .db import connect,closing
from . import edit

COLUMNS = """id [Mã],name [Tên],faculty [Khoa],gpa GPA,conduct [RL],earned [TC đạt],
position [Hạng],decision [Kết quả],tier [Mức],vnd VND"""


def show(d):
    if d.empty:
        print('Chưa có kết quả.')
    for i in range(0,len(d),20):
        page = d.iloc[i:i+20].copy()
        if 'GPA' in page:
            page['GPA'] = page.GPA.map(lambda x: f'{x:.2f}',na_action='ignore')
        print(page.astype(object).where(page.notna(),'—').to_string(index=False))
        if i+20<len(d) and input('Enter tiếp, q dừng: ').lower()=='q':
            break


def ask(label):
    value = input(label+': ').strip()
    if value.lower()=='q':
        raise InterruptedError
    return value


def action(db,key):
    base = 'SELECT '+COLUMNS+' FROM results '
    if key in ('1','2'):
        term = ask('Nhập mã hoặc tên') if key=='2' else ''
        show(read(db,base+'WHERE id LIKE ? OR name LIKE ? ORDER BY id',('%'+term+'%',)*2))
        return
    if key=='3':
        show(read(db,'SELECT * FROM faculties'))
        sid = ask('Mã mới').upper()
        edit.add(sid,ask('Tên giả lập'),ask('Khoa K1–K5').upper())
        print('Đã thêm. Dùng mục 4 và 6 để bổ sung điểm.')
        return
    if key in ('9','10','11'):
        faculty = ask('Khoa K1–K5, Enter xem tất cả').upper()
        condition = {'9':'position IS NOT NULL','10':'vnd>0','11':"decision='Chờ xét thủ công'"}[key]
        show(read(db,base+"WHERE (faculty=? OR ?='') AND "+condition+" ORDER BY faculty,display_no",(faculty,faculty)))
        return
    if key=='12':
        b = read(db,'SELECT * FROM budgets')
        show(b)
        print('Tổng đã phân bổ:',b.total_vnd.sum(),'VND')
        return
    if key=='13':
        from .report import export
        export()
        return
    if key not in ('4','5','6','7','8'):
        raise ValueError('Chọn số từ 0 đến 13')
    sid = ask('Mã sinh viên').upper()
    if not db.execute('SELECT 1 FROM students WHERE id=?',(sid,)).fetchone():
        raise ValueError('Không tìm thấy sinh viên')
    if key in ('4','5'):
        show(read(db,"""SELECT c.id,c.name,c.credits,g.qt1/100.0 QT1,g.qt2/100.0 QT2,
            g.mid/100.0 GK,g.final/100.0 CK FROM courses c LEFT JOIN grades g
            ON c.id=g.course AND g.student=?""",(sid,)))
        course = ask('Mã môn M1–M7').upper()
        old = db.execute('SELECT qt1,qt2,mid,final FROM grades WHERE student=? AND course=?',(sid,course)).fetchone()
        if (old is None)!=(key=='4'):
            raise ValueError('Dùng 4 cho môn mới, 5 cho môn đã nhập.')
        print('Enter giữ nguyên, dấu - để trống.')
        values = []
        for i,label in enumerate(['QT1 10%','QT2 20%','Giữa kỳ 20%','Cuối kỳ 50%']):
            v = ask(label)
            values.append(old[i] if old and not v else edit.score('' if v=='-' else v))
        print(sid,course,[x/100 if x is not None else '—' for x in values])
        if ask('Lưu? y/n').lower()!='y':
            return
        edit.grades(sid,course,values,key=='5')
        print('Đã lưu điểm',sid,course)
    if key=='6':
        edit.conduct(sid,int(ask('Điểm rèn luyện 0–100')))
    if key=='7':
        show(read(db,"""SELECT subject [Môn],credits TC,qt1/100.0 QT1,qt2/100.0 QT2,
            mid/100.0 GK,final/100.0 CK,milli/1000.0 [Điểm môn] FROM marks
            WHERE student=? ORDER BY course""",(sid,)))
    show(read(db,base+'WHERE id=?',(sid,)))
    reason = db.execute('SELECT reason FROM results WHERE id=?',(sid,)).fetchone()[0]
    if reason:
        print('Lý do:',reason)


def menu():
    with closing(connect()) as db:
        views(db)
        while True:
            print("""
1 Danh sách    2 Tìm sinh viên    3 Thêm sinh viên
4 Nhập môn     5 Sửa điểm môn     6 Điểm rèn luyện
7 Bảng điểm    8 Xét điều kiện    9 Xếp hạng khoa
10 Được cấp    11 Chờ xét         12 Ngân sách
13 Xuất báo cáo    0 Thoát    q Quay lại""")
            key = input('Chọn số: ').strip()
            if key in ('0','q'):
                return
            try:
                action(db,key)
            except InterruptedError:
                continue
            except sqlite3.OperationalError as exc:
                if 'locked' in str(exc).lower():
                    print('Chưa lưu. Database đang bị khóa. Kiểm tra kết nối notebook rồi thử lại.')
                else:
                    print('Lỗi SQLite:',exc)
            except (ValueError,sqlite3.Error) as exc:
                print('Kiểm tra mã, điểm hoặc dữ liệu trùng.',exc)

