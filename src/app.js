// kimelazım.com istemci uygulaması (Firebase Auth + Firestore)
// Derleme: cd src && npm run build  ->  assets/app.js
import { initializeApp } from 'firebase/app';
import {
  getAuth, connectAuthEmulator, onAuthStateChanged, GoogleAuthProvider, signInWithPopup, signInWithRedirect,
  createUserWithEmailAndPassword, signInWithEmailAndPassword, sendEmailVerification,
  sendPasswordResetEmail, signOut, updateProfile, deleteUser, reload
} from 'firebase/auth';
import {
  getFirestore, connectFirestoreEmulator, collection, doc, getDoc, getDocs, setDoc, addDoc, updateDoc, deleteDoc,
  query, where, orderBy, limit, serverTimestamp, writeBatch, onSnapshot, increment
} from 'firebase/firestore';
import { firebaseConfig } from './config.js';

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
auth.languageCode = 'tr';
const db = getFirestore(app);
// Yerel test derlemesi için (yayındaki derlemede __EMU__ false)
if (__EMU__) { connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true }); connectFirestoreEmulator(db, '127.0.0.1', 8080); }

// ---------- yardımcılar
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const params = new URLSearchParams(location.search);
const MAX_OPEN_REQUESTS = 3;
import CATEGORIES from './categories.json';
import ICON_SET from './icons.json';
// Eski ilanlardaki kategori adlarını yeni ana kategorilere eşle
const LEGACY_CATS = { 'Ev eşyası': 'Ev ve mobilya', 'Giyim': 'Giyim ve ayakkabı', 'Kitap ve kırtasiye': 'Kitap ve dergi' };
const mainCat = (c) => { const m = String(c || '').split(' / ')[0]; return LEGACY_CATS[m] || m; };
const subCat = (c) => String(c || '').split(' / ')[1] || '';
const ICONS = Object.fromEntries(CATEGORIES.map((c) => [c.n, ICON_SET[c.i]]));
const catIcon = (c) => ICONS[mainCat(c)] || ICONS['Diğer'];
const catLink = (v, label) => `<a href="ilanlar.html?kategori=${encodeURIComponent(v)}">${esc(label)}</a>`;
const catCrumbs = (c) => { const m = mainCat(c), sc = subCat(c); return catLink(m, m) + (sc ? ' / ' + catLink(m + ' / ' + sc, sc) : ''); };
const STATUS = { acik: 'Açık', verildi: 'Kişi seçildi', teslim: 'Teslim edildi' };
const REQ_STATUS = { bekliyor: ['Bekliyor', 'wait'], secildi: ['Sana verildi', 'ok'], secilmedi: ['Başkasına verildi', ''] };

function toast(text) {
  const t = $('#toast'); if (!t) return;
  t.textContent = text; t.hidden = false;
  clearTimeout(toast._t); toast._t = setTimeout(() => { t.hidden = true; }, 4000);
}
function showError(el, err) {
  if (!el) return;
  el.textContent = typeof err === 'string' ? err : errText(err);
  el.hidden = false;
}
function errText(e) {
  const c = e && e.code ? e.code : '';
  const m = {
    'auth/invalid-credential': 'E-posta ya da şifre hatalı.',
    'auth/wrong-password': 'E-posta ya da şifre hatalı.',
    'auth/user-not-found': 'Bu e-postayla bir üyelik bulunamadı.',
    'auth/email-already-in-use': 'Bu e-postayla zaten bir üyelik var. Giriş yapmayı dene.',
    'auth/weak-password': 'Şifre en az 8 karakter olmalı.',
    'auth/invalid-email': 'E-posta adresi geçerli görünmüyor.',
    'auth/too-many-requests': 'Çok fazla deneme yapıldı. Biraz bekleyip yeniden dene.',
    'auth/popup-closed-by-user': 'Google penceresi kapatıldı.',
    'auth/network-request-failed': 'İnternet bağlantısı kurulamadı.',
    'auth/requires-recent-login': 'Bu işlem için çıkış yapıp yeniden girmen gerekiyor.',
    'permission-denied': 'Bu işlem için yetkin yok. Giriş yaptığından ve e-postanı doğruladığından emin ol.',
    'unavailable': 'Sunucuya ulaşılamadı. İnternet bağlantını kontrol et.'
  };
  console.error(e);
  return m[c] || 'Bir şeyler ters gitti. Lütfen yeniden dene.';
}
function timeAgo(ts) {
  if (!ts || !ts.toDate) return 'az önce';
  const d = ts.toDate(); const s = (Date.now() - d.getTime()) / 1000;
  if (s < 60) return 'az önce';
  if (s < 3600) return Math.floor(s / 60) + ' dakika önce';
  if (s < 86400) return Math.floor(s / 3600) + ' saat önce';
  const days = Math.floor(s / 86400);
  if (days === 1) return 'dün';
  if (days < 7) return days + ' gün önce';
  return d.toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' });
}
const fmtDate = (ts) => ts && ts.toDate ? ts.toDate().toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' }) : '';
const fmtTime = (ts) => ts && ts.toDate ? ts.toDate().toLocaleString('tr-TR', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) : '';
const publicName = (p) => p ? `${p.name} ${(p.surname || '').charAt(0).toLocaleUpperCase('tr-TR')}.` : '';
const initials = (n) => (n || '?').split(' ').map((x) => x.charAt(0)).join('').slice(0, 2).toLocaleUpperCase('tr-TR');
const trLower = (s) => (s || '').toLocaleLowerCase('tr-TR');
function goLogin() { location.href = 'giris.html?next=' + encodeURIComponent(location.pathname.split('/').pop() + location.search); }
function safeNext(def) {
  const n = params.get('next');
  return n && /^[a-z-]+\.html(\?[\w=&%.-]*)?$/i.test(n) ? n : def;
}

// ---------- herkese açık profiller (ad + yuvarlak resim)
const _prof = {};
function getPublicProfile(uid) {
  if (!_prof[uid]) _prof[uid] = getDoc(doc(db, 'profiles', uid)).then((s) => (s.exists() ? s.data() : null)).catch(() => null);
  return _prof[uid];
}
const avatarHtml = (name, photo, cls = '') => photo ? `<span class="avatar ${cls}"><img src="${esc(photo)}" alt=""></span>` : `<span class="avatar ${cls}">${esc(initials(name))}</span>`;
async function fillAvatar(el, uid, name) {
  if (!el) return;
  const p = await getPublicProfile(uid);
  if (p && p.photo) el.innerHTML = `<img src="${esc(p.photo)}" alt="">`;
  else el.textContent = initials(name);
}
async function savePublicProfile(photo) {
  const data = { name: publicName(currentProfile), photo: photo || '', updatedAt: serverTimestamp() };
  await setDoc(doc(db, 'profiles', currentUser.uid), data);
  _prof[currentUser.uid] = Promise.resolve(data);
}
const ICON_MSG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>';
const ICON_EYE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
const ICON_HEART = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7.5-4.6-9.3-9.2C1.5 7.6 3.6 4.5 7 4.5c2 0 3.4 1.1 5 3 1.6-1.9 3-3 5-3 3.4 0 5.5 3.1 4.3 6.3C19.5 15.4 12 20 12 20z"/></svg>';

