/* ALMAS PHARMA — site behaviour (no dependencies) */
(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.remove('no-js');

  var DOC_LANG = document.documentElement.getAttribute('data-lang') || document.documentElement.lang || 'ar';
  function pickField(obj, key, lang) {
    var sfx = lang === 'en' ? '_en' : '';
    var full = key + sfx;
    if (obj.more) {
      if (typeof obj.more[full] !== 'undefined') return obj.more[full];
      if (typeof obj.more[key] !== 'undefined') return obj.more[key];
    }
    if (typeof obj[full] !== 'undefined') return obj[full];
    return obj[key] || '';
  }
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- sticky header ---------- */
  var header = $('.site-header');
  var toTop = $('.to-top');
  var lastY = -1;
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (y === lastY) return;
    lastY = y;
    if (header) header.classList.toggle('is-stuck', y > 8);
    if (toTop) toTop.classList.toggle('is-visible', y > 600);
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- mega menu ---------- */
  var navItems = $$('.nav__item.has-mega');
  function closeAll(except) {
    navItems.forEach(function (item) {
      if (item === except) return;
      var btn = $('.nav__link', item), panel = $('.mega', item);
      if (panel) panel.classList.remove('is-open');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    });
  }
  navItems.forEach(function (item) {
    var btn = $('.nav__link', item), panel = $('.mega', item);
    if (!btn || !panel) return;
    var timer;
    function open() {
      closeAll(item);
      panel.classList.add('is-open');
      btn.setAttribute('aria-expanded', 'true');
    }
    function close() {
      panel.classList.remove('is-open');
      btn.setAttribute('aria-expanded', 'false');
    }
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      if (panel.classList.contains('is-open')) { close(); } else { open(); }
    });
    item.addEventListener('mouseenter', function () { clearTimeout(timer); open(); });
    item.addEventListener('mouseleave', function () { timer = setTimeout(close, 160); });
    item.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); btn.focus(); }
    });
  });
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.nav__item.has-mega')) closeAll(null);
  });

  /* ---------- mobile drawer ---------- */
  var drawer = $('#drawer');
  var drawerBtn = $('.nav-toggle');
  function setDrawer(open) {
    if (!drawer) return;
    drawer.classList.toggle('is-open', open);
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    if (drawerBtn) drawerBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.classList.toggle('is-locked', open);
    if (open) {
      var first = drawer.querySelector('a,button,summary');
      if (first) first.focus();
    } else if (drawerBtn) { drawerBtn.focus(); }
  }
  if (drawerBtn) {
    drawerBtn.addEventListener('click', function () {
      setDrawer(!drawer.classList.contains('is-open'));
    });
  }
  if (drawer) {
    $$('[data-drawer-close]', drawer).forEach(function (el) {
      el.addEventListener('click', function () { setDrawer(false); });
    });
  }

  /* ---------- search ---------- */
  var search = $('#search');
  var searchBtn = $('[data-search-open]');
  var searchInput = search ? $('.search__input', search) : null;
  var searchList = search ? $('.search__results', search) : null;
  var index = null, indexPromise = null;

  function loadIndex() {
    if (indexPromise) return indexPromise;
    indexPromise = fetch('../search-index.json')
      .then(function (r) { return r.ok ? r.json() : []; })
      .then(function (d) { index = d; return d; })
      .catch(function () { index = []; return []; });
    return indexPromise;
  }
  function openSearch() {
    if (!search) return;
    search.classList.add('is-open');
    search.setAttribute('aria-hidden', 'false');
    document.body.classList.add('is-locked');
    loadIndex();
    if (searchInput) { searchInput.value = ''; searchInput.focus(); }
    renderResults('');
    loadIndex().then(function () {
      if (searchInput) renderResults(searchInput.value);
    });
  }
  function closeSearch() {
    if (!search) return;
    search.classList.remove('is-open');
    search.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('is-locked');
    if (searchBtn) searchBtn.focus();
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c];
    });
  }
  function renderResults(q) {
    if (!searchList) return;
    var items = index || [];
    var langPrefix = DOC_LANG + '/';
    var term = q.trim().toLowerCase();
    var out = items.filter(function (it) {
      if (!it || !it.url) return false;
      if (it.url.indexOf(langPrefix) !== 0) return false;
      if (!term) return true;
      return (it.title + ' ' + (it.description || '')).toLowerCase().indexOf(term) > -1;
    }).slice(0, 12);
    if (!term) out = out.slice(0, 6);
    if (!out.length) {
      searchList.innerHTML = '<li class="search__empty">لا توجد نتائج مطابقة</li>';
      return;
    }
    searchList.innerHTML = out.map(function (it) {
      var url = it.url.replace(/^[a-z]{2}\//, '');
      return '<li><a href="' + esc(url) + '"><b>' + esc(it.title) + '</b><span>' + esc(it.description || '') + '</span></a></li>';
    }).join('');
  }
  if (searchBtn) searchBtn.addEventListener('click', openSearch);
  if (search) {
    $$('[data-search-close]', search).forEach(function (el) { el.addEventListener('click', closeSearch); });
    search.addEventListener('click', function (e) { if (e.target === search) closeSearch(); });
    if (searchInput) {
      searchInput.addEventListener('input', function () { renderResults(searchInput.value); });
    }
  }
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (search && search.classList.contains('is-open')) closeSearch();
    else if (drawer && drawer.classList.contains('is-open')) setDrawer(false);
    else closeAll(null);
  });
  document.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); openSearch(); }
  });

  /* ---------- reveal ---------- */
  var reveals = $$('.reveal');
  if (reveals.length) {
    if (reduce || !('IntersectionObserver' in window)) {
      reveals.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
      reveals.forEach(function (el) { io.observe(el); });
      /* fail-safe: if IntersectionObserver is throttled or never fires,
         content must never stay invisible */
      setTimeout(function () {
        if (!document.querySelector('.reveal.is-in')) {
          reveals.forEach(function (el) { el.classList.add('is-in'); });
        }
      }, 3000);
    }
  }

  /* ---------- accordion: one open per group ---------- */
  $$('.accordion').forEach(function (group) {
    $$('details', group).forEach(function (d) {
      d.addEventListener('toggle', function () {
        if (!d.open) return;
        $$('details', group).forEach(function (o) { if (o !== d) o.open = false; });
      });
    });
  });

  /* ---------- year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- forms ---------- */
  var MESSAGES = {
    ar: {
      required: 'هذا الحقل مطلوب',
      email: 'أدخل بريدًا إلكترونيًا صحيحًا',
      sending: 'جارٍ الإرسال…',
      ok: 'تم استلام طلبك بنجاح. سنتواصل معك قريبًا.',
      err: 'تعذّر الإرسال. حاول مرة أخرى أو تواصل معنا عبر واتساب.',
      short: 'الرسالة قصيرة جدًا'
    },
    en: {
      required: 'This field is required',
      email: 'Enter a valid email address',
      sending: 'Sending…',
      ok: 'Your request has been received. We will contact you shortly.',
      err: 'Could not send. Please try again or contact us on WhatsApp.',
      short: 'The message is too short'
    }
  };
  var L = document.documentElement.lang === 'en' ? MESSAGES.en : MESSAGES.ar;

  /* static build: no server endpoint exists, so a valid submit is turned into
     a WhatsApp message instead of an HTTP POST. */
  var WHATSAPP_NUMBER = '9647710557972';
  $$('form[data-ajax]').forEach(function (form) {
    var alertBox = form.parentNode.querySelector('[data-form-alert]') || form.querySelector('[data-form-alert]');
    var submitBtn = form.querySelector('[type=submit]');
    function setError(field, msg) {
      var wrap = field.closest('.field');
      if (!wrap) return;
      var box = wrap.querySelector('.field__error');
      wrap.classList.add('has-error');
      field.setAttribute('aria-invalid', 'true');
      if (box) { box.textContent = msg; box.setAttribute('aria-live', 'polite'); }
    }
    function clearError(field) {
      var wrap = field.closest('.field');
      if (!wrap) return;
      wrap.classList.remove('has-error');
      field.removeAttribute('aria-invalid');
    }
    function show(type, msg) {
      if (!alertBox) return;
      alertBox.innerHTML = '<div class="alert alert--' + type + '"><span>' + esc(msg) + '</span></div>';
      alertBox.hidden = false;
    }
    form.addEventListener('input', function (e) {
      if (e.target.matches('input,textarea,select')) clearError(e.target);
    });
    function fieldLabel(f) {
      var lab = f.id ? form.querySelector('label[for="' + f.id + '"]') : null;
      if (!lab && f.closest) lab = f.closest('.field') ? f.closest('.field').querySelector('label') : null;
      var txt = (lab && lab.textContent) || f.getAttribute('aria-label') || f.name || '';
      return String(txt).replace(/\s*\*+\s*$/, '').trim();
    }
    function buildMessage() {
      var lines = [];
      $$('input,textarea,select', form).forEach(function (f) {
        if (f.type === 'hidden' || f.type === 'submit' || f.type === 'button') return;
        if (f.type === 'checkbox' && !f.checked) return;
        if (f.name === 'website') return;
        var v = (f.value || '').trim();
        if (!v) return;
        var label = fieldLabel(f);
        lines.push((label ? label + ': ' : '') + v);
      });
      return lines.join('\n');
    }
    form.addEventListener('submit', function (e) {
      var valid = true;
      $$('input,textarea,select', form).forEach(function (f) {
        if (f.type === 'hidden' || f.type === 'submit' || f.name === 'website') return;
        if (f.required && !f.value.trim()) { setError(f, L.required); valid = false; return; }
        if (f.type === 'email' && f.value && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.value)) { setError(f, L.email); valid = false; }
        if (f.tagName === 'TEXTAREA' && f.required && f.value.trim().length < 10) { setError(f, L.short); valid = false; }
      });
      if (!valid) {
        var firstBad = form.querySelector('[aria-invalid=true]');
        if (firstBad) firstBad.focus();
        return;
      }
      if (!window.fetch || !window.FormData) return; /* native submit fallback */
      e.preventDefault();
      var oldLabel = submitBtn ? submitBtn.textContent : '';
      if (submitBtn) { submitBtn.disabled = true; submitBtn.textContent = L.sending; }
      var waUrl = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(buildMessage());
      var waWin = window.open(waUrl, '_blank', 'noopener');
      if (waWin) {
        show('success', L.ok);
        form.reset();
        if (alertBox) alertBox.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      } else {
        show('error', L.err);
      }
      if (submitBtn) { submitBtn.disabled = false; submitBtn.textContent = oldLabel; }
    });
  });

  /* ---------- ?sent=1 / ?error=1 fallback ---------- */
  var params = new URLSearchParams(window.location.search);
  var flash = $('[data-form-alert]');
  if (flash) {
    if (params.get('sent') === '1') {
      flash.innerHTML = '<div class="alert alert--success"><span>' + esc(L.ok) + '</span></div>';
      flash.hidden = false;
    } else if (params.get('error') === '1') {
      flash.innerHTML = '<div class="alert alert--error"><span>' + esc(L.err) + '</span></div>';
      flash.hidden = false;
    }
  }

  /* ---------- product directory ---------- */
  var dir = $('[data-directory]');
  if (dir) {
    var listEl = $('[data-directory-list]', dir);
    var countEl = $('[data-directory-count]', dir);
    var qEl = $('[data-directory-q]', dir);
    var catEl = $('[data-directory-cat]', dir);
    var emptyTpl = {
      ar: 'لا توجد منتجات منشورة حاليًا. تُضاف المنتجات من لوحة الإدارة وتظهر هنا تلقائيًا.',
      en: 'No products are published yet. Products added from the admin panel appear here automatically.'
    };
    var lang = document.documentElement.lang === 'en' ? 'en' : 'ar';
    var products = [];
    function renderDir() {
      if (!listEl) return;
      var q = (qEl && qEl.value || '').trim().toLowerCase();
      var cat = catEl && catEl.value || '';
      var rows = products.filter(function (p) {
        var name = pickField(p, 'name', lang), category = pickField(p, 'category', lang),
            ingredient = pickField(p, 'ingredient', lang), form = pickField(p, 'form', lang),
            notes = pickField(p, 'notes', lang);
        var hay = [name, ingredient, category, form, notes].join(' ').toLowerCase();
        if (q && hay.indexOf(q) === -1) return false;
        if (cat && category !== cat) return false;
        return true;
      });
      if (countEl) countEl.textContent = rows.length;
      if (!rows.length) {
        listEl.innerHTML = '<div class="empty empty--full"><p class="m-0">' + emptyTpl[lang] + '</p></div>';
        return;
      }
      listEl.innerHTML = rows.map(function (p) {
        var name = pickField(p, 'name', lang), category = pickField(p, 'category', lang),
            ingredient = pickField(p, 'ingredient', lang), form = pickField(p, 'form', lang),
            notes = pickField(p, 'notes', lang);
        var meta = [category, ingredient, form].filter(Boolean).map(esc).join(' · ');
        return '<article class="card"><h3>' + esc(name) + '</h3>' +
          (meta ? '<p class="badge badge--gold mb-2">' + meta + '</p>' : '') +
          (notes ? '<p>' + esc(notes) + '</p>' : '') + '</article>';
      }).join('');
    }
    fetch('../data/products.json')
      .then(function (r) { return r.ok ? r.json() : { products: [] }; })
      .then(function (d) { products = (d && d.products) || []; renderDir(); })
      .catch(function () { renderDir(); });
    [qEl, catEl].forEach(function (el) { if (el) el.addEventListener('input', renderDir); });
  }

  /* ---------- news feed ---------- */
  var feed = $('[data-news-feed]');
  if (feed) {
    var feedLang = document.documentElement.lang === 'en' ? 'en' : 'ar';
    var feedEmpty = {
      ar: 'لا توجد أخبار منشورة حاليًا. تُنشر الأخبار من لوحة الإدارة وتظهر هنا تلقائيًا.',
      en: 'No news published yet. Items added from the admin panel appear here automatically.'
    };
    var feedSection = feed.closest('section') || feed.parentNode;
    function hideFeed() {
      feed.innerHTML = '';
      if (feedSection) feedSection.hidden = true;
    }
    fetch('../data/news.json')
      .then(function (r) { return r.ok ? r.json() : { news: [] }; })
      .then(function (d) {
        var items = (d && d.news) || [];
        if (!items.length) { hideFeed(); return; }
        if (feedSection) feedSection.hidden = false;
        feed.innerHTML = items.slice().reverse().map(function (n) {
          var title = pickField(n, 'title', feedLang), body = pickField(n, 'body', feedLang);
          return '<article class="card"><span class="badge badge--teal">' + esc(n.date || '') + '</span>' +
            '<h3 class="mt-3">' + esc(title) + '</h3>' +
            '<p>' + esc(body) + '</p></article>';
        }).join('');
      })
      .catch(function () {
        hideFeed();
      });
  }

  /* ---------- hero: lightweight molecular field (particles.js, home only) ---------- */
  var fxEl = document.getElementById('hero-fx');
  if (fxEl && typeof window.particlesJS === 'function' && !reduce) {
    window.particlesJS('hero-fx', {
      particles: {
        number: { value: window.innerWidth < 768 ? 26 : 52, density: { enable: true, value_area: 1200 } },
        color: { value: ['#8FC0E8', '#C0A265'] },
        shape: { type: 'circle' },
        opacity: { value: 0.45, random: true, anim: { enable: true, speed: 0.35, opacity_min: 0.12, sync: false } },
        size: { value: 2.4, random: true, anim: { enable: false } },
        line_linked: { enable: true, distance: 130, color: '#5E8FBE', opacity: 0.28, width: 1 },
        move: { enable: true, speed: 0.5, direction: 'none', random: true, straight: false, out_mode: 'out', bounce: false }
      },
      interactivity: {
        detect_on: 'canvas',
        events: { onhover: { enable: false }, onclick: { enable: false }, resize: true }
      },
      retina_detect: false
    });
  }
})();
