"""ScentFarm: seller snapshots -> versioned, product-specific storefront assets."""
import argparse, csv, hashlib, html, json, re, warnings
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit
import openpyxl

HERE=Path(__file__).resolve().parent
DATA=HERE/'data'/'seller-import'
XLS='review_20261215_021744.xlsx'
XL_OLD='review_20261214_231313.xlsx'
O_COUNTS=[77,107,126,131,153,218,166,211,98,85,104,96,114,151,282,163,326,288,380,304,389,411,61]
N_COUNTS={2020:5365,2021:10994,2022:5197,2023:1697,2024:1051,2025:1074,2026:814}
SETTINGS=DATA/'private-settings.json'
PRIVATE=json.loads(SETTINGS.read_text('utf-8')) if SETTINGS.exists() else {}
TEST=PRIVATE.get('test')
PHOTO=PRIVATE.get('photo','')
PII=re.compile(r'(?i)https?://|www\.|[\w.+-]+@[\w.-]+\.\w+|(?<!\d)0[12756]\d?[\s().-]*\d{3,4}[\s.-]*\d{4}(?!\d)|\d{8,}|[가-힣]+(?:로|길)\s?\d{1,4}(?:번길|\s+\d+동)|\d+동\s*\d+호|(?:카톡|인스타|계좌|연락처)\s*[:@]|@[a-z0-9_]{3,}')
def check(ok,msg):
    if not ok: raise ValueError(msg)