// ---------- görüntülenme ve favoriler
// Görüntülenme: her tarayıcıdan ilan başına bir kez sayılır, ilan sahibinin kendi bakışı sayılmaz.
function countView(l) {
  if (currentUser && currentUser.uid === l.ownerUid) return;
  const k = 'kl_v_' + l.id;
  try { if (localStorage.getItem(k)) return; } catch (e) { /* */ }
  updateDoc(doc(db, 'listings', l.id), { views: increment(1) })
    .then(() => { try { localStorage.setItem(k, '1'); } catch (e) { /* */ } })
    .catch((e) => console.warn('görüntülenme sayılamadı', e));
}
// Favori: favs/{ilanId_uid} belgesi ve ilandaki favCount birlikte değişir (kurallar ikisini birlikte ister).
async function setFav(listingId, listingTitle, on) {
  const ref = doc(db, 'favs', `${listingId}_${currentUser.uid}`);
  const batch = writeBatch(db);
  if (on) batch.set(ref, { uid: currentUser.uid, listingId, listingTitle, createdAt: serverTimestamp() });
  else batch.delete(ref);
  let listingExists = true;
  if (!on) { try { listingExists = (await getDoc(doc(db, 'listings', listingId))).exists(); } catch (e) { /* */ } }
  if (listingExists) batch.update(doc(db, 'listings', listingId), { favCount: increment(on ? 1 : -1) });
  await batch.commit();
}
function statLine(l) {
  const v = l.views || 0, f = l.favCount || 0;
  return `<span class="stat-chip" title="Kaç kişi ilanı açtı">${ICON_EYE}<b>${v}</b> görüntülenme</span><span class="stat-chip" title="Kaç kişi favorilerine ekledi">${ICON_HEART}<b>${f}</b> favori</span>`;
}
async function favButton(l, el) {
  if (!currentUser) {
    el.innerHTML = `<a class="btn btn-block fav-btn" href="giris.html?next=${encodeURIComponent('ilan.html?id=' + l.id)}">${ICON_HEART}<span>Favorilere ekle</span></a>`;
    return;
  }
  let on = false;
  try { on = (await getDoc(doc(db, 'favs', `${l.id}_${currentUser.uid}`))).exists(); } catch (e) { /* */ }
  const draw = () => { el.innerHTML = `<button class="btn btn-block fav-btn${on ? ' on' : ''}" type="button" aria-pressed="${on}">${ICON_HEART}<span>${on ? 'Favorilerinde' : 'Favorilere ekle'}</span></button>`; $('button', el).onclick = toggle; };
  const toggle = async () => {
    const b = $('button', el); b.disabled = true;
    try { await setFav(l.id, l.title, !on); on = !on; toast(on ? 'Favorilerine eklendi.' : 'Favorilerinden çıkarıldı.'); } catch (e) { toast(errText(e)); }
    draw();
  };
  draw();
}

// ---------- oturum
let currentUser = null, currentProfile = null;
const ready = new Promise((resolve) => {
  onAuthStateChanged(auth, async (u) => {
    currentUser = u; currentProfile = null;
    if (u) {
      // Doğrulama bağlantısına tıklandıysa eski kimlik jetonunu yenile, yoksa kurallar e-postayı doğrulanmamış görür
      if (u.emailVerified) { try { const t = await u.getIdTokenResult(); if (!t.claims.email_verified) await u.getIdToken(true); } catch (e) { /* */ } }
      try { const s = await getDoc(doc(db, 'users', u.uid)); currentProfile = s.exists() ? s.data() : null; } catch (e) { console.error(e); }
    }
    updateHeader();
    resolve();
  });
});
async function updateHeader() {
  const a = $('#hdr-account'); if (!a) return;
  if (!currentUser) { a.textContent = 'Giriş yap'; a.href = 'giris.html'; return; }
  const name = currentProfile ? publicName(currentProfile) : (currentUser.displayName || currentUser.email || '');
  const msg = document.createElement('a');
  msg.className = 'hdr-link'; msg.href = 'mesajlar.html'; msg.id = 'hdr-msg';
  msg.innerHTML = `${ICON_MSG}<span class="lbl">Mesajlar</span><b class="count" hidden></b>`;
  a.className = 'hdr-link hdr-profile'; a.href = 'hesabim.html'; a.title = 'Profilim';
  a.innerHTML = `<span class="avatar avatar-sm" id="hdr-av">${esc(initials(name))}</span><span class="lbl">Profil</span><b class="count" hidden></b>`;
  a.parentNode.insertBefore(msg, a);
  if (document.body.dataset.page === 'messages') msg.classList.add('active');
  if (document.body.dataset.page === 'account') a.classList.add('active');
  fillAvatar($('#hdr-av'), currentUser.uid, name);
  const badge = (el, n) => { const b = $('.count', el); if (n) { b.textContent = n > 9 ? '9+' : n; b.hidden = false; } else b.hidden = true; };
  try {
    const s = await getDocs(query(collection(db, 'requests'), where('ownerUid', '==', currentUser.uid), where('status', '==', 'bekliyor')));
    badge(a, s.size);
  } catch (e) { /* sessiz */ }
  try {
    onSnapshot(query(collection(db, 'chats'), where('members', 'array-contains', currentUser.uid)), (s) => {
      badge(msg, s.docs.filter((d) => isUnread(d.data({ serverTimestamps: 'estimate' }))).length);
    }, () => {});
  } catch (e) { /* sessiz */ }
}
function isUnread(c) {
  if (!c.lastAt || !c.lastBy || c.lastBy === currentUser.uid) return false;
  const r = c.readAt && c.readAt[currentUser.uid];
  return !r || (r.toMillis ? r.toMillis() : 0) < c.lastAt.toMillis();
}
// Giriş yapmış, e-postası doğrulanmış ve profili olan kullanıcıyı ister. Değilse kutuya açıklama yazar.
function gate(box, what) {
  if (!currentUser) {
    box.innerHTML = `<div class="panel"><h3>${esc(what)} için üye olmalısın</h3><p class="muted">Üyelik ücretsiz ve bir dakika sürer. Google hesabınla da girebilirsin.</p><a class="btn btn-primary" href="giris.html?next=${encodeURIComponent(location.pathname.split('/').pop() + location.search)}#uye">Üye ol</a> <a class="btn" href="giris.html?next=${encodeURIComponent(location.pathname.split('/').pop() + location.search)}">Giriş yap</a></div>`;
    return false;
  }
  if (!currentUser.emailVerified) {
    box.innerHTML = `<div class="panel"><h3>E-postanı doğrula</h3><p class="muted">${esc(currentUser.email)} adresine bir doğrulama bağlantısı gönderdik. Bağlantıya tıkladıktan sonra bu sayfayı yenile. Gelmediyse istenmeyen e-posta klasörüne bak.</p><button class="btn" type="button" data-resend>Bağlantıyı yeniden gönder</button> <button class="btn btn-primary" type="button" data-recheck>Doğruladım</button></div>`;
    $('[data-resend]', box).onclick = async () => { try { await sendEmailVerification(currentUser, { url: location.origin + '/hesabim.html' }); toast('Doğrulama e-postası gönderildi.'); } catch (e) { toast(errText(e)); } };
    $('[data-recheck]', box).onclick = async () => { await reload(currentUser); await currentUser.getIdToken(true); if (auth.currentUser.emailVerified) { const nx = params.get('next'); if (nx) location.href = safeNext('hesabim.html'); else location.reload(); } else toast('E-posta henüz doğrulanmamış görünüyor.'); };
    return false;
  }
  if (!currentProfile) { location.href = 'hesabim.html?next=' + encodeURIComponent(location.pathname.split('/').pop() + location.search); return false; }
  return true;
}

// ---------- ilanlar
let _listingCache = null;
async function fetchListings() {
  if (_listingCache) return _listingCache;
  const s = await getDocs(query(collection(db, 'listings'), orderBy('createdAt', 'desc'), limit(500)));
  _listingCache = s.docs.map((d) => ({ id: d.id, ...d.data() }));
  return _listingCache;
}
function card(l) {
  const img = l.cover ? `<img src="${esc(l.cover)}" alt="" loading="lazy">` : catIcon(l.category);
  const tag = l.status !== 'acik' ? `<span class="tag status">${esc(STATUS[l.status])}</span>` :
    l.priority && l.priority !== 'Fark etmez' ? `<span class="tag">${esc(l.priority)} öncelikli</span>` :
    `<span class="tag">${esc((l.delivery || []).join(', '))}</span>`;
  return `<a class="card" href="ilan.html?id=${encodeURIComponent(l.id)}"><div class="thumb">${img}</div><div class="card-body"><h3>${esc(l.title)}</h3><div class="meta">${esc(l.city)}, ${esc(l.district)} · ${esc(timeAgo(l.createdAt))}</div>${tag}</div></a>`;
}
const emptyBox = (text, btn) => `<div class="empty"><p>${text}</p>${btn || ''}</div>`;

async function pageHome() {
  const box = $('#latest');
  try {
    const all = await fetchListings();
    const open = all.filter((l) => l.status === 'acik');
    box.innerHTML = open.length ? open.slice(0, 8).map(card).join('') :
      emptyBox('Henüz açık ilan yok. İlk eşyayı sen ver, birinin işine yarasın.', '<a class="btn btn-primary" href="ilan-ver.html">Eşya ver</a>');
    $$('[data-count]').forEach((el) => {
      const n = open.filter((l) => mainCat(l.category) === el.dataset.count).length;
      el.textContent = n ? `${n} ilan` : 'Henüz ilan yok';
    });
  } catch (e) { box.innerHTML = emptyBox(esc(errText(e))); }
}

