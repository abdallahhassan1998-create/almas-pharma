# --- LEGACY GUARD (added 2026): these scripts were superseded by tools/build_v2.py
import sys as _sys
if __name__ == '__main__' and '--force-legacy' not in _sys.argv:
    raise SystemExit('LEGACY generator: use "python tools/build_v2.py". '
                     'Re-run with --force-legacy only if you intend to overwrite site/.')
# --- end guard
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DATA = ROOT / "data"
TOPICS = json.loads((DATA / "topics.json").read_text(encoding="utf-8"))
IMAGES = json.loads((DATA / "images.json").read_text(encoding="utf-8"))
BASE = "https://almaspharma.com"
PER_PAGE = max(4, min(8, len(IMAGES) // 150))

CSS = r""":root{--navy:#0B1833;--blue:#153263;--silver:#CBD8EC;--paper:#F5F8FC;--ink:#31425F;--gold:#C6A45C;--glass:rgba(255,255,255,.08)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:Arial,'Segoe UI',sans-serif;line-height:1.85;font-size:15px;overflow-x:hidden}
a{color:var(--blue);text-decoration:none}img{max-width:100%;display:block}
.progress{position:fixed;top:0;left:0;height:3px;background:linear-gradient(90deg,var(--gold),#fff);z-index:99;width:0}
header{position:sticky;top:0;z-index:20;background:rgba(11,24,51,.93);backdrop-filter:blur(14px);padding:16px 5%;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;border-bottom:1px solid rgba(255,255,255,.1)}
header img{height:54px;width:auto}
.lang{color:#fff;border:1px solid rgba(255,255,255,.45);padding:7px 14px;border-radius:2px;font-size:13px}
nav{background:var(--blue);padding:11px 5%;display:flex;gap:20px;flex-wrap:wrap}
nav a{color:#DCE7F7;font-size:13px;border-bottom:1px solid transparent;transition:.25s}
nav a:hover{color:#fff;border-color:#fff}
.hero{position:relative;min-height:92vh;overflow:hidden;display:flex;align-items:center;color:#fff}
.hero.v1 .hero-inner{margin-left:auto;margin-right:0}.hero.v2 .hero-media{background-position:center top}.hero.v3 .hero-media:after{background:linear-gradient(220deg,rgba(8,18,40,.95),rgba(25,65,120,.55))}
.bento.v2{grid-template-columns:repeat(3,1fr)}.bento.v3{grid-template-columns:repeat(2,1fr)}.gallery.v2{grid-template-columns:repeat(2,1fr)}.gallery.v3{grid-template-columns:repeat(4,1fr)}
.hero-media{position:absolute;inset:-12% 0;background-size:cover;background-position:center;filter:saturate(.9) contrast(1.06);will-change:transform}
.hero-media:after{content:'';position:absolute;inset:0;background:linear-gradient(120deg,rgba(8,18,40,.93),rgba(12,32,68,.7) 55%,rgba(8,18,40,.55))}
.hero-grid{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.03) 0 1px,transparent 1px 80px),repeating-linear-gradient(0deg,rgba(255,255,255,.03) 0 1px,transparent 1px 80px)}
.hero-inner{position:relative;z-index:2;max-width:1160px;margin:0 auto;padding:60px 5%;width:100%}
.kicker{font-size:12px;letter-spacing:3px;color:var(--silver);text-transform:uppercase;margin-bottom:22px;display:block}
.hero h1{font-family:Georgia,'Times New Roman',serif;font-size:clamp(44px,7vw,86px);line-height:1.02;margin:0 0 24px;max-width:900px}
.hero h1 .word{display:inline-block;overflow:hidden;vertical-align:top}
.hero h1 .word span{display:inline-block}
.hero .lead{font-size:clamp(16px,2vw,21px);color:#D7E4F7;max-width:720px;margin:0 0 34px}
.hero-actions{display:flex;gap:14px;flex-wrap:wrap}
.btn{padding:14px 28px;border-radius:2px;font-size:14px;letter-spacing:.5px;transition:.3s;display:inline-block}
.btn.primary{background:#fff;color:var(--navy);font-weight:700}.btn.primary:hover{background:var(--gold);transform:translateY(-3px)}
.btn.ghost{border:1px solid rgba(255,255,255,.6);color:#fff}.btn.ghost:hover{background:rgba(255,255,255,.14);transform:translateY(-3px)}
.scene{position:absolute;right:2%;bottom:4%;width:min(38vw,460px);height:min(38vw,460px);opacity:.75;z-index:1;pointer-events:none}
.scrollcue{position:absolute;bottom:26px;left:5%;font-size:11px;letter-spacing:2px;color:var(--silver);z-index:2}
.scrollcue:after{content:'↓';display:block;font-size:20px;margin-top:6px;animation:bob 1.8s infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(8px)}}
.strip{display:flex;flex-wrap:wrap;background:#fff;border-bottom:1px solid #E3EAF3}
.strip div{flex:1 1 150px;padding:16px 5%;text-align:center;border-right:1px solid #EEF2F7}
.strip b{color:var(--navy);font-size:12px;letter-spacing:1.4px;display:block}.strip span{font-size:11px;color:#7A8AA3}
main{max-width:1180px;margin:0 auto;padding:0 5%}
.sec{padding:86px 0;position:relative;border-bottom:1px solid #E5EBF4}
.sec-label{position:absolute;top:18px;right:0;font-size:11px;letter-spacing:2px;color:var(--gold)}
.sec h2{font-family:Georgia,serif;font-size:clamp(28px,4vw,46px);line-height:1.2;color:var(--navy);margin:0 0 22px;max-width:900px}
.sec p{max-width:820px;color:#45556F}
.eyebrow{color:var(--gold);font-size:11px;letter-spacing:2.5px;display:block;margin-bottom:12px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}
.photo{position:relative;border-radius:4px;overflow:hidden;box-shadow:0 24px 60px rgba(11,24,51,.18)}
.photo img{width:100%;height:420px;object-fit:cover;transition:transform 1.1s cubic-bezier(.2,.7,.2,1)}
.photo:hover img{transform:scale(1.07)}
.cap{position:absolute;bottom:0;left:0;right:0;background:linear-gradient(transparent,rgba(8,18,40,.88));color:#fff;padding:40px 18px 12px;font-size:10px;line-height:1.5}
.cap a{color:#DCE7F7;text-decoration:underline}
.bento{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:210px;gap:14px}
.bento .b{position:relative;overflow:hidden;border-radius:4px;background:var(--navy)}
.b.wide{grid-column:span 2}.b.tall{grid-row:span 2}
.b img{width:100%;height:100%;object-fit:cover;transition:.7s;opacity:.85}
.b:hover img{transform:scale(1.08);opacity:1}
.b .t{position:absolute;inset:auto 0 0 0;padding:18px;color:#fff;font-family:Georgia,serif;font-size:19px;background:linear-gradient(transparent,rgba(8,18,40,.9))}
.b.plain{background:linear-gradient(140deg,var(--navy),var(--blue));display:flex;align-items:center;padding:24px;color:#fff}
.fullbleed{position:relative;height:70vh;min-height:460px;overflow:hidden;border-radius:4px;display:flex;align-items:center}
.fullbleed img{position:absolute;inset:-10% 0;width:100%;height:120%;object-fit:cover;will-change:transform}
.fullbleed:after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,18,40,.92),rgba(8,18,40,.25))}
.fullbleed .fb{position:relative;z-index:2;color:#fff;max-width:640px;padding:40px}
.fullbleed h3{font-family:Georgia,serif;font-size:clamp(28px,4vw,48px);margin:0 0 16px}
.story{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.story .sticky{position:sticky;top:110px}
.story .items>div{padding:34px 0;border-bottom:1px solid #E3EAF3}
.story .items h3{font-family:Georgia,serif;color:var(--navy);font-size:24px;margin:0 0 8px}
.scenebox{position:relative;background:linear-gradient(140deg,#08142C,#153263);border-radius:4px;min-height:420px;overflow:hidden;display:grid;place-items:center}
.scenebox canvas{position:absolute;inset:0;width:100%;height:100%}
.scenebox .sc-txt{position:relative;z-index:2;color:#fff;text-align:center;padding:30px}
.scenebox .sc-txt h3{font-family:Georgia,serif;font-size:30px;margin:0 0 10px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.fact{background:#fff;border:1px solid #E3EAF3;border-radius:4px;padding:26px;transition:.35s;transform-style:preserve-3d}
.fact:hover{transform:perspective(700px) rotateY(6deg) translateY(-6px);box-shadow:0 18px 40px rgba(11,24,51,.12)}
.fact b{display:block;font-family:Georgia,serif;font-size:34px;color:var(--navy)}
.fact span{font-size:13px;color:#6B7C97}
.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.gallery figure{margin:0;position:relative;overflow:hidden;border-radius:4px}
.gallery img{width:100%;height:250px;object-fit:cover;transition:.6s}
.gallery figure:hover img{transform:scale(1.06)}
.gallery figcaption{position:absolute;bottom:0;left:0;right:0;padding:22px 12px 10px;color:#fff;font-size:12px;background:linear-gradient(transparent,rgba(8,18,40,.85))}
.timeline{position:relative;padding-right:34px;border-right:2px solid var(--silver)}
[dir=ltr] .timeline{padding-right:0;padding-left:34px;border-right:0;border-left:2px solid var(--silver)}
.tl{position:relative;padding-bottom:30px}.tl:before{content:'';position:absolute;top:6px;right:-41px;width:12px;height:12px;border-radius:50%;background:var(--gold)}
[dir=ltr] .tl:before{right:auto;left:-41px}
.tl h3{color:var(--navy);margin:0 0 6px;font-size:19px}
details{background:#fff;border:1px solid #E3EAF3;border-radius:3px;margin:10px 0;padding:0 18px}
summary{cursor:pointer;padding:16px 0;font-weight:700;color:var(--navy);list-style:none}
summary:after{content:'+';color:var(--gold);float:right;font-size:20px}[dir=ltr] summary:after{float:right}
details[open] summary:after{content:'−'}
details p{margin:0 0 16px}
.marquee{overflow:hidden;white-space:nowrap;background:var(--navy);color:var(--silver);padding:22px 0}
.marquee div{display:inline-block;animation:mv 28s linear infinite;font-family:Georgia,serif;font-size:26px;letter-spacing:4px}
@keyframes mv{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.cta{background:linear-gradient(130deg,#08142C,#153263);color:#fff;padding:60px;border-radius:4px;text-align:center;margin:70px 0}
.cta h3{font-family:Georgia,serif;font-size:34px;margin:0 0 12px}.cta a{color:#fff;border-bottom:1px solid rgba(255,255,255,.6)}
footer{background:#071226;color:#AFC0D8;padding:40px 5%;font-size:13px}
.totop{position:fixed;bottom:24px;right:24px;background:var(--navy);color:#fff;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;opacity:.5}
[dir=rtl] .totop{right:auto;left:24px}
.reveal{opacity:1}.no-motion *{animation:none!important;transition:none!important}
@media(max-width:900px){.two,.story{grid-template-columns:1fr}.bento{grid-template-columns:repeat(2,1fr)}.gallery{grid-template-columns:repeat(2,1fr)}.scene{display:none}.hero h1{font-size:46px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

JS = r"""(function(){
 var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 var pg=document.getElementById('pg'),top=document.getElementById('totop');
 function upd(){var h=document.documentElement.scrollHeight-innerHeight;pg.style.width=(h>0?scrollY/h*100:0)+'%';top.style.opacity=scrollY>500?'1':'.5'}addEventListener('scroll',upd,{passive:true});upd();
 if(reduce)return;
 if(window.gsap&&window.ScrollTrigger){
  gsap.registerPlugin(ScrollTrigger);
  gsap.utils.toArray('.hero-media').forEach(function(el){gsap.to(el,{yPercent:18,ease:'none',scrollTrigger:{trigger:el.parentElement,start:'top top',end:'bottom top',scrub:true}})});
  gsap.utils.toArray('.reveal').forEach(function(el){gsap.fromTo(el,{y:30,opacity:.35},{y:0,opacity:1,duration:.6,ease:'power3.out',immediateRender:false,scrollTrigger:{trigger:el,start:'top 90%'}})});
  gsap.utils.toArray('.fullbleed img').forEach(function(el){gsap.fromTo(el,{yPercent:-8},{yPercent:8,ease:'none',scrollTrigger:{trigger:el.parentElement,scrub:true}})});
  gsap.utils.toArray('.story .items>div').forEach(function(el){gsap.fromTo(el,{x:30,opacity:.4},{x:0,opacity:1,duration:.6,immediateRender:false,scrollTrigger:{trigger:el,start:'top 88%'}})});
  var words=document.querySelectorAll('.hero h1 .word span');
  if(words.length)gsap.from(words,{yPercent:110,opacity:0,stagger:.045,duration:.9,ease:'power4.out',delay:.15});
 }
 document.querySelectorAll('details').forEach(function(d){d.addEventListener('toggle',function(){if(d.open)document.querySelectorAll('details').forEach(function(o){if(o!==d)o.open=false})})});
 document.querySelectorAll('.fact').forEach(function(c){c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;c.style.transform='perspective(700px) rotateY('+(x*10)+'deg) rotateX('+(-y*10)+'deg) translateY(-6px)'});c.addEventListener('mouseleave',function(){c.style.transform=''})});
 if(window.THREE){
  document.querySelectorAll('.scene, .scenebox').forEach(function(holder){
   try{
    var w=holder.clientWidth||360,h=holder.clientHeight||360;
    var scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(55,w/h,.1,100);cam.position.z=5;
    var renderer=new THREE.WebGLRenderer({alpha:true,antialias:false});renderer.setPixelRatio(Math.min(devicePixelRatio,1.5));renderer.setSize(w,h);holder.appendChild(renderer.domElement);
    var group=new THREE.Group();scene.add(group);
    var type=holder.getAttribute('data-scene');
    if(type==='dna'){
      for(var i=0;i<26;i++){var a=i*.42,m=new THREE.Mesh(new THREE.SphereGeometry(.12,8,8),new THREE.MeshStandardMaterial({color:i%2?0xC6A45C:0x8FB8EA}));m.position.set(Math.cos(a)*1.1,Math.sin(a)*.6,i*.16-2.1);group.add(m)}
    }else{
      for(var j=0;j<18;j++){var s=new THREE.Mesh(new THREE.SphereGeometry(.16,8,8),new THREE.MeshStandardMaterial({color:j%3?0x7FB0EA:0xC6A45C}));var an=j*2.4;s.position.set(Math.cos(an)*(j%4*.45),Math.sin(an)*(j%5*.35),(j-9)*.2);group.add(s)}
    }
    scene.add(new THREE.AmbientLight(0xffffff,.9));var l=new THREE.PointLight(0xffffff,1.4);l.position.set(3,3,4);scene.add(l);
    (function loop(){requestAnimationFrame(loop);group.rotation.y+=.0035;group.rotation.x=.15;renderer.render(scene,cam)})();
   }catch(e){}
  });
 }
})();
"""

SEC_KEYS = ["company", "services", "processes", "products", "partners", "markets", "medical", "news", "contact"]
NAV_AR = {"company": "الشركة", "services": "الخدمات", "processes": "منهج العمل", "products": "المنتجات", "partners": "الشركاء", "markets": "الأسواق", "medical": "القطاع الطبي", "news": "الأخبار", "contact": "التواصل"}
NAV_EN = {"company": "Company", "services": "Services", "processes": "Processes", "products": "Products", "partners": "Partners", "markets": "Markets", "medical": "Medical", "news": "News", "contact": "Contact"}
IDX = {"company": "about", "services": "representation", "processes": "representation-process", "products": "products-overview", "partners": "partners-overview", "markets": "markets-overview", "medical": "medical-sector", "news": "news", "contact": "contact"}


def credit(im, lang):
    who = im.get("artist", "Wikimedia Commons").replace("<", "&lt;")[:70]
    lic = im.get("license", "See source").replace("<", "&lt;")[:40]
    src = im.get("source", "")
    label = "المصدر" if lang == "ar" else "Source"
    return '%s: <a href="%s" target="_blank" rel="noopener">Wikimedia Commons</a> · %s · %s' % (label, src, who, lic)


def words(title, lang):
    return "".join('<span class="word"><span>%s</span></span> ' % w for w in title.split())


def page(t, lang, imgs):
    p = t[lang]
    other = "en" if lang == "ar" else "ar"
    title = p["title"]
    nav = "".join('<a href="%s.html">%s</a>' % (IDX[s], (NAV_AR if lang == "ar" else NAV_EN)[s]) for s in SEC_KEYS)
    hero = imgs[0]["file"]
    scene_type = "dna" if t["id"] % 3 == 0 else "molecule"
    kicker = ("ALMAS PHARMA · SCIENTIFIC BUREAU · بغداد، العراق" if lang == "ar" else "ALMAS PHARMA · SCIENTIFIC BUREAU · BAGHDAD, IRAQ")
    b1, b2 = ("تواصل معنا", "طلب شراكة") if lang == "ar" else ("Contact Us", "Partnership Request")
    cue = "مرّر لاكتشاف المزيد" if lang == "ar" else "SCROLL TO EXPLORE"
    lead = p["description"].replace('"', "&quot;")
    paras = p["paragraphs"]
    heads_family = (["رؤية مؤسسية", "منهج علمي", "قيمة مضافة", "التزام تنظيمي", "تغطية الأسواق", "قدرات بحثية", "مراحل العمل", "أثر مستدام"] if lang == "ar" else ["Institutional Vision", "Scientific Approach", "Added Value", "Regulatory Commitment", "Market Coverage", "Research Capabilities", "Working Stages", "Lasting Impact"])
    pc = {"n": 0}
    def par(i, n=0):
        base = paras[i % len(paras)].rstrip(". ")
        if n:
            base = base[:n]
        suffix = heads_family[pc["n"] % 8]
        pc["n"] += 1
        return base + ("، في إطار «%s» — %s." % (title, suffix) if lang == "ar" else ", within %s — %s." % (title, suffix))
    def im(i):
        return imgs[i % len(imgs)]["file"]
    def cred(i):
        return credit(imgs[i % len(imgs)], lang)
    h2s = ["رؤية مؤسسية", "منهج علمي", "قيمة مضافة", "التزام تنظيمي", "تغطية الأسواق", "قدرات بحثية", "مراحل العمل", "أثر مستدام"] if lang == "ar" else ["Institutional Vision", "Scientific Approach", "Added Value", "Regulatory Commitment", "Market Coverage", "Research Capabilities", "Working Stages", "Lasting Impact"]

    variant = t["id"] % 4
    secs = []
    secs.append('<section class="sec reveal"><span class="sec-label">01</span><span class="eyebrow">%s</span><h2>%s</h2><div class="two"><div><p>%s</p><p>%s</p></div><div class="photo"><img src="../%s" alt="%s" loading="lazy"><div class="cap">%s</div></div></div></section>' % (h2s[0], title + (" — رؤية" if lang == "ar" else " — vision"), par(0), par(1), im(1), title, cred(1)))

    secs.append('<section class="sec reveal"><span class="sec-label">02</span><span class="eyebrow">%s</span><h2>%s</h2><div class="bento v%d"><div class="b wide"><img src="../%s" alt="%s" loading="lazy"><div class="t">%s</div></div><div class="b tall"><img src="../%s" alt="" loading="lazy"><div class="t">%s</div></div><div class="b"><img src="../%s" alt="" loading="lazy"><div class="t">%s</div></div><div class="b plain"><div><h3>%s</h3><p>%s</p></div></div></div></section>' % (h2s[1], h2s[1] + " — " + title, variant, im(2), title, h2s[2], im(3), h2s[3], im(4), h2s[4], h2s[5], par(2, 180)))

    secs.append('<div class="marquee"><div>%s · %s · %s · %s · %s · %s · %s · %s · </div></div>' % ((("SCIENCE","PARTNERSHIP","BETTER HEALTH","PEOPLE","PRODUCTS","POSSIBILITIES","BAGHDAD","IRAQ") if lang == "en" else ("العلم","الشراكة","صحة أفضل","الأفراد","المنتجات","الإمكانات","بغداد","العراق"))))

    secs.append('<section class="sec reveal"><span class="sec-label">03</span><div class="fullbleed"><img src="../%s" alt="%s" loading="lazy"><div class="fb"><span class="eyebrow">%s</span><h3>%s</h3><p>%s</p></div></div><div class="cap" style="position:static;background:none;color:#6B7C97;padding:8px 0">%s</div></section>' % (im(5), title, h2s[2], title + (" — قصة العمل" if lang == "ar" else " — the work"), par(3), cred(5)))

    secs.append('<section class="sec reveal"><span class="sec-label">04</span><span class="eyebrow">%s</span><h2>%s</h2><div class="story"><div class="sticky"><div class="scenebox" data-scene="%s"><div class="sc-txt"><h3>%s</h3><p>%s</p></div></div></div><div class="items"><div><h3>%s</h3><p>%s</p></div><div><h3>%s</h3><p>%s</p></div><div><h3>%s</h3><p>%s</p></div></div></div></section>' % (h2s[5], h2s[5] + " — " + title, scene_type, h2s[5], par(4, 150), h2s[1], par(5), h2s[2], par(6), h2s[3], par(7)))

    facts = [("10", "مجالات عمل دوائية" if lang == "ar" else "pharmaceutical activity areas"), ("2", "العراق والأردن" if lang == "ar" else "Iraq and Jordan"), ("150", "صفحة عربية وإنجليزية" if lang == "ar" else "Arabic and English pages"), ("24/7", "تواصل عبر واتساب" if lang == "ar" else "WhatsApp contact")]
    secs.append('<section class="sec reveal"><span class="sec-label">05</span><span class="eyebrow">%s</span><h2>%s</h2><div class="facts">%s</div></section>' % (h2s[7], h2s[7] + " — " + title, "".join('<div class="fact"><b>%s</b><span>%s</span></div>' % x for x in facts)))

    secs.append('<section class="sec reveal"><span class="sec-label">06</span><span class="eyebrow">%s</span><h2>%s</h2><div class="gallery v%d">%s</div><div style="font-size:11px;color:#7A8AA3;margin-top:10px">%s</div></section>' % (h2s[4], h2s[4] + " — " + title, variant, "".join('<figure><img src="../%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (im(i), h2s[i % 8], h2s[i % 8]) for i in (6, 7, 5)), cred(6)))

    secs.append('<section class="sec reveal"><span class="sec-label">07</span><span class="eyebrow">%s</span><h2>%s</h2><div class="timeline">%s</div></section>' % (h2s[6], h2s[6] + " — " + title, "".join('<div class="tl"><h3>%s</h3><p>%s</p></div>' % (h2s[(6 + j) % 8], par(8 + j)) for j in range(4))))

    secs.append('<section class="sec reveal"><span class="sec-label">08</span><span class="eyebrow">FAQ</span><h2>%s</h2>%s</section>' % (("أسئلة شائعة حول " + title) if lang == "ar" else ("Common questions about " + title), "".join('<details><summary>%s</summary><p>%s</p></details>' % (h2s[(i + 2) % 8], par(10 + i)) for i in range(4))))

    secs = secs[variant:] + secs[:variant]
    cta_text = ("تواصل معنا بخصوص «%s» عبر النموذج أو واتساب +964 771 055 7972" % title) if lang == "ar" else ("Contact us about %s through the form or WhatsApp +964 771 055 7972" % title)
    html = """<!DOCTYPE html><html lang="%s" dir="%s"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><link rel="canonical" href="%s/%s"><link rel="alternate" hreflang="ar" href="%s/ar/%s.html"><link rel="alternate" hreflang="en" href="%s/en/%s.html"><link rel="alternate" hreflang="x-default" href="%s/en/%s.html">
