# kimelazım.com sayfa üreticisi. Çalıştır: python3 tools/build.py
import os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
V='13'  # önbellek kırıcı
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
LOGO='<a class="logo" href="index.html" aria-label="Kime lazım? ana sayfa"><img src="assets/logo.svg" alt="" width="48" height="48"><span class="wm"><span class="k">KİME</span> <span class="l">LAZIM ?</span></span></a>'
def ic(d,cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
IC_PLUS=ic('<path d="M12 5v14M5 12h14"/>')
IC_LIST=ic('<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r=".6"/><circle cx="4.5" cy="12" r=".6"/><circle cx="4.5" cy="18" r=".6"/>')
IC_SEARCH=ic('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>')
IC_ARROW=ic('<path d="M5 12h14M13 6l6 6-6 6"/>','ic arr')
IC_LEAF=ic('<path d="M20 4c-9 0-15 4.5-15 11 0 2 .6 3.6 1.6 5 1.2-5.5 5-9.5 9.4-11.5C12 11 9 14.5 7.6 19.6 9 20.5 10.6 21 12.3 21 17.8 21 20 15 20 4z"/>')
IC_PEOPLE=ic('<circle cx="12" cy="7.5" r="3.2"/><path d="M5.8 20v-1.2c0-3.2 2.8-5.6 6.2-5.6s6.2 2.4 6.2 5.6V20"/><circle cx="5" cy="9.3" r="2.3"/><circle cx="19" cy="9.3" r="2.3"/><path d="M1.6 18.5v-.6c0-2.2 1.5-3.9 3.6-4.2M22.4 18.5v-.6c0-2.2-1.5-3.9-3.6-4.2"/>')
IC_CYCLE=ic('<path d="M20 12a8 8 0 0 1-14.3 4.9M4 12A8 8 0 0 1 18.3 7.1"/><path d="M18.8 3v4.4h-4.4M5.2 21v-4.4h4.4"/>')
GOOGLE_SVG='<svg class="g-logo" width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.570-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.780 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.930-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'
def head(title,page,active='',desc='Kullanmadığın eşyayı ihtiyacı olan birine ücretsiz ulaştır.'):
    nav=[('ilanlar.html','İlanlar'),('index.html#nasil','Nasıl Çalışır'),('kurallar.html','Kurallar'),('sss.html','SSS')]
    n=''.join(f'<a href="{h}"{" class=active" if t==active else ""}>{t}</a>' for h,t in nav)
    return f'''<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{'Kime lazım? · '+title if page=='home' else title+' · Kime lazım?'}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&family=Montserrat:wght@800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css?v={V}">
<link rel="icon" href="assets/favicon.ico" sizes="any"><link rel="icon" type="image/png" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#ffffff">
<meta property="og:site_name" content="Kime lazım?"><meta property="og:locale" content="tr_TR"><meta property="og:type" content="website"><meta property="og:title" content="{title} · Kime lazım?"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://xn--kimelazm-zkb.com/assets/paylasim.jpg"><meta name="twitter:card" content="summary_large_image">
<script type="module" src="assets/app.js?v={V}"></script>
</head><body data-page="{page}">
<a class="skip" href="#main">İçeriğe geç</a>
<header class="site-header"><div class="wrap">
{LOGO}
<nav class="nav" id="site-nav">{n}<a class="btn btn-primary nav-cta" href="ilan-ver.html">{IC_PLUS}Eşya Ver</a></nav>
<div class="header-actions"><a class="btn" id="hdr-account" href="giris.html">Giriş yap</a><a class="btn btn-primary hdr-cta" href="ilan-ver.html">{IC_PLUS}Eşya Ver</a><button class="menu-btn" type="button" aria-label="Menüyü aç" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button></div>
</div></header>
<main id="main">
'''
FOOT=f'''</main>
<footer class="site-footer"><div class="wrap">
<div class="cols">
<div class="about">{LOGO}<p style="margin-top:12px;max-width:26em">Kullanmadığın eşyayı, ona ihtiyacı olan birine ücretsiz ulaştır. Satış yok, takas yok, sadece iyilik.</p></div>
<div><h4>Platform</h4><ul><li><a href="ilanlar.html">İlanlar</a></li><li><a href="ilan-ver.html">Eşya ver</a></li><li><a href="index.html#nasil">Nasıl çalışır</a></li><li><a href="mesajlar.html">Mesajlar</a></li><li><a href="hesabim.html">Profilim</a></li></ul></div>
<div><h4>Güven</h4><ul><li><a href="kurallar.html">Kurallar</a></li><li><a href="kurallar.html#dogrulama">Üyelik ve doğrulama</a></li><li><a href="iletisim.html?konu=sikayet">Şikâyet bildir</a></li></ul></div>
<div><h4>Kurumsal</h4><ul><li><a href="hakkimizda.html">Hakkımızda</a></li><li><a href="kosullar.html">Kullanım koşulları</a></li><li><a href="kvkk.html">KVKK aydınlatma metni</a></li><li><a href="iletisim.html">İletişim</a></li><li><a href="sss.html">Sık sorulan sorular</a></li></ul>{f'<p class="foot-phone"><a href="{tel_href(PHONE)}">{PHONE}</a></p>' if PHONE else ''}</div>
</div>
<div class="bottom"><span>© 2026 kimelazım.com</span><span>Bir Pars Studios projesidir.</span></div>
</div></footer>
<div id="toast" class="toast" role="status" hidden></div>
<script>(function(){{var h=document.querySelector('.site-header'),b=h&&h.querySelector('.menu-btn');if(!b)return;b.addEventListener('click',function(){{var o=h.classList.toggle('menu-open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Menüyü kapat':'Menüyü aç');}});}})();</script>
</body></html>'''
def w(name,html): open(OUT+name,'w').write(html)
cat_opts='<option value="" disabled selected>Kategori seç</option>'+''.join(
    f'<optgroup label="{q(c["n"])}">'+''.join(f'<option value="{q(c["n"]+" / "+x)}">{q(x)}</option>' for x in c['s'])+f'<option value="{q(c["n"])}">{"Diğer "+c["n"].lower() if c["s"] else c["n"]}</option></optgroup>' for c in CATS)

# ---------- ana sayfa
def cat_tile(c):
    n=len(c['s'])
    subs=''.join(f'<li><a href="{q(kat_url(c["n"]+" / "+x))}">{q(x)}</a></li>' for x in c['s'][:5])
    more=f'<a class="all" href="{q(kat_url(c["n"]))}">Tümü ({n} alt kategori){IC_ARROW}</a>' if n else ''
    return f'<div class="cat"><a class="cat-main" href="{q(kat_url(c["n"]))}"><span class="cat-ic">{I[c["i"]]}</span><span class="cat-tx"><b>{q(c["n"])}</b><small>{n} kategori</small></span>{IC_ARROW}</a>{f"<ul>{subs}</ul>" if subs else ""}{more}</div>'
cats=''.join(cat_tile(c) for c in CATS if c['n']!='Diğer')  # Diğer ana sayfada yok, süzgeçte ve ilan verirken var
w('index.html',head('Ücretsiz eşya paylaşımı','home')+f'''
<section class="hero"><div class="wrap">
<div class="hero-media" aria-hidden="true"><img src="assets/hero-oda.jpg" alt="" width="1732" height="870"></div>
<div class="hero-copy">
<h1>Sana lazım değilse,<br> birine lazımdır.</h1>
<p class="lead">Kullanmadığın eşyayı ihtiyacı olan birine ücretsiz ver, ya da sana lazım olanı burada bul.</p>
<p class="lead-strong">Satış ve pazarlık yok.</p>
</div>
<div class="hero-actions">
<form class="search" action="ilanlar.html">{IC_SEARCH}<input type="search" name="q" placeholder="Ne arıyorsun? Örneğin: çalışma masası" aria-label="Eşya ara"><button class="btn btn-primary" type="submit">Ara</button></form>
<p class="hero-links"><a class="btn btn-primary" href="ilan-ver.html">{IC_PLUS}Eşya Ver</a><a class="btn btn-ghost" href="ilanlar.html">{IC_LIST}İlanlara Göz At</a></p>
</div>
</div></section>
<section class="features-sec"><div class="wrap"><div class="features">
<div class="feat">{IC_LEAF}<div><strong>Ücretsiz Paylaşım</strong><span>İhtiyaç fazlası eşyaları paylaş.</span></div></div>
<div class="feat">{IC_PEOPLE}<div><strong>Dayanışma</strong><span>İhtiyaç sahipleriyle buluş.</span></div></div>
<div class="feat">{IC_CYCLE}<div><strong>Yeniden Kullanım</strong><span>Eşyalara ikinci bir hayat ver.</span></div></div>
</div></div></section>
<section class="section cats-sec"><div class="wrap">
<h2 class="sec-title">Kategoriler</h2>
<div class="cats">{cats}</div></div></section>
<section class="section"><div class="wrap">
<div class="section-head"><h2>Yeni eklenenler</h2><a href="ilanlar.html">Tüm ilanlar</a></div>
<div class="grid" id="latest"><p class="muted">İlanlar yükleniyor…</p></div></div></section>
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
<li><strong>İlanlara bak.</strong> Kategoriye, şehre ve teslim şekline göre süz.</li>
<li><strong>İste.</strong> İlanın altına kısaca kendini ve eşyayı ne için kullanacağını yaz.</li>
<li><strong>Haber bekle.</strong> Eşya sana verilirse Mesajlar bölümünde veren kişiyle yazışıp teslimi ayarlarsın.</li></ol>
<a class="btn" href="ilanlar.html">İlanlara bak</a></div>
</div></div></section>
<section class="band"><div class="wrap">
<div><h2>Neden ücretsiz?</h2><p>İkinci el ya da sıfır, parayla eşya alınabilecek pek çok yer var. Kime lazım? parası olmadığı için ihtiyacını karşılayamayanlar için var. Burada hiçbir eşya satılmaz, karşılığında para ya da hediye istenmez.</p></div>
<div><h2>Temel kurallar</h2><ul>
<li>İlan vermek ve eşya istemek için üyelik ve doğrulanmış e-posta gerekir.</li>
<li>Alınan eşya satılamaz. Satışa çıkaranların hesabı kapatılır.</li>
<li>Bir kişinin aynı anda en fazla üç açık talebi olabilir.</li>
<li>Kuralı çiğneyen bir ilan ya da kişiyi tek tıkla bildirebilirsin.</li></ul>
<p style="margin-top:12px"><a href="kurallar.html">Tüm kurallar</a></p></div>
</div></section>
'''+FOOT)

# ---------- ilanlar
cat_tree=''.join(f'<details class="cat-node"><summary><label class="check"><input type="checkbox" name="kategori" value="{q(c["n"])}"> {q(c["n"])}</label></summary>'+(f'<div class="subs">'+''.join(f'<label class="check"><input type="checkbox" name="alt" value="{q(c["n"]+" / "+x)}"> {q(x)}</label>' for x in c['s'])+'</div>' if c['s'] else '')+'</details>' for c in CATS)
def checks(name,lst): return ''.join(f'<label class="check"><input type="checkbox" name="{name}" value="{x}"> {x}</label>' for x in lst)
w('ilanlar.html',head('İlanlar','list','İlanlar')+f'''
<div class="wrap page-title"><h1>İlanlar</h1><p class="muted">Hepsi ücretsiz. Beğendiğin ilana tıkla, neden ihtiyacın olduğunu yazarak iste.</p></div>
<div class="wrap layout">
<form class="filters" id="filters" onsubmit="return false">
<div class="group"><h3>Ara</h3><input type="search" name="q" placeholder="Eşya adı" aria-label="Eşya adı"></div>
<button class="btn btn-block filters-toggle" type="button" aria-expanded="false" onclick="var f=this.form;var o=f.classList.toggle('open');this.setAttribute('aria-expanded',o);this.textContent=o?'Süzgeçleri gizle':'Süzgeçler: kategori, şehir, teslim';">Süzgeçler: kategori, şehir, teslim</button>
<div class="more-filters">
<div class="group"><h3>Kategori</h3><div class="cat-tree">{cat_tree}</div></div>
<div class="group"><h3>Şehir</h3><select name="sehir" aria-label="Şehir">{city_opts('<option value="">Tüm Türkiye</option>')}</select></div>
<div class="group"><h3>Teslim şekli</h3>{checks('teslim',['Elden','Kargo ile'])}</div>
<div class="group"><h3>Öncelik</h3>{checks('oncelik',['Öğrenci','Çocuklu aile','Afetzede'])}</div>
<button class="btn btn-block" type="reset">Süzgeçleri temizle</button>
</div>
</form>
<div><div class="list-bar"><span class="muted small" id="count">&nbsp;</span><select id="sort" aria-label="Sırala"><option value="new">En yeni</option><option value="old">En eski</option></select></div>
<div class="grid" id="results"><p class="muted">İlanlar yükleniyor…</p></div>
<div class="pager"><button class="btn" id="more" type="button" hidden>Daha fazla göster</button></div></div>
</div>
'''+FOOT)

# ---------- ilan detay (içeriği app.js doldurur)
w('ilan.html',head('İlan','detail')+'''
<div class="wrap crumbs" id="crumbs"><a href="index.html">Ana sayfa</a> / <a href="ilanlar.html">İlanlar</a></div>
<div class="wrap" id="detail"><p class="muted">İlan yükleniyor…</p></div>
'''+FOOT)

# ---------- ilan ver
w('ilan-ver.html',head('Eşya ver','give')+f'''
<div class="form-page"><h1>Eşya ver</h1><p class="muted">İlanın hemen yayınlanır. İsteyenlerin notlarını Profilim sayfandan ve ilan sayfasından okursun.</p>
<div id="gate"></div>
<form class="form-card" id="give-form" hidden>
<h2>Eşya bilgileri</h2>
<div class="field"><label for="f-title">Başlık</label><input id="f-title" name="title" type="text" maxlength="80" required placeholder="Örneğin: 32 inç televizyon"></div>
<div class="row2"><div class="field"><label for="f-cat">Kategori</label><select id="f-cat" name="category" required>{cat_opts}</select></div>
<div class="field"><label for="f-cond">Durumu</label><select id="f-cond" name="condition"><option>Yeni gibi</option><option>Az kullanılmış</option><option>Kullanılmış, çalışır</option><option>Tamir gerekiyor</option></select></div></div>
<div class="field"><label for="f-desc">Açıklama</label><textarea id="f-desc" name="desc" maxlength="2000" required placeholder="Eşyanın durumu, eksikleri, ölçüleri. Kime vermek istediğini de yazabilirsin."></textarea></div>
<div class="field"><label for="f-photos">Fotoğraflar</label>
<label class="upload" for="f-photos"><input id="f-photos" type="file" accept="image/*" multiple class="sr-only"><span>Fotoğraf seçmek için tıkla</span><span class="hint">En fazla 4 fotoğraf. İlk fotoğraf kapak olur.</span></label>
<div class="previews" id="previews"></div></div>
<h2>Teslim</h2>
<div class="row2"><div class="field"><label for="f-city">Şehir</label><select id="f-city" name="city" required>{city_opts('<option value="">Şehir seç</option>')}</select></div>
<div class="field"><label for="f-district">İlçe</label><input id="f-district" name="district" type="text" maxlength="40" required placeholder="Örneğin: Çankaya"></div></div>
<div class="field"><span class="label">Teslim şekli</span><label class="check"><input type="checkbox" name="delivery" value="Elden" checked> Elden teslim</label><label class="check"><input type="checkbox" name="delivery" value="Kargo ile"> Kargo ile (kargo ücretini alan öder)</label></div>
<div class="field"><label for="f-prio">Öncelik vermek istediğin kişiler</label><select id="f-prio" name="priority"><option>Fark etmez</option><option>Öğrenci</option><option>Çocuklu aile</option><option>Afetzede</option></select></div>
<h2>Onay</h2>
<label class="check field"><input type="checkbox" name="consent" required> <span>Bu eşyayı ücretsiz verdiğimi, karşılığında para, hediye ya da takas istemeyeceğimi kabul ediyorum.</span></label>
<p class="form-error" id="give-error" hidden></p>
<button class="btn btn-primary btn-lg" type="submit">İlanı yayınla</button>
</form></div>
'''+FOOT)

# ---------- giriş / üye ol
w('giris.html',head('Giriş yap','auth')+f'''
<div class="auth">
<div class="form-card"><h2 class="card-title">Giriş yap</h2>
<p class="muted small">Daha önce üye olduysan buradan gir.</p>
<button class="btn btn-block btn-google" type="button" data-google>{GOOGLE_SVG}<span>Google ile devam et</span></button>
<div class="or"><span>ya da</span></div>
<form id="login-form">
<div class="field"><label for="l-email">E-posta</label><input id="l-email" type="email" autocomplete="email" required></div>
<div class="field"><label for="l-pass">Şifre</label><input id="l-pass" type="password" autocomplete="current-password" required></div>
<p class="form-error" id="login-error" hidden></p>
<button class="btn btn-primary btn-block" type="submit">Giriş yap</button></form>
<p class="small" style="margin-top:12px"><a href="#" id="forgot">Şifremi unuttum</a></p></div>
<div class="form-card" id="uye"><h2 class="card-title">Üye ol</h2>
<p class="muted small">Ücretsizdir. İlan vermek ve eşya istemek için üyelik gerekir. Bilgilerin diğer üyelerle paylaşılmaz, ilanlarda yalnızca adın ve soyadının baş harfi görünür.</p>
<button class="btn btn-block btn-google" type="button" data-google>{GOOGLE_SVG}<span>Google ile üye ol</span></button>
<div class="or"><span>ya da e-postayla</span></div>
<form id="signup-form">
<div class="row2"><div class="field"><label for="s-name">Ad</label><input id="s-name" type="text" autocomplete="given-name" maxlength="40" required></div><div class="field"><label for="s-surname">Soyad</label><input id="s-surname" type="text" autocomplete="family-name" maxlength="40" required></div></div>
<div class="field"><label for="s-city">Şehir</label><select id="s-city" required>{city_opts('<option value="">Şehir seç</option>')}</select></div>
<div class="field"><label for="s-email">E-posta</label><input id="s-email" type="email" autocomplete="email" required><div class="hint">Bu adrese bir doğrulama bağlantısı göndereceğiz.</div></div>
<div class="field"><label for="s-pass">Şifre</label><input id="s-pass" type="password" autocomplete="new-password" minlength="8" required><div class="hint">En az 8 karakter.</div></div>
<label class="check field small"><input type="checkbox" id="s-consent" required> <span><a href="kosullar.html" target="_blank">Kullanım koşullarını</a> ve <a href="kvkk.html" target="_blank">KVKK aydınlatma metnini</a> okudum, kabul ediyorum.</span></label>
<p class="form-error" id="signup-error" hidden></p>
<button class="btn btn-primary btn-block" type="submit">Üye ol</button></form></div>
</div>
'''+FOOT)

# ---------- hesabım
w('hesabim.html',head('Profilim','account')+f'''
<div class="wrap page-title"><h1>Profilim</h1></div>
<div class="wrap account" id="account"><p class="muted">Yükleniyor…</p></div>
<template id="profile-tpl">
<form class="form-card" id="profile-form">
<h2 class="card-title">Profil bilgilerin</h2>
<p class="muted small" data-first>İlan verebilmek ve eşya isteyebilmek için profilini tamamla.</p>
<div class="field avatar-field"><span class="avatar avatar-lg" id="p-avatar"></span><div><span class="label">Profil resmi</span><label class="btn btn-sm" for="p-photo">Resim seç</label> <button class="btn btn-sm btn-danger" type="button" id="p-photo-rm" hidden>Kaldır</button><input id="p-photo" type="file" accept="image/*" class="sr-only"><div class="hint">İsteğe bağlı. Yuvarlak kırpılır, ilanlarında ve mesajlarında görünür.</div></div></div>
<div class="row2"><div class="field"><label for="p-name">Ad</label><input id="p-name" type="text" maxlength="40" required></div><div class="field"><label for="p-surname">Soyad</label><input id="p-surname" type="text" maxlength="40" required></div></div>
<div class="field"><label for="p-city">Şehir</label><select id="p-city" required>{city_opts('<option value="">Şehir seç</option>')}</select></div>
<label class="check field small" data-first><input type="checkbox" id="p-consent" required> <span><a href="kosullar.html" target="_blank">Kullanım koşullarını</a> ve <a href="kvkk.html" target="_blank">KVKK aydınlatma metnini</a> okudum, kabul ediyorum.</span></label>
<p class="form-error" id="profile-error" hidden></p>
<button class="btn btn-primary" type="submit">Kaydet</button>
</form></template>
'''+FOOT)

w('mesajlar.html',head('Mesajlar','messages')+'''
<div class="wrap page-title"><h1>Mesajlar</h1><p class="muted">Eşyayı verdiğin ya da sana verilen kişilerle yazışmaların.</p></div>
<div class="wrap"><div class="inbox" id="inbox"><p class="muted">Yükleniyor…</p></div></div>
'''+FOOT)

def page(fn,title,body,active='',pg='text'):
    w(fn,head(title,pg,active)+'<div class="prose wrap">'+body+'</div>\n'+FOOT)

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
<div class="field"><label for="c-topic">Konu</label><select id="c-topic"><option value="soru">Soru</option><option value="oneri">Öneri</option><option value="sikayet">Şikâyet bildirimi</option><option value="diger">Diğer</option></select></div>
<div class="field"><label for="c-msg">Mesajın</label><textarea id="c-msg" maxlength="3000" required></textarea><div class="hint">Bir ilanı bildiriyorsan ilanın bağlantısını da ekle.</div></div>
<p class="form-error" id="contact-error" hidden></p>
<button class="btn btn-primary" type="submit">Gönder</button>
</form>
<aside class="contact-info">
'''+(f'<div class="ci"><span class="kicker">Telefon</span><a class="ci-big" href="{tel_href(PHONE)}">{PHONE}</a><span class="muted small">Hafta içi 10:00 ile 18:00 arası</span></div>' if PHONE else '')+'''
<div class="ci"><span class="kicker">Yanıt süresi</span><p>Formdan gelen mesajlara genellikle bir iş günü içinde e-postayla dönüyoruz.</p></div>
<div class="ci"><span class="kicker">Şikâyet</span><p>Kurallara aykırı bir ilan gördüysen ilan sayfasındaki <strong>Bu ilanı bildir</strong> bağlantısı en hızlı yoldur.</p></div>
<div class="ci"><span class="kicker">Sık sorulanlar</span><p>Çoğu sorunun cevabı <a href="sss.html">SSS</a> ve <a href="kurallar.html">Kurallar</a> sayfalarında.</p></div>
<div class="ci"><span class="kicker">İşleten</span><p>Pars Studios</p></div>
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
<h2>5. Sorumluluk</h2>
<p>Pars Studios, üyeler arasındaki teslim, eşyanın durumu ya da üyelerin davranışlarından doğan zararlardan sorumlu değildir. Buluşmaları kalabalık ve herkese açık yerlerde yapmanı öneririz.</p>
<h2>6. Değişiklikler</h2>
<p>Bu koşullar gerektiğinde güncellenebilir. Güncel metin her zaman bu sayfadadır. Sorular için <a href="iletisim.html">iletişim</a> sayfasını kullanabilirsin.</p>
<p class="muted small">Son güncelleme: 16 Aralık 2026</p>
''')

page('kvkk.html','KVKK aydınlatma metni','''
<h1>KVKK aydınlatma metni</h1>
<p class="lead">6698 sayılı Kişisel Verilerin Korunması Kanunu kapsamında, kişisel verilerinin nasıl işlendiğini aşağıda açıklıyoruz.</p>
<h2>Veri sorumlusu</h2>
<p>Kişisel verilerin, veri sorumlusu sıfatıyla Pars Studios tarafından işlenir. Bize <a href="iletisim.html">iletişim</a> sayfasından ulaşabilirsin.</p>
<h2>Hangi verileri işliyoruz</h2>
<ul><li>Kimlik ve iletişim: ad, soyad, e-posta adresi, şehir.</li>
<li>İlan bilgileri: ilan metni, fotoğraflar, şehir ve ilçe.</li>
<li>Talep ve mesajlar: talep notların ve eşya sahibiyle yazışmaların.</li>
<li>İşlem güvenliği: giriş kayıtları ve hesap güvenliği için gereken teknik bilgiler.</li></ul>
<h2>Hangi amaçla</h2>
<p>Üyeliğini oluşturmak, ilan ve talepleri yayınlamak, eşya sahibi ile eşyayı isteyen kişinin iletişim kurmasını sağlamak, kötüye kullanımı ve satış yasağının çiğnenmesini önlemek, şikâyetleri incelemek ve yasal yükümlülükleri yerine getirmek.</p>
<h2>Hukuki sebep</h2>
<p>Verilerin, KVKK madde 5/2 kapsamında üyelik sözleşmesinin kurulması ve ifası, hukuki yükümlülüklerin yerine getirilmesi ve meşru menfaatlerimiz için gerekli olması hukuki sebeplerine dayanarak işlenir.</p>
<h2>Kimlere aktarılır</h2>
<p>Ad ve soyadının baş harfi ile (eklediysen) profil resmin ilanlarında ve mesajlarında görünür. Talep notun yalnızca ilan sahibine, mesajların yalnızca yazıştığın kişiye görünür. Veriler, sitenin altyapısını sağlayan Google Firebase (Google Ireland Ltd.) sunucularında saklanır. Bu hizmet yurt dışında bulunduğundan veriler, açık rızan ve KVKK madde 9 kapsamındaki güvencelerle yurt dışına aktarılır. Yasal zorunluluk hâlinde yetkili kurumlarla paylaşılabilir.</p>
<h2>Çerezler ve yerel depolama</h2>
<p>Sitede reklam ya da izleme çerezi kullanılmaz. Yalnızca oturumunu açık tutmak için tarayıcının yerel depolama alanı kullanılır. Bu, sitenin çalışması için zorunludur.</p>
<h2>Saklama süresi</h2>
<p>Verilerin üyeliğin sürdüğü sürece saklanır. Hesabını sildiğinde ilanların ve profilin silinir; yasal saklama yükümlülüğü olan kayıtlar süresi dolunca silinir.</p>
<h2>Hakların</h2>
<p>KVKK madde 11 uyarınca verilerinin işlenip işlenmediğini öğrenme, bilgi isteme, düzeltilmesini ya da silinmesini isteme, aktarıldığı kişileri öğrenme ve zarara uğraman hâlinde giderilmesini isteme hakların vardır. Başvurularını <a href="iletisim.html">iletişim</a> sayfasından iletebilirsin. Hesabını ve verilerini Profilim sayfasından kendin de silebilirsin.</p>
<p class="muted small">Son güncelleme: 16 Aralık 2026</p>
''')
import re
nf=head('Sayfa bulunamadı','text')+'<div class="prose wrap"><span class="kicker">Hata 404</span><h1>Aradığın sayfa burada değil</h1><p class="lead">Bağlantı eski ya da yanlış yazılmış olabilir.</p><p><a class="btn btn-primary" href="index.html">Ana sayfaya dön</a> <a class="btn" href="ilanlar.html">İlanlara bak</a></p></div>\n'+FOOT
nf=re.sub(r'(href|src)="(?!https?:|/|#)', r'\1="/', nf)  # 404 her dizinden çalışsın diye kök yolları
w('404.html',nf)
print('ok')