async function pageList() {
  const form = $('#filters'), box = $('#results'), more = $('#more');
  const q = params.get('q'); if (q) form.q.value = q;
  const k = params.get('kategori');
  if (k) {
    const m = mainCat(k);
    $$('input[name=kategori]', form).forEach((c) => { c.checked = c.value === m; });
    $$('input[name=alt]', form).forEach((c) => { c.checked = c.value === k; });
    const g = $$('input[name=kategori]', form).find((c) => c.checked); if (g) g.closest('.cat-node').open = true;
  }
  const sh = params.get('sehir'); if (sh) form.sehir.value = sh;
  let all = [];
  try { all = await fetchListings(); } catch (e) { box.innerHTML = emptyBox(esc(errText(e))); return; }
  let shown = 24;
  const render = () => {
    const words = trLower(form.q.value).split(/\s+/).filter(Boolean);
    const cats = $$('input[name=kategori]:checked', form).map((c) => c.value);
    const subs = $$('input[name=alt]:checked', form).map((c) => c.value);
    const catOk = (l) => {
      if (!cats.length && !subs.length) return true;
      const m = mainCat(l.category), mySubs = subs.filter((x) => mainCat(x) === m);
      if (mySubs.length) return mySubs.includes(m + ' / ' + subCat(l.category));
      return cats.includes(m);
    };
    const del = $$('input[name=teslim]:checked', form).map((c) => c.value);
    const pr = $$('input[name=oncelik]:checked', form).map((c) => c.value);
    const city = form.sehir.value;
    let list = all.filter((l) => l.status === 'acik'
      && catOk(l)
      && (!city || l.city === city)
      && (!del.length || del.some((d) => (l.delivery || []).includes(d)))
      && (!pr.length || pr.includes(l.priority))
      && words.every((w) => trLower(l.title + ' ' + l.desc + ' ' + l.category + ' ' + l.district).includes(w)));
    if ($('#sort').value === 'old') list = list.slice().reverse();
    $('#count').textContent = list.length ? `${list.length} ilan bulundu` : '';
    const any = words.length || cats.length || subs.length || city || del.length || pr.length;
    box.innerHTML = list.length ? list.slice(0, shown).map(card).join('') :
      emptyBox(any ? 'Bu süzgeçlere uyan açık ilan yok. Süzgeçleri gevşetmeyi dene.' : 'Henüz açık ilan yok. Kullanmadığın bir eşya varsa ilk ilanı sen aç.',
        any ? '<button class="btn" type="button" onclick="document.getElementById(\'filters\').reset()">Süzgeçleri temizle</button>' : '<a class="btn btn-primary" href="ilan-ver.html">Eşya ver</a>');
    more.hidden = list.length <= shown;
  };
  // Alt kategori seçilince ana kategoriyi de işaretle; ana kaldırılınca altları da kaldır
  form.addEventListener('change', (ev) => {
    const t = ev.target, node = t.closest && t.closest('.cat-node'); if (!node) return;
    if (t.name === 'alt' && t.checked) { $('input[name=kategori]', node).checked = true; node.open = true; }
    if (t.name === 'kategori') { if (!t.checked) $$('input[name=alt]', node).forEach((c) => { c.checked = false; }); else node.open = true; }
  });
  form.addEventListener('input', () => { shown = 24; render(); });
  form.addEventListener('change', () => { shown = 24; render(); });
  form.addEventListener('reset', () => setTimeout(() => { shown = 24; render(); }));
  $('#sort').onchange = render;
  more.onclick = () => { shown += 24; render(); };
  render();
}

// ---------- görsel küçültme
async function loadImage(file) {
  const url = URL.createObjectURL(file);
  try {
    const img = new Image(); img.src = url; await img.decode(); return img;
  } finally { setTimeout(() => URL.revokeObjectURL(url), 1000); }
}
// Profil resmi oturtma: kullanıcı resmi sürükleyip yakınlaştırır, onaylayınca kırpılır.
// Vazgeçerse null döner.
function cropAvatar(img) {
  return new Promise((resolve) => {
    const W = img.naturalWidth, H = img.naturalHeight, VIEW = 280, OUT = 240;
    const dlg = document.createElement('dialog'); dlg.className = 'crop-dlg';
    dlg.innerHTML = `<h3>Profil resmini oturt</h3>
      <p class="muted small">Resmi sürükleyerek kaydır, alttaki çubukla yakınlaştır.</p>
      <div class="crop-stage" style="width:${VIEW}px;height:${VIEW}px"><canvas width="${VIEW * 2}" height="${VIEW * 2}"></canvas><span class="crop-ring"></span></div>
      <label class="crop-zoom"><span>Küçült</span><input type="range" min="1" max="4" step="0.01" value="1" aria-label="Yakınlaştır"><span>Büyüt</span></label>
      <div class="crop-actions"><button type="button" class="btn" data-x>Vazgeç</button><button type="button" class="btn btn-primary" data-ok>Onayla</button></div>`;
    document.body.appendChild(dlg);
    const cv = $('canvas', dlg), g = cv.getContext('2d'), zoom = $('input', dlg);
    const base = VIEW / Math.min(W, H); // en küçük ölçek: daireyi tam doldurur
    let z = 1, cx = W / 2, cy = H / 2; // görünen merkez (resim pikseli)
    const clamp = () => {
      const half = VIEW / 2 / (base * z);
      cx = Math.min(W - half, Math.max(half, cx)); cy = Math.min(H - half, Math.max(half, cy));
    };
    const draw = () => {
      clamp(); const s = base * z * 2;
      g.fillStyle = '#fff'; g.fillRect(0, 0, cv.width, cv.height);
      g.drawImage(img, cv.width / 2 - cx * s, cv.height / 2 - cy * s, W * s, H * s);
    };
    const setZoom = (nz) => { z = Math.min(4, Math.max(1, nz)); zoom.value = z; draw(); };
    zoom.oninput = () => setZoom(+zoom.value);
    let drag = null;
    cv.onpointerdown = (e) => { drag = { x: e.clientX, y: e.clientY, cx, cy }; cv.setPointerCapture(e.pointerId); };
    cv.onpointermove = (e) => {
      if (!drag) return; const s = base * z * cv.clientWidth / VIEW;
      cx = drag.cx - (e.clientX - drag.x) / s; cy = drag.cy - (e.clientY - drag.y) / s; draw();
    };
    cv.onpointerup = cv.onpointercancel = () => { drag = null; };
    cv.addEventListener('wheel', (e) => { e.preventDefault(); setZoom(z * (e.deltaY < 0 ? 1.08 : 1 / 1.08)); }, { passive: false });
    const done = (val) => { dlg.close(); dlg.remove(); resolve(val); };
    $('[data-x]', dlg).onclick = () => done(null);
    dlg.addEventListener('cancel', (e) => { e.preventDefault(); done(null); });
    $('[data-ok]', dlg).onclick = () => {
      const side = VIEW / (base * z);
      const c = document.createElement('canvas'); c.width = c.height = OUT;
      const o = c.getContext('2d'); o.fillStyle = '#fff'; o.fillRect(0, 0, OUT, OUT);
      o.drawImage(img, cx - side / 2, cy - side / 2, side, side, 0, 0, OUT, OUT);
      done(c.toDataURL('image/jpeg', 0.85));
    };
    draw(); dlg.showModal();
  });
}
function toJpeg(img, max, maxBytes) {
  let size = max, q = 0.78, out = '';
  for (let i = 0; i < 8; i++) {
    const r = Math.min(1, size / Math.max(img.naturalWidth, img.naturalHeight));
    const c = document.createElement('canvas');
    c.width = Math.round(img.naturalWidth * r); c.height = Math.round(img.naturalHeight * r);
    const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.drawImage(img, 0, 0, c.width, c.height);
    out = c.toDataURL('image/jpeg', q);
    if (out.length <= maxBytes) return out;
    if (q > 0.55) q -= 0.1; else size = Math.round(size * 0.8);
  }
  return out;
}

