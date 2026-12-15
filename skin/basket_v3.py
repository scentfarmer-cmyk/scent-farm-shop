"""Scent Farm Cafe24 basket patch for the pre-V3 sf-service--basket template.

Usage: python basket_v3.py original.html proposed.html
Keep the original template private. Review the generated HTML before applying
it to /order/basket.html. The script does not deploy or overwrite files.
"""
import re
from pathlib import Path

STYLE = r"""/* Scent Farm | Basket */
#sf-cart-v3 {
  --ink:#202429; --muted:#656b72; --line:#e4e6e9; --soft:#f6f7f8; --accent:#ab1c2b;
  max-width:1240px; width:calc(100% - 72px); min-width:0; margin:0 auto;
  padding:54px 0 84px; color:var(--ink); font-size:14px; line-height:1.55;
  letter-spacing:-.025em; font-variant-numeric:tabular-nums; text-align:left;
}
#sf-cart-v3 *, #sf-cart-v3 *::before, #sf-cart-v3 *::after {box-sizing:border-box}
#sf-cart-v3 :is(a,button,input,summary):focus-visible {outline:2px solid #285ac4;outline-offset:3px}
#sf-cart-v3 .displaynone, #sf-cart-v3 [hidden] {display:none!important}
#sf-cart-v3 :is(ul,ol) {padding:0;margin:0;list-style:none}
#sf-cart-v3 :is(h2,h3,h4,p) {margin:0;padding:0}
#sf-cart-v3 .sc-heading {display:flex;align-items:center;justify-content:space-between;gap:20px;margin:0 0 32px}
#sf-cart-v3 .sc-heading h2 {font-size:32px;font-weight:750;letter-spacing:-.055em;line-height:1.3;color:var(--ink)}
#sf-cart-v3 .sc-heading ol,#sf-cart-v3 .sc-heading li {display:flex;align-items:center}
#sf-cart-v3 .sc-heading li {gap:7px;color:#777e87;font-size:13px;font-weight:500}
#sf-cart-v3 .sc-heading b {display:grid;place-items:center;background:#f0f1f3;border-radius:50%;width:24px;height:24px;font-size:12px;font-weight:650}
#sf-cart-v3 .sc-heading li+li:before {content:"";height:1px;width:28px;background:#dbdee2;margin:0 8px 0 15px}
#sf-cart-v3 .sc-heading [aria-current] {color:var(--accent);font-weight:700}
#sf-cart-v3 .sc-heading [aria-current] b {color:white;background:var(--accent)}
#sf-cart-v3 .xans-order-basketpackage {display:block;background:none;margin:0;padding:0;box-shadow:none;border:none;width:100%;overflow:visible}
#sf-cart-v3 .sc-columns {display:grid;grid-template-columns:minmax(0,1fr) clamp(318px,30%,366px);gap:clamp(22px,3.4vw,48px);align-items:start}
#sf-cart-v3 .sc-items {min-width:0;container:cart-items / inline-size}
#sf-cart-v3 .sc-items > div {border:none;background:none;padding:0;margin:0;box-shadow:none;border-radius:0;min-width:0}
#sf-cart-v3 .xans-order-tabinfo .menu {display:flex;gap:28px;align-items:center;border-bottom:1px solid #d9dce1}
#sf-cart-v3 .xans-order-tabinfo .menu li {margin:0 0 -1px;border:0;float:none;list-style:none;width:auto}
#sf-cart-v3 .xans-order-tabinfo .menu a {display:block;color:var(--muted);font-size:16px;line-height:1.4;font-weight:500;padding:8px 2px 16px;background:none;border:0;border-bottom:2px solid transparent;text-decoration:none}
#sf-cart-v3 .xans-order-tabinfo .menu li.selected a {color:var(--ink);font-weight:700;border-bottom-color:var(--ink)}
#sf-cart-v3 .xans-order-tabinfo p {font-size:12px;color:var(--muted);margin-top:8px}
#sf-cart-v3 .sc-items .orderListArea {overflow:visible}
#sf-cart-v3 .orderListArea > .title {font-size:13px;padding:14px 0 2px;margin:0;border:none;background:none}
#sf-cart-v3 .orderListArea > .xans-order-normtitle {display:none}
#sf-cart-v3 .orderListArea > table,#sf-cart-v3 .sc-payment .total > table {display:block;border:0;background:none;width:100%;min-width:0;margin:0;border-collapse:collapse;box-shadow:none;border-radius:0;overflow:visible}
#sf-cart-v3 .orderListArea > table {display:flex;flex-direction:column}
#sf-cart-v3 :is(.orderListArea,.total) > table > :is(caption,colgroup),#sf-cart-v3 .orderListArea > table > thead th:not(:first-child) {display:none}
#sf-cart-v3 .orderListArea > table > :is(thead,tbody,tfoot), #sf-cart-v3 .orderListArea > table > thead > tr,#sf-cart-v3 .orderListArea > table > tfoot > tr {display:block;width:100%;margin:0;padding:0;background:none;border:none}
#sf-cart-v3 .orderListArea > table > thead th:first-child {display:block;background:none;padding:16px 0;border:0;border-bottom:1px solid var(--line);text-align:left;width:100%;height:auto}
#sf-cart-v3 .sc-check {display:inline-flex;align-items:center;gap:10px;color:#383e45;font-size:14px;font-weight:600;cursor:pointer;vertical-align:middle}
#sf-cart-v3 .orderListArea input[type=checkbox] {appearance:auto!important;width:18px;height:18px;margin:0;accent-color:var(--accent);cursor:pointer;vertical-align:middle}
#sf-cart-v3 .orderListArea > table > tbody > tr {
 display:grid;position:relative;grid-template-columns:18px 116px minmax(0,1fr) auto;
 grid-template-areas:"check image name price" ". image name discount" ". image name points" ". image shipping shipping" ". image qty actions";
 gap:0 16px;align-items:start;padding:24px 0;border-bottom:1px solid var(--line);background:white;min-width:0
}
#sf-cart-v3 .orderListArea > table > tbody > tr > td {display:block;min-width:0;height:auto;border:0;padding:0;margin:0;text-align:left;background:none;line-height:1.55;font-size:14px;vertical-align:top;overflow-wrap:anywhere}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:first-child {grid-area:check;padding-top:2px}
#sf-cart-v3 .orderListArea td.thumb {grid-area:image}
#sf-cart-v3 .orderListArea td.thumb a {display:block}
#sf-cart-v3 .orderListArea td.thumb img {width:100%;height:auto;aspect-ratio:1;object-fit:cover;max-width:none;border-radius:10px;border:1px solid #0000000a;background:#fafafa;display:block}
#sf-cart-v3 .orderListArea td.left {grid-area:name}
#sf-cart-v3 .orderListArea td.left .name, #sf-cart-v3 .orderListArea .name a {font-size:16px;line-height:1.5;font-weight:700;color:var(--ink);word-break:keep-all;overflow-wrap:anywhere;letter-spacing:-.035em}
#sf-cart-v3 .orderListArea .option {margin:6px 0 0}
#sf-cart-v3 .orderListArea .option li {list-style:none;margin:0;background:none;border:none;padding:0;font-size:13px;line-height:1.55;color:var(--muted)}
#sf-cart-v3 .orderListArea .option a {text-decoration:underline}
#sf-cart-v3 .sc-items:not(:has(.xans-order-tabinfo li:nth-child(2).selected)) :is(.sc-weight,.xans-order-weight) {display:none}
#sf-cart-v3 .sc-weight,#sf-cart-v3 .xans-order-weight {font-size:12px;color:var(--muted)}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(5) {grid-area:price;text-align:right;font-size:18px;line-height:1.3;white-space:nowrap}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(5) strong {font-size:inherit;color:var(--ink);font-weight:750}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(6) {grid-area:discount;text-align:right;color:var(--accent);font-size:13px}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(7) {grid-area:points;text-align:right;color:var(--muted);font-size:12px}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(6) strong {color:var(--accent)}
#sf-cart-v3 .sc-dash {display:none!important}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(8) {grid-area:shipping;justify-self:end}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(9):not(.button) {grid-area:shipping;justify-self:start}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:is(:nth-child(8),:nth-child(9):not(.button)) {color:var(--muted);font-size:12px;margin:10px 0 0;max-width:59%}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(8) {max-width:39%;text-align:right}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(9):not(.button):before {content:"배송비 ";font-weight:500}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(9) p {display:inline;margin-right:5px}
#sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(9) p br {display:none}
#sf-cart-v3 .orderListArea > table > tbody > tr > td.center {grid-area:qty;align-self:end;display:flex;align-items:center;margin-top:18px}
#sf-cart-v3 .orderListArea td.center > span:not(.displaynone) {display:inline-flex;align-items:center;gap:6px}
#sf-cart-v3 .sc-items .ec-base-qty {display:inline-flex;width:auto;align-items:center;position:static;border:1px solid #d8dce0;border-radius:6px;overflow:hidden;padding:0;height:36px;background:white;vertical-align:middle}
#sf-cart-v3 .sc-items .ec-base-qty input {order:2;text-align:center;font-size:14px;line-height:34px;width:38px;height:34px;background:white;border:0;border-left:1px solid #eee;border-right:1px solid #eee;border-radius:0;padding:0;margin:0;color:var(--ink)}
#sf-cart-v3 .sc-items .ec-base-qty a {order:3;position:relative;inset:auto;display:grid;place-items:center;height:34px;width:33px;background:none;color:var(--ink);text-decoration:none}
#sf-cart-v3 .sc-items .ec-base-qty a:has(.down) {order:1}
#sf-cart-v3 .sc-items .ec-base-qty img {position:absolute;inset:0;opacity:0;width:100%;height:100%}
#sf-cart-v3 .sc-items .ec-base-qty a:before {content:"+";font:18px/1 Arial}
#sf-cart-v3 .sc-items .ec-base-qty a:has(.down):before {content:"−"}
#sf-cart-v3 .orderListArea > table > tbody > tr > td.button {grid-area:actions;display:flex;gap:6px;align-self:end;justify-content:flex-end;margin-top:18px}
#sf-cart-v3 .sc-items td.button a:has(>span.displaynone) {display:none!important}
#sf-cart-v3 .sc-items :is(td.button,td.center,.xans-order-selectorder) a:where(:not(.ec-base-qty a)) {margin:0;display:inline-flex;align-items:center;justify-content:center;padding:0;line-height:1.2;text-decoration:none;width:auto;height:auto;border:0;background:none}
#sf-cart-v3 .sc-items .ec-base-qty > a {flex:0 0 36px;width:36px;height:34px}
#sf-cart-v3 .sc-items .ec-base-qty > a:hover {background:var(--soft)}
#sf-cart-v3 .sc-items .ec-base-qty > a:focus-visible {outline-offset:-3px}
#sf-cart-v3 .sc-items td.button a:last-child {order:-1}
#sf-cart-v3 .sc-payment h3,#sf-cart-v3 .xans-order-basketguide h3 {font-family:inherit!important;font-weight:700!important}
#sf-cart-v3 .xans-order-selectorder.sc-folded .gLeft a:nth-of-type(n+3),
#sf-cart-v3 .xans-order-selectorder.sc-folded .gRight a:nth-of-type(n+2) {display:none}
#sf-cart-v3 .xans-order-selectorder .sc-manage {margin-left:auto;background:white;color:#49535c;cursor:pointer;border:none;font:inherit;font-size:13px;padding:8px 6px}
#sf-cart-v3 .sc-manage:after {content:"";display:inline-block;vertical-align:3px;margin-left:9px;width:6px;height:6px;border:solid currentColor;border-width:0 1px 1px 0;transform:rotate(45deg)}
#sf-cart-v3 .sc-manage[aria-expanded=true]:after {transform:rotate(225deg);vertical-align:0}
#sf-cart-v3 .sc-manage:hover {color:var(--accent)}
#sf-cart-v3 .sc-items :is(td.button,td.center,.xans-order-selectorder) a > span {display:inline-flex;align-items:center;justify-content:center;min-width:0;width:auto;height:36px;padding:0 13px;font-size:13px;font-weight:500;border:1px solid #d8dce0;border-radius:6px;color:#394047;background:#fff;white-space:nowrap;margin:0}
#sf-cart-v3 .sc-items td.button a:has(.color_btn) {order:3}
#sf-cart-v3 .sc-items td.button .color_btn:not(.displaynone) {background:#30353a;border-color:#30353a;color:white}
#sf-cart-v3 .sc-items td.button a:last-child span {border-color:transparent;color:var(--muted);padding:0 6px}
#sf-cart-v3 .sc-items :is(td.button,td.center,.xans-order-selectorder) a:hover>span {border-color:#646970}
#sf-cart-v3 .orderListArea > table > tfoot {order:4}
#sf-cart-v3 .orderListArea > table > tfoot > tr > td {display:block;border:none;background:var(--soft);color:#525961;padding:14px 16px;text-align:right;font-size:13px;line-height:1.7;border-radius:0 0 8px 8px}
#sf-cart-v3 .orderListArea tfoot .gLeft {float:left}
#sf-cart-v3 .orderListArea tfoot :is(.txtEm,.txt18) {font-size:14px;color:var(--ink)}
#sf-cart-v3 .sc-items .xans-order-basketpriceinfoguide {font-size:13px;color:var(--muted);margin-top:15px}
#sf-cart-v3 .sc-items .xans-order-basketpriceinfoguide .info {font-size:13px;color:var(--muted);padding:0;background:none}
#sf-cart-v3 .sc-items .xans-order-selectorder,#sf-cart-v3 .xans-order-selectorder :is(.gLeft,.gRight) {display:flex;align-items:center;flex-wrap:wrap;justify-content:space-between;gap:6px;float:none}
#sf-cart-v3 .sc-items .xans-order-selectorder {padding:16px 0;gap:8px}
#sf-cart-v3 .xans-order-selectorder:before,#sf-cart-v3 .xans-order-selectorder:after,#sf-cart-v3 .xans-order-selectorder .text {display:none}
#sf-cart-v3 .sc-items .xans-order-selectorder a>span {font-size:12px;padding:0 9px;height:32px;color:#505861}

#sf-cart-v3 .sc-payment {position:sticky;top:88px;border:1px solid #dee1e5;border-radius:16px;background:#fff;padding:24px;min-width:0;box-shadow:0 6px 22px rgba(24,31,44,.045)}
#sf-cart-v3 .sc-payment h3 {display:block;font-size:20px;line-height:1.4;letter-spacing:-.04em;color:var(--ink);font-weight:700;margin:0 0 18px}
#sf-cart-v3 .sc-payment .total {margin:0;padding:0;background:none;border:none;box-shadow:none;overflow:visible}
#sf-cart-v3 .sc-payment .total > table {display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;border-top:1px solid var(--line);padding-top:13px}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody),
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr {display:contents}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr>:is(th,td) {display:flex;align-items:center;border:0;background:none;width:auto;min-width:0;padding:7px 0;line-height:1.55;height:auto}
#sf-cart-v3 .sc-payment .total > table > thead > tr > th {grid-column:1;justify-content:start;text-align:left;font-size:14px;color:#535962}
#sf-cart-v3 .sc-payment .total > table > thead > tr > th strong {font-weight:500;font-size:inherit}
#sf-cart-v3 .sc-payment .total > table > tbody > tr > td {grid-column:2;justify-content:end;text-align:right;font-size:15px;color:var(--ink)}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr>:nth-child(1) {grid-row:1}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr>:nth-child(2) {grid-row:2}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr>:nth-child(3) {grid-row:3}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr>:nth-child(4) {grid-row:4}
#sf-cart-v3 .sc-payment .total > table > tbody > tr > td > .box {width:auto;margin:0;padding:0;border:0;height:auto;font-size:inherit;color:inherit;line-height:inherit}
#sf-cart-v3 .sc-payment .total .box :is(.txt23,strong) {font-size:inherit;color:inherit;font-weight:650;line-height:inherit}
#sf-cart-v3 .sc-payment .total > table > :is(thead,tbody)>tr>:last-child {grid-row:5;border-top:1px solid var(--line);padding:20px 0 0;margin:13px 0 0;font-weight:700;color:var(--ink);line-height:32px;font-size:16px}
#sf-cart-v3 .sc-payment .total > table > thead > tr > th:last-child strong {font-weight:700}
#sf-cart-v3 .sc-payment .total > table > tbody > tr > td:last-child {font-size:22px;color:var(--accent);letter-spacing:-.045em}
#sf-cart-v3 .sc-payment .total > table > tbody > tr > td:last-child .box strong:first-child {display:none}
#sf-cart-v3 .sc-payment .total > table > tbody > tr > td:last-child .box strong {font-weight:750}
#sf-cart-v3 .sc-payment .xans-order-totalorder {display:flex;flex-direction:column;gap:10px;align-items:stretch;width:100%;margin:24px 0 0;position:static;padding:0;border:0;background:none;box-shadow:none;float:none}
#sf-cart-v3 .sc-payment .xans-order-totalorder:before,#sf-cart-v3 .sc-payment .xans-order-totalorder:after {display:none}
#sf-cart-v3 .xans-order-totalorder > a {display:block;padding:0;margin:0;width:100%;background:none;border:0;text-decoration:none;height:auto}
#sf-cart-v3 .xans-order-totalorder > a > span {display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:650;letter-spacing:-.02em;height:52px;width:100%;border:1px solid #d1d5db;margin:0;padding:0;color:#272d32;background:white;border-radius:8px}
#sf-cart-v3 .xans-order-totalorder > a:hover > span {border-color:#23272b}
#sf-cart-v3 .xans-order-totalorder > a > span.color_btn {background:var(--accent);color:white;border-color:var(--accent)}
#sf-cart-v3 .xans-order-totalorder > a:hover > span.color_btn {background:#891723}
#sf-cart-v3 .xans-order-totalorder > .gRight {float:none;order:5;position:static;margin:2px auto 0}
#sf-cart-v3 .xans-order-totalorder > .gRight span {display:inline;height:auto;margin:0;padding:0;font-size:13px;background:none;border:none;color:#545b64;font-weight:500}
#sf-cart-v3 .xans-order-totalorder > .gRight span:after {content:" →"}
#sf-cart-v3 #NaverChk_Button:empty {display:none}
#sf-cart-v3 #NaverChk_Button {width:100%!important;float:none!important;margin:8px 0 0!important;min-width:0;container:cart-pay / inline-size}
#sf-cart-v3 #NaverChk_Button .npay_storebtn_bx,#sf-cart-v3 #NaverChk_Button .npay_button_box {width:100%!important;min-width:0!important;max-width:100%!important;padding-inline:0!important;box-sizing:border-box!important;height:auto!important}
#sf-cart-v3 #NaverChk_Button .npay_button {width:auto!important;height:auto!important;zoom:1.15!important}
#sf-cart-v3 #NaverChk_Button .npay_btn_list {width:100%!important;table-layout:fixed!important}
#sf-cart-v3 #NaverChk_Button .npay_btn_item:not(.btn_width),#sf-cart-v3 #NaverChk_Button .npay_btn_pay,#sf-cart-v3 #NaverChk_Button .npay_event {width:auto!important}
@container cart-pay (max-width:279px) {#sf-cart-v3 #NaverChk_Button .npay_button {zoom:1!important}}
@container cart-pay (min-width:300px) {#sf-cart-v3 #NaverChk_Button .npay_button {zoom:1.24!important}}
#sf-cart-v3 .sc-columns:has(.xans-order-empty:not(.displaynone)) {display:block}
#sf-cart-v3 .sc-columns:has(.xans-order-empty:not(.displaynone)) .sc-payment {display:none}
#sf-cart-v3 .sc-items .xans-order-empty {padding:0;min-height:0}
#sf-cart-v3 .sc-blank {display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fafafa;border-radius:14px;margin:20px 0 0;padding:64px 0;gap:18px;text-align:center}
#sf-cart-v3 .sc-blank svg {color:#949aa2}
#sf-cart-v3 .sc-blank p {font-size:18px;font-weight:600;color:var(--ink)}
#sf-cart-v3 .sc-blank a {font-size:15px;font-weight:600;color:white;background:var(--accent);border-radius:8px;padding:13px 38px;text-decoration:none}
#sf-cart-v3 .xans-order-basketguide {clear:both;padding:0;margin:52px 0 0;background:none;border:0;border-radius:0;box-shadow:none}
#sf-cart-v3 .xans-order-basketguide h3 {font-size:18px;font-weight:700;color:var(--ink);margin:0 0 14px;border:none;padding:0;background:none}
#sf-cart-v3 .xans-order-basketguide .inner {background:none;border:none;border-top:1px solid #dcdfe3;padding:0;margin:0}
#sf-cart-v3 .xans-order-basketguide details {border-bottom:1px solid var(--line)}
#sf-cart-v3 .xans-order-basketguide summary {list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;padding:17px 6px;font-size:14px;font-weight:550;color:#373d45}
#sf-cart-v3 summary::-webkit-details-marker {display:none}
#sf-cart-v3 .xans-order-basketguide summary:after {content:"";width:8px;height:8px;border-right:1.5px solid #626973;border-bottom:1.5px solid #626973;transform:rotate(45deg);margin:0 6px 4px}
#sf-cart-v3 .xans-order-basketguide details[open] summary:after {transform:rotate(225deg);margin-bottom:-3px}
#sf-cart-v3 .xans-order-basketguide ol {margin:0;padding:15px 20px 15px 35px;background:#f8f9fa}
#sf-cart-v3 .xans-order-basketguide li {list-style:disc;padding:2px 0;margin:0;font-size:13px;line-height:1.75;color:#535c66;background:none}
#sf-cart-v3 .xans-order-basketguide li:before {content:none}
@media(max-height:690px){#sf-cart-v3 .sc-payment {position:static}}
@media(min-width:901px) and (max-width:1439px){
 #sf-cart-v3 .sc-columns {padding-right:clamp(0px,calc(94px - (100vw - 1240px)/2),66px)}
 #sf-cart-v3 .sc-heading {padding-right:clamp(0px,calc(94px - (100vw - 1240px)/2),66px)}
}
@media(max-width:1100px){#sf-cart-v3 {width:calc(100% - 40px);padding-top:34px} #sf-cart-v3 .sc-payment {padding:20px}}
@media(max-width:900px){
 #sf-cart-v3 .sc-columns {grid-template-columns:minmax(0,1fr);gap:18px}
 #sf-cart-v3 .sc-payment {position:static}
 #sf-cart-v3 .sc-heading h2 {font-size:27px}
 #sf-cart-v3 .xans-order-basketguide {margin-top:32px}
}
@container cart-items (max-width:730px){
 #sf-cart-v3 .orderListArea > table > tbody > tr {grid-template-columns:18px 94px minmax(0,1fr) auto;gap:0 12px;grid-template-areas:"check image name price" ". image name discount" ". image name points" ". image shipping shipping" ". qty qty actions"}
 #sf-cart-v3 .orderListArea td.left .name,#sf-cart-v3 .orderListArea .name a {font-size:15px}
 #sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(5) {font-size:16px}
 #sf-cart-v3 .sc-items td.button a > span {padding:0 10px}
}
@container cart-items (max-width:520px){
 #sf-cart-v3 .orderListArea > table > tbody > tr {grid-template-columns:18px 82px minmax(0,1fr);gap:0 10px;padding:18px 0;grid-template-areas:"check image name" ". image price" ". image discount" ". image points" "shipping shipping shipping" "qty qty qty" "actions actions actions"}
 #sf-cart-v3 .orderListArea > table > tbody > tr > td:is(:nth-child(5),:nth-child(6),:nth-child(7)) {text-align:left}
 #sf-cart-v3 .orderListArea > table > tbody > tr > td:nth-child(5) {padding-top:7px;font-size:17px}
 #sf-cart-v3 .orderListArea > table > tbody > tr > td.center {margin-top:12px}
 #sf-cart-v3 .orderListArea > table > tbody > tr > td.button {margin-top:12px;justify-content:flex-start}
 #sf-cart-v3 .sc-items td.button a:last-child {margin-right:auto;order:-1}
 #sf-cart-v3 .sc-items td.button a>span {height:38px;padding:0 14px}
 #sf-cart-v3 .orderListArea > table > tfoot > tr > td {font-size:12px;padding:10px;text-align:left}
 #sf-cart-v3 .orderListArea tfoot .gLeft {display:block;float:none;margin-bottom:4px}
 #sf-cart-v3 .xans-order-tabinfo .menu {gap:18px}
 #sf-cart-v3 .xans-order-tabinfo .menu a {font-size:14px;padding:8px 0 12px}
 #sf-cart-v3 .xans-order-selectorder .gLeft {gap:5px}
 #sf-cart-v3 .sc-items .xans-order-selectorder a>span {font-size:12px;padding:0 7px}
}
@media(max-width:600px){
 #sf-cart-v3 {width:calc(100% - 32px);padding:24px 0 100px}
 #sf-cart-v3 .sc-heading {align-items:start;flex-direction:column;gap:14px;margin-bottom:22px}
 #sf-cart-v3 .sc-heading h2 {font-size:25px}
 #sf-cart-v3 .sc-heading li {gap:5px;font-size:12px}
 #sf-cart-v3 .sc-heading li+li:before {width:16px;margin:0 5px}
 #sf-cart-v3 .sc-heading b {width:20px;height:20px;font-size:11px}
 #sf-cart-v3 .sc-payment {padding:18px 15px;border-radius:12px}
 #sf-cart-v3 .sc-payment h3 {font-size:18px;margin-bottom:14px}
 #sf-cart-v3 .sc-payment .total > table > tbody > tr > td:last-child {font-size:20px}
 #sf-cart-v3 .sc-payment .xans-order-totalorder {margin-top:16px}
 #sf-cart-v3 .xans-order-basketguide summary {padding:15px 2px}
 #sf-cart-v3 .xans-order-basketguide ol {padding:12px 14px 12px 28px}
}"""

