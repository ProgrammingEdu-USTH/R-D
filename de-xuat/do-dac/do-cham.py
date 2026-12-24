"""Ca thử cố định của bài học để lọt bao nhiêu lỗi sai một chỗ?

Cách chạy (khoảng 20 giây, cần numpy và pandas):
    python3 do-cham.py <pe-usth>/scripts/pe-da/out/lessons.json

Sửa đúng một chỗ trong lời giải mẫu (dấu so sánh, phép tính, and/or, hằng số ± 1), chạy qua ca cố định.
Bản nào lọt thì chạy tiếp trên 200 đầu vào sinh từ chính các ca của bài.
"khong-thay-khac" gồm cả bản sửa mà không đổi hành vi. Đầu vào sinh ra có thể nằm ngoài đề, nên số
"chi-dau-vao-la" phải đọc từng dòng trước khi kết luận. Bỏ bài vẽ hình, giao diện và bài cần tệp dữ liệu.
"""
import ast,copy,io,json,os,random,tempfile,signal,sys,contextlib,collections,warnings
from multiprocessing import Pool
import numpy, pandas  # nạp trước khi chia tiến trình: nạp lần đầu lâu hơn hạn 0,5 giây của mỗi lượt chạy
warnings.filterwarnings('ignore')
L=json.load(open(sys.argv[1]))['lessons']
class Het(Exception): pass
def _h(*a): raise Het()
def chay(code,k,vao):
    ns={'__name__':'x'}; vao=copy.deepcopy(vao)
    with contextlib.redirect_stdout(io.StringIO()):
        if k and k.get('mode')=='script':
            ns[k['inputVariable']]=vao; exec(code,ns); r=ns[k['resultVariable']]
        else: exec(code,ns); r=ns['solve'](vao)
    return chuan(r)
def chuan(v):
    if hasattr(v,'tolist'): v=v.tolist()
    if isinstance(v,(bool,str,type(None))): return repr(v)
    if isinstance(v,(int,float)): return 'nan' if v!=v else repr(round(float(v),6))
    if isinstance(v,(list,tuple)): return '['+','.join(map(chuan,v))+']'
    if isinstance(v,dict): return '{'+','.join(sorted(repr(a)+':'+chuan(b) for a,b in v.items()))+'}'
    if isinstance(v,(set,frozenset)): return '<'+','.join(sorted(map(chuan,v)))+'>'
    raise TypeError(type(v))
def thu(code,k,v):
    signal.setitimer(signal.ITIMER_REAL,.5)
    try: return ('ok',chay(code,k,v))
    except Het: return ('het','')
    except Exception as e: return ('loi',type(e).__name__)
    finally: signal.setitimer(signal.ITIMER_REAL,0)
SS={ast.Lt:[ast.LtE],ast.LtE:[ast.Lt],ast.Gt:[ast.GtE],ast.GtE:[ast.Gt],ast.Eq:[ast.NotEq],ast.NotEq:[ast.Eq]}
PH={ast.Add:ast.Sub,ast.Sub:ast.Add,ast.Mult:ast.Add,ast.Div:ast.FloorDiv,ast.FloorDiv:ast.Div}
def bien_the(code):
    ra=[]; n=len(list(ast.walk(ast.parse(code))))
    for i in range(n):
        for kieu in range(2):
            c=ast.parse(code); x=list(ast.walk(c))[i]; ten=None
            if isinstance(x,ast.Compare) and kieu==0 and type(x.ops[0]) in SS: x.ops[0]=SS[type(x.ops[0])][0](); ten='so sánh'
            elif isinstance(x,ast.BinOp) and kieu==0 and type(x.op) in PH: x.op=PH[type(x.op)](); ten='phép tính'
            elif isinstance(x,ast.BoolOp) and kieu==0: x.op=ast.Or() if isinstance(x.op,ast.And) else ast.And(); ten='and/or'
            elif isinstance(x,ast.Constant) and type(x.value) in(int,float): x.value+= 1 if kieu else -1; ten='hằng số'
            if ten: ra.append((ten,ast.unparse(c)))
    return ra
