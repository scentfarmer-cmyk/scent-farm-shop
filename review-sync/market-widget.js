(function(){
  'use strict';
  const manifest=/*MANIFEST*/{};
  const mount=document.getElementById('sf-market-reviews');
  if(!mount||mount.dataset.loaded)return;
  const code=document.getElementById('sf-market-product')?.dataset.code;
  const entry=manifest[code];
  const board=document.querySelector('#prdReview > .board');
  const tabs=[...document.querySelectorAll('a[href="#prdReview"]')];
  const counts=tabs.map(a=>a.querySelector('span')?.textContent.replace(/\D/g,'')).filter(Boolean).map(Number);
  const native=Math.max(0,...counts);
  const write=board?.querySelector('a[href*="/write.html"]');
  const en=document.documentElement.lang.toLowerCase().startsWith('en')||new URLSearchParams(location.search).get('lang')==='en';
  const tr=(a,b)=>en?b:a,fmt=n=>n.toLocaleString('ko-KR');
  const names={N:tr('네이버 스마트스토어','Naver Smart Store'),O:tr('오늘의집','Ohouse')};
  const label=tr('리뷰','Reviews');
  mount.dataset.loaded='1';
  mount.setAttribute('aria-label',label);
  const style=document.createElement('style');
  style.textContent=`
#prdReview.sf-unified > .board > :is(h3,.nodata),#prdReview.sf-write > .board > .ec-base-button{display:none!important}
#prdReview.sf-empty > .board{display:none!important}
#prdReview.sf-unified > .board{padding-top:0;margin-top:0}
#prdReview.sf-unified > .board .ec-base-table{text-align:center}
#Detail_tab a.sf-review-tab{white-space:nowrap;column-gap:4px}
#Detail_tab a.sf-review-tab b{font:inherit;letter-spacing:inherit;color:inherit}
#sf-market-reviews{--red:#e74e39;--line:#e4e5e7;width:var(--sfP-width,100%);max-width:1280px;margin:36px auto 56px;box-sizing:border-box;font:400 14px/1.6 var(--sfP-font,Arial,sans-serif);text-align:left;color:#1c2024;white-space:normal;scroll-margin-top:134px}
#sf-market-reviews *{box-sizing:border-box;letter-spacing:-.02em}
#sf-market-reviews [hidden]{display:none!important}
#sf-market-reviews h3{font-size:22px;line-height:1.45;text-align:center;font-weight:700;color:#171a20;padding:0;margin:0 0 28px}
#sf-market-reviews :is(button,.rv-write){display:inline-flex;align-items:center;justify-content:center;border:1px solid #d3d6da;border-radius:6px;background:white;font:inherit;font-size:13px;color:#23272e;cursor:pointer;height:auto;min-width:0;padding:8px 17px;line-height:1.45;text-decoration:none}
#sf-market-reviews button:disabled{opacity:.4;cursor:default}
#sf-market-reviews :is(a,button):focus-visible{outline:2px solid #2d61c4;outline-offset:2px}
#sf-market-reviews .rv-summary{display:grid;grid-template-columns:1fr 1fr 1.55fr 1.25fr;align-items:center;text-align:center;border:1px solid #dcdfe2;border-radius:6px;padding:26px 0;margin-bottom:26px}
#sf-market-reviews .rv-summary>div{position:relative;min-width:0}
#sf-market-reviews .rv-summary>div+div:before{position:absolute;content:"";left:0;height:64px;border-left:1px solid #e0e1e3;top:50%;transform:translateY(-50%)}
#sf-market-reviews .rv-title{display:inline-block;font-size:13px;line-height:26px;border-radius:4px;background:#f4f5f6;padding:0 17px;margin-bottom:6px;font-weight:600}
#sf-market-reviews .rv-number{font-size:14px;line-height:1.35;color:#717881;font-variant-numeric:tabular-nums}
#sf-market-reviews .rv-number strong{color:#171a20;font-size:27px;font-weight:600;margin:0 4px;vertical-align:-2px}
#sf-market-reviews .rv-star{font-size:19px;color:var(--red)}
#sf-market-reviews .rv-bars{display:flex;gap:clamp(5px,1vw,16px);justify-content:center;align-items:end}
#sf-market-reviews .rv-bin{min-width:27px;line-height:1.35;font-size:12px}
#sf-market-reviews .rv-bin small{display:block;font-size:11px;color:#737b85;margin-top:2px}
#sf-market-reviews .rv-track{display:flex;align-items:flex-end;height:54px;width:10px;background:#eee;border-radius:2px;overflow:hidden;margin:0 auto 6px}
#sf-market-reviews .rv-track i{display:block;width:100%;background:var(--red)}
#sf-market-reviews .rv-prompt{font-size:13px;font-weight:600;margin-bottom:10px}
#sf-market-reviews .rv-write:hover{border-color:#393e43}
#sf-market-reviews .rv-gallery{border-bottom:2px solid #222;padding-bottom:14px;margin:0 0 20px}
#sf-market-reviews .rv-gallery strong{font-size:15px}
#sf-market-reviews .rv-gallery small{color:#727985;font-size:12px;margin-left:8px}
#sf-market-reviews .rv-film{display:flex;gap:10px;overflow-x:auto;padding:10px 0 4px;scroll-snap-type:x proximity;scrollbar-width:thin}
#sf-market-reviews .rv-pic{padding:0;border:0;display:block;border-radius:5px;overflow:hidden;flex:none;scroll-snap-align:start;background:#f3f3f3}
#sf-market-reviews .rv-pic img{display:block;object-fit:cover;width:72px;height:72px;max-width:none}
#sf-market-reviews .rv-film img{width:clamp(82px,8vw,106px);height:clamp(82px,8vw,106px)}
#sf-market-reviews .rv-tools{display:flex;align-items:center;gap:14px;background:#f8f8f8;padding:10px 16px;border-radius:5px;margin:0 0 18px}
#sf-market-reviews .rv-tools button{border:0;background:transparent;padding:6px 4px;color:#656c75;gap:6px}
#sf-market-reviews .rv-tools button[aria-pressed=true]{font-weight:700;color:#14181d}
#sf-market-reviews .rv-tools small{margin-left:auto;color:#686f78;font-size:12px}
#sf-market-reviews .rv-list{scroll-margin-top:145px}
#sf-market-reviews article{display:grid;grid-template-columns:minmax(0,1fr) 148px;padding:21px 0;border-top:1px solid var(--line);gap:15px}
#sf-market-reviews article time{display:block;border-left:1px solid #eee;color:#727984;padding-left:24px;font-size:12px}
#sf-market-reviews .rv-rating{display:flex;align-items:center;gap:8px;font-weight:bold;line-height:1.3;margin-bottom:12px}
#sf-market-reviews .rv-stars{display:inline-block;position:relative;font:16px/1 Arial,sans-serif;letter-spacing:1px;color:#e0e1e2}
#sf-market-reviews .rv-stars:after{content:"★★★★★";position:absolute;inset:0;width:var(--fill);overflow:hidden;color:#f2b500;white-space:nowrap}
#sf-market-reviews .rv-body{margin:0;white-space:pre-wrap;overflow-wrap:anywhere;font-size:14px;line-height:1.75;color:#272c31}
#sf-market-reviews .rv-pic+.rv-body{margin-top:11px}
#sf-market-reviews .rv-source{font-size:12px;color:#747b85;white-space:normal}
#sf-market-reviews .rv-pager{display:flex;gap:16px;justify-content:center;align-items:center;border-top:1px solid var(--line);padding:20px 0;font-size:13px}
#sf-market-reviews .rv-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding-bottom:18px}
#sf-market-reviews .rv-grid img{width:100%;height:auto;aspect-ratio:1}
#sf-market-reviews .rv-empty{text-align:center;color:#68707a;padding:24px 0}
#sf-market-reviews dialog{margin:auto;max-width:min(660px,94vw);max-height:90vh;background:white;border:0;padding:16px;border-radius:10px;text-align:right;color:#171a20;overflow:auto}
#sf-market-reviews dialog img{width:100%;object-fit:contain;max-height:55vh;display:block;margin:12px auto}
#sf-market-reviews dialog .rv-body{text-align:left}
@media(min-width:761px){#sf-market-reviews .rv-readonly{grid-template-columns:1fr 1fr 1.5fr}}
@media(max-width:760px){
 #Detail_tab a.sf-review-tab{flex-direction:column;line-height:1.3!important}
 #Detail_tab a.sf-review-tab b{font-size:11px}
 #sf-market-reviews{width:100%;padding:0 14px;margin:20px auto 28px;scroll-margin-top:100px}
 #sf-market-reviews h3{margin-bottom:16px;font-size:19px}
 #sf-market-reviews .rv-summary{grid-template-columns:1fr 1fr;gap:17px 0;padding:18px 0;margin-bottom:20px}
 #sf-market-reviews .rv-summary>div:nth-child(3):before{display:none}
 #sf-market-reviews .rv-bars{gap:2px}
 #sf-market-reviews .rv-bin{font-size:11px;min-width:23px}
 #sf-market-reviews .rv-bin small{font-size:10px}
 #sf-market-reviews .rv-track{height:40px;width:8px}
 #sf-market-reviews .rv-prompt{font-size:12px}
 #sf-market-reviews .rv-number strong{font-size:23px}
 #sf-market-reviews .rv-film{gap:7px}
 #sf-market-reviews .rv-tools{margin-bottom:12px;padding:6px 10px}
 #sf-market-reviews article{display:block;position:relative;padding:16px 0}
 #sf-market-reviews article time{position:absolute;top:16px;right:0;border:0;padding:0;font-size:11px}
 #sf-market-reviews .rv-grid{grid-template-columns:repeat(3,1fr);gap:6px}
}
`;
  document.head.append(style);
  function el(parent,tag,cls,text){
    const node=document.createElement(tag);
    if(cls)node.className=cls;
    if(text!==undefined)node.textContent=text;
    parent.append(node);return node;
  }
  function button(parent,text,fn,cls){
    const b=el(parent,'button',cls,text);b.type='button';b.addEventListener('click',fn);return b;
  }
  function setTotal(n){
    for(const a of tabs){
      a.classList.add('sf-review-tab');
      a.textContent=label+' ';
      el(a,'b','',fmt(n)+tr('개',''));
      a.setAttribute('aria-label',label+' '+fmt(n)+tr('개',''));
    }
  }
  function renderReviews(rows){
    const total=rows.length+native;
    setTotal(total);
    const host=mount.closest('#prdReview');
    const nativeRatings=[...(board?.querySelectorAll('tbody img[alt$="점"]')||[])].map(i=>Number(i.alt.replace('점',''))).filter(n=>n>=1&&n<=5);
    const ratings=rows.map(r=>r[2]);
    if(nativeRatings.length===native)ratings.push(...nativeRatings);
    const photos=rows.filter(row=>row[4]);
    el(mount,'h3','',label);
    const summary=el(mount,'div','rv-summary');
    const qty=el(summary,'div');
    el(qty,'div','rv-title',tr('리뷰 개수','Reviews'));
    const count=el(qty,'div','rv-number',tr('전체 ','Total '));
    el(count,'strong','',fmt(total));count.append(tr('개',''));
    const avg=el(summary,'div');
    el(avg,'div','rv-title',tr('구매 만족도','Average rating'));
    const number=el(avg,'div','rv-number');
    el(number,'span','rv-star','★');
    el(number,'strong','',ratings.length?(ratings.reduce((a,b)=>a+b,0)/ratings.length).toFixed(1):'–');
    number.append(' / 5');
    if(ratings.length!==total)el(avg,'small','',tr('평점 확인 ','Ratings ')+fmt(ratings.length)+tr('개 기준',''));
    const bars=el(summary,'div','rv-bars');
    const bins=[0,0,0,0,0,0];
    for(const r of ratings)bins[Math.round(r)]++;
    for(let v=5;v>=1;v--){
      const pct=ratings.length?bins[v]*100/ratings.length:0;
      const bin=el(bars,'div','rv-bin');
      const track=el(bin,'div','rv-track');
      el(track,'i').style.height=bins[v]?Math.max(pct,2)+'%':'0';
      bin.append(v+tr('점','★'));
      el(bin,'small','',bins[v]?(pct<1?'<1':Math.round(pct))+'%':'–');
      bin.title=fmt(bins[v])+tr('개',' reviews');
    }
    if(write){
      const action=el(summary,'div');
      el(action,'div','rv-prompt',tr('구매 리뷰를 남겨주세요.','Share your experience'));
      const a=el(action,'a','rv-write',tr('리뷰 작성하기','Write a review'));a.href=write.href;
    }else summary.classList.add('rv-readonly');
    function caption(parent,[m,date,rating,body]){
      const p=el(parent,'p','rv-body',body||tr('별점만 남긴 리뷰입니다.','Rating only'));
      el(p,'span','rv-source',en?' ('+date+' · Posted on '+names[m]+')':' ('+date+' '+names[m]+'에서 등록한 구매평)');
    }
    function stars(parent,rating){
      const box=el(parent,'div','rv-rating');
      const star=el(box,'span','rv-stars','★★★★★');star.style.setProperty('--fill',rating*20+'%');star.setAttribute('aria-hidden','true');
      el(box,'span','',Number.isInteger(rating)?rating.toFixed(1):String(rating));
    }
    const modal=el(mount,'dialog');modal.setAttribute('aria-label',tr('포토리뷰','Photo review'));
    button(modal,tr('닫기','Close'),()=>modal.close());
    const zoom=el(modal,'div');
    modal.addEventListener('click',e=>{if(e.target===modal)modal.close()});
    function picture(parent,row){
      const pic=row[4],local=pic.startsWith('/web/upload/sf-review-');
      const src=local?pic:'https://phinf.pstatic.net'+pic;
      const desc=pic.startsWith('/image.nmv/')?tr('영상 대표 이미지','Video cover'):tr('리뷰 사진','Review photo');
      const tile=button(parent,'',()=>{
        zoom.replaceChildren();
        const img=el(zoom,'img');img.alt=desc;img.referrerPolicy='no-referrer';img.src=src;
        stars(zoom,row[2]);caption(zoom,row);modal.showModal();modal.scrollTop=0;
      },'rv-pic');
      tile.setAttribute('aria-label',row[1]+' '+desc+tr(' 확대',' zoom'));
      const img=el(tile,'img');img.alt=desc;img.referrerPolicy='no-referrer';img.loading='lazy';
      img.addEventListener('error',()=>{if(!local&&!img.dataset.fallback){img.dataset.fallback='1';img.src=src}else tile.remove()});
      img.src=local?src:src+'?type=f200';
    }
    if(photos.length){
      const gallery=el(mount,'div','rv-gallery');
      el(gallery,'strong','',tr('포토리뷰 모아보기','Photo reviews'));
      el(gallery,'small','',tr('최근 ','Latest ')+Math.min(20,photos.length)+tr('개',''));
      const film=el(gallery,'div','rv-film');
      photos.slice(0,20).forEach(r=>picture(film,r));
    }
    const tools=el(mount,'div','rv-tools');
    const list=el(mount,'div','rv-list');
    const pager=el(mount,'div','rv-pager');
    let grid=false,page=0;
    const imageBtn=button(tools,tr('▦ 이미지','▦ Images'),()=>view(true));
    const listBtn=button(tools,tr('☰ 리스트','☰ List'),()=>view(false));
    imageBtn.hidden=!photos.length;tools.hidden=!rows.length;
    if(rows.length)el(tools,'small','',tr('최신순','Newest first'));
    const prev=button(pager,tr('이전','Previous'),()=>flip(-1));
    const info=el(pager,'span');info.setAttribute('aria-live','polite');
    const next=button(pager,tr('다음','Next'),()=>flip(1));
    function flip(dir){page+=dir;draw();list.scrollIntoView({block:'start'})}
    function view(showPhotos){grid=showPhotos;page=0;draw()}
    function draw(){
      const data=grid?photos:rows,size=grid?15:10;
      imageBtn.setAttribute('aria-pressed',String(grid));listBtn.setAttribute('aria-pressed',String(!grid));
      list.classList.toggle('rv-grid',grid);list.replaceChildren();
      for(const row of data.slice(page*size,(page+1)*size)){
        if(grid){picture(list,row);continue}
        const card=el(list,'article'),main=el(card,'div');
        stars(main,row[2]);
        if(row[4])picture(main,row);
        caption(main,row);
        el(card,'time','',tr('작성 ','')+row[1].replaceAll('-','.')).dateTime=row[1];
      }
      const pages=Math.ceil(data.length/size);
      info.textContent=fmt(page+1)+' / '+fmt(pages);
      prev.disabled=!page;next.disabled=page+1>=pages;pager.hidden=pages<=1;
    }
    view(false);
    const empty=board?.querySelector('.nodata')&&!board.querySelector('tbody tr,.noAccess,.minor');
    if(!total&&empty)el(list,'div','rv-empty',tr('아직 등록된 리뷰가 없습니다.','No reviews yet.'));
    if(board&&host){
      host.classList.add('sf-unified');
      if(write)host.classList.add('sf-write');
      if(!native&&empty&&write)host.classList.add('sf-empty');
      else if(native&&board.querySelector('tbody tr')){
        board.querySelector('h3')?.setAttribute('hidden','');
        if(write)board.querySelector('.ec-base-button')?.setAttribute('hidden','');
        mount.insertBefore(board,tools);
      }
    }
    mount.hidden=false;
  }
  if(!entry){renderReviews([]);return}
  setTotal(native+entry[1]);
  window.sfMarketRender=function(id,rows){
    if(id!==code||rows.length!==entry[1]||mount.childElementCount)return;
    renderReviews(rows);
  };
  const data=document.createElement('script');
  data.src='/web/upload/'+entry[0];data.charset='utf-8';data.async=true;
  data.onerror=()=>{
    setTotal(native+entry[1]);
    el(mount,'p','rv-empty',tr('리뷰를 불러오지 못했습니다. 새로고침해 주세요.','Reviews unavailable. Please reload.'));
    mount.hidden=false;
  };
  document.head.append(data);
})();
