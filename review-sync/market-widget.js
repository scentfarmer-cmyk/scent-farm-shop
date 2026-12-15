(function(){
  'use strict';
  const manifest=/*MANIFEST*/{};
  const mount=document.getElementById('sf-market-reviews');
  const code=document.getElementById('sf-market-product')?.dataset.code;
  const entry=manifest[code];
  if(!entry||!mount||mount.dataset.loaded)return;
  mount.dataset.loaded='1';
  const en=(document.documentElement.lang||'').toLowerCase().startsWith('en');
  const tr=(a,b)=>en?b:a;
  const style=document.createElement('style');
  style.textContent='#sf-market-reviews{max-width:1080px;margin:36px auto 54px;padding:0 20px;text-align:left;color:#23342a;font-size:14px;line-height:1.6;box-sizing:border-box;white-space:normal;scroll-margin-top:125px}#sf-market-reviews *{box-sizing:border-box;letter-spacing:normal}#sf-market-reviews h3{font-size:21px;line-height:1.4;color:#1f3027;margin:0 0 8px;text-align:left;padding:0;font-weight:600}#sf-market-reviews .sf-note{color:#646f68;font-size:13px;line-height:1.65;margin:6px 0 16px}#sf-market-reviews .sf-score{font-size:23px;font-weight:600;margin-right:10px}#sf-market-reviews .sf-filter{display:flex;flex-wrap:wrap;gap:7px;margin:16px 0}#sf-market-reviews button{display:inline-block;cursor:pointer;font:inherit;line-height:1.35;font-size:13px;color:#253c31;border-radius:20px;border:1px solid #cad2cc;background:white;padding:9px 14px;height:auto;min-width:0}#sf-market-reviews button[aria-pressed=true]{background:#274535;border-color:#274535;color:white}#sf-market-reviews button:disabled{opacity:.42;cursor:default}#sf-market-reviews button:focus-visible{outline:2px solid #43805c;outline-offset:2px}#sf-market-reviews article{display:flex;gap:16px;align-items:flex-start;padding:21px 0;border-top:1px solid #e1e6e2}#sf-market-reviews .sf-main{flex:1;min-width:0}#sf-market-reviews .sf-meta{display:flex;gap:6px 14px;align-items:center;flex-wrap:wrap;color:#606e66;font-size:12px}#sf-market-reviews .sf-badge{color:#27563e;font-weight:600}#sf-market-reviews .sf-body{margin:9px 0 0;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.7;color:#27312c;font-size:14px}#sf-market-reviews .sf-pic{padding:0;border:0;border-radius:9px;overflow:hidden;flex:0 0 auto}#sf-market-reviews .sf-pic img{display:block;width:88px;height:88px;object-fit:cover}#sf-market-reviews .sf-pager{display:flex;gap:14px;align-items:center;justify-content:center;margin-top:12px}#sf-market-reviews dialog{margin:auto;padding:14px;max-width:92vw;max-height:92vh;border:0;border-radius:12px;background:white;text-align:right}#sf-market-reviews dialog::backdrop{background:#142219ab}#sf-market-reviews dialog img{display:block;max-width:82vw;max-height:72vh;object-fit:contain;margin-top:10px}#sf-market-reviews [hidden]{display:none!important}@media(max-width:550px){#sf-market-reviews{padding:0 12px}#sf-market-reviews .sf-pic img{width:68px;height:68px}#sf-market-reviews article{gap:9px}#sf-market-reviews button{font-size:12px;padding:8px 11px}#sf-market-reviews .sf-meta{gap:4px 9px}}';
  document.head.append(style);
  function el(p,tag,cls,txt){
    const e=document.createElement(tag);if(cls)e.className=cls;
    if(txt!==undefined)e.textContent=txt;p.append(e);return e;
  }
  function button(p,txt,fn,cls){
    const b=el(p,'button',cls,txt);b.type='button';b.addEventListener('click',fn);return b;
  }
  const fmt=n=>n.toLocaleString('ko-KR');
  const names={N:tr('네이버 스마트스토어','Naver Smart Store'),O:tr('오늘의집','Ohouse')};
  window.sfMarketRender=function(id,rows){
    if(id!==code||rows.length!==entry[1]||mount.childElementCount)return;
    const title=el(mount,'h3','',tr('판매처 후기','Marketplace reviews')+' '+fmt(rows.length));
    const score=rows.reduce((s,r)=>s+r[2],0)/rows.length;
    el(mount,'span','sf-score','★ '+score.toFixed(2)+' / 5');
    el(mount,'p','sf-note',tr('다른 판매처에 작성된 후기를 모았습니다. 자사몰 후기와 별도로 집계하며, 사진과 영상은 일부만 표시됩니다.','Reviews from other stores, counted separately. Some media is unavailable.'));
    const filters=el(mount,'div','sf-filter'),list=el(mount,'div'),pager=el(mount,'div','sf-pager');
    const modal=el(mount,'dialog');modal.setAttribute('aria-label',tr('후기 이미지','Review image'));
    button(modal,tr('닫기','Close'),()=>modal.close());
    const zoom=el(modal,'img');zoom.referrerPolicy='no-referrer';
    modal.addEventListener('click',e=>{if(e.target===modal)modal.close()});
    const size=5, tabs=[];let active=rows,page=0;
    const prev=button(pager,tr('이전','Previous'),()=>flip(-1));
    const label=el(pager,'span');label.setAttribute('aria-live','polite');
    const next=button(pager,tr('다음','Next'),()=>flip(1));
    function flip(dir){page+=dir;render();mount.scrollIntoView({block:'start'})}
    function render(){
      list.replaceChildren();
      for(const [m,date,rating,body,pic] of active.slice(page*size,page*size+size)){
        const card=el(list,'article'),main=el(card,'div','sf-main'),meta=el(main,'div','sf-meta');
        el(meta,'span','sf-badge','★ '+rating);
        el(meta,'span','',names[m]);el(meta,'time','',date.replaceAll('-','.'));
        el(main,'p','sf-body',body||tr('별점만 남긴 후기입니다.','Rating only'));
        if(!pic)continue;
        const local=pic.startsWith('/web/upload/sf-review-');
        const src=local?pic:'https://phinf.pstatic.net'+pic;
        const desc=pic.startsWith('/image.nmv/')?tr('영상 대표 이미지','Video cover'):tr('후기 사진','Review photo');
        const holder=button(card,'',()=>{zoom.alt=desc;zoom.src=src;modal.showModal()},'sf-pic');
        holder.setAttribute('aria-label',desc+' '+tr('확대','Expand'));
        const img=el(holder,'img');img.alt=desc;img.referrerPolicy='no-referrer';img.loading='lazy';
        img.addEventListener('error',()=>{if(!local&&!img.dataset.fallback){img.dataset.fallback='1';img.src=src}else holder.remove()});
        img.src=local?src:src+'?type=f80';
      }
      const total=Math.ceil(active.length/size);
      label.textContent=fmt(page+1)+' / '+fmt(total);prev.disabled=page===0;next.disabled=page+1>=total;pager.hidden=total<=1;
    }
    function filter(name,data){
      if(!data.length)return;
      const b=button(filters,name+' '+fmt(data.length),()=>{tabs.forEach(x=>x.setAttribute('aria-pressed',String(x===b)));page=0;active=data;render()});
      b.setAttribute('aria-pressed',String(!tabs.length));tabs.push(b);
    }
    filter(tr('전체','All'),rows);
    for(const m of ['N','O'])filter(names[m],rows.filter(r=>r[0]===m));
    filter(tr('사진·영상 표지','Images'),rows.filter(r=>r[4]));
    render();mount.hidden=false;
    document.querySelectorAll('.detail_tab a[href="#prdReview"]').forEach(a=>{
      if(a.querySelector('.sf-ext-count'))return;
      el(a,'small','sf-ext-count',' · '+tr('판매처 ','External ')+fmt(rows.length));
    });
  };
  const data=document.createElement('script');data.src='/web/upload/'+entry[0];data.charset='utf-8';data.async=true;document.head.append(data);
})();