async function pageGive() {
  const form = $('#give-form');
  if (!gate($('#gate'), 'İlan vermek')) return;
  form.hidden = false;
  if (currentProfile.city) form.city.value = currentProfile.city;
  const photos = [];
  const prev = $('#previews');
  const drawPrev = () => {
    prev.innerHTML = photos.map((p, i) => `<figure><img src="${p.full}" alt=""><button type="button" data-rm="${i}" aria-label="Fotoğrafı kaldır">Kaldır</button></figure>`).join('');
    $$('[data-rm]', prev).forEach((b) => { b.onclick = () => { photos.splice(+b.dataset.rm, 1); drawPrev(); }; });
  };
  $('#f-photos').onchange = async (ev) => {
    for (const f of [...ev.target.files]) {
      if (photos.length >= 4) { toast('En fazla 4 fotoğraf ekleyebilirsin.'); break; }
      if (!f.type.startsWith('image/')) continue;
      try {
        const img = await loadImage(f);
        photos.push({ full: toJpeg(img, 1280, 700000), cover: toJpeg(img, 520, 90000) });
      } catch (e) { toast('Bu fotoğraf açılamadı: ' + f.name); }
    }
    ev.target.value = ''; drawPrev();
  };
  form.onsubmit = async (ev) => {
    ev.preventDefault();
    const err = $('#give-error'); err.hidden = true;
    const delivery = $$('input[name=delivery]:checked', form).map((c) => c.value);
    if (!delivery.length) return showError(err, 'En az bir teslim şekli seç.');
    if (form.desc.value.trim().length < 10) return showError(err, 'Açıklama en az 10 karakter olmalı.');
    const btn = $('button[type=submit]', form); btn.disabled = true; btn.textContent = 'Yayınlanıyor…';
    try {
      const ref = doc(collection(db, 'listings'));
      await setDoc(ref, {
        title: form.title.value.trim(), category: form.category.value, condition: form.condition.value,
        desc: form.desc.value.trim(), city: form.city.value, district: form.district.value.trim(),
        delivery, priority: form.priority.value, ownerUid: currentUser.uid, ownerName: publicName(currentProfile),
        cover: photos[0] ? photos[0].cover : '', photoCount: photos.length, status: 'acik', chosenUid: null,
        createdAt: serverTimestamp()
      });
      for (let i = 0; i < photos.length; i++) await setDoc(doc(db, 'listings', ref.id, 'photos', String(i)), { data: photos[i].full, ownerUid: currentUser.uid });
      location.href = 'ilan.html?id=' + ref.id + '&yeni=1';
    } catch (e) { btn.disabled = false; btn.textContent = 'İlanı yayınla'; showError(err, e); }
  };
}

// ---------- ilan detayı
async function pageDetail() {
  const box = $('#detail'); const id = params.get('id');
  if (!id) { box.innerHTML = emptyBox('İlan bulunamadı.', '<a class="btn" href="ilanlar.html">İlanlara dön</a>'); return; }
  let l;
  try {
    const s = await getDoc(doc(db, 'listings', id));
    if (!s.exists()) { box.innerHTML = emptyBox('Bu ilan kaldırılmış ya da hiç yok.', '<a class="btn" href="ilanlar.html">İlanlara dön</a>'); return; }
    l = { id: s.id, ...s.data() };
  } catch (e) { box.innerHTML = emptyBox(esc(errText(e))); return; }
  document.title = l.title + ' · Kime lazım?';
  $('#crumbs').innerHTML = `<a href="index.html">Ana sayfa</a> / ${catCrumbs(l.category)} / ${esc(l.title)}`;
  const isOwner = currentUser && currentUser.uid === l.ownerUid;
  let given = 0;
  try { given = (await getDocs(query(collection(db, 'listings'), where('ownerUid', '==', l.ownerUid), where('status', '==', 'teslim')))).size; } catch (e) { /* */ }
  box.innerHTML = `<div class="detail">
  <div class="detail-main"><div class="gallery"><div class="main" id="g-main">${l.cover ? `<img src="${esc(l.cover)}" alt="${esc(l.title)}">` : catIcon(l.category)}</div><div class="thumbs" id="g-thumbs"></div></div>
  <div class="panel desc" style="margin-top:20px"><h2>Açıklama</h2><p style="white-space:pre-wrap">${esc(l.desc)}</p></div></div>
  <div class="detail-side">
  ${params.get('yeni') && isOwner ? '<div class="form-ok" style="margin-bottom:16px">İlanın yayında. Gelen talepleri bu sayfada ve Hesabım sayfanda göreceksin.</div>' : ''}
  <div class="panel"><h1 style="font-size:1.6rem">${esc(l.title)}</h1>
  <dl class="facts"><dt>Durum</dt><dd>${esc(STATUS[l.status])}</dd><dt>Eşyanın durumu</dt><dd>${esc(l.condition)}</dd><dt>Konum</dt><dd>${esc(l.city)}, ${esc(l.district)}</dd><dt>Teslim</dt><dd>${esc((l.delivery || []).join(', '))}</dd><dt>Öncelik</dt><dd>${esc(l.priority)}</dd><dt>İlan tarihi</dt><dd>${esc(fmtDate(l.createdAt))}</dd></dl>${isOwner ? '' : '<div id="fav-slot" style="margin-top:14px"></div>'}</div>
  <div class="panel"><div class="giver"><div class="avatar" id="giver-av">${esc(initials(l.ownerName))}</div><div><strong>${esc(l.ownerName)}</strong><div class="verified">E-postası doğrulanmış üye</div><div class="muted small">${given ? given + ' eşyayı teslim etti' : 'Kime lazım? üyesi'}</div></div></div></div>
  <div id="action"></div>
  <div class="notice">Eşya için ödeme, kapora ya da kargo dışında bir ücret isteyen olursa <button class="link-btn" type="button" id="report-open">bu ilanı bildir</button>.</div>
  <div id="report-box"></div>
  </div></div>`;
  // fotoğraflar
  if (l.photoCount > 0) {
    getDocs(collection(db, 'listings', id, 'photos')).then((s) => {
      const imgs = s.docs.sort((a, b) => +a.id - +b.id).map((d) => d.data().data);
      if (!imgs.length) return;
      const main = $('#g-main'), th = $('#g-thumbs');
      const show = (i) => { main.innerHTML = `<img src="${imgs[i]}" alt="${esc(l.title)}">`; $$('button', th).forEach((b, j) => b.classList.toggle('on', j === i)); };
      th.innerHTML = imgs.length > 1 ? imgs.map((src, i) => `<button type="button" aria-label="Fotoğraf ${i + 1}"><img src="${src}" alt=""></button>`).join('') : '';
      $$('button', th).forEach((b, i) => { b.onclick = () => show(i); });
      show(0);
    }).catch(console.error);
  }
  fillAvatar($('#giver-av'), l.ownerUid, l.ownerName);
  if (params.get('yeni')) history.replaceState(null, '', 'ilan.html?id=' + encodeURIComponent(id));
  $('#report-open').onclick = () => reportForm(l);
  countView(l);
  if (!isOwner && l.status === 'acik') favButton(l, $('#fav-slot'));
  else if ($('#fav-slot')) $('#fav-slot').remove();
  const action = $('#action');
  if (isOwner) return ownerPanel(l, action);
  if (!currentUser) {
    action.innerHTML = l.status === 'acik' ? `<div class="panel"><h3>Bu eşya sana lazım mı?</h3><p class="muted">İstemek için üye olman gerekiyor. Üyelik ücretsiz.</p><a class="btn btn-primary btn-block" href="giris.html?next=${encodeURIComponent('ilan.html?id=' + id)}#uye">Üye ol ve iste</a><p class="small" style="margin-top:10px;text-align:center">Zaten üye misin? <a href="giris.html?next=${encodeURIComponent('ilan.html?id=' + id)}">Giriş yap</a></p></div>` :
      `<div class="panel"><h3>Bu eşya verildi</h3><p class="muted">Benzer eşyalara ${catLink(l.category, subCat(l.category) || mainCat(l.category))} kategorisinden bakabilirsin.</p></div>`;
    return;
  }
  requesterPanel(l, action);
}

