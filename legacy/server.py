import gzip
import hashlib
import hmac
import html
import io
import json
import re
import secrets
import shutil
import time
import zipfile
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
DATA = ROOT / "data"
BACKUPS = ROOT / "backups"
CATALOG = DATA / "catalog.json"
USERS = DATA / "users.json"
SESSIONS = DATA / "sessions.json"
AUDIT = DATA / "audit.log"
AUDIT_MAX = 1_000_000

for p in (DATA, BACKUPS):
    p.mkdir(parents=True, exist_ok=True)
if not CATALOG.exists():
    CATALOG.write_text(json.dumps({"products": [], "partners": [], "news": [], "inquiries": []}, ensure_ascii=False, indent=2), encoding="utf-8")
if not USERS.exists():
    pw = hashlib.pbkdf2_hmac("sha256", b"Almas@2026", b"almas-salt", 200000).hex()
    USERS.write_text(json.dumps({"admin": {"salt": "almas-salt", "hash": pw, "role": "owner"}}, indent=2), encoding="utf-8")
if not SESSIONS.exists():
    SESSIONS.write_text("{}", encoding="utf-8")

RATE = {}
LOGIN_RATE = {}

MIME = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".xml": "application/xml; charset=utf-8",
    ".txt": "text/plain; charset=utf-8",
    ".svg": "image/svg+xml",
    ".webp": "image/webp",
    ".avif": "image/avif",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif": "image/gif",
    ".ico": "image/x-icon",
    ".woff2": "font/woff2",
    ".woff": "font/woff",
    ".zip": "application/zip",
    ".pdf": "application/pdf",
}
COMPRESSIBLE = ("text/", "application/javascript", "application/json", "application/xml",
                "image/svg+xml", "application/rss+xml")

CSP = ("default-src 'self'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; "
       "object-src 'none'; img-src 'self' data:; font-src 'self'; style-src 'self'; "
       "script-src 'self'; connect-src 'self'; manifest-src 'self'")
SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "geolocation=(), microphone=(), camera=(), payment=()",
    "Cross-Origin-Opener-Policy": "same-origin",
    "Content-Security-Policy": CSP,
}


