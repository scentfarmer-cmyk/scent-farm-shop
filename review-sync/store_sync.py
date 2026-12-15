"""Incremental seller review intake and Cafe24 release preparation, on loopback only."""
import json, re, html, secrets, shutil, argparse
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs
from datetime import datetime
from channel_sync import HERE, DATA, N_COUNTS, source, norm, build, package, check, as_json, stamp
from pathlib import Path

START='<!-- SCENTFARM_CARDS_BEGIN -->'
END='<!-- SCENTFARM_CARDS_END -->'
ORIGIN='http://127.0.0.1:48675'
LAST=DATA/'storefront-state.json'
FEED=DATA/'recurring.json'
ROOT=HERE/'data'/'releases'
PENDING=HERE/'data'/'publish'
INIT='sfr-651ae2b531e9'
def atomic(p,s):
    tmp=p.with_suffix('.temp')
    tmp.write_bytes(s.encode('utf-8'))
    tmp.replace(p)
def get(p,default):
    return json.loads(p.read_text('utf-8')) if p.exists() else default
def sku_number(code):
    check(re.fullmatch('P00000[0A-Z][A-Z]',code),'코드 확인')
    return (0 if code[-2]=='0' else (ord(code[-2])-65)*26)+ord(code[-1])-65
def bundle(rows,slug):
    check(re.fullmatch('sfr-[0-9a-f]{12}',slug),'버전 확인')
    totals={str(sku_number(k)):len(v) for k,v in rows.items()}
    script=(HERE/'product-cards.js').read_text('utf-8').replace('/*REVIEW_TOTALS*/{}',as_json(totals))
    css=(HERE/'product-cards.css').read_text('utf-8')
    return f'{START}\n<style>\n{css}</style>\n<script>\n{script}</script>\n<script charset="utf-8" defer src="/web/upload/{slug}.js"></script>\n{END}'
def merge(layout,block):
    check(layout.count('</head>')==1 and layout.count('<!--@contents-->')==1,'공통 레이아웃 확인')
    check(layout.count(START)==layout.count(END)<=1,'표시 구간 중복')
    if START in layout:
        left,rest=layout.split(START)
        return left+block+rest.split(END)[1]
    return layout.replace('</head>',block+'\n</head>')
def clean_batch(batch):
    check(set(batch)=={'N','O','N_total','O_total'},'두 채널 수집 형식 확인')
    result={'N':{},'O':{}}
    for m in result:
        check(len(batch[m])==batch[m+'_total']<=5000,'조회 건수 확인')
        for row in batch[m]:
            check(isinstance(row,list) and len(row)==(9 if m=='N' else 6),'열 확인')
            if m=='N':
                _,sku,rating,body,dt,key,state,url,_=row
                check(sku.isdecimal() and state in ('정상','블라인드'),'네이버 상품·전시 상태 확인')
                val=[0,sku,rating,body,dt,key,state,url,'']
            else:
                key,sku,opt,body,rating,dt=row
                dt=dt.replace('-','.')
                check(sku and '\n' not in sku and len(sku)<350,'오늘의집 제품명 확인')
                val=dict(번호=key,제품명=sku,선택옵션=opt,내용=body,평균별점=rating,작성일=dt)
            check(key.isdecimal() and key not in result[m] and len(body)<30000 and 1<=float(rating)<=5 and float(rating)*4%1==0,'번호 중복 또는 형식 확인')
            datetime.strptime(dt[:10],'%Y.%m.%d')
            result[m][key]=val
    return result
def ingest(batch):
    incoming=clean_batch(batch)
    old=get(FEED,{'N':{},'O':{}})
    nbase={r[5]:r for y,n in N_COUNTS.items() for i in range(0,n,500) for r in source(f'naver-{y}-{i//500+1}')}
    obase=get(DATA/'seller-base-20261215.json',{})['ohouse']
    report=[]
    for m,src in [('N',nbase),('O',obase)]:
        added=hidden=held=0
        for k,r in incoming[m].items():
            prev=old[m].get(k,src.get(k))
            if prev is None:
                old[m][k]=r;added+=1
            elif m=='N' and r[6]=='블라인드' and prev[6]!='블라인드':
                old[m][k]=r;hidden+=1
            elif m=='N':
                if (prev[1],float(prev[2]),norm(prev[3]),prev[4][:10])!=(r[1],float(r[2]),norm(r[3]),r[4][:10]):held+=1
            elif (prev['제품명'],float(prev['평균별점']),norm(prev['내용']))!=(r['제품명'],float(r['평균별점']),norm(r['내용'])):held+=1
        report.append(f'{m} 조회 {len(incoming[m])} 신규 {added} 비공개 {hidden} 수정검토 {held}')
    atomic(FEED,as_json(old))
    return ' / '.join(report)
