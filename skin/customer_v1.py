"""Scent Farm customer screens for Cafe24 /layout/basic/layout.html.

Usage: python customer_v1.py original.html proposed.html
Use the unmodified pre-SF_CARE_V1 layout. Never commit templates or customer data.
Review changes before applying. No files are overwritten or deployed by this script.
Q&A uses board 6. Set listing enabled, member writing, staff replies and name
masking in Cafe24. Board access is managed separately from the design.
"""
import re, hashlib
from pathlib import Path
root=Path(__file__).resolve().parent
def digest(source):
    return hashlib.sha256(source.encode('utf8')).hexdigest()[:12]
def change(original):
    css=r"""/* Scent Farm customer pages */
body[data-care] {
 --c-ink:#212427;--c-sub:#62676e;--c-line:#e1e4e7;--c-paper:#f7f8fa;--c-wine:#ab1c2b;
 --c-width:1200px;--c-space:64px;--c-size:min(var(--c-width),calc(100% - var(--c-space)));
}
body[data-care=policy],body[data-care=guide],body[data-care=about]{--c-width:940px}
body[data-care=member]{--c-width:840px}
body[data-care=search]{--c-width:1280px}
body[data-care] :is(.sf-care,.sf-hub) {width:var(--c-size);max-width:var(--c-width);min-width:0;margin:0 auto;padding:0;color:var(--c-ink);font:inherit;font-size:14px;letter-spacing:-.024em;line-height:1.65;overflow-wrap:anywhere}
body[data-care] :is(.sf-care,.sf-hub,.sf-care *,.sf-hub *){box-sizing:border-box}
body[data-care] .sf-hub{padding:54px 0 30px}
body[data-care] .sf-hub-row{display:flex;gap:16px;align-items:center;justify-content:space-between}
body[data-care] .sf-hub h1{margin:0;font:inherit;font-size:32px;font-weight:750;line-height:1.28;letter-spacing:-.055em}
.sf-hub-tabs{display:flex;gap:32px;max-width:100%;margin-top:22px;border-bottom:1px solid var(--c-line);overflow-x:auto;scrollbar-width:thin}
.sf-hub-tabs a,.sf-contents a,.sf-hub-cta{color:var(--c-sub);font-size:15px;font-weight:550;text-decoration:none;white-space:nowrap}
.sf-hub-tabs a{display:block;padding:13px 2px 14px;border-bottom:3px solid transparent}
.sf-hub-tabs a[aria-current],.sf-hub-tabs a:hover{color:var(--c-wine);border-color:currentColor;font-weight:700}
.sf-hub-note{margin:20px 0 0;padding:16px 20px;background:var(--c-paper);color:#51575b;border-radius:10px;font-size:14px;line-height:1.7}
.sf-hub-cta{border:1px solid var(--c-line);border-radius:8px;padding:9px 18px;font-size:14px;color:var(--c-ink)}
.sf-hub-cta:hover,.sf-contents a:hover{border-color:var(--c-ink);color:var(--c-ink)}
.sf-contents{display:flex;gap:8px;flex-wrap:wrap;padding-top:20px}
.sf-contents a{border:1px solid var(--c-line);padding:7px 15px;border-radius:24px;font-size:14px}
.sf-brandmark{margin:34px auto 0;padding:70px 22px;background:#f7f4f0;color:var(--c-wine);text-align:center;font-size:clamp(28px,5vw,62px);line-height:1.25;letter-spacing:.06em;font-weight:800;border-radius:16px}
body[data-care] .sf-footer{margin-top:90px}
body[data-care] :is(.sf-hub-duplicate,.sf-care.path,.sf-care .path){display:none!important}
body[data-care] .sf-care :is(h2,h3,h4,p,fieldset,ul,ol,dl,dd){margin:0}
body[data-care] .sf-care :is(h2,h3,h4){font-family:inherit;color:var(--c-ink);line-height:1.45;letter-spacing:-.035em;font-weight:700}
body[data-care] .sf-care h2{font-size:23px}
body[data-care] .sf-care h3{font-size:19px}
body[data-care] .sf-care fieldset{padding:0;border:0;min-width:0}
body[data-care] .sf-care :is(caption,legend){position:absolute;width:1px;height:1px;padding:0;clip-path:inset(50%);overflow:hidden;white-space:nowrap}
body[data-care] .sf-care img{max-width:100%;height:auto}
body[data-care] .sf-care :is(select,textarea,input:not([type=checkbox],[type=radio],[type=image],[type=hidden],[type=file])){max-width:100%;min-width:0;height:42px;line-height:1.4;padding:8px 11px;border:1px solid #d3d7db;border-radius:7px;background-color:white;color:var(--c-ink);font-family:inherit;font-size:14px;vertical-align:middle}
body[data-care] .sf-care select{padding-right:24px}
body[data-care] .sf-care textarea{height:auto;min-height:108px}
body[data-care] .sf-care input:is([type=checkbox],[type=radio]){width:17px;height:17px;accent-color:var(--c-wine);vertical-align:middle}
body[data-care] :is(.sf-care,.sf-hub) :is(a,summary,button,input,select,textarea):focus-visible{outline:2px solid #2a62bb;outline-offset:2px}
body[data-care] .sf-care :is(.color_btn,.grey_btn,.white_btn,.black_btn):not(.displaynone){display:inline-flex;align-items:center;justify-content:center;width:auto;min-width:66px;min-height:40px;height:auto;max-width:100%;border:1px solid #d5d9de;background:#fff;border-radius:7px;padding:9px 16px;font:inherit;font-size:14px;line-height:1.35;font-weight:550;color:#333a40;white-space:normal;vertical-align:middle}
body[data-care] .sf-care :is(.color_btn,.black_btn):not(.displaynone){background:var(--c-wine);color:#fff;border-color:var(--c-wine)}
body[data-care] .sf-care a:hover :is(.white_btn,.grey_btn){border-color:var(--c-ink)}
body[data-care] .sf-care a:hover .color_btn{background:#8f1521}
body[data-care] .sf-care .ec-base-button:not(.displaynone){padding:18px 0 0;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:8px;background:none;border:0}
body[data-care] .sf-care .ec-base-button :is(.gLeft,.gRight){float:none}
body[data-care] .sf-care .ec-base-button .gLeft{margin-right:auto}
body[data-care] .sf-care .ec-base-button .gRight{margin-left:auto}
body[data-care] .sf-care .ec-base-table{border:0;max-width:100%;min-width:0;overflow-x:auto}
body[data-care] .sf-care .ec-base-table>table{width:100%;border-collapse:collapse;border-spacing:0;border:0;border-top:1.5px solid #333a40;font-size:14px;line-height:1.6;color:var(--c-ink)}
body[data-care] .sf-care .ec-base-table>table> :is(thead,tbody,tfoot)>tr>:is(td,th){padding:16px 12px;border:0;border-bottom:1px solid var(--c-line);vertical-align:middle;background:#fff;height:auto}
body[data-care] .sf-care .ec-base-table>table>thead>tr>th{background:var(--c-paper);color:#565c64;text-align:center;font-weight:600;white-space:nowrap;font-size:13px}
body[data-care] .sf-care .ec-base-table>table>tbody>tr>th{text-align:left;background:var(--c-paper);font-size:14px;font-weight:600;padding-left:18px}
body[data-care] .sf-care .typeList>table>tbody>tr>td{text-align:center;color:var(--c-sub);font-variant-numeric:tabular-nums}
body[data-care] .sf-care .typeList>table>tbody>tr>td:is(.subject,.left,.name){text-align:left;color:var(--c-ink)}
body[data-care] .sf-care .typeList .thumb img{width:68px;height:68px;object-fit:cover;border-radius:8px}
body[data-care] .sf-care .typeList .subject>a{font-size:15px;font-weight:550;color:var(--c-ink)}
body[data-care] .sf-care .typeList .subject>a:hover{text-decoration:underline;text-underline-offset:4px}
body[data-care] .sf-care .typeList .prd_name{display:block;font-size:13px;color:var(--c-sub);margin-bottom:4px}
body[data-care] .sf-care .typeList .prd_name a{color:inherit}
body[data-care] .sf-care :is(.xans-board-empty,p.message,p.empty,.noData):not(.displaynone){text-align:center;padding:74px 18px;font-size:15px;line-height:1.65;background:#fafbfc;border:0;border-bottom:1px solid var(--c-line);color:var(--c-sub)}
body[data-care] :is(.sf-care.ec-base-paginate,.sf-care .ec-base-paginate,.sf-care.xans-board-paging):not(.displaynone){display:flex;gap:8px;align-items:center;justify-content:center;margin:30px auto;flex-wrap:wrap;padding:0;border:0}
body[data-care] :is(.sf-care.ec-base-paginate,.sf-care .ec-base-paginate,.sf-care.xans-board-paging) :is(ol,ul){list-style:none;display:flex;gap:4px;padding:0;flex-wrap:wrap}
body[data-care] :is(.sf-care.ec-base-paginate,.sf-care .ec-base-paginate,.sf-care.xans-board-paging) a:not(.displaynone){display:inline-flex;align-items:center;justify-content:center;min-width:36px;min-height:36px;height:auto;padding:4px 8px;border-radius:7px;border:0;font-size:13px;text-decoration:none;color:var(--c-sub)}
body[data-care] :is(.sf-care.ec-base-paginate,.sf-care .ec-base-paginate,.sf-care.xans-board-paging) a:is(.this,.selected,:hover){background:var(--c-ink);color:#fff}
body[data-care=board] .sf-care .xans-board-title :is(.title,.imgArea){margin:0;padding:0;min-height:0;height:auto}
body[data-care=board] .sf-care .xans-board-title .title p{text-align:left;font-size:14px;color:var(--c-sub);margin:0 0 20px}
body[data-care=board] .sf-care .xans-board-search{padding:0;margin:24px auto;background:none;border:0}
body[data-care=board] .sf-care fieldset.boardSearch p{display:flex;justify-content:center;gap:7px;align-items:center;flex-wrap:wrap}
body[data-care=board] .sf-care fieldset.boardSearch input{width:min(320px,36vw)}
body[data-care=board] .sf-care .boardSearch .grey_btn{height:42px;color:white;background:var(--c-ink);border-color:var(--c-ink)}
body[data-care=board] .sf-care :is(.detail,.fr-view-article){padding:20px 0;line-height:1.85;overflow-wrap:anywhere;font-size:16px}
body[data-care=board] .sf-care :is(.ec-base-box,.xans-board-product){padding:20px;border:1px solid var(--c-line);border-radius:12px;margin-bottom:20px}
body[data-care=board] .sf-care :is(input#subject,textarea#content){width:100%}
body[data-care=board] .sf-care .xans-board-buttonlist .color_btn{padding:11px 23px}
body.sf-page #prdQnA.detail_tab>.board{padding:30px 0;text-align:left}
body.sf-page #prdQnA.detail_tab>.board>h3{font:inherit;font-size:23px;font-weight:700;letter-spacing:-.03em;margin:0 0 18px}
body.sf-page #prdQnA.detail_tab>.board :is(.empty,.message):not(.displaynone){padding:52px 14px;color:#676d73;background:#f7f8fa;border-radius:10px;text-align:center}
body.sf-page #prdQnA.detail_tab>.board :is(.color_btn,.white_btn,.grey_btn):not(.displaynone){display:inline-flex;align-items:center;justify-content:center;min-height:42px;width:auto;padding:0 18px;border-radius:8px;border:1px solid #d9dce1;font-size:14px;font-weight:600;line-height:1.4;background:white;color:#282e34}
body.sf-page #prdQnA.detail_tab>.board .color_btn:not(.displaynone){color:#fff;background:#ab1c2b;border-color:#ab1c2b}
body[data-care=guide] .sf-care .ec-base-tab{display:block;scroll-margin-top:90px;margin:0;border:0;background:none;padding:0}
body[data-care=guide] .sf-care .ec-base-tab>.cont{display:block;padding:32px 0;margin:0;line-height:1.9;border:0;border-top:1px solid var(--c-line);background:white;font-size:15px;text-align:left}
body[data-care=guide] .sf-care .cont h3{margin-bottom:14px;font-size:20px}
body[data-care=guide] .sf-care .cont:target,body[data-care=guide] .sf-care .ec-base-tab:target h3{color:var(--c-wine)}
body[data-care=policy] :is(.sf-care.xans-mall,.sf-care .agree,.sf-care .fr-view){font-size:15px;line-height:1.9;padding:0;border:0;white-space:normal;overflow-wrap:anywhere;height:auto;max-height:none}
body[data-care=policy] .sf-care.xans-mall{border-top:1px solid #393d42;padding-top:24px}
body[data-care=about] .sf-care.xans-mall-company{text-align:center;font-size:18px;line-height:1.9}
body[data-care=member] .sf-care .sf-service-hero{min-height:0}
body[data-care=member] .sf-care :is(.findId,.findPw,.findPassword,.findPasswd,.login){max-width:500px;width:100%;margin:auto;padding:32px;border:1px solid var(--c-line);border-radius:16px;background:white}
body[data-care=member] .sf-care fieldset>p:not(.ec-base-button,.displaynone){margin:12px 0}
body[data-care=member] .sf-care fieldset>p>strong{display:block;margin-bottom:6px;font-weight:600}
body[data-care=member] .sf-care fieldset>p>input.lostInput,body[data-care=member] .sf-care fieldset>p.member>select{width:100%}
body[data-care=member] .sf-care :is(.findId,.findPw,.findPassword,.findPasswd) .ec-base-button :is(a,.color_btn){width:100%}
body[data-care=member] .sf-care :is(.xans-member-join,.joinArea) h3{margin:26px 0 10px}
body[data-care=member] .sf-care .agreeArea{border:1px solid var(--c-line);border-radius:10px;padding:18px;margin:12px 0}
body[data-care=member] .sf-care .agreeArea .agree{background:var(--c-paper);padding:14px;max-height:160px;overflow:auto;font-size:13px;border:0;margin:10px 0}
body[data-care=my] .sf-care :is(.xans-myshop-benefit,.xans-myshop-asyncbenefit,.xans-myshop-bankbook,.xans-myshop-asyncbankbook,.xans-myshop-orderstate,.xans-myshop-orderhistoryhead):not(.displaynone),
body[data-care=my] .sf-care:is(.xans-myshop-benefit,.xans-myshop-asyncbenefit,.xans-myshop-bankbook,.xans-myshop-asyncbankbook,.xans-myshop-orderstate,.xans-myshop-orderhistoryhead):not(.displaynone){border:1px solid var(--c-line);background:white;padding:24px;border-radius:14px;margin-bottom:20px;min-height:0;height:auto}
body[data-care=my] .sf-care :is(.ec-base-tab .menu,.xans-myshop-orderstate ul,.xans-myshop-bankbook ul,.xans-myshop-asyncbankbook ul),body[data-care=my] .sf-care:is(.ec-base-tab,.xans-myshop-orderstate,.xans-myshop-bankbook,.xans-myshop-asyncbankbook) ul{margin:0;padding:0;list-style:none;display:flex;gap:14px;flex-wrap:wrap}
body[data-care=my] :is(.sf-care.xans-myshop-orderstate,.sf-care .xans-myshop-orderstate) :is(.title,.state){height:auto;display:block;border:0;background:none;padding:0 0 16px;margin:0}
body[data-care=my] :is(.sf-care.xans-myshop-orderstate,.sf-care .xans-myshop-orderstate) :is(.order,.cs){width:100%;float:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;padding:0;margin:0}
body[data-care=my] :is(.sf-care.xans-myshop-orderstate,.sf-care .xans-myshop-orderstate) .cs{grid-template-columns:repeat(3,minmax(0,1fr));margin-top:12px}
body[data-care=my] :is(.sf-care.xans-myshop-orderstate,.sf-care .xans-myshop-orderstate) :is(.order,.cs)>li{border:0;background:var(--c-paper);float:none;text-align:center;border-radius:10px;margin:0;padding:16px 4px;width:auto;height:auto;font-size:14px}
body[data-care=my] :is(.sf-care.xans-myshop-orderstate,.sf-care .xans-myshop-orderstate) .order .count{display:block;margin:4px 0 0;font-size:26px;font-weight:750;color:var(--c-wine)}
body[data-care=my] :is(.sf-care#myshopMain,.sf-care #myshopMain,.sf-care.xans-myshop-main,.sf-care .xans-myshop-main){display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;padding:0;margin-block:22px;border:0}
body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain:not(.displaynone){position:relative;float:none;min-width:0;background:#fff;border:1px solid var(--c-line);border-radius:12px;padding:24px;margin:0;text-align:left;width:auto;height:auto}
body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain:hover{border-color:#7c8289}
body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain h3{margin:0 0 8px;background:none;padding:0;font-size:18px}
body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain h3 a{font:inherit;display:block;color:var(--c-ink);background:none;padding:0}
body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain h3 a:after{content:'›';position:absolute;right:20px;top:16px;font-size:24px;font-weight:400}
body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain p{font-size:14px;line-height:1.7;color:var(--c-sub)}
body[data-care=my] .sf-care .ec-base-tab .menu a,body[data-care=my] .sf-care.ec-base-tab .menu a{display:block;padding:10px 12px;border-bottom:2px solid var(--c-line);color:var(--c-sub)}
body[data-care=my] :is(.sf-care.ec-base-tab,.sf-care .ec-base-tab) .menu .selected a{color:var(--c-wine);border-color:currentColor}
body[data-care=my] .sf-care .ec-base-help{margin-top:32px;padding:22px;background:var(--c-paper);border-radius:12px}
body[data-care=search] #searchForm .xans-search-form{margin:0;padding:0;border:0}
body[data-care=search] #searchForm .searchbox{background:var(--c-paper);border:0;border-radius:14px;padding:24px}
body[data-care=search] #searchForm .searchbox fieldset{width:100%;display:grid;grid-template-columns:1fr 1fr;gap:12px;max-width:900px;margin:auto}
body[data-care=search] #searchForm .searchbox .item:not(.displaynone){display:flex;gap:8px;align-items:center;min-width:0;flex-wrap:wrap;padding:0;margin:0}
body[data-care=search] #searchForm .searchbox .item>strong{width:92px;font-size:14px;font-weight:550}
body[data-care=search] #searchForm .searchbox :is(input,select){width:auto;flex:1;min-width:0}
body[data-care=search] #searchForm .searchbox :is(.item:has(#keyword),.popular,.button){grid-column:1/-1}
body[data-care=search] #searchForm .searchbox .item:has(#keyword){grid-row:1}
body[data-care=search] #searchForm .searchbox .item:has(#keyword) select{flex:0 0 124px}
body[data-care=search] #searchForm .searchbox .button{text-align:center}
body[data-care=search] #searchForm .searchbox button{border:0;background:none;padding:0;cursor:pointer}
body[data-care=search] #searchForm .searchbox button .color_btn{min-width:180px;font-size:15px}
body[data-care=search] #searchForm .searchResult{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:32px 0 18px;border:0;border-bottom:1px solid var(--c-line);padding:0 0 14px}
body[data-care=search] #searchForm .searchResult ul{display:flex;gap:13px;flex-wrap:wrap;list-style:none;padding:0}
body[data-care=search] #searchForm .noData ul{list-style:none;padding:14px 0}
body[data-care=search] .sf-care .prdList.grid4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:42px 22px;padding:0;margin:0;list-style:none}
body[data-care=search] .sf-care .prdList.grid4>li{min-width:0;float:none;padding:0;margin:0;text-align:left;width:100%;font-size:14px;display:block}
body[data-care=search] .sf-care .prdList .thumbnail{margin:0;position:relative}
body[data-care=search] .sf-care .prdList .prdImg{position:relative;aspect-ratio:1;border-radius:12px;overflow:hidden;background:#f3f4f5}
body[data-care=search] .sf-care .prdImg a:has(img.thumb){position:absolute;inset:0;display:block}
body[data-care=search] .sf-care .prdImg img.thumb{object-fit:cover;width:100%;height:100%;display:block}
body[data-care=search] .sf-care .prdImg a:has(.over_product){opacity:0;pointer-events:none}
@media(hover:hover){body[data-care=search] .sf-care .prdImg:hover a:has(.over_product){z-index:2;opacity:1}}
body[data-care=search] .sf-care .prdList .thumbnail :is(.button,.icons,.thum_icon,.likeButton):not(.displaynone){display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:12px}
body[data-care=search] .sf-care .prdList .thumbnail .button{padding:8px 0}
body[data-care=search] .sf-care .prdList .thumbnail .button img{cursor:pointer}
body[data-care=search] .sf-care .prdList .description{margin:8px 0 0;padding:0;min-width:0}
body[data-care=search] .sf-care .description .name a span{font-size:16px!important;line-height:1.55;font-weight:600!important;color:var(--c-ink)!important}
body[data-care=search] .sf-care .description ul{list-style:none;padding:0}
@media(max-width:950px){
 body[data-care=search] .sf-care .prdList.grid4{grid-template-columns:repeat(3,minmax(0,1fr))}
 body[data-care=my] :is(.sf-care#myshopMain,.sf-care #myshopMain,.sf-care.xans-myshop-main,.sf-care .xans-myshop-main){grid-template-columns:repeat(2,minmax(0,1fr))}
 body[data-care=search] #searchForm .searchbox fieldset{grid-template-columns:minmax(0,1fr)}
}
@media(max-width:740px){
 body[data-care]{--c-space:32px}
 body[data-care] .sf-hub{padding:30px 0 20px}
 body[data-care] .sf-hub h1{font-size:26px}
 .sf-hub-tabs{margin-top:14px;gap:20px;scrollbar-width:none}
 .sf-hub-tabs a{font-size:14px;padding:10px 0}
 .sf-hub-note{font-size:13px;padding:12px 14px;margin-top:14px}
 .sf-contents a{font-size:13px;padding:6px 12px}
 body[data-care] .sf-footer{margin-top:56px}
 body[data-care] .sf-care .ec-base-table>table> :is(thead,tbody,tfoot)>tr>:is(td,th){padding:12px 6px;font-size:13px}
 body[data-care] .sf-care .ec-base-table.typeWrite>table>colgroup,body[data-care=board] .sf-care .typeList>table>:is(colgroup,thead){display:none}
 body[data-care] .sf-care .ec-base-table.typeWrite>table>tbody>tr>:is(th,td){display:block;text-align:left;width:100%;padding:10px 0;background:white}
 body[data-care] .sf-care .ec-base-table.typeWrite>table>tbody>tr>th{padding-bottom:0;border-bottom:0}
 body[data-care=board] .sf-care .typeList>table>tbody>tr{display:flex;align-items:center;flex-wrap:wrap;gap:6px 14px;padding:16px 0;border-bottom:1px solid var(--c-line)}
 body[data-care=board] .sf-care .typeList>table>tbody>tr>td{font-size:12px;border:0;padding:0;text-align:left}
 body[data-care=board] .sf-care .typeList>table>tbody>tr>td.subject{order:-1;flex:1 1 calc(100% - 78px);font-size:14px}
 body[data-care=board] .sf-care .typeList>table>tbody>tr>td.thumb{order:-2;width:60px}
 body[data-care=board] .sf-care .typeList .thumb img{width:60px;height:60px}
 body[data-care=board] .sf-care fieldset.boardSearch p{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
 body[data-care=board] .sf-care fieldset.boardSearch :is(select,input,a,.grey_btn){width:100%;min-width:0}
 body[data-care=member] .sf-care :is(.findId,.findPw,.findPassword,.findPasswd,.login){padding:20px}
 body[data-care=my] :is(.sf-care.xans-myshop-orderstate,.sf-care .xans-myshop-orderstate) .order{grid-template-columns:repeat(2,minmax(0,1fr))}
 body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain:not(.displaynone){padding:16px}
 body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain h3{font-size:16px;padding-right:14px}
 body[data-care=my] :is(#myshopMain,.xans-myshop-main)>.shopMain h3 a:after{right:10px;top:10px}
 body[data-care=search] .sf-care .prdList.grid4{grid-template-columns:repeat(2,minmax(0,1fr));gap:30px 12px}
 body[data-care=search] .sf-care .description .name a span{font-size:14px!important}
 body[data-care=search] #searchForm .searchbox{padding:16px}
 body[data-care=search] #searchForm .searchbox .item>strong{width:100%}
 body[data-care=search] #searchForm .searchbox .item:has(#keyword) select{flex-basis:92px}
 body[data-care=search] #searchForm .searchbox button,body[data-care=search] #searchForm .searchbox button .color_btn{width:100%}
 body[data-care] .sf-care :is(input,select,textarea){font-size:16px}
 .sf-footer .sf-footer__links{flex-wrap:wrap;row-gap:12px}
}
@media(max-width:390px){
 .sf-hub-tabs{gap:14px}
 .sf-hub-tabs a{font-size:13px}
 body[data-care=my] :is(.sf-care#myshopMain,.sf-care #myshopMain,.sf-care.xans-myshop-main,.sf-care .xans-myshop-main){grid-template-columns:minmax(0,1fr)}
}
/* Cafe24 myshop_main: rows of three account destinations */
body.sf-care-dash main.sf-care.sf-service--myshop{padding:0;margin:0 auto;width:var(--c-size);min-width:0}
body.sf-care-dash #myshopMain.xans-myshop-main,body.sf-care-dash .sf-care #myshopMain{display:block;padding:0;border:0;width:100%;min-width:0}
body.sf-care-dash .sf-care #myshopMain .my_wrap{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin:16px 0;padding:0;width:100%;height:auto;border:0;float:none;background:none}
body.sf-care-dash .sf-care #myshopMain .my_wrap:before,body.sf-care-dash .sf-care #myshopMain .my_wrap:after{display:none}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner:not(.displaynone){position:relative;border:1px solid var(--c-line);border-radius:14px;float:none;padding:24px;margin:0;text-align:left;width:100%;min-width:0;height:auto;background:white;box-shadow:none}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner:is(:hover,:focus-within){border-color:#80858c;background:#fbfbfa}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul{padding:0;margin:0;width:auto;height:auto;background:none;list-style:none;text-align:left}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li{padding:0;margin:0;text-align:left;float:none;height:auto;width:auto;border:0;background:none;line-height:1.5}
body.sf-care-dash .sf-care #myshopMain .banner ul :is(i,.txt br),body.sf-care-dash .sf-care #myshopMain .banner:has(.title:not(.displaynone)) .eng_title{display:none}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li a{padding:0 20px 0 0;display:block;font-size:18px;font-weight:700;line-height:1.5;letter-spacing:-.045em;color:var(--c-ink);text-align:left}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li a:after{content:'›';position:absolute;top:18px;right:21px;font-size:24px;font-weight:400;color:#676e74}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li.txt{margin-top:8px;font-size:14px;line-height:1.65;color:var(--c-sub);word-break:keep-all}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul .cnt{color:var(--c-wine);font-weight:650;padding-left:6px}
body.sf-care-dash .sf-care .myshop_asyncbenefit .information{display:flex;align-items:center;gap:18px;padding:0}
body.sf-care-dash .sf-care .myshop_asyncbenefit .thumbnail img{width:60px;border-radius:50%}
body.sf-care-dash .sf-care .myshop_asyncbenefit .description{min-width:0;line-height:1.75;padding:0;margin:0;border:0}
body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 30px;padding:0;margin:0}
body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul>li:not(.displaynone){display:flex;align-items:center;justify-content:space-between;gap:10px;float:none;width:100%;padding:8px 0;min-height:42px;height:auto;margin:0;border:none;border-bottom:1px solid var(--c-line)}
body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul>li strong{position:static;float:none;color:var(--c-ink);padding:0;background:none;width:auto}
body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul>li .button{position:static;margin-left:10px}
body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul>li .white_btn{min-height:32px;padding:5px 9px;min-width:44px;font-size:13px}
body.sf-care-dash .sf-care .xans-myshop-orderstate .order>li .icon{display:none}
body.sf-care-dash .sf-care .xans-myshop-orderstate .order>li strong{display:block;margin:0;font-size:14px;color:var(--c-sub)}
body.sf-care-dash .sf-care .xans-myshop-orderstate h3 .desc{font-size:13px;color:var(--c-sub);font-weight:400}
body[data-care] :is(.sf-care,.sf-care *) .displaynone{display:none!important}
body[data-care=board] .sf-care .xans-board-title .imgArea:not(:has(img)){display:none}
body[data-care=board] .sf-care .xans-layout-boardinfo:not(.sf-hub-duplicate) ul{display:flex;flex-wrap:wrap;gap:14px;list-style:none;margin:0 0 20px;padding:0}
body[data-care=board] .sf-care .xans-board-title .title:has(.sf-hub-duplicate){margin:0;padding:0}
@media(max-width:820px){
 body.sf-care-dash .sf-care #myshopMain .my_wrap{gap:10px;margin:10px 0}
 body.sf-care-dash .sf-care #myshopMain .my_wrap .banner:not(.displaynone){padding:16px}
 body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li a{font-size:16px}
 body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li a:after{top:11px;right:14px}
 body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul{grid-template-columns:1fr;gap:2px}
 body.sf-care-dash .sf-care :is(.xans-myshop-orderstate,.xans-myshop-asyncbenefit,.xans-myshop-asyncbankbook):not(.displaynone){padding:16px}
}
@media(max-width:640px){
 body.sf-care-dash .sf-care #myshopMain .my_wrap{grid-template-columns:1fr;margin:0;gap:0}
 body.sf-care-dash .sf-care #myshopMain .my_wrap .banner:not(.displaynone){padding:17px 4px;border:0;border-bottom:1px solid var(--c-line);border-radius:0}
 body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li.txt{display:none}
 body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li a:after{right:5px}
 body.sf-care-dash .sf-care .myshop_asyncbenefit .information{gap:10px}
 body.sf-care-dash .sf-care .myshop_asyncbenefit .thumbnail img{width:42px}
 body.sf-care-dash .sf-care .xans-myshop-orderstate h3 .desc{display:block}
 body.sf-care-dash .sf-care .xans-myshop-orderstate .cs li{font-size:12px}
}
/* Restore workable input widths over the older account/search module styles. */
body[data-care=member]:has(#findIdForm,#findPasswdForm){--c-width:500px}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(.xans-member-findid,.xans-member-findpasswd){margin:0 auto;padding:0;width:100%;max-width:none;min-width:0;border:0;background:none}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(.findId,.findPw){margin:0;width:100%;height:auto;max-width:none}
body[data-care=member] :is(#findIdForm,#findPasswdForm) h3{display:none}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(ul.ec-base-desc,fieldset){width:100%;min-width:0;margin:0;padding:0;list-style:none}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(ul.ec-base-desc>li,fieldset>p){text-align:left;padding:0;float:none;line-height:1.6;margin:0 0 14px;width:100%}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(.term,fieldset>p>strong){display:block;position:static;float:none;width:auto;font-size:14px;line-height:1.5;margin:0 0 6px}
body[data-care=member] #findPasswdForm .findPw .desc{display:block;width:100%;margin:0;padding:0;float:none}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(input.lostInput,select:not([id^=mobile])){width:100%;height:44px;margin:0}
body[data-care=member] :is(#findIdForm,#findPasswdForm) :is(input,select)[id^=mobile]{width:27%;margin:0;padding:6px}
body[data-care=member] :is(#findIdForm,#findPasswdForm) .ec-base-button{margin:0;padding:10px 0 0}
body[data-care=member] :is(#findIdForm,#findPasswdForm) .ec-base-button .color_btn{height:46px}
body[data-care=member] #findPasswdForm .gBlank5{display:block;margin:14px 0}
body[data-care=member] .xans-member-join .eTooltip{display:block;width:100%;max-width:100%;margin:0 0 5px}
body[data-care=member] .xans-member-join .eTooltip .ec-base-tooltip{width:100%;height:auto;margin:8px 0;padding:12px 14px;background:#f6f7f8;border:0;border-radius:8px;line-height:1.65;font-size:13px;color:#525961}
body[data-care=member] .xans-member-join .eTooltip .ec-base-help{padding:0;list-style:none}
body[data-care=member] .xans-member-join .eTooltip .ec-base-tooltip .btnClose{display:inline-block;width:auto;margin-top:4px}
body[data-care=member] .xans-member-join .eTooltip .ec-member-pw-toggle{top:21px!important}
body[data-care=search] #searchForm .searchbox fieldset :is(.button,.popular){margin:0;padding:0;min-width:0;width:100%}
body[data-care=search] #searchForm .searchbox fieldset .button{grid-column:1/-1;margin:7px 0 0}
body[data-care=search] #searchForm .searchbox fieldset #except_keyword_wrap_id{grid-column:auto;display:flex;align-items:center;flex-wrap:wrap;gap:8px}
body[data-care=search] #searchForm .searchbox #except_keyword_wrap_id strong{margin:0;padding:0;width:92px;font-size:14px;font-weight:550;color:var(--c-ink);text-align:left}
body[data-care=search] #searchForm .searchbox #exceptkeyword{margin:0;min-width:0;flex:1}
body[data-care=search] #searchForm .searchResult :is(.record,.record strong){font-size:14px;padding:0;line-height:1.6}
body[data-care=search] #searchForm .searchResult .listType{padding:0;float:none;gap:10px;list-style:none}
body[data-care=search] #searchForm .searchResult .listType li{padding:0;background:none;height:auto;margin:0}
body[data-care=search] #searchForm .searchResult .listType a{font-size:13px;line-height:1.6}
body[data-care=board] .sf-care fieldset.boardSearch p select{margin:0}
body[data-care=board] .sf-care .typeList>table .txtNum{font-size:13px;line-height:1.4}
body[data-care=board] .sf-care .typeList>table td:has(.txtNum){padding-inline:5px}
@media(min-width:741px){
 body[data-care=board] .sf-care .typeList>table col.sf-date{width:155px!important}
 body[data-care=board] .sf-care fieldset.boardSearch p:before{padding-right:8px}
}
@media(max-width:740px){
 body[data-care=board] .sf-care fieldset.boardSearch p:before{content:none!important}
 body[data-care=board] .sf-care fieldset.boardSearch p :is(select,input,a,.grey_btn){width:100%;margin:0;min-width:0;max-width:100%}
 body[data-care=board] .sf-care .typeList>table .txtNum{font-size:12px}
 body[data-care=member] .xans-member-join :is(#member_id,#name,#passwd,#user_passwd_confirm,#email1){width:100%;display:block;margin:0 0 6px}
 body[data-care=search] #searchForm .searchbox #except_keyword_wrap_id strong{width:100%}
 body[data-care=search] #searchForm .searchbox fieldset .button button .color_btn{min-width:0;width:100%}
 body[data-care=search] #searchForm .searchResult .listType{display:flex;flex-wrap:wrap;gap:7px 12px}
 body[data-care=search] #searchForm .searchResult .listType a{font-size:12px}
 body[data-care=search] #searchForm .searchResult .record{width:100%}
}
/* Board reads and Cafe24 account preview */
body[data-care=board] #boardSearchForm fieldset.boardSearch p #search_date{margin:0!important}
body[data-care=board] .sf-care.xans-board-movement{margin-block:28px;padding:0;border:0}
body[data-care=board] .sf-care.xans-board-movement ul{list-style:none;margin:0;padding:0;border-top:1px solid var(--c-line)}
body[data-care=board] .sf-care.xans-board-movement ul li:not(.displaynone){padding:15px 0;margin:0;display:flex;align-items:center;gap:14px;background:none;border-bottom:1px solid var(--c-line);min-width:0}
body[data-care=board] .sf-care.xans-board-movement ul li strong{flex:none;display:block;width:auto;float:none;line-height:1.55;color:var(--c-sub);padding:0 14px;background:none;border:0}
body[data-care=board] .sf-care.xans-board-movement ul li a{display:block;width:auto;max-width:100%;min-width:0;flex:1;padding:0;float:none;white-space:nowrap;text-overflow:ellipsis;overflow:hidden;font-size:14px;line-height:1.65}
body[data-care=board] .sf-care .ec-base-box.typeProduct:not(.displaynone){display:flex;gap:16px;align-items:center}
body[data-care=board] .sf-care .ec-base-box.typeProduct .thumbnail{width:92px;height:auto;flex:none;margin:0;float:none}
body[data-care=board] .sf-care .ec-base-box.typeProduct .thumbnail img{display:block;width:100%;height:auto;border-radius:9px;object-fit:cover}
body[data-care=board] .sf-care .ec-base-box.typeProduct .information{min-width:0;flex:1;padding:0;margin:0;border:none}
body[data-care=board] .sf-care .ec-base-box.typeProduct .information h3{font-size:16px;margin:0 0 5px}
body[data-care=board] .sf-care .ec-base-box.typeProduct .information p.button{margin:8px 0 0;padding:0}
body[data-care=board] .sf-care .ec-base-box.typeProduct p.button span{min-height:34px;font-size:13px}
body[data-care=board] .sf-care.xans-board-listsgroup h3{margin:28px 0 14px}
body.sf-care-dash .sf-care :is(.xans-myshop-asyncbankbook,.xans-myshop-orderstate,.xans-myshop-asyncbenefit):not(.displaynone){width:100%;max-width:100%;margin:0 auto 20px;float:none}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state{width:100%;padding:0;float:none}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state :is(.order,.cs){width:100%;border:none;background:none;min-height:0;height:auto;float:none}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state .cs li{line-height:1.45;min-height:0;background:white;border:1px solid var(--c-line);padding:10px 4px}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state :is(.order,.cs):after,body.sf-care-dash .sf-care .myshop_asyncbankbook.gHalf>ul:after{display:none}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state .cs .count{font-weight:650;color:var(--c-ink)}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state .order .count{line-height:1.4}
body.sf-care-dash .sf-care .xans-myshop-orderstate .state .cs .icoDot{display:none}
body.sf-care-dash .sf-care #myshopMain .my_wrap .banner ul li.txt{white-space:normal}
@media(max-width:740px){
 body[data-care=board] .sf-care .ec-base-box.typeProduct:not(.displaynone){padding:14px;gap:12px}
 body[data-care=board] .sf-care .ec-base-box.typeProduct .thumbnail{width:72px}
 body[data-care=board] .sf-care .ec-base-box.typeProduct .information h3{font-size:14px}
 body[data-care=board] .sf-care .ec-base-box.typeProduct .information p.button span{padding:6px 11px;min-width:0}
 body[data-care=member] .sf-care .xans-member-join .eTooltip .ec-base-tooltip{width:100%!important;max-width:100%!important}
 body[data-care=member] .sf-care .xans-member-join .eTooltip{width:100%!important;max-width:100%!important}
 body.sf-page .sf-topbar .sf-topbar__links>.sf-topbar__hide-m:has(a[href*="/myshop/index.html"]){display:list-item}
 body.sf-page .sf-topbar .sf-topbar__links{gap:10px}
 body.sf-page .sf-topbar .sf-topbar__links a{white-space:nowrap}
}
@media(max-width:410px){
 body.sf-page .sf-topbar .sf-topbar__links,body.sf-page .sf-topbar .sf-topbar__in{gap:6px}
 body.sf-page .sf-topbar .sf-topbar__links a,body.sf-page .sf-topbar .sf-language a{font-size:11px}
 body.sf-page .sf-topbar .sf-language{padding-left:4px}
 body.sf-page .sf-topbar .sf-language a{padding-inline:3px}
}
/* Standalone account modules and date filters */
body[data-care=my] .sf-care.ec-base-table{max-width:var(--c-size);overflow-x:auto;border:0}
body[data-care=my] .sf-care.ec-base-table>table{width:100%;border-collapse:collapse;border-spacing:0;table-layout:auto;color:var(--c-ink);font-size:14px;border:0;border-top:1.5px solid #343b41}
body[data-care=my] .sf-care.ec-base-table>table>:is(thead,tbody)>tr>:is(th,td){border:0;border-bottom:1px solid var(--c-line);text-align:center;padding:14px 8px;line-height:1.6}
body[data-care=my] .sf-care.ec-base-table>table>thead>tr>th{background:var(--c-paper);font-size:13px;font-weight:600;color:var(--c-sub)}
body[data-care=my] .sf-care.ec-base-table td.thumb img{width:76px;border-radius:8px;height:auto}
body[data-care=my] .sf-care.ec-base-table td.button a:not(.displaynone){display:block;margin:4px 0}
body[data-care=my] .sf-care.ec-base-table td.button a span:not(.displaynone){display:inline-flex;width:100%;min-width:90px;padding:7px 10px;font-size:13px;min-height:34px}
body[data-care=my] .sf-care.ec-base-table>table>tbody>tr>td.left{text-align:left}
body[data-care=my] .sf-care.ec-base-button:not(.displaynone){display:flex;gap:10px;flex-wrap:wrap;align-items:center;justify-content:space-between;margin-block:18px}
body[data-care=my] .sf-care.ec-base-button :is(.gLeft,.gRight){display:flex;align-items:center;flex-wrap:wrap;gap:6px;float:none}
body[data-care=my] .sf-care.ec-base-button a:not(.displaynone){display:inline-flex}
body[data-care=my] .sf-care.ec-base-help{margin-block:34px;padding:22px 26px;border-radius:12px;border:0;background:var(--c-paper)}
body[data-care=my] .sf-care.ec-base-help h3{margin-bottom:12px;font-size:16px}
body[data-care=my] .sf-care.ec-base-help :is(ol,ul){padding:0 0 0 18px;line-height:1.85;color:var(--c-sub)}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box{display:flex;flex-wrap:wrap;align-items:center;gap:9px;padding:0;margin:0;height:auto;border:0;background:none;font-size:14px}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .stateSelect{margin:0;padding:0;border:0;float:none;width:auto}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .period{position:static;display:flex;flex-wrap:wrap;align-items:center;gap:5px;margin:0;padding:0;float:none;height:auto;width:auto;max-width:100%;background:none}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .period a{display:inline-flex;align-items:center;justify-content:center;position:relative;float:none;width:auto;height:38px;min-width:48px;margin:0;padding:0 10px;background:white;border:1px solid #d5d9de;border-radius:7px;font-size:13px;line-height:1.35;white-space:nowrap;box-sizing:border-box}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead .period a[data-sf-period]:after{content:attr(data-sf-period);color:var(--c-ink)}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead .period a[data-sf-period] img{position:absolute;inset:0;width:100%;height:100%;opacity:0}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset .period a:is(:hover,:focus-visible,.selected){border-color:var(--c-wine);background:#fff5f5}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box input.hasDatepicker{width:112px;font-size:14px;padding:7px;margin:0}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead .ui-datepicker-trigger{padding:3px;background:transparent;border:0;cursor:pointer;margin:0}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead #order_search_btn{width:52px;height:32px;vertical-align:middle;margin:0}
body[data-care=my] .sf-care .xans-myshop-orderhistoryhead ul{list-style:disc;margin:18px 0 0;padding-left:18px;color:var(--c-sub);font-size:13px;line-height:1.75}
body[data-care=my] .sf-care .couponSerial{border-radius:10px;background:var(--c-paper);margin:24px 0;padding:18px;border:0}
body[data-care=my] .sf-care .couponSerial fieldset{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;align-items:center;height:auto;width:100%;min-width:0;padding:0}
body[data-care=my] .sf-care .eTooltip{display:block;max-width:100%}
body[data-care=my] .sf-care .eTooltip .ec-base-tooltip{background:var(--c-paper);padding:14px;border-radius:8px;font-size:13px;line-height:1.7;max-width:100%;margin-block:8px}
body[data-care=my] .sf-care .eTooltip .ec-base-help{padding:0;margin:0}
body[data-care=my] .sf-care .eTooltip .ec-member-pw-toggle{top:21px!important}
@media(max-width:880px){
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .period{flex-basis:100%}
 body[data-care=my] .sf-care.ec-base-table>table:has(th:nth-child(7)){min-width:750px}
}
@media(max-width:740px){
 body[data-care=my] .sf-care.ec-base-table>table{min-width:560px}
 body[data-care=my] .sf-care .ec-base-table.typeList>table{min-width:540px}
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead:not(.displaynone){padding:14px 10px}
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box{gap:6px}
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .period a{padding:0 7px;min-width:39px;font-size:12px}
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box input.hasDatepicker{width:96px;padding:4px;font-size:13px}
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .stateSelect,body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset select{width:100%}
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box .period{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:3px}
 body[data-care=my] .sf-care.ec-base-table:not(:has(tbody>tr:not(.displaynone))):has(p.message:not(.displaynone))>table{display:none}
 body[data-care=my] .sf-care.ec-base-help{padding:18px}
 body[data-care=my] .sf-care .couponSerial input.inputTypeText{width:100%}
 body[data-care=my] .sf-care.ec-base-tab .menu{gap:4px}
 body[data-care=my] .sf-care.ec-base-tab .menu a{font-size:13px;padding:10px 6px}
}
@media(max-width:360px){
 body[data-care=my] .sf-care .xans-myshop-orderhistoryhead fieldset.ec-base-box input.hasDatepicker{width:86px;padding:3px;font-size:12px}
}
body[data-care=search] #searchForm fieldset.sf-simple-search .sf-more-field{display:none!important}
body[data-care=search] #searchForm .searchbox fieldset .button{display:flex;justify-content:center;align-items:center;gap:9px}
body[data-care=search] #searchForm .searchbox fieldset .button .sf-more-search{border:1px solid #cfd4d9;border-radius:7px;background:white;font:inherit;font-size:14px;height:40px;color:var(--c-ink);padding:0 14px;min-width:112px;width:auto;white-space:nowrap}
body[data-care=search] #searchForm .sf-more-search:after{content:'';display:inline-block;margin:0 0 3px 10px;width:6px;height:6px;border:solid currentColor;border-width:0 1px 1px 0;transform:rotate(45deg)}
body[data-care=search] #searchForm .sf-more-search[aria-expanded=true]:after{transform:rotate(225deg);margin-bottom:0}
body[data-care=search] #searchForm .searchResult .record{float:none;text-align:left}
body[data-care=my] .sf-care.ec-base-table:has(p.message:not(.displaynone))>table:not(:has(tbody>tr:not(.displaynone) td:not(.displaynone))){display:none}
@media(min-width:741px) and (max-width:880px){
 body[data-care=my] .sf-care.ec-base-table>table:has(th:nth-child(7)){min-width:680px}
}
@media(max-width:740px){
 body[data-care=search] #searchForm .searchbox fieldset .button button:first-child{min-width:0;flex:1}
 body[data-care=search] #searchForm .searchbox fieldset .button .sf-more-search{padding:0 10px;min-width:99px}
 body[data-care=search] #searchForm .searchResult{margin:18px 0 14px;gap:4px}
}"""
    js=r"""(function(){
'use strict';
var path=location.pathname.replace(/^\/skin-[\w-]+(?=\/)/,''), area='';
if(/^\/(board|article)\//.test(path))area='board';
else if(/^\/myshop\/|^\/member\/(modify|check_password)/.test(path))area='my';
else if(/^\/member\/(agreement|privacy)/.test(path))area='policy';
else if(/^\/member\//.test(path))area='member';
else if(/^\/shopinfo\/guide/.test(path))area='guide';
else if(/^\/shopinfo\/company/.test(path))area='about';
else if(/^\/product\/search/.test(path))area='search';
else if(/^\/(coupon|attend|benefit)\//.test(path))area='other';
var page=document.querySelector('body.sf-page'), bar=document.querySelector('header.sf-header');
if(!page||!bar||!area||page.dataset.care)return;
var sections=[];
for(var item=bar.nextElementSibling;item&&!item.matches('.sf-footer');item=item.nextElementSibling){
  if(!item.matches('script,style,link,meta,noscript,iframe,.sf-float,input'))sections.push(item);
}
if(!sections.length)return;
var $=function(s){return sections.find(function(n){return n.matches(s)})||sections.reduce(function(m,n){return m||n.querySelector(s)},null)};
var node=function(tag,cls,txt){
  var n=document.createElement(tag);if(cls)n.className=cls;if(txt)n.textContent=txt;return n;
};
var link=function(href,label,cls){var a=node('a',cls,label);a.href=href;return a};
var title=$('.xans-board-title h2,.titleArea h2,.titleArea h3,.sf-service-intro h2');
var initial=title?title.textContent.trim():'';
var board=new URLSearchParams(location.search).get('board_no')||((path.match(/^\/(?:article|board)\/[^/]+\/(\d+)(?:\/|$)/)||[])[1]||'');
var qa=area==='board'&&(board==='6'||(!board&&/상품\s*(?:Q&A|문의)/i.test(initial)));
var notice=area==='board'&&(board==='1'||(!board&&initial==='공지사항'));
var dash=area==='my'&&/^\/myshop\/(index\.html)?$/.test(path);
var titleText=qa?'상품문의':notice?'공지사항':dash?'마이페이지':area==='search'?'상품 검색':initial;
if(!titleText&&area==='member'&&path.includes('/id/'))titleText='아이디 찾기';
if(!titleText&&area==='member'&&path.includes('/passwd/'))titleText='비밀번호 찾기';
if(!titleText)titleText=({my:'마이페이지',board:'고객센터',guide:'이용안내',policy:'이용 정책',about:'회사소개',member:'회원 서비스',other:'회원 혜택'})[area];
var header=node('section','sf-hub');
header.setAttribute('aria-label',titleText);
var row=node('div','sf-hub-row');
var heading=node('h1','',titleText);
row.appendChild(heading);header.appendChild(row);
var nav=node('nav','sf-hub-tabs');
function tab(url,name,active){
  var a=link(url,name);
  if(active)a.setAttribute('aria-current','page');
  nav.appendChild(a);
}
if(area==='board'||area==='guide'){
  nav.setAttribute('aria-label','고객센터');
  tab('/board/공지사항/1/','공지사항',notice);
  tab('/board/product/list.html?board_no=6','상품문의 Q&A',qa);
  tab('/shopinfo/guide.html','이용안내',area==='guide');
  header.appendChild(nav);
  var listing=$('.xans-board-listpackage');
  var boardNav=$('.xans-board-title .xans-layout-boardinfo');
  if(boardNav&&Array.from(boardNav.querySelectorAll('a')).every(function(a){return ['공지사항','상품 Q&A'].includes(a.textContent.trim())}))boardNav.classList.add('sf-hub-duplicate');
  var boardCaption=$('.xans-board-title .title p');
  if(boardCaption&&['상품 Q&A입니다.','센트팜 공지사항'].includes(boardCaption.textContent.trim()))boardCaption.classList.add('sf-hub-duplicate');
  if(qa&&listing){
    var writable=listing.querySelector('.xans-board-buttonlist:not(.displaynone) a[href*="write"]:not(.displaynone)');
    if(!writable&&bar.querySelector('a[href*="/member/login"]')){
      row.appendChild(link('/member/login.html?returnUrl='+encodeURIComponent('/board/product/list.html?board_no=6'),'로그인','sf-hub-cta'));
    }
    header.appendChild(node('p','sf-hub-note','상품별 문의는 해당 상품 상세의 Q&A에서 작성해 주세요. 주문번호와 연락처는 공개 글에 남기지 마세요.'));
  }
  if(listing){
    var captions={NO:'번호',ITEM:'상품',SUBJECT:'제목',WRITER:'작성자',DATE:'작성일',READ:'조회',RECOMMEND:'추천',POINT:'평점',CATEGORY:'분류'};
    listing.querySelectorAll('thead th').forEach(function(th){
      var key=th.textContent.trim();
      if(key==='DATE'){
        var col=th.closest('table').querySelectorAll('col')[th.cellIndex];
        if(col)col.classList.add('sf-date');
      }
      if(!th.children.length&&Object.prototype.hasOwnProperty.call(captions,key))th.textContent=captions[key];
    });
    var empty=listing.querySelector('.xans-board-empty');
    if(empty&&!new URLSearchParams(location.search).get('search')&&!empty.children.length&&/검색결과가 없습니다/.test(empty.textContent))
      empty.textContent=notice?'아직 등록된 공지사항이 없습니다.':qa?'아직 등록된 문의가 없습니다.':'아직 등록된 게시물이 없습니다.';
  }
  var guide=$('.xans-mall-faq');
  if(guide)guide.querySelectorAll('.ec-base-tab[id]').forEach(function(block){
    var menu=block.querySelector('ul.menu');
    if(menu&&block.querySelector('.cont'))menu.classList.add('sf-hub-duplicate');
    var h=block.querySelector('.cont h3');
    if(h&&block.id&&/^[a-z]+$/.test(block.id)){
      var dest=header.querySelector('.sf-contents');
      if(!dest){dest=node('nav','sf-contents');dest.setAttribute('aria-label','이용안내 목차');header.appendChild(dest)}
      dest.appendChild(link('#'+block.id,h.textContent.trim().replace(/\s*안내$/,'')));
    }
  });
}
if(area==='my'){
  var finder=$('.xans-myshop-orderhistoryhead');
  if(finder)finder.querySelectorAll('.period a img[alt]').forEach(function(img){
    if(img.alt.trim())img.closest('a').setAttribute('data-sf-period',img.alt.trim());
  });
  nav.setAttribute('aria-label','내 쇼핑 메뉴');
  tab('/myshop/index.html','마이페이지',dash);
  tab('/myshop/order/list.html','주문·배송',path.indexOf('/myshop/order/')===0);
  tab('/myshop/wish_list.html','관심상품',path.indexOf('wish_list')>=0);
  tab('/myshop/board_list.html','내 게시글',path.indexOf('board_list')>=0);
  tab('/myshop/addr/list.html','배송지',path.indexOf('/addr/')>=0);
  header.appendChild(nav);
  if(dash)row.appendChild(link('/board/product/list.html?board_no=6','상품문의','sf-hub-cta'));
}
if(area==='about'){
  header.appendChild(node('div','sf-brandmark','SCENT FARM'));
}
if(area==='search'){
  var keyword=$('#searchForm #keyword');
  if(keyword){keyword.placeholder='찾으시는 상품을 입력해 주세요';keyword.setAttribute('aria-label','검색어')}
  var field=keyword&&keyword.closest('fieldset');
  if(field&&field.querySelector('.button')){
    var advanced=Array.from(field.querySelectorAll('.item,#except_keyword_wrap_id')).filter(function(n){return !n.contains(keyword)});
    var active=advanced.some(function(group){
      return Array.from(group.querySelectorAll('select,input[type=text],input[type=number]')).some(function(ctrl){
        return ctrl.tagName==='SELECT'?ctrl.selectedIndex>0:ctrl.value.trim().length>0;
      });
    });
    advanced.forEach(function(n){n.classList.add('sf-more-field')});
    var more=node('button','sf-more-search','상세 검색');
    more.type='button';
    function expand(show){
      more.setAttribute('aria-expanded',String(show));
      field.classList.toggle('sf-simple-search',!show);
    }
    more.addEventListener('click',function(){expand(more.getAttribute('aria-expanded')!=='true')});
    field.querySelector('.button').appendChild(more);
    expand(active);
  }
  var popular=$('.xans-search-hotkeyword p');
  if(popular&&!popular.textContent.trim())popular.parentElement.classList.add('sf-hub-duplicate');
  var record=$('.searchResult .record strong')||$('.searchResult .record');
  if(record)Array.from(record.childNodes).forEach(function(n){if(n.nodeType===3)n.textContent=n.textContent.replace(/\s*PRODUCT ITEMS?/i,'개 상품')});
}
if(title){
  var group=title.closest('.titleArea,.xans-board-title .title');
  if(group&&!group.querySelector('a,button,input,select')&&group.querySelectorAll('h2,h3').length===1&&
     (group.matches('.sf-service-hero')||!group.querySelector('p')||group.querySelector('p').textContent.trim()==='센트팜 공지사항'))group.classList.add('sf-hub-duplicate');
  else title.classList.add('sf-hub-duplicate');
}
page.dataset.care=area;
if(dash)page.classList.add('sf-care-dash');
sections.forEach(function(n){n.classList.add('sf-care')});
bar.after(header);
if(['board','search','member','my','guide'].includes(area)){
  var tries=0;
  function clearGreeting(){
    var host=document.querySelector('#ch-plugin-entry > div');
    if(host&&host.shadowRoot){
      var css=node('style','','article[role="dialog"][class*="BubblePopupLayer"]:has(button[class*="LabelButton__LabelButton"]){display:none!important}');
      host.shadowRoot.appendChild(css);
    }else if(++tries<36)setTimeout(clearGreeting,350);
  }
  clearGreeting();
}
})();"""
    if 'SF_CARE_V1' in original or '</script' in js.lower() or '</style' in css.lower():
        raise ValueError('Check patch version')
    text=original
    def add(anchor,content):
        nonlocal text
        if text.count(anchor)!=1: raise ValueError('Expected one '+anchor[:35])
        text=text.replace(anchor,content)
    note='<li><a href="/board/공지사항/1/"><span data-sf-en="Announcements">공지사항</span></a></li>'
    qa='<li><a href="/board/product/list.html?board_no=6"><span data-sf-en="Q&amp;A">Q&amp;A</span></a></li>'
    add(note,note+'\n      '+qa)
    quick='<li><a href="/product/list.html?cate_no=23" tabindex="-1"><span data-sf-en="All products">전체상품</span></a></li>'
    add(quick,quick+'\n        '+qa.replace('<a href','<a tabindex="-1" href'))
    footer='<ul class="sf-footer__links">'
    add(footer,footer+'\n      '+note+'\n      '+qa+'\n      <li><a href="/myshop/index.html"><span data-sf-en="My account">마이페이지</span></a></li>')
    add('</head>','<!-- SF_CARE_V1 -->\n<style>\n'+css+'\n</style>\n</head>')
    add('</body>','<script>\n'+js+'\n</script>\n<!-- SF_CARE_END -->\n</body>')
    for pattern in (r'\{\$[^}]+\}',r'\bmodule="[^"]+"',r'<!--@[^>]+-->',r'<script[^>]*\bsrc=[^>]+>'):
        if re.findall(pattern,original)!=re.findall(pattern,text): raise ValueError(pattern)
    if text.count('<!--@contents-->')!=1:raise ValueError('contents')
    return text
if __name__=='__main__':
    import sys
    source=Path(sys.argv[1]).read_text('utf8')
    result=change(source)
    with Path(sys.argv[2]).open('x',encoding='utf8',newline='') as f:f.write(result)
    print(digest(source),digest(result))