def load(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def save(path, obj):
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def audit(action, detail=""):
    try:
        if AUDIT.exists() and AUDIT.stat().st_size > AUDIT_MAX:
            AUDIT.replace(DATA / "audit.log.1")
    except Exception:
        pass
    with AUDIT.open("a", encoding="utf-8") as f:
        f.write("%s | %s | %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), action, detail[:200]))


def esc(x):
    return html.escape(str(x), quote=True)


def client_ip(handler):
    return handler.client_address[0]


def asset_v(rel):
    from pathlib import Path as _P
    p = SITE / rel
    try:
        return str(int(p.stat().st_mtime))
    except OSError:
        return "1"


class Handler(BaseHTTPRequestHandler):
    server_version = "AlmasServer/2.0"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        pass

    # ---------------------------------------------------------------- responses
    def _common(self):
        for k, v in SECURITY_HEADERS.items():
            self.send_header(k, v)

    def respond(self, code, body, ctype, cache="no-cache", extra=None, head_only=False):
        if isinstance(body, str):
            body = body.encode("utf-8")
        headers = {"Content-Type": ctype, "Vary": "Accept-Encoding"}
        if extra:
            headers.update(extra)

        etag = '"%s"' % hashlib.sha1(body).hexdigest()[:20]
        inm = self.headers.get("If-None-Match")
        compressible = any(ctype.startswith(x) for x in COMPRESSIBLE)
        accept = (self.headers.get("Accept-Encoding") or "").lower()
        use_gzip = compressible and "gzip" in accept and len(body) > 900
        payload = gzip.compress(body, 6) if use_gzip else body

        if inm and inm == etag and code == 200:
            self.send_response(304)
            self.send_header("ETag", etag)
            self.send_header("Cache-Control", cache)
            self._common()
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", cache)
        self.send_header("ETag", etag)
        if use_gzip:
            self.send_header("Content-Encoding", "gzip")
        self._common()
        self.end_headers()
        if not head_only:
            self.wfile.write(payload)

    def send_json(self, obj, code=200, cache="no-store"):
        self.respond(code, json.dumps(obj, ensure_ascii=False), "application/json; charset=utf-8",
                     cache=cache, head_only=self.command == "HEAD")

    def redirect(self, target, code=303, cookie=None):
        self.send_response(code)
        self.send_header("Location", target)
        self.send_header("Content-Length", "0")
        self.send_header("Cache-Control", "no-store")
        if cookie:
            self.send_header("Set-Cookie", cookie)
        self._common()
        self.end_headers()

    # ---------------------------------------------------------------- sessions
    def session(self):
        raw = self.headers.get("Cookie", "")
        c = SimpleCookie()
        try:
            c.load(raw)
        except Exception:
            return None, None
        sid = c.get("sid").value if c.get("sid") else None
        if not sid:
            return None, None
        sess = load(SESSIONS, {})
        s = sess.get(sid)
        if s and s.get("exp", 0) > time.time():
            return sid, s
        return None, None

    def require(self):
        sid, s = self.session()
        if not s:
            self.redirect("/admin", 303)
            return None, None
        return sid, s

    def check_csrf(self, s, post):
        return hmac.compare_digest(post.get("_csrf", [""])[0], s.get("csrf", ""))

    def body(self):
        try:
            n = int(self.headers.get("Content-Length", 0) or 0)
        except ValueError:
            return {}
        if n > 200000:
            return {}
        raw = self.rfile.read(n).decode("utf-8", "replace")
        return parse_qs(raw, keep_blank_values=True)

    # ---------------------------------------------------------------- static
    def cache_for(self, rel, ext):
        if rel.startswith("assets/img/") or rel.startswith("assets/fonts/") or rel.startswith("assets/vendor/"):
            return "public, max-age=31536000, immutable"
        if ext in (".css", ".js"):
            return "public, max-age=3600, must-revalidate"
        if ext in (".svg", ".webp", ".png", ".jpg", ".jpeg", ".ico"):
            return "public, max-age=604800"
        return "no-cache"

    def static(self, path, head_only=False):
        rel = path.lstrip("/")
        if ".." in rel or "\\" in rel or "\x00" in rel:
            self.not_found(head_only)
            return
        if rel == "":
            rel = "ar/home.html"
        if rel.endswith("/"):
            cand = SITE / (rel + "home.html")
            if cand.is_file():
                rel = rel + "home.html"
        f = SITE / rel
        if f.is_dir():
            target = "/" + rel.rstrip("/") + "/"
            self.redirect(target, 301)
            return
        if not f.exists() or not f.is_file():
            self.not_found(head_only)
            return
        ext = f.suffix.lower()
        ctype = MIME.get(ext)
        if not ctype:
            self.not_found(head_only)
            return
        data = f.read_bytes()
        self.respond(200, data, ctype, cache=self.cache_for(rel, ext), head_only=head_only)

    def not_found(self, head_only=False):
        page = SITE / "404.html"
        if page.is_file():
            self.respond(404, page.read_bytes(), MIME[".html"], cache="no-store", head_only=head_only)
        else:
            self.respond(404, "<h1>404 — الصفحة غير موجودة</h1>", MIME[".html"], head_only=head_only)

    # ---------------------------------------------------------------- verbs
    def do_HEAD(self):
        u = urlparse(self.path)
        p = u.path
        if p.startswith("/admin"):
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self._common()
            self.end_headers()
            return
        if p == "/api/catalog":
            self.send_json(self.catalog_public(), cache="public, max-age=60", head_only=True)
            return
        self.static(p, head_only=True)

    def do_GET(self):
        u = urlparse(self.path)
        p = u.path
        if p == "/favicon.ico":
            self.static("/assets/favicon.svg")
            return
        if p == "/api/catalog":
            self.send_json(self.catalog_public(), cache="public, max-age=60")
            return
        if p.startswith("/admin"):
            self.admin_get(p)
            return
        self.static(p)

    def do_POST(self):
        u = urlparse(self.path)
        p = u.path
        post = self.body()
        if p == "/admin/login":
            self.login(post)
        elif p == "/admin/logout":
            sid, s = self.session()
            if sid:
                sess = load(SESSIONS, {})
                sess.pop(sid, None)
                save(SESSIONS, sess)
            audit("logout")
            self.redirect("/admin", 303, "sid=; Max-Age=0; Path=/; HttpOnly; SameSite=Lax")
        elif p == "/admin/save":
            self.admin_save(post)
        elif p == "/admin/delete":
            self.admin_delete(post)
        elif p == "/admin/backup":
            self.admin_backup()
        elif p == "/admin/restore":
            self.admin_restore(post)
        elif p == "/api/inquiry":
            self.inquiry(post)
        else:
            self.not_found()

    # ---------------------------------------------------------------- public api
    def catalog_public(self):
        cat = load(CATALOG, {})
        return {
            "products": cat.get("products", []),
            "partners": cat.get("partners", []),
            "news": cat.get("news", []),
        }

    # ---------------------------------------------------------------- auth
    def login(self, post):
        ip = client_ip(self)
        now = time.time()
        hits = [t for t in LOGIN_RATE.get(ip, []) if now - t < 600]
        if len(hits) >= 8:
            audit("login_blocked", ip)
            self.respond(429, self.page("محاولات كثيرة", "<p>تم تجاوز عدد المحاولات المسموح. حاول بعد قليل.</p>"), MIME[".html"])
            return
        hits.append(now)
        LOGIN_RATE[ip] = hits

        user = post.get("username", [""])[0].strip()
        pw = post.get("password", [""])[0]
        users = load(USERS, {})
        rec = users.get(user)
        ok = False
        if rec:
            calc = hashlib.pbkdf2_hmac("sha256", pw.encode(), rec["salt"].encode(), 200000).hex()
            ok = hmac.compare_digest(calc, rec["hash"])
        if not ok:
            audit("login_failed", user)
            self.respond(401, self.login_page("بيانات الدخول غير صحيحة"), MIME[".html"])
            return
        LOGIN_RATE.pop(ip, None)
        sid = secrets.token_urlsafe(32)
        sess = load(SESSIONS, {})
        for k in [k for k, v in sess.items() if v.get("exp", 0) < time.time()]:
            sess.pop(k, None)
        sess[sid] = {"user": user, "csrf": secrets.token_urlsafe(24), "exp": time.time() + 7200}
        save(SESSIONS, sess)
        audit("login", user)
        self.redirect("/admin/dashboard", 303, "sid=%s; Path=/; HttpOnly; SameSite=Lax" % sid)

    # ---------------------------------------------------------------- admin ui
    def page(self, title, body, extra_head=""):
        return """<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>%s | ALMAS PHARMA</title>
<meta name="robots" content="noindex,nofollow">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/style.css?v=%s"><link rel="stylesheet" href="/assets/admin.css?v=%s">%s
</head><body class="admin-body">%s</body></html>""" % (esc(title), asset_v("assets/style.css"), asset_v("assets/admin.css"), extra_head, body)

    def login_page(self, error=""):
        err = ('<div class="alert alert--error mt-4"><span>%s</span></div>' % esc(error)) if error else ""
        body = """
<section class="admin-login">
  <div class="admin-login__card">
    <img src="/assets/almas-logo.svg" alt="ALMAS PHARMA" width="236" height="56">
    <h1 class="admin-login__title">لوحة إدارة الموقع</h1>
    <p class="small-muted admin-login__lead">مخصصة للمستخدمين المصرّح لهم فقط.</p>
    %s
    <form method="post" action="/admin/login" class="form">
      <div class="field"><label for="u">اسم المستخدم</label>
        <input id="u" name="username" autocomplete="username" required></div>
      <div class="field"><label for="p">كلمة المرور</label>
        <input id="p" name="password" type="password" autocomplete="current-password" required></div>
      <button class="btn btn--primary btn--block" type="submit">دخول</button>
    </form>
    <p class="small-muted admin-login__back"><a href="/ar/home.html">← العودة إلى الموقع</a></p>
  </div>
</section>""" % err
        return self.page("تسجيل الدخول", body)

    def dashboard(self, s):
        cat = load(CATALOG, {"products": [], "partners": [], "news": [], "inquiries": []})
        csrf = s["csrf"]

        def rows(key):
            items = cat.get(key, [])
            if not items:
                return '<li class="admin-empty">لا توجد بيانات بعد.</li>'
            out = []
            for x in items:
                label = esc(str(x.get("name") or x.get("title") or "—"))
                sub = esc(str(x.get("category") or x.get("country") or x.get("date") or ""))
                ident = esc(str(x.get("id", "")))
                out.append(
                    '<li><div><strong>%s</strong>%s</div>'
                    "<form method='post' action='/admin/delete' class='inline'>"
                    "<input type='hidden' name='_csrf' value='%s'>"
                    "<input type='hidden' name='entity' value='%s'>"
                    "<input type='hidden' name='id' value='%s'>"
                    "<button class='btn btn--ghost btn--sm' type='submit'>حذف</button></form></li>"
                    % (label, ('<span>' + sub + '</span>') if sub else "", csrf, key, ident))
            return "".join(out)

        inquiry_rows = cat.get("inquiries", [])
        inquiries = "".join(
            "<li><div><strong>%s</strong><span>%s · %s · %s</span></div></li>"
            % (esc(i.get("name", "")), esc(i.get("form_type", "")), esc(i.get("email", "")), esc(i.get("at", "")))
            for i in inquiry_rows[-20:]) or '<li class="admin-empty">لا توجد طلبات.</li>'

        audit_tail = ""
        if AUDIT.exists():
            lines = AUDIT.read_text(encoding="utf-8").splitlines()[-12:]
            audit_tail = "".join("<li><code>%s</code></li>" % esc(x) for x in lines)

        backups = "".join(
            '<li><div><strong>%s</strong><span>%s</span></div><a class="btn btn--ghost btn--sm" href="/admin/download/%s">تنزيل</a></li>'
            % (esc(f.name), "%.1f MB" % (f.stat().st_size / 1048576), esc(f.name))
            for f in sorted(BACKUPS.glob("*.zip"))[-6:]) or '<li class="admin-empty">لا توجد نسخ.</li>'

        body = """
<header class="admin-top"><div class="admin-top__in">
  <img src="/assets/almas-logo-light.svg" alt="ALMAS PHARMA" width="236" height="56">
  <div class="admin-top__actions"><span>مرحباً %s</span>
  <a class="btn btn--outline-light btn--sm" href="/ar/home.html">الموقع</a>
  <a class="btn btn--light btn--sm" href="/admin/logout">خروج</a></div>
</div></header>
<main class="admin-main">
  <div class="admin-stats">
    <div class="stat"><b>%d</b><span>المنتجات</span></div>
    <div class="stat"><b>%d</b><span>الشركاء</span></div>
    <div class="stat"><b>%d</b><span>الأخبار</span></div>
    <div class="stat"><b>%d</b><span>الطلبات</span></div>
  </div>

  <section class="admin-card"><h2>إضافة منتج</h2>
    <form method="post" action="/admin/save" class="form form--grid">
      <input type="hidden" name="_csrf" value="%s"><input type="hidden" name="entity" value="products">
      <div class="field"><label for="p-name">اسم المنتج *</label><input id="p-name" name="name" required maxlength="120"></div>
      <div class="field"><label for="p-cat">التصنيف العلاجي</label><input id="p-cat" name="category" maxlength="120"></div>
      <div class="field"><label for="p-ing">المادة الفعالة</label><input id="p-ing" name="ingredient" maxlength="120"></div>
      <div class="field"><label for="p-form">الشكل الصيدلاني</label><input id="p-form" name="form" maxlength="80"></div>
      <div class="field field--wide"><label for="p-notes">ملاحظات</label><textarea id="p-notes" name="notes" maxlength="1000" rows="3"></textarea></div>
      <button class="btn btn--primary" type="submit">حفظ المنتج</button>
    </form>
    <ul class="admin-list">%s</ul>
  </section>

  <section class="admin-card"><h2>إضافة شريك</h2>
    <form method="post" action="/admin/save" class="form form--grid">
      <input type="hidden" name="_csrf" value="%s"><input type="hidden" name="entity" value="partners">
      <div class="field"><label for="s-name">اسم الشريك *</label><input id="s-name" name="name" required maxlength="120"></div>
      <div class="field"><label for="s-country">البلد</label><input id="s-country" name="country" maxlength="80"></div>
      <div class="field field--wide"><label for="s-notes">ملاحظات</label><textarea id="s-notes" name="notes" maxlength="1000" rows="3"></textarea></div>
      <button class="btn btn--primary" type="submit">حفظ الشريك</button>
    </form>
    <ul class="admin-list">%s</ul>
  </section>

  <section class="admin-card"><h2>إضافة خبر</h2>
    <form method="post" action="/admin/save" class="form form--grid">
      <input type="hidden" name="_csrf" value="%s"><input type="hidden" name="entity" value="news">
      <div class="field"><label for="n-title">العنوان *</label><input id="n-title" name="title" required maxlength="160"></div>
      <div class="field"><label for="n-date">التاريخ</label><input id="n-date" name="date" placeholder="2026-01-31" maxlength="20"></div>
      <div class="field field--wide"><label for="n-body">النص</label><textarea id="n-body" name="body" maxlength="3000" rows="4"></textarea></div>
      <button class="btn btn--primary" type="submit">نشر الخبر</button>
    </form>
    <ul class="admin-list">%s</ul>
  </section>

  <section class="admin-card"><h2>طلبات التواصل</h2><ul class="admin-list">%s</ul></section>

  <section class="admin-card"><h2>النسخ الاحتياطي</h2>
    <div class="admin-actions">
      <form method="post" action="/admin/backup"><input type="hidden" name="_csrf" value="%s">
        <button class="btn btn--brand" type="submit">إنشاء نسخة احتياطية</button></form>
      <form method="post" action="/admin/restore" class="inline-form">
        <input type="hidden" name="_csrf" value="%s">
        <div class="field"><label for="r-file">استعادة من ملف</label>
        <input id="r-file" name="filename" placeholder="backup-YYYYMMDD-HHMMSS.zip" required></div>
        <button class="btn btn--ghost" type="submit">استعادة</button></form>
    </div>
    <ul class="admin-list">%s</ul>
  </section>

  <section class="admin-card"><h2>سجل العمليات</h2><ul class="admin-log">%s</ul></section>
</main>""" % (esc(s["user"]),
               len(cat.get("products", [])), len(cat.get("partners", [])), len(cat.get("news", [])), len(inquiry_rows),
               csrf, rows("products"), csrf, rows("partners"), csrf, rows("news"),
               inquiries, csrf, csrf, backups, audit_tail or "<li class='admin-empty'>لا توجد عمليات.</li>")
        return self.page("لوحة التحكم", body)

    def admin_get(self, p):
        if p in ("/admin", "/admin/"):
            self.respond(200, self.login_page(), MIME[".html"], cache="no-store")
            return
        if p.startswith("/admin/download/"):
            sid, s = self.require()
            if not s:
                return
            name = p.split("/admin/download/", 1)[1]
            if not name or "/" in name or "\\" in name or ".." in name:
                self.not_found()
                return
            f = BACKUPS / name
            if not f.is_file():
                self.not_found()
                return
            audit("download", name)
            self.respond(200, f.read_bytes(), "application/zip",
                         cache="no-store", extra={"Content-Disposition": 'attachment; filename="%s"' % name})
            return
        sid, s = self.require()
        if not s:
            return
        if p == "/admin/dashboard":
            self.respond(200, self.dashboard(s), MIME[".html"], cache="no-store")
        elif p == "/admin/backup":
            self.admin_backup()
        elif p == "/admin/logout":
            self.redirect("/admin", 303)
        else:
            self.not_found()

    # ---------------------------------------------------------------- admin actions
    def admin_save(self, post):
        sid, s = self.require()
        if not s:
            return
        if not self.check_csrf(s, post):
            self.respond(403, "CSRF invalid", "text/plain; charset=utf-8")
            return
        entity = post.get("entity", [""])[0]
        if entity not in ("products", "partners", "news"):
            self.respond(400, "Invalid entity", "text/plain; charset=utf-8")
            return
        item = {"id": secrets.token_hex(6)}
        for k, v in post.items():
            if k in ("_csrf", "entity"):
                continue
            val = v[0].strip()
            item[k] = val[:4000]
        if not item.get("name") and not item.get("title"):
            self.respond(400, "Missing field", "text/plain; charset=utf-8")
            return
        cat = load(CATALOG, {})
        cat.setdefault(entity, []).append(item)
        save(CATALOG, cat)
        audit("save", entity + ":" + str(item.get("name", item.get("title", ""))))
        self.redirect("/admin/dashboard", 303)

    def admin_delete(self, post):
        sid, s = self.require()
        if not s:
            return
        if not self.check_csrf(s, post):
            self.respond(403, "CSRF invalid", "text/plain; charset=utf-8")
            return
        entity = post.get("entity", [""])[0]
        ident = post.get("id", [""])[0]
        cat = load(CATALOG, {})
        items = cat.get(entity)
        if not isinstance(items, list):
            self.redirect("/admin/dashboard", 303)
            return
        removed = None
        # delete by stable id (correct under concurrent edits); fall back to legacy index
        for i, x in enumerate(items):
            if ident and str(x.get("id", "")) == ident:
                removed = items.pop(i)
                break
        if removed is None:
            try:
                idx = int(post.get("idx", ["-1"])[0])
            except ValueError:
                idx = -1
            if 0 <= idx < len(items):
                removed = items.pop(idx)
        if removed is not None:
            save(CATALOG, cat)
            audit("delete", entity + ":" + str(removed.get("name", removed.get("title", ""))))
        self.redirect("/admin/dashboard", 303)

    def admin_backup(self):
        sid, s = self.require()
        if not s:
            return
        name = "backup-" + time.strftime("%Y%m%d-%H%M%S") + ".zip"
        path = BACKUPS / name
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(DATA.iterdir()):
                if f.is_file() and not f.name.endswith(".tmp"):
                    z.write(f, f.name)
        audit("backup", name)
        self.redirect("/admin/dashboard", 303)

    def admin_restore(self, post):
        sid, s = self.require()
        if not s:
            return
        if not self.check_csrf(s, post):
            self.respond(403, "CSRF invalid", "text/plain; charset=utf-8")
            return
        name = post.get("filename", [""])[0]
        if not name or "/" in name or "\\" in name or ".." in name or not name.endswith(".zip"):
            self.respond(400, "Invalid filename", "text/plain; charset=utf-8")
            return
        src = BACKUPS / name
        if not src.exists():
            self.respond(404, "Backup not found", "text/plain; charset=utf-8")
            return
        # reject any archive member that escapes DATA (zip-slip)
        try:
            with zipfile.ZipFile(src) as z:
                for info in z.infolist():
                    target = (DATA / info.filename).resolve()
                    if not str(target).startswith(str(DATA.resolve())) or info.filename.startswith("/"):
                        self.respond(400, "Invalid archive member", "text/plain; charset=utf-8")
                        return
                safety = DATA / ("_pre_restore_" + time.strftime("%Y%m%d-%H%M%S"))
                safety.mkdir()
                for f in DATA.iterdir():
                    if f.is_file():
                        shutil.copy2(f, safety / f.name)
                z.extractall(DATA)
        except zipfile.BadZipFile:
            self.respond(400, "Bad archive", "text/plain; charset=utf-8")
            return
        audit("restore", name)
        self.redirect("/admin/dashboard", 303)

    # ---------------------------------------------------------------- inquiry
    def inquiry(self, post):
        ip = client_ip(self)
        now = time.time()
        hits = [t for t in RATE.get(ip, []) if now - t < 60]
        if len(hits) >= 5:
            self.send_json({"ok": False, "error": "rate limit"}, 429)
            return
        hits.append(now)
        RATE[ip] = hits
        if len(RATE) > 5000:
            RATE.clear()
        if post.get("website", [""])[0].strip():
            self.send_json({"ok": True})
            return
        item = {}
        for k in ("form_type", "name", "email", "phone", "message"):
            v = post.get(k, [""])[0].strip()
            item[k] = v[:3000]
        if not item["name"] or not item["email"] or not item["message"] or "@" not in item["email"]:
            self.send_json({"ok": False, "error": "invalid"}, 400)
            return
        item["id"] = secrets.token_hex(6)
        item["at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        cat = load(CATALOG, {})
        cat.setdefault("inquiries", []).append(item)
        save(CATALOG, cat)
        audit("inquiry", item["form_type"] + ":" + item["email"])
        wants_json = ("application/json" in (self.headers.get("Accept") or "")
                      or (self.headers.get("X-Requested-With") or "").lower() == "fetch")
        if wants_json:
            self.send_json({"ok": True})
            return
        lang = post.get("lang", ["ar"])[0]
        lang = "en" if lang == "en" else "ar"
        self.redirect("/%s/contact.html?sent=1" % lang, 303)


if __name__ == "__main__":
    srv = ThreadingHTTPServer(("127.0.0.1", 8080), Handler)
    print("Almas site: http://127.0.0.1:8080/ | admin: http://127.0.0.1:8080/admin")
    print("login: admin / Almas@2026  (change it before delivery)")
    srv.serve_forever()