def prepare():
    old=get(LAST,{'slug':INIT})
    check(re.fullmatch('sfr-[a-f0-9]{12}',old['slug']),'배포 기준 확인')
    data=build(Path.home()/'Downloads',[])
    home=package(data)
    before=ROOT/old['slug']
    check(before.is_dir(),'이전 버전 필요')
    changed=[f for f in home.glob('*.js') if not (before/f.name).exists()]
    stage=PENDING/(old['slug']+'_'+home.name)
    stage.mkdir(exist_ok=True,parents=True)
    for f in changed:shutil.copyfile(f,stage/f.name)
    check({p.name for p in stage.iterdir()}=={f.name for f in changed},'배포 폴더 확인')
    block=bundle(data,home.name)
    result=dict(slug=home.name,block=stamp(block),count=sum(map(len,data.values())))
    atomic(DATA/'proposed-block.txt',block)
    atomic(DATA/'pending.json',as_json(result))
    different=result!=old
    return block, f'{home.name} | 공개 {result["count"]} | 변경 파일 {len(changed)} | '+('적용 필요' if different else '변경 없음')+(' | '+str(stage) if changed else '')
def accept(layout):
    block=(DATA/'proposed-block.txt').read_text('utf-8')
    pending=get(DATA/'pending.json',{})
    check(pending['block']==stamp(block) and layout.count(block)==1 and merge(layout,block)==layout,'저장된 운영본 확인 필요')
    atomic(DATA/'layout.current.html',layout)
    atomic(LAST,as_json(pending))
    return '운영본 기록 완료 '+pending['slug']
class Console(BaseHTTPRequestHandler):
    def show(self,message='',rendered=''):
        content=f"""<!DOCTYPE html><meta charset=utf-8><title>센트팜 갱신</title>
<h2>센트팜 판매처 갱신</h2><p>{html.escape(message)}</p>
<form method=post><input type=hidden name=nonce value="{self.server.nonce}">
<textarea aria-label="입력" name=value cols=90 rows=7></textarea><br>
<button name=job value=read>두 판매처 수집</button>
<button name=job value=layout>레이아웃 준비</button>
<button name=job value=ok>검증한 운영본 기록</button></form>
<textarea aria-label="결과" readonly cols=90 rows=12>{html.escape(rendered)}</textarea>""".encode()
        self.send_response(200)
        for k,v in [('Content-Type','text/html; charset=utf-8'),('Content-Length',str(len(content))),('Cache-Control','no-store'),('Content-Security-Policy',"default-src 'none'; frame-ancestors 'none'; form-action 'self'")]:self.send_header(k,v)
        self.end_headers();self.wfile.write(content)
    def do_GET(self):
        if self.path!='/' or self.headers.get('Host')!=ORIGIN[7:]:return self.send_error(404)
        self.show()
    def do_POST(self):
        if self.path!='/' or self.headers.get('Host')!=ORIGIN[7:] or self.headers.get('Origin')!=ORIGIN:return self.send_error(403)
        length=int(self.headers.get('Content-Length','0'))
        if length>12000000 or not length:return self.send_error(400)
        try:
            p=parse_qs(self.rfile.read(length).decode())
            if p['nonce']!=[self.server.nonce]:return self.send_error(403)
            val=p['value'][0].replace('\r\n','\n')
            job=p['job'][0]
            if job=='read':
                msg=ingest(json.loads(val));_,status=prepare();self.show(msg+' | '+status)
            elif job=='layout':
                code,status=prepare()
                live=merge(val,code)
                atomic(DATA/('layout-backup-'+stamp(val)+'.html'),val)
                self.show('레이아웃 준비 완료 | '+status,live)
            elif job=='ok':self.show(accept(val))
            else:self.send_error(400)
        except Exception as e:self.show('검증 실패 '+type(e).__name__+(' '+str(e)[:85] if type(e)==ValueError else ''))
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--prepare',action='store_true')
    if cli.parse_args().prepare:print(prepare()[1])
    else:
        server=HTTPServer(('127.0.0.1',48675),Console)
        server.nonce=secrets.token_hex(24)
        server.serve_forever()