def xao(v,r,kho):
    if isinstance(v,bool): return r.random()<.5
    if isinstance(v,int): return r.choice([v,v+1,v-1,max(0,v+r.randint(-5,5)),*kho['i']])
    if isinstance(v,float): return round(r.choice([v,v+1,v-1,v+r.uniform(-3,3),*kho['f']]),2)
    if isinstance(v,str): return r.choice([v,*kho['s']])
    if isinstance(v,list):
        o=[xao(x,r,kho) for x in v]; t=r.random()
        if v and all(type(x)==type(v[0]) and not isinstance(x,(list,)) for x in v):
            if t<.25: o.pop(r.randrange(len(o)))
            elif t<.6: o.insert(r.randrange(len(o)+1),xao(r.choice(v),r,kho))
            elif t<.75: r.shuffle(o)
        return o
    if isinstance(v,dict): return {a:xao(b,r,kho) for a,b in v.items()}
    return v
def gom(v,k):
    if isinstance(v,bool):pass
    elif isinstance(v,int):k['i'].add(v)
    elif isinstance(v,float):k['f'].add(v)
    elif isinstance(v,str):k['s'].add(v)
    elif isinstance(v,(list,dict)):
        for x in (v.values() if isinstance(v,dict) else v): gom(x,k)
def bai(l):
    signal.signal(signal.SIGALRM,_h)
    s=l['content_json']['step_4']; k=s.get('contract'); code=s['solutionCode']; ma=l['lesson_code']; T=s['tests']
    if any('input' not in t for t in T): return ma,'khong-input',[]
    goc=[thu(code,k,t['input']) for t in T]
    if any(g[0]!='ok' for g in goc): return ma,'khong-chay '+str(goc[0]),[]
    r=random.Random(ma); kho={'i':set(),'f':set(),'s':set()}
    for t in T: gom(t['input'],kho)
    kho={a:sorted(b) for a,b in kho.items()}
    la=[]
    for _ in range(200):
        v=xao(r.choice(T)['input'],r,kho); q=thu(code,k,v)
        if q[0]=='ok' and 'nan' not in q[1]: la.append((v,q))
    ra=[]
    for ten,b in bien_the(code):
        if any(thu(b,k,t['input'])!=g for t,g in zip(T,goc)): ra.append((ten,'ca-co-dinh',None,b)); continue
        x=next((v for v,q in la if thu(b,k,v)!=q),None)
        ra.append((ten,'chi-dau-vao-la' if x is not None else 'khong-thay-khac',x,b))
    return ma,'ok:%d'%len(la),ra
if __name__=='__main__':
    os.chdir(tempfile.mkdtemp())  # vài bài ghi tệp ra thư mục đang đứng
    B=[l for l in L if (l['content_json'].get('step_4') or {}).get('tests') and l['lesson_code'][:2] not in('VZ','TH','GU') and not l['content_json']['step_4'].get('dataFiles')]
    with Pool() as p: K=p.map(bai,B,chunksize=1)
    c=collections.Counter(); loai=collections.Counter(); hong=set(); chay_duoc=0; it=[]
    for ma,tt,ra in K:
        if not tt.startswith('ok'): loai[tt.split()[0]]+=1; print('BỎ',ma,tt); continue
        chay_duoc+=1
        if int(tt[3:])<50: it.append((ma,tt))
        for t,kq,x,b in ra:
            c[kq]+=1
            if kq=='chi-dau-vao-la': hong.add(ma)
    print('bài xét',len(B),'chạy được',chay_duoc,'| biến thể',sum(c.values()),dict(c),'| bài có lỗi lọt',len(hong)); print('ít đầu vào hợp lệ:',it)
    for ma,_,ra in K:
        for ten,kq,x,b in ra:
            if kq=='chi-dau-vao-la': print('\n##',ma,ten,'| đầu vào:',json.dumps(x,ensure_ascii=False)); print(b)
