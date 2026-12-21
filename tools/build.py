# kimelazım.com sayfa üreticisi. Çalıştır: python3 tools/build.py
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
V='14'  # önbellek kırıcı
SITE='https://xn--kimelazm-zkb.com/'
# ---- 5651 / KVKK künyesi: yalnızca bu üç satırı doldurman yeterli, tüm sayfalara yansır
KUNYE_AD='[AD SOYAD / UNVAN]'
KUNYE_ADRES='[AÇIK ADRES]'
KUNYE_EPOSTA='[TEBLİGAT E-POSTA]'
def kunye_mail():
    return f'<a href="mailto:{KUNYE_EPOSTA}">{KUNYE_EPOSTA}</a>' if '@' in KUNYE_EPOSTA else KUNYE_EPOSTA
PHONE=''  # iletişim telefonu, örn. '0532 000 00 00' (boşsa gösterilmez)
def tel_href(p): return 'tel:+90'+''.join(ch for ch in p if ch.isdigit()).lstrip('0')
import json, html
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')
I=json.load(open(os.path.join(SRC,'icons.json')))
CATS=json.load(open(os.path.join(SRC,'categories.json')))  # [{n: ana kategori, i: ikon, s: [alt kategoriler]}]
def q(v): return html.escape(v,quote=True)
def kat_url(v): return 'ilanlar.html?kategori='+v.replace(' ','+')
CITIES="Adana,Adıyaman,Afyonkarahisar,Ağrı,Aksaray,Amasya,Ankara,Antalya,Ardahan,Artvin,Aydın,Balıkesir,Bartın,Batman,Bayburt,Bilecik,Bingöl,Bitlis,Bolu,Burdur,Bursa,Çanakkale,Çankırı,Çorum,Denizli,Diyarbakır,Düzce,Edirne,Elazığ,Erzincan,Erzurum,Eskişehir,Gaziantep,Giresun,Gümüşhane,Hakkari,Hatay,Iğdır,Isparta,İstanbul,İzmir,Kahramanmaraş,Karabük,Karaman,Kars,Kastamonu,Kayseri,Kilis,Kırıkkale,Kırklareli,Kırşehir,Kocaeli,Konya,Kütahya,Malatya,Manisa,Mardin,Mersin,Muğla,Muş,Nevşehir,Niğde,Ordu,Osmaniye,Rize,Sakarya,Samsun,Şanlıurfa,Siirt,Sinop,Şırnak,Sivas,Tekirdağ,Tokat,Trabzon,Tunceli,Uşak,Van,Yalova,Yozgat,Zonguldak".split(',')
def city_opts(first): return first+''.join(f'<option>{c}</option>' for c in CITIES)
LOGO='<a class="logo" href="index.html" aria-label="Kime lazım? ana sayfa"><img src="assets/logo.svg" alt="" width="42" height="42"><span class="wm">Kime lazım<span class="q">?</span></span></a>'
def ic(d,cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
IC_PLUS=ic('<path d="M12 5v14M5 12h14"/>')
IC_LIST=ic('<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r=".6"/><circle cx="4.5" cy="12" r=".6"/><circle cx="4.5" cy="18" r=".6"/>')
IC_SEARCH=ic('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>')
IC_ARROW=ic('<path d="M5 12h14M13 6l6 6-6 6"/>','ic arr')
IC_LEAF=ic('<path d="M20 4c-9 0-15 4.5-15 11 0 2 .6 3.6 1.6 5 1.2-5.5 5-9.5 9.4-11.5C12 11 9 14.5 7.6 19.6 9 20.5 10.6 21 12.3 21 17.8 21 20 15 20 4z"/>')
IC_PEOPLE=ic('<circle cx="12" cy="7.5" r="3.2"/><path d="M5.8 20v-1.2c0-3.2 2.8-5.6 6.2-5.6s6.2 2.4 6.2 5.6V20"/><circle cx="5" cy="9.3" r="2.3"/><circle cx="19" cy="9.3" r="2.3"/><path d="M1.6 18.5v-.6c0-2.2 1.5-3.9 3.6-4.2M22.4 18.5v-.6c0-2.2-1.5-3.9-3.6-4.2"/>')
IC_CYCLE=ic('<path d="M20 12a8 8 0 0 1-14.3 4.9M4 12A8 8 0 0 1 18.3 7.1"/><path d="M18.8 3v4.4h-4.4M5.2 21v-4.4h4.4"/>')
GOOGLE_SVG='<svg class="g-logo" width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.570-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.780 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.930-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'
DESCS={
 'index.html':'Kullanmadığın eşyayı ihtiyacı olan birine ücretsiz ver, sana lazım olanı burada bul. Satış ve pazarlık yok, mahalle dayanışması var.',
 'ilanlar.html':'Ücretsiz verilen eşya ilanları: mobilya, beyaz eşya, elektronik, bebek ve öğrenci eşyaları. Şehre ve kategoriye göre filtrele.',
 'ilan.html':'Ücretsiz verilen bir eşya ilanı. İhtiyacın varsa nedenini yazarak iste.',
 'ilan-ver.html':'Kullanmadığın eşyayı bir dakikada ücretsiz paylaş. Kime vereceğine talepleri okuyarak sen karar ver.',
 'giris.html':'Kime lazım? hesabına gir ya da ücretsiz üye ol. Google hesabınla veya e-postanla.',
 'hesabim.html':'Profilin, ilanların, taleplerin ve favorilerin.',
 'mesajlar.html':'Eşyayı verdiğin ya da sana verilen kişilerle yazışmaların.',
 'hakkimizda.html':'Kime lazım? kullanılmayan eşyaları ihtiyacı olan insanlara ücretsiz ulaştıran bir Pars Studios dayanışma projesidir.',
 'kurallar.html':'Kime lazım? kuralları: yalnızca ücretsiz paylaşım, satış yasağı, doğrulanmış üyelik ve güvenli teslim.',
 'iletisim.html':'Soru, öneri, şikâyet ve 5651 içerik kaldırma bildirimleri için Kime lazım? iletişim sayfası ve yer sağlayıcı künyesi.',
 'sss.html':'Kime lazım? hakkında sık sorulan sorular: üyelik, ilan verme, eşya isteme, kargo ve güvenlik.',
 'kosullar.html':'Kime lazım? kullanım koşulları, yer sağlayıcı statüsü ve 5651 uyar-kaldır prosedürü.',
 'kvkk.html':'6698 sayılı KVKK kapsamında Kime lazım? kişisel veri aydınlatma metni, saklama süreleri ve başvuru yolları.',
 '404.html':'Aradığın sayfa bulunamadı.',
}
def head(title,page,active='',desc=None,fn='index.html'):
    desc=desc or DESCS.get(fn,'Kullanmadığın eşyayı ihtiyacı olan birine ücretsiz ulaştır.')
    nav=[('ilanlar.html','İlanlar'),('index.html#nasil','Nasıl Çalışır'),('kurallar.html','Kurallar'),('sss.html','SSS')]
    n=''.join(f'<a href="{h}"{" class=active aria-current=page" if t==active else ""}>{t}</a>' for h,t in nav)
    full='Kime lazım? · '+title if page=='home' else title+' · Kime lazım?'
    canon=SITE+('' if fn=='index.html' else fn)
    return f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{q(desc)}">
<link rel="canonical" href="{canon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={V}">
<link rel="icon" href="assets/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#f6f3ee">
<meta property="og:site_name" content="Kime lazım?"><meta property="og:locale" content="tr_TR"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:title" content="{q(full)}"><meta property="og:description" content="{q(desc)}"><meta property="og:image" content="{SITE}assets/paylasim.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="module" src="assets/app.js?v={V}"></script>
</head><body data-page="{page}">
<a class="skip" href="#main">İçeriğe geç</a>
<header class="site-header"><div class="wrap">
{LOGO}
<nav class="nav" id="site-nav" aria-label="Ana menü">{n}<a class="btn btn-primary nav-cta" href="ilan-ver.html">{IC_PLUS}Eşya Ver</a></nav>
<div class="header-actions"><a class="btn btn-quiet" id="hdr-account" href="giris.html">Giriş yap</a><a class="btn btn-primary hdr-cta" href="ilan-ver.html">{IC_PLUS}Eşya Ver</a><button class="menu-btn" type="button" aria-label="Menüyü aç" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button></div>
</div></header>
<div class="menu-scrim" hidden></div>
<main id="main">
'''
FOOT=f'''</main>
<footer class="site-footer"><div class="wrap">
<div class="cols">
<div class="about">{LOGO}<p>Kullanmadığın eşyayı, ona ihtiyacı olan birine ücretsiz ulaştır. Satış yok, takas yok, sadece iyilik.</p></div>
<div><h4>Platform</h4><ul><li><a href="ilanlar.html">İlanlar</a></li><li><a href="ilan-ver.html">Eşya ver</a></li><li><a href="index.html#nasil">Nasıl çalışır</a></li><li><a href="mesajlar.html">Mesajlar</a></li><li><a href="hesabim.html">Profilim</a></li></ul></div>
<div><h4>Güven</h4><ul><li><a href="kurallar.html">Kurallar</a></li><li><a href="kurallar.html#dogrulama">Üyelik ve doğrulama</a></li><li><a href="iletisim.html?konu=5651">İçerik kaldırma bildirimi</a></li><li><a href="iletisim.html?konu=sikayet">Şikâyet bildir</a></li></ul></div>
<div><h4>Kurumsal</h4><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="kosullar.html">Kullanım koşulları</a></li><li><a href="kvkk.html">KVKK aydınlatma metni</a></li><li><button class="foot-link" type="button" data-cookie-prefs>Çerez tercihleri</button></li><li><a href="iletisim.html">İletişim</a></li><li><a href="sss.html">Sık sorulan sorular</a></li></ul>{f'<p class="foot-phone"><a href="{tel_href(PHONE)}">{PHONE}</a></p>' if PHONE else ''}</div>
</div>
<p class="kunye"><span><b>Yer sağlayıcı:</b> {KUNYE_AD}</span><span><b>Adres:</b> {KUNYE_ADRES}</span><span><b>Tebligat ve ihlal bildirimi:</b> {kunye_mail()}</span></p>
<div class="bottom"><span>© 2026 kimelazım.com</span><span>Bir Pars Studios projesidir.</span></div>
</div></footer>
<div id="toast" class="toast" role="status" aria-live="polite" hidden></div>
<script>(function(){{var h=document.querySelector('.site-header'),b=h&&h.querySelector('.menu-btn'),s=document.querySelector('.menu-scrim');if(!b)return;
function set(o){{h.classList.toggle('menu-open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Menüyü kapat':'Menüyü aç');document.documentElement.classList.toggle('no-scroll',o);if(s)s.hidden=!o;}}
b.addEventListener('click',function(){{set(!h.classList.contains('menu-open'));}});
if(s)s.addEventListener('click',function(){{set(false);}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&h.classList.contains('menu-open')){{set(false);b.focus();}}}});
window.addEventListener('resize',function(){{if(innerWidth>1000&&h.classList.contains('menu-open'))set(false);}});}})();</script>
</body></html>'''
def w(name,html): open(OUT+name,'w').write(html)
cat_opts='<option value="" disabled selected>Kategori seç</option>'+''.join(
    f'<optgroup label="{q(c["n"])}">'+''.join(f'<option value="{q(c["n"]+" / "+x)}">{q(x)}</option>' for x in c['s'])+f'<option value="{q(c["n"])}">{"Diğer "+c["n"].lower() if c["s"] else c["n"]}</option></optgroup>' for c in CATS)

# ---------- ana sayfa
FEATURED=['Ev ve mobilya','Beyaz eşya','Elektronik','Bebek ve çocuk','Giyim ve ayakkabı','Okul ve öğrenci','Mutfak','Kitap ve dergi']
def cat_tile(c):
    n=len(c['s'])
    return f'<a class="cat" href="{q(kat_url(c["n"]))}"><span class="cat-ic">{I[c["i"]]}</span><span class="cat-tx"><b>{q(c["n"])}</b><small>{n} alt kategori</small></span></a>'
by_name={c['n']:c for c in CATS}
feat_cats=''.join(cat_tile(by_name[n]) for n in FEATURED)
rest=[c for c in CATS if c['n'] not in FEATURED and c['n']!='Diğer']
rest_cats=''.join(cat_tile(c) for c in rest)
total_cats=len([c for c in CATS if c['n']!='Diğer'])
w('index.html',head('Ücretsiz eşya paylaşımı','home')+f'''
<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy">
<h1>Sana lazım değilse, birine lazımdır.</h1>
<p class="lead">Kullanmadığın eşyayı ihtiyacı olan birine ücretsiz ver, ya da sana lazım olanı burada bul. Satış ve pazarlık yok.</p>
<form class="search" action="ilanlar.html" role="search">{IC_SEARCH}<input type="search" name="q" placeholder="Ne arıyorsun? Örneğin: çalışma masası" aria-label="Eşya ara"><button class="btn btn-primary" type="submit">Ara</button></form>
<p class="hero-links"><a class="btn btn-primary btn-lg" href="ilan-ver.html">{IC_PLUS}Eşya ver</a><a class="btn btn-lg" href="ilanlar.html">{IC_LIST}İlanlara göz at</a></p>
</div>
<figure class="hero-media"><img src="assets/hero-oda.jpg" alt="Güneş alan bir odada kitaplık, sandalye ve eşyalar" width="1732" height="870" fetchpriority="high"></figure>
</div></section>
<section class="strip" aria-label="Kime lazım? nasıl bir yer"><div class="wrap strip-row">
<p><b>Tamamen ücretsiz.</b> Para, kapora, takas ya da hediye istenmez.</p>
<p><b>Kararı veren verir.</b> İlan sahibi talep notlarını okuyup kime vereceğini seçer.</p>
<p><b>Doğrulanmış üyeler.</b> İlan vermek ve istemek için doğrulanmış hesap gerekir.</p>
</div></section>
<section class="section cats-sec"><div class="wrap">
<div class="section-head"><h2>Kategoriler</h2><a href="ilanlar.html">Tüm ilanlar</a></div>
<div class="cats">{feat_cats}</div>
<details class="all-cats"><summary class="btn">Tüm kategorileri gör ({total_cats})</summary><div class="cats cats-rest">{rest_cats}</div></details>
</div></section>
<section class="section section-alt"><div class="wrap">
<div class="section-head"><h2>Yeni eklenenler</h2><a href="ilanlar.html">Tüm ilanlar</a></div>
<div class="grid" id="latest" aria-busy="true">{'<div class="card skel"><div class="thumb"></div><div class="card-body"><i></i><i></i></div></div>'*4}</div></div></section>
<section class="section how" id="nasil"><div class="wrap">
<div class="section-head"><h2>Nasıl çalışır?</h2><a href="sss.html">Sık sorulan sorular</a></div>
<div class="how-cols">
<div class="how-col"><h3>Eşya veriyorsan</h3><ol class="steps-list">
<li><strong>Üye ol.</strong> Google hesabınla ya da e-postanla bir dakikada.</li>
<li><strong>İlanını aç.</strong> Fotoğraf ekle, durumunu yaz, şehrini ve teslim şeklini seç.</li>
<li><strong>Talepleri oku.</strong> İsteyenler neden ihtiyaçları olduğunu yazar. Kime vereceğine sen karar verirsin.</li>
<li><strong>Teslim et.</strong> Seçtiğin kişiyle site içinden yazışıp elden ya da kargoyla teslim edersin.</li></ol>
<a class="btn btn-primary" href="ilan-ver.html">Eşya ver</a></div>
<div class="how-col"><h3>Bir şeye ihtiyacın varsa</h3><ol class="steps-list">
<li><strong>Üye ol.</strong> Talep göndermek için üyelik gerekir.</li>
<li><strong>İlanlara bak.</strong> Kategoriye, şehre ve teslim şekline göre filtrele.</li>
<li><strong>İste.</strong> İlanın altına kısaca kendini ve eşyayı ne için kullanacağını yaz.</li>
<li><strong>Haber bekle.</strong> Eşya sana verilirse Mesajlar bölümünde veren kişiyle yazışıp teslimi ayarlarsın.</li></ol>
<a class="btn" href="ilanlar.html">İlanlara bak</a></div>
</div></div></section>
<section class="section band"><div class="wrap">
<div><h2>Neden ücretsiz?</h2><p>İkinci el ya da sıfır, parayla eşya alınabilecek pek çok yer var. Kime lazım? parası olmadığı için ihtiyacını karşılayamayanlar için var. Burada hiçbir eşya satılmaz, karşılığında para ya da hediye istenmez.</p></div>
<div><h2>Temel kurallar</h2><ul>
<li>İlan vermek ve eşya istemek için üyelik ve doğrulanmış e-posta gerekir.</li>
<li>Alınan eşya satılamaz. Satışa çıkaranların hesabı kapatılır.</li>
<li>Bir kişinin aynı anda en fazla üç açık talebi, günde en fazla üç yeni ilanı olabilir.</li>
<li>Kuralı çiğneyen bir ilan ya da kişiyi tek tıkla bildirebilirsin.</li></ul>
<p><a href="kurallar.html">Tüm kurallar</a></p></div>
</div></section>
'''+FOOT)

# ---------- ilanlar
cat_tree=''.join(f'<details class="cat-node"><summary><label class="check"><input type="checkbox" name="kategori" value="{q(c["n"])}"> {q(c["n"])}</label></summary>'+(f'<div class="subs">'+''.join(f'<label class="check"><input type="checkbox" name="alt" value="{q(c["n"]+" / "+x)}"> {q(x)}</label>' for x in c['s'])+'</div>' if c['s'] else '')+'</details>' for c in CATS)
def checks(name,lst): return ''.join(f'<label class="check"><input type="checkbox" name="{name}" value="{x}"> {x}</label>' for x in lst)
FT='Filtrele (Kategori, Şehir, Teslim)'
w('ilanlar.html',head('İlanlar','list','İlanlar',fn='ilanlar.html')+f'''
<div class="wrap page-title"><h1>İlanlar</h1><p class="muted">Hepsi ücretsiz. Beğendiğin ilana tıkla, neden ihtiyacın olduğunu yazarak iste.</p></div>
<div class="wrap layout">
<form class="filters" id="filters" onsubmit="return false">
<div class="group"><h3>Ara</h3><input type="search" name="q" placeholder="Eşya adı" aria-label="Eşya adı"></div>
<button class="btn btn-block filters-toggle" type="button" aria-expanded="false" aria-controls="more-filters" onclick="var f=this.form;var o=f.classList.toggle('open');this.setAttribute('aria-expanded',o);this.textContent=o?'Filtreleri gizle':'{FT}';">{FT}</button>
<div class="more-filters" id="more-filters">
<div class="group"><h3>Kategori</h3><div class="cat-tree">{cat_tree}</div></div>
<div class="group"><h3>Şehir</h3><select name="sehir" aria-label="Şehir">{city_opts('<option value="">Tüm Türkiye</option>')}</select></div>
<div class="group"><h3>Teslim şekli</h3>{checks('teslim',['Elden','Kargo ile'])}</div>
<div class="group"><h3>Öncelik</h3>{checks('oncelik',['Öğrenci','Çocuklu aile','Afetzede'])}</div>
<button class="btn btn-block" type="reset">Filtreleri temizle</button>
</div>
</form>
<div><div class="list-bar"><span class="muted small" id="count" aria-live="polite">&nbsp;</span><select id="sort" aria-label="Sırala"><option value="new">En yeni</option><option value="old">En eski</option></select></div>
<div class="grid" id="results" aria-busy="true">{'<div class="card skel"><div class="thumb"></div><div class="card-body"><i></i><i></i></div></div>'*6}</div>
<div class="pager"><button class="btn" id="more" type="button" hidden>Daha fazla göster</button></div></div>
</div>
'''+FOOT)

# ---------- ilan detay (içeriği app.js doldurur)
w('ilan.html',head('İlan','detail',fn='ilan.html')+'''
<div class="wrap crumbs" id="crumbs"><a href="index.html">Ana sayfa</a> / <a href="ilanlar.html">İlanlar</a></div>
<div class="wrap" id="detail"><p class="muted">İlan yükleniyor…</p></div>
'''+FOOT)

# ---------- ilan ver
CONSENT_LISTING=[
 ('c-yasak','Yasak ürün beyanı','Bu ilanda ilaç, uyuşturucu, silah, patlayıcı, çalıntı/kaçak mal, tütün, alkol, canlı hayvan, sahte/telif ihlalli veya mevzuatça devri yasak herhangi bir ürün paylaşmadığımı beyan ederim.'),
 ('c-bedel','Mülkiyet ve bedelsizlik taahhüdü','Paylaştığım eşyanın yasal sahibi olduğumu; karşılığında hiçbir ad altında para, kargo/kapora bedeli, IBAN transferi, hediye veya takas talep etmeyeceğimi taahhüt ederim.'),
 ('c-adli','Adli kayıt paylaşımı ve yasal onay','Suç şüphesi, dolandırıcılık veya yetkili makamların (savcılık, emniyet, mahkeme) talebi hâlinde IP/trafik ve hesap kayıtlarımın yasal mevzuat gereği paylaşılacağını; <a href="kosullar.html" target="_blank">Kullanım Koşulları</a> ve <a href="kvkk.html" target="_blank">KVKK Aydınlatma Metni</a>\'ni okuduğumu kabul ederim.'),
]
def consent_box(items,name):
    return '<fieldset class="consents" data-consents><legend class="sr-only">Zorunlu onaylar</legend>'+''.join(
        f'<label class="consent"><input type="checkbox" id="{i}" name="{name}" required><span><b>{t}.</b> {x}</span></label>' for i,t,x in items)+'</fieldset>'
CONSENT_USER=[
 ('{p}-c1','Koşullar ve KVKK','<a href="kosullar.html" target="_blank">Kullanım Koşulları</a>\'nı ve <a href="kvkk.html" target="_blank">KVKK Aydınlatma Metni</a>\'ni okudum, kabul ediyorum.'),
 ('{p}-c2','Yaş ve kurallar','18 yaşından büyük olduğumu; eşyaları yalnızca ücretsiz paylaşacağımı, yasak ürün paylaşmayacağımı ve aldığım eşyayı satmayacağımı beyan ederim.'),
 ('{p}-c3','Adli talep','Suç şüphesi veya yetkili makamların talebi hâlinde işlem ve trafik kayıtlarımın (IP adresi, tarih-saat) yetkili makamlarla paylaşılacağını kabul ederim.'),
]
def user_consents(pfx): return consent_box([(i.format(p=pfx),t,x) for i,t,x in CONSENT_USER],'consent')
w('ilan-ver.html',head('Eşya ver','give',fn='ilan-ver.html')+f'''
<div class="form-page"><h1>Eşya ver</h1><p class="muted">Üç kısa adım. İlanın yayınlanınca isteyenlerin notlarını ilan sayfandan ve Profilim'den okursun.</p>
<div id="gate"></div>
<form class="form-card give" id="give-form" novalidate hidden>
<section class="step"><h2><span class="step-no">1</span>Eşya ve fotoğraflar</h2>
<div class="field"><label for="f-title">Başlık</label><input id="f-title" name="title" type="text" minlength="3" maxlength="80" required placeholder="Örneğin: 32 inç televizyon" aria-describedby="e-title"><p class="field-error" id="e-title" hidden></p></div>
<div class="row2"><div class="field"><label for="f-cat">Kategori</label><select id="f-cat" name="category" required aria-describedby="e-cat">{cat_opts}</select><p class="field-error" id="e-cat" hidden></p></div>
<div class="field"><label for="f-cond">Durumu</label><select id="f-cond" name="condition"><option>Yeni gibi</option><option>Az kullanılmış</option><option>Kullanılmış, çalışır</option><option>Tamir gerekiyor</option></select></div></div>
<div class="field"><label for="f-desc">Açıklama</label><textarea id="f-desc" name="desc" minlength="10" maxlength="2000" required placeholder="Eşyanın durumu, eksikleri, ölçüleri. Kime vermek istediğini de yazabilirsin." aria-describedby="e-desc"></textarea><p class="field-error" id="e-desc" hidden></p></div>
<div class="field"><span class="label" id="l-photos">Fotoğraflar</span>
<label class="upload" id="dropzone" for="f-photos"><input id="f-photos" type="file" accept="image/*" multiple class="sr-only" aria-labelledby="l-photos"><span class="up-main">Fotoğrafları buraya sürükle ya da seçmek için tıkla</span><span class="hint">En fazla 4 fotoğraf. Kapak fotoğrafını seçebilirsin.</span></label>
<div class="previews" id="previews"></div></div>
</section>
<section class="step"><h2><span class="step-no">2</span>Konum ve teslim</h2>
<div class="row2"><div class="field"><label for="f-city">Şehir</label><select id="f-city" name="city" required aria-describedby="e-city">{city_opts('<option value="">Şehir seç</option>')}</select><p class="field-error" id="e-city" hidden></p></div>
<div class="field"><label for="f-district">İlçe</label><input id="f-district" name="district" type="text" maxlength="40" required placeholder="Örneğin: Çankaya" aria-describedby="e-district"><p class="field-error" id="e-district" hidden></p></div></div>
<fieldset class="field"><legend class="label">Teslim şekli</legend><label class="check"><input type="checkbox" name="delivery" value="Elden" checked> Elden teslim</label><label class="check"><input type="checkbox" name="delivery" value="Kargo ile"> Kargo ile (alıcı ödemeli, ücreti kargo firmasına ödenir)</label><p class="field-error" id="e-delivery" hidden></p></fieldset>
<div class="field"><label for="f-prio">Öncelik vermek istediğin kişiler</label><select id="f-prio" name="priority"><option>Fark etmez</option><option>Öğrenci</option><option>Çocuklu aile</option><option>Afetzede</option></select></div>
</section>
<section class="step"><h2><span class="step-no">3</span>Yasal onaylar</h2>
<p class="muted small">Üç kutunun tamamı işaretlenmeden ilan yayınlanamaz.</p>
{consent_box(CONSENT_LISTING,'consent')}
</section>
<p class="form-error" id="give-error" role="alert" hidden></p>
<button class="btn btn-primary btn-lg" type="submit" disabled>İlanı yayınla</button>
</form></div>
'''+FOOT)

# ---------- giriş / üye ol
w('giris.html',head('Giriş yap','auth',fn='giris.html')+f'''
<div class="auth">
<h1>Hesabına gir veya aramıza katıl</h1>
<div class="form-card auth-card">
<div class="tabs" role="tablist" aria-label="Giriş ya da üyelik">
<button class="tab" type="button" role="tab" id="t-giris" aria-controls="p-giris" aria-selected="true">Giriş yap</button>
<button class="tab" type="button" role="tab" id="t-uye" aria-controls="uye" aria-selected="false" tabindex="-1">Üye ol</button>
</div>
<div class="tab-panel" id="p-giris" role="tabpanel" aria-labelledby="t-giris">
<button class="btn btn-block btn-google" type="button" data-google>{GOOGLE_SVG}<span>Google ile devam et</span></button>
<div class="or"><span>ya da e-postayla</span></div>
<form id="login-form">
<div class="field"><label for="l-email">E-posta</label><input id="l-email" type="email" autocomplete="email" required></div>
<div class="field"><label for="l-pass">Şifre</label><input id="l-pass" type="password" autocomplete="current-password" required></div>
<p class="form-error" id="login-error" role="alert" hidden></p>
<button class="btn btn-primary btn-block" type="submit">Giriş yap</button></form>
<p class="small center"><button class="link-btn" type="button" id="forgot">Şifremi unuttum</button></p>
</div>
<div class="tab-panel" id="uye" role="tabpanel" aria-labelledby="t-uye" hidden>
<p class="muted small">Ücretsizdir. Bilgilerin diğer üyelerle paylaşılmaz, ilanlarda yalnızca adın ve soyadının baş harfi görünür.</p>
<button class="btn btn-block btn-google" type="button" data-google>{GOOGLE_SVG}<span>Google ile üye ol</span></button>
<p class="hint center">Google ile ilk girişte, profilini tamamlarken onay kutularını işaretlemen istenir.</p>
<div class="or"><span>ya da e-postayla</span></div>
<form id="signup-form">
<div class="row2"><div class="field"><label for="s-name">Ad</label><input id="s-name" type="text" autocomplete="given-name" maxlength="40" required></div><div class="field"><label for="s-surname">Soyad</label><input id="s-surname" type="text" autocomplete="family-name" maxlength="40" required></div></div>
<div class="field"><label for="s-city">Şehir</label><select id="s-city" required>{city_opts('<option value="">Şehir seç</option>')}</select></div>
<div class="field"><label for="s-email">E-posta</label><input id="s-email" type="email" autocomplete="email" required><div class="hint">Bu adrese bir doğrulama bağlantısı göndereceğiz.</div></div>
<div class="field"><label for="s-pass">Şifre</label><input id="s-pass" type="password" autocomplete="new-password" minlength="8" required><div class="hint">En az 8 karakter.</div></div>
{user_consents('s')}
<p class="form-error" id="signup-error" role="alert" hidden></p>
<button class="btn btn-primary btn-block" type="submit" disabled>Üye ol</button></form>
</div>
</div></div>
'''+FOOT)

# ---------- hesabım
w('hesabim.html',head('Profilim','account',fn='hesabim.html')+f'''
<div class="wrap page-title"><h1>Profilim</h1></div>
<div class="wrap account" id="account" aria-busy="true"><div class="panel skel-panel"><i></i><i></i><i></i></div><div class="panel skel-panel"><i></i><i></i></div></div>
<template id="profile-tpl">
<form class="form-card" id="profile-form">
<h2 class="card-title">Profil bilgilerin</h2>
<p class="muted small" data-first>İlan verebilmek ve eşya isteyebilmek için profilini tamamla.</p>
<div class="field avatar-field"><span class="avatar avatar-lg" id="p-avatar"></span><div><span class="label">Profil resmi</span><label class="btn btn-sm" for="p-photo">Resim seç</label> <button class="btn btn-sm btn-danger" type="button" id="p-photo-rm" hidden>Kaldır</button><input id="p-photo" type="file" accept="image/*" class="sr-only"><div class="hint">İsteğe bağlı. Yuvarlak kırpılır, ilanlarında ve mesajlarında görünür.</div></div></div>
<div class="row2"><div class="field"><label for="p-name">Ad</label><input id="p-name" type="text" maxlength="40" required></div><div class="field"><label for="p-surname">Soyad</label><input id="p-surname" type="text" maxlength="40" required></div></div>
<div class="field"><label for="p-city">Şehir</label><select id="p-city" required>{city_opts('<option value="">Şehir seç</option>')}</select></div>
<div data-first>{user_consents('p')}</div>
<p class="form-error" id="profile-error" role="alert" hidden></p>
<button class="btn btn-primary" type="submit">Kaydet</button>
</form></template>
'''+FOOT)

w('mesajlar.html',head('Mesajlar','messages',fn='mesajlar.html')+'''
<div class="wrap page-title"><h1>Mesajlar</h1><p class="muted">Eşyayı verdiğin ya da sana verilen kişilerle yazışmaların.</p></div>
<div class="wrap"><div class="inbox" id="inbox" aria-busy="true"><div class="inbox-list"><div class="skel-row"></div><div class="skel-row"></div><div class="skel-row"></div></div><div class="inbox-main"></div></div></div>
'''+FOOT)

def page(fn,title,body,active='',pg='text'):
    w(fn,head(title,pg,active,fn=fn)+'<div class="prose wrap">'+body+'</div>\n'+FOOT)

page('hakkimizda.html','Hakkımızda','''
<h1>Hakkımızda</h1>
<p class="lead">Kime lazım?, evlerde kullanılmadan duran eşyaları onlara gerçekten ihtiyacı olan insanlara ücretsiz ulaştırmak için kuruldu.</p>
<p>Hepimizin evinde bir köşede duran bir şey var: yenisi alındığı için kenara konmuş bir televizyon, çocuklar büyüdüğü için kullanılmayan bir bebek arabası, sınavı bitmiş bir öğrencinin kitapları. Bu eşyalar bizim için artık yer kaplıyor, ama başka biri için bir ihtiyacın karşılanması demek.</p>
<p>Parayla eşya alınabilecek pek çok yer zaten var. Biz parası olmadığı için ihtiyacını karşılayamayanlara, öğrencilere, yeni bir hayata başlayanlara ve zor bir dönemden geçen ailelere odaklanıyoruz. Bu yüzden burada hiçbir şey satılmaz, pazarlık yapılmaz, karşılığında bir şey istenmez.</p>
<h2>Nasıl güvende tutuyoruz</h2>
<p>İlan vermek ve eşya istemek için üyelik ve doğrulanmış e-posta gerekir. İlan sahibi, eşyayı kime vereceğine talep notlarını okuyarak kendisi karar verir. Telefon ya da adres gibi bilgiler herkese açık görünmez, yalnızca eşyanın verildiği kişiyle site içi mesajlaşmada paylaşılır. Aldığı eşyayı satışa çıkaranların hesabı kalıcı olarak kapatılır. Ayrıntılar <a href="kurallar.html">Kurallar</a> sayfasında.</p>
<h2>Kimiz</h2>
<p>Kime lazım?, bir Pars Studios projesidir. Sosyal bir proje olarak başladı ve öyle kalacak: sitede reklam yok, üyelik ve kullanım ücretsiz.</p>
''')

page('kurallar.html','Kurallar','''
<h1>Kurallar</h1>
<p class="lead">Burası bir iyilik platformu. Kurallar az ama nettir ve herkes için geçerlidir.</p>
<h2>Ücretsiz paylaşım</h2>
<ul><li>Eşyalar yalnızca ücretsiz verilir. Para, hediye, takas ya da kapora istenemez.</li>
<li>Kargo ile gönderimde yalnızca kargo ücreti, eşyayı alan kişi tarafından kargo firmasına ödenir.</li>
<li>Satılması yasak olan ürünler (ilaç, silah, alkol, tütün, canlı hayvan gibi) ilana konamaz.</li></ul>
<h2 id="dogrulama">Üyelik ve doğrulama</h2>
<ul><li>İlan vermek ve eşya istemek için üye olmak ve e-posta adresini doğrulamak gerekir. Google ile girenlerin adresi Google tarafından doğrulanmış sayılır.</li>
<li>Bir kişi yalnızca bir hesap açabilir. Aynı kişiye ait birden çok hesap kapatılır.</li>
<li>Kişisel bilgilerin diğer üyelerle paylaşılmaz. İlanlarda yalnızca adın ve soyadının baş harfi görünür.</li></ul>
<h2>Talep ve teslim</h2>
<ul><li>Bir eşyayı isterken neden ihtiyacın olduğunu kısaca yazarsın. Kime verileceğine ilan sahibi karar verir.</li>
<li>Aynı anda en fazla üç açık talebin olabilir. Talebin sonuçlanınca yeni talep açabilirsin.</li>
<li>Bir kişi 24 saat içinde en fazla üç yeni ilan açabilir.</li>
<li>İlanlarda ve mesajlarda IBAN, ücret, kargo parası, kapora ya da satış ifadeleri kullanılamaz; sistem bu ifadeleri içeren gönderimleri engeller.</li>
<li>Üç farklı üyenin bildirdiği ilan, incelenene kadar otomatik olarak yayından kaldırılır.</li>
<li>İlan sahibi bir kişiyi seçtiğinde ikiniz arasında site içi mesajlaşma açılır. Teslim yerini ve zamanını orada konuşursunuz.</li>
<li>Elden teslimde kalabalık ve herkese açık bir yerde buluşmanızı öneririz.</li></ul>
<h2>Satış yasağı</h2>
<ul><li>Buradan alınan eşya satılamaz. Satışa çıkarıldığı tespit edilen hesap kalıcı olarak kapatılır.</li>
<li>Kuralları çiğneyen bir ilan ya da kişi gördüğünde ilan sayfasındaki "Bu ilanı bildir" bağlantısını kullan ya da <a href="iletisim.html?konu=sikayet">bize yaz</a>.</li></ul>
''','Kurallar')

page('iletisim.html','İletişim','''
<h1>İletişim</h1>
<p class="lead">Bir öneri, soru ya da şikâyetin mi var? Okuyoruz.</p>
<div class="contact">
<form class="form-card" id="contact-form">
<div class="row2"><div class="field"><label for="c-name">Adın</label><input id="c-name" type="text" maxlength="80" required></div>
<div class="field"><label for="c-email">E-posta adresin</label><input id="c-email" type="email" maxlength="120" required></div></div>
<div class="field"><label for="c-topic">Konu</label><select id="c-topic"><option value="soru">Soru</option><option value="oneri">Öneri</option><option value="sikayet">Şikâyet bildirimi</option><option value="5651">5651 İhlal / İçerik Kaldırma Bildirimi</option><option value="diger">Diğer</option></select></div>
<div class="field"><label for="c-msg">Mesajın</label><textarea id="c-msg" maxlength="3000" required></textarea><div class="hint">Bir ilanı ya da içeriği bildiriyorsan bağlantısını ve hangi hakkının ihlal edildiğini de yaz.</div></div>
<p class="form-error" id="contact-error" hidden></p>
<button class="btn btn-primary" type="submit">Gönder</button>
</form>
<aside class="contact-info">
'''+(f'<div class="ci"><span class="kicker">Telefon</span><a class="ci-big" href="{tel_href(PHONE)}">{PHONE}</a><span class="muted small">Hafta içi 10:00 ile 18:00 arası</span></div>' if PHONE else '')+'''
<div class="ci"><span class="kicker">Yanıt süresi</span><p>Formdan gelen mesajlara genellikle bir iş günü içinde e-postayla dönüyoruz.</p></div>
<div class="ci"><span class="kicker">Şikâyet</span><p>Kurallara aykırı bir ilan gördüysen ilan sayfasındaki <strong>Bu ilanı bildir</strong> bağlantısı en hızlı yoldur.</p></div>
<div class="ci"><span class="kicker">Sık sorulanlar</span><p>Çoğu sorunun cevabı <a href="sss.html">SSS</a> ve <a href="kurallar.html">Kurallar</a> sayfalarında.</p></div>
<div class="ci kunye-block"><span class="kicker">Yer sağlayıcı künyesi (5651)</span><dl><dt>Unvan / Ad Soyad</dt><dd>'''+KUNYE_AD+'''</dd><dt>Açık adres</dt><dd>'''+KUNYE_ADRES+'''</dd><dt>Tebligat e-postası</dt><dd>'''+kunye_mail()+'''</dd><dt>Proje</dt><dd>Pars Studios</dd></dl></div>
</aside>
</div>
''',pg='contact')

page('sss.html','Sık sorulan sorular','''
<h1>Sık sorulan sorular</h1>
<p class="lead">Aklına takılan bir şey burada yoksa <a href="iletisim.html">bize yaz</a>.</p>
<h2>Genel</h2>
<details class="faq"><summary>Kime lazım? gerçekten ücretsiz mi?</summary><p>Evet. Üyelik, ilan vermek, eşya istemek ve mesajlaşmak tamamen ücretsiz. Sitede reklam da yok. Eşya karşılığında para, hediye ya da takas istemek kurallara aykırıdır.</p></details>
<details class="faq"><summary>Kimler eşya isteyebilir?</summary><p>Üye olan ve e-posta adresini doğrulayan herkes. İlan sahibi isterse öğrenciler, aileler gibi öncelik verdiği kişileri ilanında belirtebilir. Kime verileceğine her zaman ilan sahibi karar verir.</p></details>
<details class="faq"><summary>Neden üye olmam gerekiyor?</summary><p>Eşyaların gerçekten ihtiyacı olanlara gitmesi ve satıcıların siteyi kötüye kullanmaması için. Doğrulanmış hesaplar sayesinde kuralları çiğneyen kişileri kalıcı olarak uzaklaştırabiliyoruz.</p></details>
<h2>Eşya vermek</h2>
<details class="faq"><summary>Nasıl ilan veririm?</summary><p>Üye olup e-postanı doğruladıktan sonra üstteki <strong>Eşya ver</strong> düğmesine bas. Fotoğraf ekle, eşyanın durumunu, şehrini ve teslim şeklini yaz. İlanın hemen yayına girer.</p></details>
<details class="faq"><summary>Kime vereceğimi nasıl seçerim?</summary><p>İlanına gelen talepleri, kişilerin neden ihtiyaç duyduklarını yazdıkları notlarla birlikte görürsün. Birini seçtiğinde aranızda site içi mesajlaşma açılır, diğer talepler kibarca kapatılır.</p></details>
<details class="faq"><summary>Eşyayı teslim ettikten sonra ne yapmalıyım?</summary><p>İlan sayfasında <strong>Teslim edildi</strong> düğmesine bas. İlan yayından kalkar ve profilinde teslim ettiğin eşyalar arasında görünür.</p></details>
<h2>Eşya istemek</h2>
<details class="faq"><summary>Aynı anda kaç eşya isteyebilirim?</summary><p>En fazla üç açık talebin olabilir. Bir talebin sonuçlandığında yenisini açabilirsin. Böylece eşyalar daha adil dağılır.</p></details>
<details class="faq"><summary>Seçildiğimi nasıl anlarım?</summary><p>Üst menüdeki <strong>Mesajlar</strong> bölümünde ilan sahibiyle yazışman açılır ve okunmamış mesaj sayısı görünür. Taleplerinin durumunu <strong>Profil</strong> sayfanda da görebilirsin.</p></details>
<details class="faq"><summary>Kargo ücretini kim öder?</summary><p>Kargo ile gönderimde kargo ücretini eşyayı alan kişi kargo firmasına öder. İlan sahibine hiçbir ödeme yapılmaz.</p></details>
<h2>Güvenlik ve hesap</h2>
<details class="faq"><summary>Telefon numaram ya da adresim görünür mü?</summary><p>Hayır. İlanlarda yalnızca adın, soyadının baş harfi ve (eklediysen) profil resmin görünür. Adres ve telefon gibi bilgileri yalnızca eşyanın verildiği kişiyle mesajlarda kendin paylaşırsın.</p></details>
<details class="faq"><summary>Profil resmimi nasıl değiştiririm?</summary><p>Üst menüden <strong>Profil</strong>'e gir, <strong>Resim seç</strong> ile bir fotoğraf yükle ve kaydet. Resim yuvarlak kırpılır. İstediğin zaman kaldırabilirsin.</p></details>
<details class="faq"><summary>Kurallara uymayan birini nasıl bildiririm?</summary><p>İlan sayfasındaki <strong>Bu ilanı bildir</strong> bağlantısını kullan ya da <a href="iletisim.html?konu=sikayet">iletişim formundan</a> yaz. Her bildirimi inceliyoruz.</p></details>
<details class="faq"><summary>Hesabımı nasıl silerim?</summary><p>Profil sayfanın altındaki <strong>Hesabımı sil</strong> düğmesiyle. İlanların, taleplerin ve profilin kalıcı olarak silinir.</p></details>
''','SSS')

page('kosullar.html','Kullanım koşulları','''
<h1>Kullanım koşulları</h1>
<p class="lead">kimelazım.com'u kullanarak aşağıdaki koşulları kabul etmiş olursun.</p>
<h2>1. Hizmet</h2>
<p>Kime lazım? (kimelazım.com), Pars Studios tarafından işletilen, kullanılmayan eşyaların ücretsiz olarak ihtiyacı olan kişilere verilmesine aracılık eden bir platformdur. Platform eşyaların sahibi, satıcısı ya da taşıyıcısı değildir. Eşyanın verilmesi ve teslimi tamamen ilan sahibi ile eşyayı alan kişi arasında gerçekleşir.</p>
<h2>2. Üyelik</h2>
<ul><li>Üye olmak için 18 yaşını doldurmuş olmak gerekir.</li>
<li>Üyelik bilgilerinin doğru olmasından ve hesabının güvenliğinden sen sorumlusun.</li>
<li>Her kişi tek bir hesap açabilir.</li></ul>
<h2>3. İlanlar ve talepler</h2>
<ul><li>İlanlar yalnızca ücretsiz verilecek eşyalar için açılır. Ücret, kapora, hediye ya da takas istemek yasaktır.</li>
<li>İlan sahibi, eşyanın açıklamada yazdığı gibi olmasından sorumludur.</li>
<li>Satışı ya da devri yasak ürünler, sağlığa zararlı ya da tehlikeli eşyalar ilana konamaz.</li>
<li>Talep notunda doğru bilgi verilmelidir. Alınan eşya satılamaz.</li></ul>
<h2>4. Yaptırımlar</h2>
<p>Kurallara aykırı ilanlar ve mesajlar uyarı yapılmadan kaldırılabilir. Kuralları çiğneyen, eşyayı satışa çıkaran ya da diğer üyeleri yanıltan kişilerin hesabı kapatılabilir.</p>
<h2 id="5651">5. Yer sağlayıcı statüsü ve 5651 m. 5 uyar-kaldır prosedürü</h2>
<p>kimelazım.com, 5651 sayılı İnternet Ortamında Yapılan Yayınların Düzenlenmesi ve Bu Yayınlar Yoluyla İşlenen Suçlarla Mücadele Edilmesi Hakkında Kanun kapsamında <strong>yer sağlayıcıdır</strong>. İlanları, fotoğrafları ve mesajları üyeler kendileri oluşturur; platform bu içerikleri yayınlamadan önce kontrol etmekle ya da hukuka aykırı bir faaliyetin söz konusu olup olmadığını araştırmakla yükümlü değildir.</p>
<ul><li>Hukuka aykırı olduğunu düşündüğün bir içeriği, ilan sayfasındaki <strong>Bu ilanı bildir</strong> düğmesiyle ya da '''+kunye_mail()+''' adresine yazarak bildirebilirsin. Bildirimde içeriğin bağlantısını ve aykırılığın gerekçesini belirt.</li>
<li>Bildirimler <strong>en geç 24 saat içinde</strong> incelenir. Hukuka aykırılığı tespit edilen içerik, 5651 sayılı Kanun'un 5. maddesi uyarınca yayından kaldırılır.</li>
<li>Üç farklı doğrulanmış üye tarafından bildirilen ilanlar inceleme beklenmeden otomatik olarak gizlenir.</li>
<li>Kanunun 5. maddesinin 3. fıkrası gereği, yer sağlayıcı olarak sunduğumuz hizmetlere ilişkin trafik bilgileri (IP adresi, port, tarih-saat, işlem türü) en az bir, en fazla iki yıl süreyle saklanır ve yalnızca yetkili makamların talebiyle paylaşılır.</li></ul>
<p class="kunye-inline"><b>Yer sağlayıcı:</b> '''+KUNYE_AD+''' · <b>Adres:</b> '''+KUNYE_ADRES+''' · <b>Tebligat:</b> '''+kunye_mail()+'''</p>
<h2>6. Otomatik denetim</h2>
<p>İlan ve mesajlar, dolandırıcılığı ve yasak ürün paylaşımını önlemek için otomatik olarak denetlenir. IBAN, ücret, kapora, kargo parası ya da satış ifadeleri içeren gönderimler engellenir. İlan metinleri ve fotoğrafları otomatik içerik güvenliği servisiyle taranabilir; şüpheli bulunan ilanlar incelemeye alınır ya da yayından kaldırılır.</p>
<h2>7. Sorumluluk</h2>
<p>Pars Studios, üyeler arasındaki teslim, eşyanın durumu ya da üyelerin davranışlarından doğan zararlardan sorumlu değildir. Buluşmaları kalabalık ve herkese açık yerlerde yapmanı öneririz.</p>
<h2>8. Değişiklikler</h2>
<p>Bu koşullar gerektiğinde güncellenebilir. Güncel metin her zaman bu sayfadadır. Sorular için <a href="iletisim.html">iletişim</a> sayfasını kullanabilirsin.</p>
<p class="muted small">Son güncelleme: 21 Aralık 2026</p>
''')

page('kvkk.html','KVKK aydınlatma metni','''
<h1>KVKK aydınlatma metni</h1>
<p class="lead">6698 sayılı Kişisel Verilerin Korunması Kanunu'nun ("KVKK") 10. maddesi uyarınca, kişisel verilerinin hangi amaçla ve nasıl işlendiğini aşağıda açıklıyoruz.</p>
<h2>1. Veri sorumlusu</h2>
<dl class="kunye-dl"><dt>Unvan / Ad Soyad</dt><dd>'''+KUNYE_AD+'''</dd><dt>Açık adres</dt><dd>'''+KUNYE_ADRES+'''</dd><dt>Tebligat e-postası</dt><dd>'''+kunye_mail()+'''</dd><dt>Hizmet</dt><dd>Kime lazım? (kimelazım.com), bir Pars Studios projesi</dd></dl>
<h2>2. İşlenen kişisel veri kategorileri</h2>
<ul><li><strong>Kimlik:</strong> ad, soyad, (isteğe bağlı) profil fotoğrafı.</li>
<li><strong>İletişim:</strong> e-posta adresi, şehir.</li>
<li><strong>İlan ve fotoğraf:</strong> ilan başlığı, açıklaması, fotoğraflar, şehir ve ilçe.</li>
<li><strong>Talep ve mesaj:</strong> talep notların, eşya sahibiyle yazışmaların, şikâyet ve engelleme kayıtların.</li>
<li><strong>Hukuki işlem:</strong> onay kutularıyla verdiğin beyanlar ve bunların zaman damgası ile sürüm bilgisi.</li>
<li><strong>İşlem güvenliği:</strong> IP adresi, port bilgisi, tarih-saat damgası, cihaz/tarayıcı bilgisi ve işlem türü (giriş, kayıt, ilan açma, mesaj gönderme, şikâyet). Bunlar 5651 sayılı Kanun m. 5/3 kapsamındaki trafik loglarını da içerir.</li></ul>
<h2>3. İşleme amaçları</h2>
<p>Üyeliğini oluşturmak, ilan ve talepleri yayınlamak, eşya sahibi ile eşyayı isteyen kişinin iletişim kurmasını sağlamak, dolandırıcılığı, satış yasağının çiğnenmesini ve yasak ürün paylaşımını önlemek, şikâyetleri incelemek, 5651 sayılı Kanun'dan doğan yer sağlayıcı yükümlülüklerini yerine getirmek ve yetkili makamların bilgi taleplerini yanıtlamak.</p>
<h2>4. Hukuki sebepler</h2>
<p>Verilerin KVKK m. 5/2 kapsamında; (c) üyelik sözleşmesinin kurulması ve ifası, (ç) 5651 sayılı Kanun başta olmak üzere hukuki yükümlülüklerin yerine getirilmesi, (e) bir hakkın tesisi, kullanılması veya korunması ve (f) platform güvenliği için meşru menfaatimiz hukuki sebeplerine dayanılarak işlenir. Yurt dışına aktarım bakımından açık rızan alınır.</p>
<h2>5. Aktarım ve yurt dışına aktarım (KVKK m. 9)</h2>
<p>Ad ve soyadının baş harfi ile (eklediysen) profil resmin ilanlarında ve mesajlarında görünür. Talep notun yalnızca ilan sahibine, mesajların yalnızca yazıştığın kişiye görünür.</p>
<p>Sitenin altyapısı <strong>Google Firebase</strong> (Google Ireland Ltd.; kimlik doğrulama, veritabanı ve sunucu işlevleri) üzerinde çalışır. İlan metinleri ve fotoğrafları, otomatik içerik güvenliği taraması için <strong>OpenAI Moderation API</strong> (OpenAI, L.L.C., ABD) hizmetine gönderilir; bu servis yalnızca içeriğin kurallara aykırı olup olmadığını değerlendirir. Bu hizmet sağlayıcılar yurt dışında bulunduğundan veriler, KVKK m. 9 kapsamındaki standart sözleşmeler ve hukuki güvenceler çerçevesinde ve açık rızana dayanılarak yurt dışına aktarılır.</p>
<p>Suç şüphesi ya da yetkili makamların (savcılık, emniyet, mahkeme) talebi hâlinde kimlik, hesap ve trafik kayıtları mevzuat gereği bu makamlarla paylaşılır.</p>
<h2>6. Saklama süreleri</h2>
<div class="table-wrap"><table class="table"><thead><tr><th scope="col">Veri</th><th scope="col">Saklama süresi</th></tr></thead><tbody>
<tr><td>Üyelik ve profil bilgileri</td><td>Hesap silinene kadar</td></tr>
<tr><td>İlanlar ve fotoğraflar</td><td>İlan ya da hesap silinene kadar</td></tr>
<tr><td>Mesaj kayıtları</td><td>Hesap ya da yazışma silinene kadar</td></tr>
<tr><td>Onay kayıtları (beyanlar ve zaman damgaları)</td><td>Hesap silinene kadar, uyuşmazlık hâlinde zamanaşımı süresince</td></tr>
<tr><td>5651 trafik ve işlem logları (audit_logs)</td><td>En az 1 yıl, en fazla 2 yıl; süre dolunca otomatik silinir</td></tr>
</tbody></table></div>
<h2>7. Çerezler ve yerel depolama</h2>
<p>Sitede reklam ya da izleme çerezi kullanılmaz. Oturumunu açık tutmak ve güvenliği sağlamak için tarayıcının yerel depolama alanı kullanılır; bu zorunludur. İlk ziyaretinde çıkan çerez bildiriminde tercihini seçebilir, sayfanın altındaki <strong>Çerez tercihleri</strong> bağlantısıyla istediğin zaman değiştirebilirsin.</p>
<h2>8. KVKK m. 11 kapsamındaki hakların</h2>
<p>Kişisel verilerinin işlenip işlenmediğini öğrenme, işlenmişse bilgi talep etme, işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme, yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme, eksik veya yanlış işlenmişse düzeltilmesini, KVKK m. 7 şartları çerçevesinde silinmesini veya yok edilmesini isteme, bu işlemlerin aktarılan üçüncü kişilere bildirilmesini isteme, münhasıran otomatik sistemlerle analiz edilmesi sonucu aleyhine bir sonuç çıkmasına itiraz etme ve kanuna aykırı işleme nedeniyle zarara uğraman hâlinde zararın giderilmesini talep etme hakların vardır.</p>
<h2>9. Başvuru yolu</h2>
<p>Başvurunu, kimliğini tespit edici bilgilerle birlikte yazılı olarak '''+KUNYE_ADRES+''' adresine ya da kayıtlı e-posta adresinden '''+kunye_mail()+''' adresine iletebilirsin. Başvurular en geç <strong>30 gün</strong> içinde ücretsiz olarak sonuçlandırılır. Hesabını ve verilerini Profilim sayfasından kendin de silebilirsin; 5651 kapsamında saklanması zorunlu trafik logları yasal süre dolana kadar saklanır.</p>
<p class="muted small">Metin sürümü: 2026-12-21 · Son güncelleme: 21 Aralık 2026</p>
''')
import re
nf=head('Sayfa bulunamadı','text',fn='404.html')+'<div class="prose wrap"><span class="kicker">Hata 404</span><h1>Aradığın sayfa burada değil</h1><p class="lead">Bağlantı eski ya da yanlış yazılmış olabilir.</p><p><a class="btn btn-primary" href="index.html">Ana sayfaya dön</a> <a class="btn" href="ilanlar.html">İlanlara bak</a></p></div>\n'+FOOT
nf=re.sub(r'(href|src)="(?!https?:|/|#)', r'\1="/', nf)  # 404 her dizinden çalışsın diye kök yolları
w('404.html',nf)
print('ok')

# ---------- yasaklı ifade kalıpları: src/moderation.json -> firestore.rules ve functions/
MODJ=json.load(open(os.path.join(SRC,'moderation.json')))
def rules_str(alts): return "'(?s).*(" + '|'.join(alts).replace('\\','\\\\') + ").*'"
rp=OUT+'firestore.rules'; rs=open(rp).read()
block=("    // BEGIN MODERATION (tools/build.py yazar)\n"
       f"    function scamRe() {{ return {rules_str(MODJ['scam'])}; }}\n"
       f"    function bannedRe() {{ return {rules_str(MODJ['banned'])}; }}\n"
       "    // END MODERATION")
rs=re.sub(r'    // BEGIN MODERATION.*?// END MODERATION', lambda m: block, rs, flags=re.S)
open(rp,'w').write(rs)
os.makedirs(OUT+'functions',exist_ok=True)
json.dump(MODJ,open(OUT+'functions/moderation.json','w'),ensure_ascii=False,indent=2)
print('rules+functions ok')