async function requesterPanel(l, action) {
  const rid = `${l.id}_${currentUser.uid}`;
  let mine = null;
  try { const s = await getDoc(doc(db, 'requests', rid)); if (s.exists()) mine = s.data(); } catch (e) { /* yok */ }
  if (mine) {
    const [label, cls] = REQ_STATUS[mine.status] || ['', ''];
    action.innerHTML = `<div class="panel"><h3>Talebin</h3><p><span class="badge ${cls}">${label}</span></p><p class="muted small" style="white-space:pre-wrap">${esc(mine.note)}</p>${mine.status === 'bekliyor' ? '<button class="btn btn-sm btn-danger" type="button" id="withdraw">Talebimi geri çek</button>' : ''}</div><div id="chat-box"></div>`;
    if ($('#withdraw')) $('#withdraw').onclick = async () => { if (!confirm('Talebini geri çekmek istiyor musun?')) return; try { await deleteDoc(doc(db, 'requests', rid)); location.reload(); } catch (e) { toast(errText(e)); } };
    if (mine.status === 'secildi') chat(`${l.id}_${currentUser.uid}`, $('#chat-box'), 'Eşya sana verildi. Teslim yerini ve zamanını buradan konuş.');
    return;
  }
  if (l.status !== 'acik') { action.innerHTML = `<div class="panel"><h3>Bu eşya verildi</h3><p class="muted">Benzer eşyalara ${catLink(l.category, subCat(l.category) || mainCat(l.category))} kategorisinden bakabilirsin.</p></div>`; return; }
  action.innerHTML = '<div id="req-gate"></div>';
  if (!gate($('#req-gate'), 'Eşya istemek')) return;
  let open = 0;
  try { open = (await getDocs(query(collection(db, 'requests'), where('requesterUid', '==', currentUser.uid), where('status', '==', 'bekliyor')))).size; } catch (e) { console.error(e); }
  if (open >= MAX_OPEN_REQUESTS) {
    action.innerHTML = `<div class="panel"><h3>Açık talep sınırına ulaştın</h3><p class="muted">Aynı anda en fazla ${MAX_OPEN_REQUESTS} açık talebin olabilir. Taleplerinden biri sonuçlanınca ya da birini geri çekince yeni talep açabilirsin.</p><a class="btn" href="hesabim.html">Taleplerime bak</a></div>`;
    return;
  }
  action.innerHTML = `<form class="panel" id="req-form"><h3>Bu eşya sana lazım mı?</h3>
  <div class="field"><label for="neden">Neden ihtiyacın var?</label><textarea id="neden" maxlength="1000" required placeholder="Kısaca kendini ve eşyayı ne için kullanacağını anlat."></textarea><div class="hint">Notunu sadece ilan sahibi görür. Açık talep hakkın: ${MAX_OPEN_REQUESTS - open}.</div></div>
  <label class="check field"><input type="checkbox" required> <span>Bu eşyayı satmayacağımı, sadece kendim ya da ailem için kullanacağımı kabul ediyorum.</span></label>
  <p class="form-error" id="req-error" hidden></p>
  <button class="btn btn-primary btn-block btn-lg" type="submit">Talep gönder</button></form>`;
  $('#req-form').onsubmit = async (ev) => {
    ev.preventDefault();
    const note = $('#neden').value.trim();
    if (note.length < 20) return showError($('#req-error'), 'Lütfen biraz daha ayrıntı yaz (en az 20 karakter).');
    const btn = $('#req-form button[type=submit]'); btn.disabled = true;
    try {
      await setDoc(doc(db, 'requests', `${l.id}_${currentUser.uid}`), {
        listingId: l.id, listingTitle: l.title, ownerUid: l.ownerUid, requesterUid: currentUser.uid,
        requesterName: publicName(currentProfile), requesterCity: currentProfile.city || '', note, status: 'bekliyor', createdAt: serverTimestamp()
      });
      toast('Talebin gönderildi.'); requesterPanel(l, action);
    } catch (e) { btn.disabled = false; showError($('#req-error'), e); }
  };
}

async function ownerPanel(l, action) {
  let reqs = [];
  try {
    const s = await getDocs(query(collection(db, 'requests'), where('listingId', '==', l.id), where('ownerUid', '==', currentUser.uid)));
    reqs = s.docs.map((d) => ({ id: d.id, ...d.data() })).sort((a, b) => (a.createdAt?.seconds || 0) - (b.createdAt?.seconds || 0));
  } catch (e) { console.error(e); }
  const chosen = reqs.find((r) => r.status === 'secildi');
  const list = reqs.length ? reqs.map((r) => {
    const [label, cls] = ({ bekliyor: ['Bekliyor', 'wait'], secildi: ['Seçtiğin kişi', 'ok'], secilmedi: ['Seçilmedi', ''] })[r.status] || ['', ''];
    return `<div class="req"><div class="req-head"><span class="who"><span class="avatar avatar-sm" data-uid="${esc(r.requesterUid)}" data-name="${esc(r.requesterName)}">${esc(initials(r.requesterName))}</span><strong>${esc(r.requesterName)}</strong></span><span class="muted small">${esc(r.requesterCity)} · ${esc(timeAgo(r.createdAt))}</span></div><p>${esc(r.note)}</p>
    ${l.status === 'acik' ? `<button class="btn btn-primary btn-sm" type="button" data-choose="${esc(r.id)}">Bu kişiye ver</button>` : `<span class="badge ${cls}">${label}</span>`}</div>`;
  }).join('') : '<p class="muted">Henüz talep yok. Talep geldiğinde burada ve Hesabım sayfanda görünür.</p>';
  action.innerHTML = `<div class="panel"><h3>Senin ilanın</h3>
  <div class="owner-stats">${statLine(l)}</div>
  <p class="muted small" style="margin-top:-4px">Bu sayıları sadece sen görürsün.</p>
  ${l.status === 'verildi' && chosen ? `<p>Eşyayı <strong>${esc(chosen.requesterName)}</strong> kişisine vermeyi seçtin. Aşağıdan yazışıp teslimi ayarlayın.</p><button class="btn btn-primary btn-sm" type="button" id="done">Teslim ettim</button> <button class="btn btn-sm" type="button" id="undo">Seçimi geri al</button>` : ''}
  ${l.status === 'teslim' ? '<p>Bu eşyayı teslim ettin. Teşekkürler!</p>' : ''}
  ${l.status === 'acik' ? '<p class="muted small">Talepleri oku, eşyayı kime vereceğini seç. Seçtiğin kişiyle aranızda mesajlaşma açılır.</p>' : ''}
  <button class="btn btn-sm btn-danger" type="button" id="del">İlanı sil</button></div>
  <div id="chat-box"></div>
  <div class="panel"><h3>Talepler (${reqs.length})</h3>${list}</div>`;
  $$('[data-uid]', action).forEach((el) => fillAvatar(el, el.dataset.uid, el.dataset.name));
  if (chosen && l.status !== 'acik') chat(`${l.id}_${chosen.requesterUid}`, $('#chat-box'), `${chosen.requesterName} ile yazışma`);
  $$('[data-choose]', action).forEach((b) => {
    b.onclick = async () => {
      const r = reqs.find((x) => x.id === b.dataset.choose);
      if (!confirm(`Eşyayı ${r.requesterName} kişisine vermek istiyor musun? Diğer talepler "başkasına verildi" olarak işaretlenir.`)) return;
      try {
        const batch = writeBatch(db);
        batch.update(doc(db, 'listings', l.id), { status: 'verildi', chosenUid: r.requesterUid });
        reqs.forEach((x) => batch.update(doc(db, 'requests', x.id), { status: x.id === r.id ? 'secildi' : 'secilmedi' }));
        batch.set(doc(db, 'chats', `${l.id}_${r.requesterUid}`), { listingId: l.id, listingTitle: l.title, ownerUid: l.ownerUid, ownerName: l.ownerName, requesterUid: r.requesterUid, requesterName: r.requesterName, members: [l.ownerUid, r.requesterUid], createdAt: serverTimestamp(), lastAt: serverTimestamp(), lastText: 'Eşya sana verildi. Teslimi buradan konuşabilirsiniz.', lastBy: l.ownerUid, readAt: {} });
        await batch.commit(); location.reload();
      } catch (e) { toast(errText(e)); }
    };
  });
  if ($('#done')) $('#done').onclick = async () => { if (!confirm('Eşyayı teslim ettin mi? İlan kapanacak.')) return; try { await updateDoc(doc(db, 'listings', l.id), { status: 'teslim' }); location.reload(); } catch (e) { toast(errText(e)); } };
  if ($('#undo')) $('#undo').onclick = async () => {
    if (!confirm('Seçimi geri alırsan ilan yeniden açılır ve tüm talepler bekliyor durumuna döner.')) return;
    try {
      const batch = writeBatch(db);
      batch.update(doc(db, 'listings', l.id), { status: 'acik', chosenUid: null });
      reqs.forEach((x) => batch.update(doc(db, 'requests', x.id), { status: 'bekliyor' }));
      await batch.commit(); location.reload();
    } catch (e) { toast(errText(e)); }
  };
  $('#del').onclick = async () => {
    if (!confirm('İlanı silmek istiyor musun? Bu geri alınamaz.')) return;
    try { await deleteListing(l, reqs); location.href = 'hesabim.html'; } catch (e) { toast(errText(e)); }
  };
}
async function deleteListing(l, reqs) {
  if (!reqs) {
    try { reqs = (await getDocs(query(collection(db, 'requests'), where('listingId', '==', l.id), where('ownerUid', '==', currentUser.uid)))).docs.map((d) => ({ id: d.id, ...d.data() })); } catch (e) { reqs = []; }
  }
  const batch = writeBatch(db);
  for (let i = 0; i < (l.photoCount || 0); i++) batch.delete(doc(db, 'listings', l.id, 'photos', String(i)));
  (reqs || []).forEach((x) => batch.update(doc(db, 'requests', x.id), { status: 'secilmedi' }));
  batch.delete(doc(db, 'listings', l.id));
  await batch.commit();
}

