/* Product amounts stay in Cafe24. The count table is generated from the detail release. */
(function(){
'use strict';
const totals=/*REVIEW_TOTALS*/{};
const en=document.documentElement.lang.toLowerCase().startsWith('en')||new URLSearchParams(location.search).get('lang')==='en';
const fmt=n=>n.toLocaleString('ko-KR'), money=n=>en?'₩'+fmt(n):fmt(n)+'원', tr=(a,b)=>en?b:a;
function make(parent,tag,cls,text){
 const e=document.createElement(tag);e.className=cls;if(text!=null)e.textContent=text;parent.append(e);return e;
}
function paint(card){
 const id=card.id.slice('anchorBoxId_'.length);
 if(!/^\d+$/.test(id))return;
 const home=card.classList.contains('sf-card'), ranked=card.classList.contains('sf-ranked-card');
 const wrap=home?card:card.querySelector(ranked?'.sf-ranked-description':'.description');
 if(!wrap)return;
 const name=wrap.querySelector(home?'.sf-card__name':ranked?'.sf-ranked-name':'.name a');
 if(!name||!name.href||name.origin!==location.origin)return;
 const v={},marks=[];
 for(const li of wrap.querySelectorAll(home?'.sf-card__spec li':ranked?'.sf-ranked-spec li':'.spec li')){
  const key=(li.querySelector('strong')?.textContent||'').replace(/[\s:]/g,'');
  const kind=/^(소비자가|정상가|정가|RetailPrice|ListPrice)$/i.test(key)?'orig':
   /^(판매가|Price|SellingPrice)$/i.test(key)?'base':
   /^(할인판매가|최적할인가|할인가|DiscountedPrice|SalePrice)$/i.test(key)?'sale':
   /^(사용후기|상품후기|리뷰수|상품사용후기|Reviews)$/i.test(key)?'native':'';
  if(!kind)continue;
  const amount=li.textContent.replace(/[\d.]+\s*%/g,'').match(/\d[\d,]*/);
  if(!amount)continue;
  const n=Number(amount[0].replace(/,/g,''));
  if(!Number.isSafeInteger(n))continue;
  v[kind]=kind==='sale'&&v.sale?Math.min(v.sale,n):n;
  marks.push(li);
 }
 const sale=v.sale||v.base;
 if(!(sale>0))return;
 const orig=v.orig>sale?v.orig:v.base>sale?v.base:0;
 const count=(totals[id]||0)+(v.native||0);
 const signature=[orig,sale,count,name.href].join('|');
 const old=wrap.querySelector(':scope > .sfc-offer');
 if(old?.dataset.signature===signature)return;
 const box=document.createElement('div');box.className='sfc-offer';box.dataset.signature=signature;
 if(orig){
  const top=make(box,'div','sfc-normal');
  make(top,'span','',tr('정상가','Regular'));make(top,'del','',money(orig));
 }
 const row=make(box,'div','sfc-deal');
 make(row,'span','sfc-label',orig?tr('할인가','Sale'):tr('정상가','Regular'));
 if(orig){
  const pct=Math.floor((orig-sale)*100/orig);
  if(pct>0)make(row,'b','sfc-rate',pct+'%');
 }
 make(row,'strong','sfc-final',money(sale));
 const link=make(box,'a','sfc-reviews');link.href=name.href.split('#')[0]+'#prdReview';
 make(link,'span','sfc-icon').setAttribute('aria-hidden','true');
 make(link,'span','',tr('리뷰 ','Reviews ')+fmt(count)+tr('개',''));
 link.setAttribute('aria-label',name.textContent.trim()+' '+link.textContent);
 if(old)old.replaceWith(box);else (home||ranked?name:wrap.querySelector('.name')).after(box);
 marks.forEach(li=>{
  li.classList.add('sfc-source');
  if(ranked)li.style.setProperty('display','none','important');
 });
 card.classList.add('sfc-ready');
}
function install(){
 const sel='li[id^="anchorBoxId_"]',queue=new Set();let frame;
 document.querySelectorAll(sel).forEach(paint);
 new MutationObserver(changes=>{
  for(const m of changes){
   if(m.target.closest?.('.sfc-offer'))continue;
   const c=m.target.closest?.(sel);if(c)queue.add(c);
   for(const n of m.addedNodes)if(n.nodeType===1){
    if(n.matches(sel))queue.add(n);else n.querySelectorAll(sel).forEach(item=>queue.add(item));
   }
  }
  if(!queue.size||frame)return;
  frame=requestAnimationFrame(()=>{frame=0;const batch=[...queue];queue.clear();batch.forEach(c=>{if(c.isConnected)paint(c)})});
 }).observe(document.body,{childList:true,subtree:true});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install,{once:true});else install();
})();
