"""Câu SELECT trong bài S01–S18 của khoá Database có cho cùng kết quả trên MySQL và SQLite không?

Cách chạy (cần pymysql và một MySQL TRỐNG, chỉ để đo: script nạp lại ba CSDL mẫu, xoá bảng cũ cùng tên):
    python3 so-sqlite-mysql.py <pe-usth> <đường dẫn socket MySQL>

Đo ngày 24/12/2026 với MySQL 8.0.46 và SQLite 3.55.0. Chạy lại bằng sql.js trong pe-usth (SQLite 3.54.1): S04–S12 cũng 59/59.
"mysql-loi" là câu cần bảng, view hay hàm mà bài tự tạo trước đó, không phải câu sai.
"""
import collections, datetime, decimal, glob, re, sqlite3, sys
import pymysql
from pymysql.constants import CLIENT

F = sys.argv[1].rstrip('/') + '/scripts/pe-doc/source/database/'


def ket(db=None):
    return pymysql.connect(unix_socket=sys.argv[2], user='root', database=db,
                           client_flag=CLIENT.MULTI_STATEMENTS, autocommit=True)


for f in ('pe_shop', 'northwind_pe', 'company_pe'):
    k = ket().cursor()
    k.execute(open(F + 'fixtures/' + f + '.sql').read())
    while k.nextset():
        pass


def lite(db):
    """Chép nguyên bảng và dữ liệu từ MySQL sang SQLite trong bộ nhớ."""
    m = ket(db).cursor()
    s = sqlite3.connect(':memory:')
    m.execute("select table_name from information_schema.tables where table_schema=%s and table_type='BASE TABLE'", (db,))
    for (t,) in m.fetchall():
        m.execute('select column_name,data_type from information_schema.columns '
                  'where table_schema=%s and table_name=%s order by ordinal_position', (db, t))
        cot = m.fetchall()
        kieu = lambda d: 'INTEGER' if 'int' in d else 'REAL' if d in ('decimal', 'double', 'float') else 'TEXT'
        s.execute(f'create table "{t}"(' + ','.join(f'"{a}" {kieu(b)}' for a, b in cot) + ')')
        m.execute(f'select * from `{t}`')
        for r in m.fetchall():
            s.execute(f'insert into "{t}" values(' + ','.join('?' * len(r)) + ')', [
                float(x) if isinstance(x, decimal.Decimal)
                else str(x) if isinstance(x, (datetime.date, datetime.timedelta)) else x for x in r])
    return s


def chuan(v):
    if isinstance(v, (int, float, decimal.Decimal)):
        return round(float(v), 4)
    return None if v is None else str(v)


def tui(rs):
    return collections.Counter(tuple(map(chuan, r)) for r in rs)


def thu(q, my, li):
    try:
        k = my.cursor()
        k.execute(q)
        a = k.fetchall()
    except Exception as e:
        return 'mysql-loi', str(e)[:110]
    try:
        b = li.execute(q).fetchall()
    except Exception as e:
        return 'sqlite-loi', str(e)[:110]
    return ('giong', '') if tui(a) == tui(b) else ('khac', (a[:3], b[:3]))


my, li = ket('pe_shop'), lite('pe_shop')
for f in sorted(glob.glob(F + 'S*.md')):
    chu, dem = open(f).read(), collections.Counter()
    cau = [q for x in re.findall(r'```sql\n(.*?)```', chu, re.S) for q in re.split(r';\s*(?:\n|$)', x)]
    cau += re.findall(r'`(SELECT [^`]*? FROM [^`]*)`', chu)
    for q in cau:
        q = re.sub(r'^(--.*\n)+', '', q.strip()).strip().rstrip(';')
        if not re.match(r'(SELECT|WITH|\()', q, re.I) or 'FOR UPDATE' in q or re.search(r'(?<!@)@\w', q):  # bỏ câu đọc biến phiên
            continue
        kq, ly = thu(q, my, li)
        dem[kq] += 1
        if kq != 'giong':
            print('  ', kq, ly, '|', q[:120].replace('\n', ' '))
    if dem:
        print(f[-6:-3], dict(dem))