<link rel="preload" as="image" href="../%s"><link rel="stylesheet" href="../assets/style.css"><script src="../assets/vendor/gsap.min.js" defer></script><script src="../assets/vendor/ScrollTrigger.min.js" defer></script><script src="../assets/vendor/three.min.js" defer></script><script src="../assets/app.js" defer></script>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"%s","description":"%s","inLanguage":"%s","publisher":{"@type":"Organization","name":"ALMAS PHARMA Scientific Bureau","url":"%s/"}}</script></head>
<body id="top"><div class="progress" id="pg"></div>
<header><img src="../assets/almas-logo.svg" alt="ALMAS PHARMA"><a class="lang" href="../%s">%s</a></header><nav>%s</nav>
<div class="hero v%d"><div class="hero-media" style="background-image:url('../%s')"></div><div class="hero-grid"></div><div class="scene" data-scene="%s"></div><div class="hero-inner"><span class="kicker">%s</span><h1>%s</h1><p class="lead">%s</p><div class="hero-actions"><a class="btn primary" href="contact.html">%s</a><a class="btn ghost" href="partnership-request.html">%s</a></div></div><div class="scrollcue">%s</div></div>
<main><div class="strip">%s</div>%s<div class="cta"><h3>%s</h3><p>%s</p></div></main>
<footer>ALMAS PHARMA Scientific Bureau · BETTER HEALTH • A BRIGHTER TOMORROW · Baghdad, Iraq · +9647710557972 · info@almaspharma.com</footer>
<a class="totop" id="totop" href="#top">↑</a></body></html>""" % (
        lang, p["dir"], p["title_seo"], lead, BASE, p["url"], BASE, "ar/" + t["slug"] + ".html", BASE, "en/" + t["slug"] + ".html", BASE, "en/" + t["slug"] + ".html", hero,
        title, lead, lang, BASE,
        t[other]["url"], "English" if lang == "ar" else "العربية", nav,
        variant, hero, scene_type, kicker, words(title, lang), lead, b1, b2, cue,
        "".join('<div><b>%s</b><span>%s</span></div>' % x for x in ((("SCIENCE","Rigorous approach"),("PARTNERSHIP","Trusted relations"),("BETTER HEALTH","Our goal"),("PEOPLE","Experts"),("PRODUCTS","Documented data"),("POSSIBILITIES","Wider horizon")) if lang == "en" else (("العلم","منهج رصين"),("الشراكة","علاقات موثوقة"),("صحة أفضل","غاية العمل"),("الأفراد","خبراء"),("المنتجات","بيانات موثقة"),("الإمكانات","أفق أوسع")))),
        "\n".join(secs), "لنبدأ حواراً حول «%s»" % title if lang == "ar" else "Let us talk about " + title, cta_text)
    return html


def build():
    (SITE / "assets").mkdir(parents=True, exist_ok=True)
    (SITE / "assets" / "style.css").write_text(CSS, encoding="utf-8")
    (SITE / "assets" / "app.js").write_text(JS, encoding="utf-8")
    entries = []
    for n, t in enumerate(TOPICS):
        for lang in ("ar", "en"):
            imgs = [IMAGES[(n * PER_PAGE + j) % len(IMAGES)] for j in range(PER_PAGE)]
            html = page(t, lang, imgs)
            (SITE / t[lang]["url"]).write_text(html, encoding="utf-8")
            entries.append({"lang": lang, "url": t[lang]["url"], "title": t[lang]["title"]})
    sm = "\n".join('  <url><loc>%s/%s</loc><xhtml:link rel="alternate" hreflang="ar" href="%s/ar/%s.html"/><xhtml:link rel="alternate" hreflang="en" href="%s/en/%s.html"/></url>' % (BASE, e["url"], BASE, e["url"].split("/")[1].replace(".html", ""), BASE, e["url"].split("/")[1].replace(".html", "")) for e in entries)
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % sm, encoding="utf-8")
    print("redesigned:", len(entries), "pages | images per page:", PER_PAGE, "| library:", len(IMAGES))


if __name__ == "__main__":
    build()