function chat(chatId, box, title) {
  if (chat._unsub) { chat._unsub(); chat._unsub = null; }
  box.innerHTML = `<div class="panel"><h3>Mesajlar</h3><p class="muted small">${esc(title)}. Adres ve telefon gibi bilgileri yalnızca burada paylaş.</p><div class="chat"><div class="chat-log" id="chat-log"><p class="muted small">Henüz mesaj yok.</p></div><form id="chat-form"><textarea maxlength="2000" placeholder="Mesajını yaz" aria-label="Mesaj" required></textarea><button class="btn btn-primary" type="submit">Gönder</button></form></div></div>`;
  const log = $('#chat-log');
  const markRead = () => updateDoc(doc(db, 'chats', chatId), { ['readAt.' + currentUser.uid]: serverTimestamp() }).catch(() => {});
  markRead();
  // Sohbet açıkken gelen her yeni mesaj okunmuş sayılır (özet güncellemesi mesajdan sonra gelse bile)
  const unDoc = onSnapshot(doc(db, 'chats', chatId), (d) => { if (d.exists() && !d.metadata.hasPendingWrites && isUnread(d.data({ serverTimestamps: 'estimate' }))) markRead(); }, () => {});
  const unMsgs = onSnapshot(query(collection(db, 'chats', chatId, 'messages'), orderBy('createdAt', 'asc'), limit(500)), (s) => {
    if (!s.size) return;
    log.innerHTML = s.docs.map((d) => { const m = d.data(); return `<div class="msg ${m.uid === currentUser.uid ? 'me' : ''}">${esc(m.text)}<small>${esc(fmtTime(m.createdAt))}</small></div>`; }).join('');
    log.scrollTop = log.scrollHeight;
  }, (e) => { log.innerHTML = `<p class="muted small">${esc(errText(e))}</p>`; });
  chat._unsub = () => { unDoc(); unMsgs(); };
  const f = $('#chat-form');
  f.onsubmit = async (ev) => {
    ev.preventDefault(); const t = $('textarea', f); const text = t.value.trim(); if (!text) return;
    t.value = '';
    try {
      await addDoc(collection(db, 'chats', chatId, 'messages'), { uid: currentUser.uid, text, createdAt: serverTimestamp() });
      updateDoc(doc(db, 'chats', chatId), { lastAt: serverTimestamp(), lastText: text.slice(0, 140), lastBy: currentUser.uid, ['readAt.' + currentUser.uid]: serverTimestamp() }).catch(() => {});
    } catch (e) { t.value = text; toast(errText(e)); }
  };
  $('textarea', f).addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); f.requestSubmit(); } });
}

function reportForm(l) {
  const box = $('#report-box');
  if (!currentUser) { box.innerHTML = `<div class="panel"><p class="muted small">Bildirmek için <a href="giris.html?next=${encodeURIComponent('ilan.html?id=' + l.id)}">giriş yap</a> ya da <a href="iletisim.html?konu=sikayet">iletişim formunu</a> kullan.</p></div>`; return; }
  box.innerHTML = `<form class="panel" id="rep"><h3>Bu ilanı bildir</h3><div class="field"><label for="rep-why">Ne oldu?</label><select id="rep-why"><option>Para, kapora ya da hediye istendi</option><option>Eşya satışa çıkarılmış</option><option>Yasak ya da tehlikeli ürün</option><option>Yanıltıcı ilan</option><option>Diğer</option></select></div><div class="field"><label for="rep-note">Açıklama</label><textarea id="rep-note" maxlength="1000"></textarea></div><button class="btn btn-primary" type="submit">Bildir</button></form>`;
  $('#rep').onsubmit = async (ev) => {
    ev.preventDefault();
    try { await addDoc(collection(db, 'reports'), { listingId: l.id, listingTitle: l.title, ownerUid: l.ownerUid, reason: $('#rep-why').value, note: $('#rep-note').value.trim(), reporterUid: currentUser.uid, createdAt: serverTimestamp() }); box.innerHTML = '<div class="form-ok">Bildirimin alındı, teşekkürler. İnceleyeceğiz.</div>'; } catch (e) { toast(errText(e)); }
  };
}

// ---------- giriş / üyelik
async function afterLogin() {
  const s = await getDoc(doc(db, 'users', auth.currentUser.uid));
  const next = safeNext('hesabim.html');
  location.href = s.exists() ? next : 'hesabim.html?next=' + encodeURIComponent(next);
}
async function pageAuth() {
  if (currentUser) return afterLogin();
  $$('[data-google]').forEach((b) => {
    b.onclick = async () => {
      const p = new GoogleAuthProvider(); p.setCustomParameters({ prompt: 'select_account' });
      try { await signInWithPopup(auth, p); await afterLogin(); } catch (e) {
        if (e.code === 'auth/popup-blocked' || e.code === 'auth/operation-not-supported-in-this-environment') return signInWithRedirect(auth, p);
        if (e.code !== 'auth/cancelled-popup-request') toast(errText(e));
      }
    };
  });
  $('#login-form').onsubmit = async (ev) => {
    ev.preventDefault(); const err = $('#login-error'); err.hidden = true;
    try { await signInWithEmailAndPassword(auth, $('#l-email').value.trim(), $('#l-pass').value); await afterLogin(); } catch (e) { showError(err, e); }
  };
  $('#forgot').onclick = async (ev) => {
    ev.preventDefault(); const em = $('#l-email').value.trim(); const err = $('#login-error');
    if (!em) return showError(err, 'Önce e-posta adresini yaz, sonra "Şifremi unuttum"a bas.');
    try { await sendPasswordResetEmail(auth, em); err.hidden = true; toast('Şifre sıfırlama bağlantısı e-postana gönderildi.'); } catch (e) { showError(err, e); }
  };
  $('#signup-form').onsubmit = async (ev) => {
    ev.preventDefault(); const err = $('#signup-error'); err.hidden = true;
    const btn = $('#signup-form button[type=submit]'); btn.disabled = true;
    try {
      const cred = await createUserWithEmailAndPassword(auth, $('#s-email').value.trim(), $('#s-pass').value);
      const prof = { name: $('#s-name').value.trim(), surname: $('#s-surname').value.trim(), city: $('#s-city').value, consentAt: serverTimestamp(), createdAt: serverTimestamp() };
      await setDoc(doc(db, 'users', cred.user.uid), prof);
      await updateProfile(cred.user, { displayName: `${prof.name} ${prof.surname}` });
      await sendEmailVerification(cred.user, { url: location.origin + '/' + safeNext('hesabim.html') });
      const nx = params.get('next'); location.href = 'hesabim.html?yeni=1' + (nx ? '&next=' + encodeURIComponent(safeNext('hesabim.html')) : '');
    } catch (e) { btn.disabled = false; showError(err, e); }
  };
}