def table(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def dump(p,headers,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(headers)
        for row in rows:w.writerow([("'"+v if isinstance(v,str) and re.match(r'^\s*[=+@-]',v) else v) for v in row])
def source(tag):
    paths=[DATA/'cafe-a9209469eed06f.json'] if tag=='cafe' else list(DATA.glob(tag+'-*.json'))
    check(len(paths)==1,'원본 중복 또는 누락 '+tag)
    return json.loads(paths[0].read_text('utf-8'))
def xls(p):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',UserWarning)
        book=openpyxl.load_workbook(p,read_only=True,data_only=True)
    sheet=book.active;sheet.reset_dimensions()
    try:
        it=iter(sheet.values);head=next(it)
        check(head[10]=='리뷰글번호' and head[13]=='전시상태','엑셀 열 확인')
        for a in it:
            yield [0,str(a[0]),str(a[3]),html.unescape(str(a[5] or '')),str(a[8])[:17],str(a[10]),a[13],a[4] or '','']
    finally:book.close()
def norm(s):return ''.join(s.split())
def media(url,key):
    if not url:return ''
    if key==TEST:return PHOTO
    p=urlsplit(url)
    if p.scheme!='https' or p.netloc!='phinf.pstatic.net' or not p.path.startswith(('/checkout.phinf/','/image.nmv/')):return ''
    if re.search(r'[@\\<>\x00-\x1f]|01[016789][ -]?\d{3,4}[ -]?\d{4}(?!\d)',unquote(p.path.split('/')[-1])):return ''
    if not re.search(r'(?i)\.(?:jpe?g|png|gif|webp)$',p.path):return ''
    return p.path
def as_json(v):
    return json.dumps(v,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace('>',r'\u003e').replace('\u2028',r'\u2028').replace('\u2029',r'\u2029')
def stamp(s):return hashlib.sha256(s.encode()).hexdigest()[:12]
def build(download,updates,archive=False):
    cafe=dict(source('cafe'));oh=dict(source('ohouse'))
    check(len(cafe)==85 and len(oh)==97 and len(set(oh.values()))==len(oh),'상품 목록 확인')
    snapshot=DATA/'seller-base-20261215.json'
    saved=json.loads(snapshot.read_text('utf-8')) if snapshot.exists() and not archive else None
    live=saved['live'] if saved else {a['상품번호(스마트스토어)']:a['상품명'] for a in table(download/'Product_20261215_021832.csv') if a['판매상태']=='판매중'}
    check(len(live)==111,'판매 목록 확인')
    om={v:k for k,v in oh.items()}
    linked={}
    for a in table(HERE/'channel-map.csv'):
        m,id_,c=a['channel'],a['id'],a['cafe24']
        if not c:continue
        check((m,id_) not in linked and c in cafe and (live if m=='N' else oh).get(id_)==a['name'],'상품 검증 실패 '+id_)
        linked[m,id_]=c
    nrows={}
    for year,count in N_COUNTS.items():
        for i in range(0,count,500):
            group=source(f'naver-{year}-{i//500+1}')
            check([a[0] for a in group]==list(range(min(500,count-i))),'행 누락')
            for r in group:
                check(r[5] not in nrows and f'{year-1}.12.16'<=r[4][:10]<=f'{year}.12.15','네이버 중복/기간 오류')
                nrows[r[5]]=r
    for filename,count in [(XLS,814),(XL_OLD,1231)]:
        if saved:break
        items=list(xls(download/filename))
        check(len(items)==count,'원본 수량 불일치')
        for r in items:
            old=nrows[r[5]]
            check(old[1:3]==r[1:3] and old[4][:10]==r[4][:10] and norm(old[3])==norm(r[3]) and old[6]==r[6] and old[7].split('?')[0]==r[7].split('?')[0],'원본 불일치 '+r[5])
    orows=saved['ohouse'] if saved else {}
    for i,n in enumerate(O_COUNTS):
        if saved:break
        p=download/('리뷰 목록'+(f' ({i})' if i else '')+'.csv')
        chunk=table(p);check(len(chunk)==n,'오늘의집 건수 오류 '+p.name)
        for a in chunk:
            check(a['번호'] not in orows,'오늘의집 중복')
            orows[a['번호']]={k:a[k] for k in ('번호','제품명','선택옵션','내용','평균별점','작성일')}
    check(len(orows)==sum(O_COUNTS),'오늘의집 원본 확인')
    if archive and not snapshot.exists():
        snapshot.write_text(json.dumps(dict(live=live,ohouse=orows),ensure_ascii=False),encoding='utf-8')
    # Later seller exports override matching IDs. Never assume a partial export is a deletion.
    inbox=HERE/'data'/'updates'
    inbox.mkdir(parents=True,exist_ok=True)
    paths=sorted([p for p in inbox.iterdir() if p.suffix.lower() in ('.csv','.xlsx') and not p.name.startswith('~')],key=lambda p:(p.stat().st_mtime,p.name))
    for p in paths+list(updates):
        if p.suffix.lower()=='.xlsx':
            for r in xls(p):
                prev=nrows.get(r[5])
                if prev and norm(prev[3])==norm(r[3]):
                    r[3]=prev[3]
                nrows[r[5]]=r
        elif p.suffix.lower()=='.csv':
            for a in table(p):orows[a['번호']]=a
        else:raise ValueError('xlsx / csv 필요')
    automatic=DATA/'recurring.json'
    if automatic.exists():
        delta=json.loads(automatic.read_text('utf-8'))
        for key,r in delta['N'].items():
            check(key==r[5] and (key not in nrows or nrows[key][1]==r[1]),'네이버 상품 변경 검토')
            nrows[key]=r
        for key,r in delta['O'].items():
            check(key==r['번호'] and (key not in orows or orows[key]['제품명']==r['제품명']),'오늘의집 상품 변경 검토')
            orows[key]=r
    denied=set((HERE/'channel-hide.txt').read_text('utf-8').split()) if (HERE/'channel-hide.txt').exists() else set()
    grouped=defaultdict(list);audit=[];counts=Counter();missing=Counter()
    def add(m,id_,sku,dt,score,body,url,normal,option=''):
        check(id_.isdigit() and 1<=float(score)<=5 and float(score)*4%1==0,'후기번호/평점 확인')
        date=datetime.strptime(dt[:10],'%Y.%m.%d').date().isoformat()
        target=linked.get((m,sku),'')
        body=body.strip()
        reason='공개대상'
        if not normal or m+':'+id_ in denied:reason='비공개'
        elif sku not in (live if m=='N' else oh):reason='판매중 미확인'
        elif not target:reason='자사몰 대응 미확인'
        elif re.match(r'^\s*(?:추가\s*상품|추가\s*구매|행어상판|상판\s?[ML]|행거상판)',option):reason='추가상품'
        elif PII.search(body):reason='개인정보 검토'
        pic=media(url,id_) if reason=='공개대상' else ''
        audit.append((m,id_,sku,target,date,reason,'영상 표지' if pic.startswith('/image.nmv/') else '대표 사진' if pic else '미디어 미반영' if url else ''))
        counts[m,reason]+=1
        if reason=='공개대상':grouped[target].append([m,date,float(score),body,pic])
        elif reason=='자사몰 대응 미확인':missing[m,sku]+=1
    for _,sku,star,body,dt,id_,state,url,_ in nrows.values():
        add('N',id_,sku,dt,star,body,url,state=='정상')
    for a in orows.values():
        add('O',a['번호'],om.get(a['제품명'],''),a['작성일'],a['평균별점'],a['내용'],'',True,a['선택옵션'])
    for rows in grouped.values():rows.sort(key=lambda a:a[1],reverse=True)
    stats=[]
    for c,name in cafe.items():
        rows=grouped.get(c,[])
        stats.append([c,name.splitlines()[0],sum(r[0]=='N' for r in rows),sum(r[0]=='O' for r in rows),len(rows),sum(bool(r[4]) for r in rows),sum(not r[3] for r in rows)])
    dump(HERE/'상품별-후기-집계.csv',['카페24','상품','스마트스토어','오늘의집','합계','사진·영상표지','별점만'],stats)
    dump(HERE/'연결검토.csv',['판매처','판매처 상품번호','상품명','후기 수'],[(m,k,(live if m=='N' else oh)[k],v) for (m,k),v in missing.most_common()])
    dump(DATA/'review-ledger.csv',['채널','번호','상품','자사몰','작성일','처리','미디어'],audit)
    print(counts)
    print('products, reviews, images, ratings only',len(grouped),*[sum(r[i] for r in stats) for i in [4,5,6]])
    print('top',sorted([(r[4],r[0]) for r in stats],reverse=True)[:6])
    print('XL',[r[2:] for r in stats if r[0]=='P000000V'])
    return grouped

def package(grouped):
    template=(HERE/'market-widget.js').read_text('utf-8')
    files={};manifest={}
    for c,rows in grouped.items():
        payload='window.sfMarketRender('+as_json(c)+','+as_json(rows)+');\n'
        name='sf-'+stamp(payload)+'.js'
        files[name]=payload;manifest[c]=[name,len(rows)]
    app=template.replace('/*MANIFEST*/{}',as_json(manifest))
    main='sfr-'+stamp(app)+'.js';files[main]=app
    home=HERE/'data'/'releases'/main[:-3];home.mkdir(parents=True,exist_ok=True)
    check(len(files)<=100,'100개씩 분할 필요')
    for k,s in files.items():
        check(len(s.encode())<10000000,'파일 크기 초과')
        (home/k).write_bytes(s.encode())
    print(home,len(files),sum(len(s.encode()) for s in files.values()),main)
    return home
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--downloads',type=Path,default=Path.home()/'Downloads')
    parser.add_argument('--update',type=Path,nargs='*',default=[])
    parser.add_argument('--audit',action='store_true')
    parser.add_argument('--archive',action='store_true')
    opts=parser.parse_args()
    records=build(opts.downloads,opts.update,opts.archive)
    if not opts.audit:package(records)
