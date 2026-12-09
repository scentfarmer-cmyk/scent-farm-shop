/* SCENT FARM store skin — behaviour (banner slides, price layout, cart, sticky bar).
   Works on the Cafe24 skin and on the static preview. No libraries needed. */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function toNum(text) {
    var m = String(text || '').replace(/,/g, '').match(/\d+/);
    return m ? parseInt(m[0], 10) : 0;
  }
  function won(n) { return n.toLocaleString('ko-KR') + '원'; }

  /* ---------- banner slides ---------- */
  function initHero() {
    var hero = $('.sf-hero');
    if (!hero) return;
    document.body.classList.add('sf-home');
    var slides = $all('.sf-hero__slide', hero);
    var dotsBox = $('.sf-hero__dots', hero);
    var playBtn = $('.sf-play', hero);
    var i = 0, timer = null, playing = !reduce;
    var SLIDE_MS = 7000;

    var dots = slides.map(function (_, k) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'sf-dot';
      b.setAttribute('aria-label', (k + 1) + '번째 배너 보기');
      b.innerHTML = '<span></span>';
      b.addEventListener('click', function () { show(k); restart(); });
      if (dotsBox) dotsBox.appendChild(b);
      return b;
    });

    function videos() { return $all('video', hero); }
    function show(k) {
      i = (k + slides.length) % slides.length;
      slides.forEach(function (s, j) {
        var on = j === i;
        s.classList.toggle('is-active', on);
        s.setAttribute('aria-hidden', on ? 'false' : 'true');
        var v = $('video', s);
        if (v) {
          if (on && playing) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
          else if (!on) { v.pause(); }
        }
      });
      dots.forEach(function (d, j) { d.setAttribute('aria-current', j === i ? 'true' : 'false'); });
    }
    function restart() {
      clearInterval(timer);
      if (playing && slides.length > 1) timer = setInterval(function () { show(i + 1); }, SLIDE_MS);
    }
    function setPlaying(on) {
      playing = on;
      if (playBtn) {
        playBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
        playBtn.setAttribute('aria-label', on ? '배너 자동 넘김 정지' : '배너 자동 넘김 재생');
      }
      videos().forEach(function (v) { if (!on) v.pause(); });
      if (on) show(i);
      restart();
    }
    if (playBtn) playBtn.addEventListener('click', function () { setPlaying(!playing); });
    if (slides.length < 2 && dotsBox) dotsBox.hidden = true;
    // a missing video file falls back to its slot note
    videos().forEach(function (v) {
      v.addEventListener('error', function () { v.closest('.sf-hero__slide').classList.add('is-empty'); }, true);
    });
    show(0);
    setPlaying(playing);

    // snow for the Christmas season
    var snow = $('.sf-snow', hero);
    if (snow && !reduce && document.body.classList.contains('sf-season-xmas')) {
      var html = '';
      for (var k = 0; k < 50; k++) {
        var size = 2 + ((k * 7) % 5);
        html += '<i style="left:' + ((k * 29) % 100) + '%;width:' + size + 'px;height:' + size + 'px;opacity:' +
          (0.4 + ((k * 13) % 6) / 10).toFixed(2) + ';animation-duration:' + (9 + ((k * 11) % 8)) + 's;animation-delay:-' +
          ((k * 17) % 14) + 's"></i>';
      }
      snow.innerHTML = html;
    }
  }

  /* ---------- mobile search toggle ---------- */
  function initSearch() {
    var form = $('.sf-search');
    if (!form) return;
    var input = $('input', form);
    form.addEventListener('submit', function (e) {
      var mobile = window.matchMedia('(max-width: 767px)').matches;
      if (mobile && !form.classList.contains('is-open')) {
        e.preventDefault();
        form.classList.add('is-open');
        input.focus();
        return;
      }
      if (!input.value.trim()) { e.preventDefault(); input.focus(); }
    });
    input.addEventListener('blur', function () {
      if (!input.value.trim()) setTimeout(function () { form.classList.remove('is-open'); }, 150);
    });
  }

  /* ---------- compact bar after the banner ---------- */
  function initSticky() {
    var bar = $('.sf-sticky'), hero = $('.sf-hero') || $('.sf-header');
    if (!bar || !hero || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (entries) {
      var off = !entries[0].isIntersecting;
      bar.classList.toggle('is-on', off);
      var fl = $('.sf-float'); if (fl) fl.classList.toggle('is-on', off);
      bar.setAttribute('aria-hidden', off ? 'false' : 'true');
      $all('a, button', bar).forEach(function (el) { el.tabIndex = off ? 0 : -1; });
    }, { rootMargin: '-120px 0px 0px 0px' }).observe(hero);
  }

  /* ---------- price layout: Cafe24 prints "title : value" rows; show strike + rate + price ---------- */
  function initPrices(root) {
    // Cafe24 may print one spec <ul> per row instead of one <li> per row, so read every list in the card together
    $all('.sf-card', root).forEach(function (card) {
      var uls = $all('.sf-card__spec:not(.is-read)', card);
      if (!uls.length) return;
      var ul = uls[0];
      var orig = 0, sale = 0, best = 0, summary = '';
      uls.forEach(function (list) { $all('li', list).forEach(function (li) {
        var t = li.querySelector('.title');
        var title = (t ? t.textContent : '').replace(/[:\s]/g, '');
        var full = li.textContent.replace(/\s+/g, ' ');
        var value = t ? full.replace(t.textContent.replace(/\s+/g, ' '), '') : full;
        if (/소비자가/.test(title)) orig = toNum(value);
        else if (/할인|최적/.test(title)) best = best || toNum(value);
        else if (/판매가/.test(title)) sale = toNum(value);
        else if (/요약/.test(title)) summary = value.replace(/^[\s:]+/, '').trim();
      }); });
      if (!sale && !best) return; // nothing to rebuild (sold out text, member-only price, etc.)
      var now = best || sale;
      var was = orig > now ? orig : (best && sale > best ? sale : 0);
      var box = document.createElement('div');
      box.className = 'sf-price';
      var html = '';
      if (was) html += '<span class="sf-price__orig"><span class="sf-sr">정가 </span>' + won(was) + '</span>';
      html += '<span class="sf-price__row">';
      if (was) html += '<span class="sf-price__rate">' + Math.floor((was - now) / was * 100) + '%</span>';
      html += '<span class="sf-price__now"><span class="sf-sr">판매가 </span>' + won(now) + '</span>';
      if (best && best < sale) html += '<span class="sf-price__note">최적할인가</span>';
      html += '</span>';
      if (summary) html += '<span class="sf-price__note">' + summary.replace(/</g, '&lt;') + '</span>';
      box.innerHTML = html;
      ul.parentNode.insertBefore(box, ul);
      uls.forEach(function (list) { list.classList.add('is-read'); });
    });
  }

  /* ---------- cart button on each card ---------- */
  var toastEl;
  function toast(msg) {
    if (!toastEl) {
      toastEl = document.createElement('div');
      toastEl.className = 'sf-toast';
      toastEl.setAttribute('role', 'status');
      document.body.appendChild(toastEl);
    }
    toastEl.textContent = msg;
    toastEl.classList.add('is-on');
    clearTimeout(toastEl._t);
    toastEl._t = setTimeout(function () { toastEl.classList.remove('is-on'); }, 2200);
  }
  function initCart(root) {
    $all('.sf-card__cart', root).forEach(function (btn) {
      if (btn._sf) return;
      btn._sf = true;
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        var no = parseInt(btn.getAttribute('data-no'), 10);
        var cafe = window.CAPP_SHOP_NEW_PRODUCT_OPTIONSELECT;
        if (cafe && typeof cafe.selectOptionCommon === 'function' && no) {
          // Cafe24 opens its own option picker when the product has options
          cafe.selectOptionCommon(no, 1, 'basket', '');
          return;
        }
        if (document.documentElement.hasAttribute('data-sf-preview')) {
          btn.classList.add('is-done');
          toast('장바구니에 담았어요 (미리보기)');
          setTimeout(function () { btn.classList.remove('is-done'); }, 1600);
          return;
        }
        var link = btn.closest('.sf-card').querySelector('a[href]');
        if (link) window.location.href = link.href;
      });
    });
  }

  /* ---------- floating: share + top ---------- */
  function initFloat() {
    var share = $('.sf-share');
    if (share) share.addEventListener('click', function () {
      var data = { title: document.title, url: window.location.href };
      if (navigator.share) { navigator.share(data).catch(function () {}); return; }
      if (navigator.clipboard) navigator.clipboard.writeText(data.url).then(function () { toast('주소를 복사했어요'); });
    });
  }

  window.SF = { refresh: function (root) { initPrices(root); initCart(root); } };

  function boot() {
    initHero(); initSearch(); initSticky(); initFloat();
    window.SF.refresh(document);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