// ---------- hesabım
async function pageAccount() {
  const box = $('#account');
  if (!currentUser) return goLogin();
  const tpl = $('#profile-tpl').content.cloneNode(true);
  box.innerHTML = '';
  const intro = document.createElement('div'); intro.className = 'wide'; box.appendChild(intro);
  if (!currentUser.emailVerified) gate(intro, '');
  else if (params.get('yeni') || params.get('next')) intro.innerHTML = '<div class="form-ok">Hoş geldin! Üyeliğin hazır.' + (params.get('next') && currentProfile ? ` <a href="${esc(safeNext('hesabim.html'))}">Kaldığın yere dön</a>` : '') + '</div>';
  const pf = document.createElement('div'); pf.appendChild(tpl); box.appendChild(pf);
  const f = $('#profile-form', pf);
  const first = !currentProfile;
  if (!first) { $$('[data-first]', f).forEach((e) => e.remove()); $('#p-name', f).value = currentProfile.name; $('#p-surname', f).value = currentProfile.surname; $('#p-city', f).value = currentProfile.city || ''; }
  else {
    const dn = (currentUser.displayName || '').trim().split(/\s+/);
    if (dn.length > 1) { $('#p-surname', f).value = dn.pop(); $('#p-name', f).value = dn.join(' '); } else $('#p-name', f).value = dn[0] || '';
    intro.insertAdjacentHTML('beforeend', '<div class="notice" style="margin-top:12px">Son bir adım: profilini tamamla.</div>');
  }
  // yuvarlak profil resmi
  let photo = '', photoChanged = false;
  const av = $('#p-avatar', f), rm = $('#p-photo-rm', f);
  const drawAv = () => {
    const nm = `${$('#p-name', f).value} ${$('#p-surname', f).value}`;
    av.innerHTML = photo ? `<img src="${esc(photo)}" alt="">` : esc(initials(nm.trim() || '?'));
    rm.hidden = !photo;
  };
  getPublicProfile(currentUser.uid).then((pp) => { if (pp && pp.photo && !photoChanged) { photo = pp.photo; drawAv(); } });
  drawAv();
  $('#p-photo', f).onchange = async (ev) => {
    const file = ev.target.files[0]; ev.target.value = '';
    if (!file || !file.type.startsWith('image/')) return;
    let img; try { img = await loadImage(file); } catch (e) { toast('Bu resim açılamadı.'); return; }
    const out = await cropAvatar(img);
    if (!out) return;
    photo = out; photoChanged = true; drawAv(); toast('Resim hazır. Kaydetmeyi unutma.');
  };
  rm.onclick = () => { photo = ''; photoChanged = true; drawAv(); };
  f.onsubmit = async (ev) => {
    ev.preventDefault(); const err = $('#profile-error'); err.hidden = true;
    const data = { name: $('#p-name', f).value.trim(), surname: $('#p-surname', f).value.trim(), city: $('#p-city', f).value };
    try {
      if (first) await setDoc(doc(db, 'users', currentUser.uid), { ...data, consentAt: serverTimestamp(), createdAt: serverTimestamp() });
      else await updateDoc(doc(db, 'users', currentUser.uid), data);
      await updateProfile(currentUser, { displayName: `${data.name} ${data.surname}` });
      currentProfile = { ...(currentProfile || {}), ...data };
      await savePublicProfile(photo);
      if ($('#hdr-av')) $('#hdr-av').innerHTML = photo ? `<img src="${esc(photo)}" alt="">` : esc(initials(publicName(currentProfile)));
      if (first) { location.href = safeNext('hesabim.html'); return; }
      toast('Bilgilerin kaydedildi.');
    } catch (e) { showError(err, e); }
  };
  if (first) return;
  const side = document.createElement('div'); side.className = 'panel'; side.innerHTML = `<h3>Hesap</h3><p class="muted small">${esc(currentUser.email)}${currentUser.emailVerified ? ' · doğrulanmış' : ' · doğrulanmamış'}</p><button class="btn" type="button" id="logout">Çıkış yap</button> <button class="btn btn-danger" type="button" id="del-acc">Hesabımı sil</button>`;
  box.appendChild(side);
  $('#logout').onclick = async () => { await signOut(auth); location.href = 'index.html'; };
  $('#del-acc').onclick = async () => {
    if (!confirm('Hesabın, ilanların ve taleplerin kalıcı olarak silinecek. Emin misin?')) return;
    try {
      const mine = (await getDocs(query(collection(db, 'listings'), where('ownerUid', '==', currentUser.uid)))).docs.map((d) => ({ id: d.id, ...d.data() }));
      const myReqs = (await getDocs(query(collection(db, 'requests'), where('requesterUid', '==', currentUser.uid)))).docs.map((d) => ({ id: d.id, ...d.data() }));
      for (const l of mine) await deleteListing(l);
      for (const r of myReqs) if (r.status === 'bekliyor') await deleteDoc(doc(db, 'requests', r.id));
      const myFavs = (await getDocs(query(collection(db, 'favs'), where('uid', '==', currentUser.uid)))).docs.map((d) => d.data());
      for (const fv of myFavs) await setFav(fv.listingId, '', false).catch(() => {});
      await deleteDoc(doc(db, 'profiles', currentUser.uid)).catch(() => {});
      await deleteDoc(doc(db, 'users', currentUser.uid));
      await deleteUser(currentUser);
      location.href = 'index.html';
    } catch (e) { toast(errText(e)); }
  };
  const sec = (title, inner) => { const d = document.createElement('div'); d.className = 'panel wide'; d.innerHTML = `<h3>${title}</h3>${inner}`; box.appendChild(d); return d; };
  const [mine, myReqs, incoming, chats, favs] = await Promise.all([
    getDocs(query(collection(db, 'listings'), where('ownerUid', '==', currentUser.uid))).then((s) => s.docs.map((d) => ({ id: d.id, ...d.data() }))).catch(() => []),
    getDocs(query(collection(db, 'requests'), where('requesterUid', '==', currentUser.uid))).then((s) => s.docs.map((d) => ({ id: d.id, ...d.data() }))).catch(() => []),
    getDocs(query(collection(db, 'requests'), where('ownerUid', '==', currentUser.uid))).then((s) => s.docs.map((d) => d.data())).catch(() => []),
    getDocs(query(collection(db, 'chats'), where('members', 'array-contains', currentUser.uid))).then((s) => s.docs.map((d) => d.data())).catch(() => []),
    getDocs(query(collection(db, 'favs'), where('uid', '==', currentUser.uid))).then((s) => s.docs.map((d) => d.data())).catch(() => [])
  ]);
  const byNew = (a, b) => (b.createdAt?.seconds || 0) - (a.createdAt?.seconds || 0);
  mine.sort(byNew); myReqs.sort(byNew);
  sec('İlanlarım', mine.length ? `<ul class="mini-list">${mine.map((l) => {
    const n = incoming.filter((r) => r.listingId === l.id).length, w = incoming.filter((r) => r.listingId === l.id && r.status === 'bekliyor').length;
    return `<li>${l.cover ? `<img src="${esc(l.cover)}" alt="">` : '<span class="ph"></span>'}<div class="grow"><a class="title" href="ilan.html?id=${encodeURIComponent(l.id)}">${esc(l.title)}</a><div class="muted small">${esc(STATUS[l.status])} · ${n} talep${w && l.status === 'acik' ? `, <strong>${w} yanıt bekliyor</strong>` : ''}</div><div class="owner-stats sm">${statLine(l)}</div></div><a class="btn btn-sm" href="ilan.html?id=${encodeURIComponent(l.id)}">Aç</a></li>`;
  }).join('')}</ul>` : '<p class="muted">Henüz ilan vermedin.</p><a class="btn btn-primary" href="ilan-ver.html">Eşya ver</a>');
  sec('Taleplerim', myReqs.length ? `<ul class="mini-list">${myReqs.map((r) => { const [label, cls] = REQ_STATUS[r.status] || ['', '']; return `<li><div class="grow"><a class="title" href="ilan.html?id=${encodeURIComponent(r.listingId)}">${esc(r.listingTitle)}</a><div class="muted small">${esc(timeAgo(r.createdAt))}</div></div><span class="badge ${cls}">${label}</span></li>`; }).join('')}</ul>` : '<p class="muted">Henüz bir eşya istemedin.</p><a class="btn" href="ilanlar.html">İlanlara bak</a>');
  favs.sort(byNew);
  const favSec = sec('Favorilerim', favs.length ? `<ul class="mini-list">${favs.map((f) => `<li><div class="grow"><a class="title" href="ilan.html?id=${encodeURIComponent(f.listingId)}">${esc(f.listingTitle)}</a><div class="muted small">${esc(timeAgo(f.createdAt))} eklendi</div></div><button class="btn btn-sm" type="button" data-unfav="${esc(f.listingId)}">Çıkar</button></li>`).join('')}</ul>` : '<p class="muted">Beğendiğin ilanları favorilerine ekleyince burada görürsün.</p>');
  $$('[data-unfav]', favSec).forEach((b) => {
    b.onclick = async () => { b.disabled = true; try { await setFav(b.dataset.unfav, '', false); b.closest('li').remove(); toast('Favorilerinden çıkarıldı.'); } catch (e) { b.disabled = false; toast(errText(e)); } };
  });
  if (chats.length) sec('Mesajlar', `<ul class="mini-list">${chats.map((c) => `<li><div class="grow"><a class="title" href="ilan.html?id=${encodeURIComponent(c.listingId)}">${esc(c.listingTitle)}</a><div class="muted small">${esc(c.ownerUid === currentUser.uid ? c.requesterName : c.ownerName)} ile</div></div><a class="btn btn-sm" href="ilan.html?id=${encodeURIComponent(c.listingId)}">Mesajlara git</a></li>`).join('')}</ul>`);
}