def edit(src):
    assert '<div module="Order_BasketPackage">' in src and 'sf-service--basket' in src and 'sf-cart-v3' not in src
    a=src.index('<div class="path">')
    b=src.index('<!-- 장바구니 모듈 Package -->')
    head="""<header class="sc-heading">
    <h2>장바구니</h2>
    <ol aria-label="주문 진행 단계">
        <li aria-current="step"><b>1</b>장바구니</li>
        <li><b>2</b>주문/결제</li>
        <li><b>3</b>주문 완료</li>
    </ol>
</header>
"""
    s=src[:a]+head+src[b:]
    def one(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError('marker '+old[:40])
        s=s.replace(old,new)
    one('<main class="sf-service sf-service--basket">','<main id="sf-cart-v3" class="sf-service sf-service--basket">')
    one('<!-- 탭 -->','<div class="sc-columns">\n<section class="sc-items" aria-label="담은 상품">\n    <!-- 탭 -->')
    one('<!-- 총 주문금액 : 국내배송상품 -->','''</section>
    <aside class="sc-payment" aria-label="결제 요약">
    <h3>결제 요약</h3>
    <!-- 총 주문금액 : 국내배송상품 -->''')
    pos=s.index('<!-- //장바구니 모듈 Package -->')
    end=s.rindex('</div>',0,pos)
    s=s[:end]+'    </aside>\n    </div>\n'+s[end:]
    one('<p id="font_bold">장바구니가 비어 있습니다.</p>','''<div class="sc-blank">
        <svg aria-hidden="true" viewBox="0 0 48 48" width="52" height="52" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 15h32l2 27H6z"/><path d="M17 21V12a7 7 0 0 1 14 0v9"/></svg>
        <p>장바구니가 비어 있습니다.</p>
        <a href="/product/list.html?cate_no=23">상품 둘러보기</a>
    </div>''')
    for name in ('장바구니 이용안내','무이자할부 이용안내'):
        start=s.index('<h4>'+name+'</h4>',s.index('module="Order_BasketGuide"'))
        end=s.index('</ol>',start)+5
        s=s[:start]+'<details><summary>'+name+'</summary>'+s[s.index('</h4>',start)+5:end]+'</details>'+s[end:]
    one('>삭제하기</span>', '>선택 삭제</span>')
    one('>해외배송 장바구니로 이동</span>','>해외 장바구니로 이동</span>')
    one('>장바구니비우기</span>','>장바구니 비우기</span>')
    one('>전체상품주문</span>', '>전체 상품 주문하기</span>')
    one('>선택상품주문</span>', '>선택 상품 주문하기</span>')
    one('>쇼핑계속하기</span>', '>쇼핑 계속하기</span>')
    one('할인 적용 금액은 주문서작성의 결제예정금액에서 확인 가능합니다.','최종 할인 금액은 주문서에서 확인해 주세요.')
    one('[쇼핑계속하기]','[쇼핑 계속하기]')
    s=s.replace('>관심상품등록</span>','>관심상품</span>')
    s=s.replace('class="gBlank5 {$product_weight_display|display}"','class="gBlank5 sc-weight {$product_weight_display|display}"')
    s=s.replace('<th scope="col"><input type="checkbox" onclick=\'', '<th scope="col"><label class="sc-check"><input type="checkbox" onclick=\'')
    s=s.replace("{$chk_basketlist}' /></th>","{$chk_basketlist}' />전체 선택</label></th>")
    assert s.count('class="sc-check"')==s.count('전체 선택</label>')==7
    assert re.findall(r'\{\$[^}]+\}',src)==re.findall(r'\{\$[^}]+\}',s)
    assert re.findall(r'(?:module|onclick|link-login|link-order)="[^"]*"',src)==re.findall(r'(?:module|onclick|link-login|link-order)="[^"]*"',s)
    css=STYLE
    assert '<' not in css
    patch="""<script>
(function(){
  var root=document.getElementById('sf-cart-v3');
  if(!root)return;
  // Keep the chat launcher and messages. Suppress only the automatic label in the basket.
  var checks=0;
  function quietCart(){
    var host=document.querySelector('#ch-plugin-entry > div');
    var shadow=host && host.shadowRoot;
    if(shadow){
      if(shadow.querySelector('style[data-sf-cart]'))return;
      var rule=document.createElement('style');
      rule.setAttribute('data-sf-cart','');
      rule.textContent='article[role="dialog"][class*="BubblePopupLayer"]:has(button[class*="LabelButton__LabelButton"]){display:none!important}';
      shadow.appendChild(rule);
    }else if(++checks<40){
      setTimeout(quietCart,350);
    }
  }
  quietCart();
  root.querySelectorAll('.xans-order-selectorder').forEach(function(bar){
    var toggle=document.createElement('button');
    toggle.type='button';
    toggle.className='sc-manage';
    toggle.textContent='장바구니 관리';
    toggle.setAttribute('aria-expanded','false');
    toggle.addEventListener('click',function(){
      toggle.setAttribute('aria-expanded',String(!bar.classList.toggle('sc-folded')));
    });
    bar.appendChild(toggle);
    bar.classList.add('sc-folded');
  });
  function refresh(){
    root.querySelectorAll('.orderListArea > table > tbody > tr').forEach(function(row){
      var name=row.querySelector('.name');
      if(!name)return;
      var title=name.textContent.trim();
      var check=row.querySelector('input[type=checkbox]');
      var qty=row.querySelector('.ec-base-qty input');
      if(check)check.setAttribute('aria-label',title+' 선택');
      if(qty)qty.setAttribute('aria-label',title+' 수량');
      [5,6].forEach(function(i){
        var cell=row.cells[i];
        if(!cell)return;
        var text=cell.innerText.trim();
        if(!cell.classList.contains('sc-dash')&&text==='-')cell.classList.add('sc-dash');
      });
    });
  }
  refresh();
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',refresh,{once:true});
})();
</script>"""
    s=s.rstrip()+'\n'+patch
    return s.rstrip()+'\n<style>\n'+css+'\n</style>\n'

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3 or not __debug__:
        raise SystemExit("python basket_v3.py original.html proposed.html")
    result=edit(Path(sys.argv[1]).read_text("utf-8"))
    with Path(sys.argv[2]).open("x",encoding="utf-8",newline="") as dest:
        dest.write(result)