// ---------- mesajlar
async function pageMessages() {
  const box = $('#inbox');
  if (!currentUser) return goLogin();
  let chats = [];
  const render = async () => {
    chats.sort((a, b) => (b.lastAt?.seconds || 0) - (a.lastAt?.seconds || 0));
    if (!chats.length) {
      box.innerHTML = '<div class="empty"><p>Henüz bir yazışman yok. Bir eşyayı birine verdiğinde ya da sana bir eşya verildiğinde yazışma burada açılır.</p><a class="btn" href="ilanlar.html">İlanlara bak</a></div>';
      return;
    }
    const sel = params.get('c') && chats.find((c) => c.id === params.get('c')) ? params.get('c') : (window.innerWidth > 900 ? chats[0].id : null);
    box.classList.toggle('has-sel', !!sel);
    box.innerHTML = `<ul class="threads">${chats.map((c) => {
      const other = c.ownerUid === currentUser.uid ? { uid: c.requesterUid, name: c.requesterName } : { uid: c.ownerUid, name: c.ownerName };
      const role = c.ownerUid === currentUser.uid ? 'Verdiğin eşya' : 'Sana verilen eşya';
      return `<li><a class="thread${c.id === sel ? ' on' : ''}${isUnread(c) ? ' unread' : ''}" href="mesajlar.html?c=${encodeURIComponent(c.id)}" data-id="${esc(c.id)}">
        <span class="avatar" data-uid="${esc(other.uid)}" data-name="${esc(other.name)}">${esc(initials(other.name))}</span>
        <span class="t-body"><span class="t-top"><strong>${esc(other.name)}</strong><small>${esc(timeAgo(c.lastAt))}</small></span>
        <span class="t-item">${esc(role)}: ${esc(c.listingTitle)}</span>
        <span class="t-last">${esc(c.lastText || '')}</span></span></a></li>`;
    }).join('')}</ul><div class="thread-view" id="thread-view"></div>`;
    $$('.threads [data-uid]', box).forEach((el) => fillAvatar(el, el.dataset.uid, el.dataset.name));
    $$('.thread', box).forEach((a) => {
      a.onclick = (ev) => { ev.preventDefault(); history.replaceState(null, '', a.getAttribute('href')); params.set('c', a.dataset.id); render(); };
    });
    if (sel) {
      const c = chats.find((x) => x.id === sel);
      const other = c.ownerUid === currentUser.uid ? c.requesterName : c.ownerName;
      const tv = $('#thread-view');
      tv.innerHTML = `<div class="tv-head"><a class="btn btn-sm back" href="mesajlar.html">← Tüm mesajlar</a><span class="tv-who"><strong>${esc(other)}</strong><a class="small" href="ilan.html?id=${encodeURIComponent(c.listingId)}">${esc(c.listingTitle)}</a></span></div><div id="tv-chat"></div>`;
      $('.back', tv).onclick = (ev) => { ev.preventDefault(); history.replaceState(null, '', 'mesajlar.html'); params.delete('c'); box.classList.remove('has-sel'); render(); };
      chat(sel, $('#tv-chat'), `${other} ile yazışma`);
    }
  };
  onSnapshot(query(collection(db, 'chats'), where('members', 'array-contains', currentUser.uid)), (s) => {
    const before = chats.map((c) => c.id).sort().join();
    chats = s.docs.map((d) => ({ id: d.id, ...d.data({ serverTimestamps: 'estimate' }) }));
    const changed = !box.dataset.ready || before !== chats.map((c) => c.id).sort().join();
    box.dataset.ready = '1';
    if (changed) render();
    else $$('.thread', box).forEach((a) => { const c = chats.find((x) => x.id === a.dataset.id); if (c) { a.classList.toggle('unread', isUnread(c) && !a.classList.contains('on')); $('.t-last', a).textContent = c.lastText || ''; } });
  }, (e) => { box.innerHTML = `<div class="empty"><p>${esc(errText(e))}</p></div>`; });
}

// ---------- iletişim
function pageContact() {
  const f = $('#contact-form'); if (!f) return;
  const k = params.get('konu'); if (k) $('#c-topic').value = k;
  if (currentUser) { $('#c-email').value = currentUser.email || ''; $('#c-name').value = currentProfile ? `${currentProfile.name} ${currentProfile.surname}` : (currentUser.displayName || ''); }
  f.onsubmit = async (ev) => {
    ev.preventDefault(); const err = $('#contact-error'); err.hidden = true;
    const btn = $('button[type=submit]', f); btn.disabled = true;
    try {
      await addDoc(collection(db, 'contact'), { name: $('#c-name').value.trim(), email: $('#c-email').value.trim(), topic: $('#c-topic').value, message: $('#c-msg').value.trim(), uid: currentUser ? currentUser.uid : null, createdAt: serverTimestamp() });
      f.innerHTML = '<div class="form-ok">Mesajın bize ulaştı. Teşekkürler, en kısa sürede e-postayla dönüş yapacağız.</div>';
    } catch (e) { btn.disabled = false; showError(err, e); }
  };
}

const PAGES = { messages: pageMessages, home: pageHome, list: pageList, detail: pageDetail, give: pageGive, auth: pageAuth, account: pageAccount, contact: pageContact };
ready.then(() => { const fn = PAGES[document.body.dataset.page]; if (fn) fn(); });

// ---------- hareket: görünür olunca beliriş, sayfa geçişinde ilerleme çizgisi, kayan üst bar
(function motion() {
  const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hdr = document.querySelector('.site-header');
  const onScroll = () => hdr && hdr.classList.toggle('scrolled', window.scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  // aynı sitedeki bağlantıya tıklanınca üstte ince ilerleme çizgisi
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
    const u = new URL(a.href, location.href);
    if (u.origin !== location.origin || (u.pathname === location.pathname && u.search === location.search)) return;
    document.body.classList.add('leaving');
  });
  addEventListener('pageshow', () => document.body.classList.remove('leaving'));
  if (reduce || !('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('js-reveal');
  const io = new IntersectionObserver((ents) => ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
  let stagger = 0, t = null;
  const watch = (el) => { if (el.dataset.rv) return; el.dataset.rv = '1'; el.style.transitionDelay = (Math.min(stagger++, 8) * 45) + 'ms'; clearTimeout(t); t = setTimeout(() => { stagger = 0; }, 120); io.observe(el); };
  const scan = (root) => { root.querySelectorAll && root.querySelectorAll('[data-reveal], .grid > .card').forEach(watch); };
  scan(document);
  new MutationObserver((ms) => ms.forEach((m) => m.addedNodes.forEach((n) => { if (n.nodeType === 1) { if (n.matches('[data-reveal], .grid > .card')) watch(n); scan(n); } }))).observe(document.body, { childList: true, subtree: true });
})();
