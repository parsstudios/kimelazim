// kimelazım.com Cloud Functions (v2) — moderasyon, şikâyetle gizleme, açık talep sınırı ve 5651 trafik kaydı.
// Yayınlama (Blaze planı gerekir):
//   firebase functions:secrets:set OPENAI_API_KEY
//   firebase deploy --only firestore:rules,functions
const { onDocumentCreated, onDocumentUpdated } = require('firebase-functions/v2/firestore');
const { onCall, HttpsError } = require('firebase-functions/v2/https');
const { setGlobalOptions, logger } = require('firebase-functions/v2');
const { defineSecret } = require('firebase-functions/params');
const { initializeApp } = require('firebase-admin/app');
const { getFirestore, FieldValue, Timestamp } = require('firebase-admin/firestore');
const MOD = require('./moderation.json');

initializeApp();
const db = getFirestore();
const OPENAI_API_KEY = defineSecret('OPENAI_API_KEY');
// Firestore eur3 (çok bölgeli Avrupa) için tetikleyiciler europe-west1'de çalışır
setGlobalOptions({ region: 'europe-west1', maxInstances: 10 });

const REPORT_HIDE_THRESHOLD = 3;   // bu kadar farklı üye bildirince ilan gizlenir
const MAX_OPEN_REQUESTS = 3;       // kişi başı aynı anda açık talep
const MAX_DAILY_LISTINGS = 3;      // kişi başı 24 saatte yeni ilan
const AUDIT_RETENTION_DAYS = 730;  // 5651 m. 5/3: en az 1, en fazla 2 yıl (TTL politikası expiresAt alanında)
// Bu kategorilerde işaretlenen ilan doğrudan reddedilir; diğer işaretlemeler incelemeye alınır
const SEVERE = ['sexual/minors', 'violence/graphic', 'self-harm/instructions', 'illicit/violent', 'hate/threatening', 'harassment/threatening'];

// ---------- yasaklı ifade kalıpları (istemci ve kurallarla aynı kaynak)
const toJsRe = (p) => new RegExp(p.replace(/\\pL/g, '\\p{L}').replace(/\\pN/g, '\\p{N}'), 'u');
const SCAM_RE = MOD.scam.map(toJsRe);
const BANNED_RE = MOD.banned.map(toJsRe);
function localPolicy(text) {
  const t = String(text || '').toLowerCase();
  if (SCAM_RE.some((r) => r.test(t))) return { flagged: true, severe: false, reason: 'Ücret, IBAN, kargo parası ya da satış ifadesi' };
  if (BANNED_RE.some((r) => r.test(t))) return { flagged: true, severe: true, reason: 'Yasak ürün' };
  return { flagged: false };
}

// ---------- OpenAI omni-moderation-latest
async function openaiModerate(text, images) {
  const key = OPENAI_API_KEY.value();
  if (!key) { logger.warn('OPENAI_API_KEY tanımlı değil, yalnızca yerel kalıplar uygulandı'); return { flagged: false }; }
  const input = [{ type: 'text', text: String(text || '').slice(0, 8000) }];
  for (const url of images || []) if (typeof url === 'string' && url.startsWith('data:image/')) input.push({ type: 'image_url', image_url: { url } });
  const res = await fetch('https://api.openai.com/v1/moderations', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + key },
    body: JSON.stringify({ model: 'omni-moderation-latest', input })
  });
  if (!res.ok) { logger.error('moderation API hatası', res.status, await res.text().catch(() => '')); return { flagged: false, error: true }; }
  const data = await res.json();
  const r = (data.results || [])[0] || {};
  const cats = Object.entries(r.categories || {}).filter(([, v]) => v).map(([k]) => k);
  return { flagged: !!r.flagged, severe: cats.some((c) => SEVERE.includes(c)), reason: cats.length ? 'Otomatik içerik denetimi: ' + cats.join(', ') : '' };
}

async function moderateListing(ref, l) {
  if (!l) return;
  const text = `${l.title || ''}\n${l.desc || ''}`;
  let verdict = localPolicy(text);
  if (!verdict.flagged) {
    try { verdict = await openaiModerate(text, l.cover ? [l.cover] : []); } catch (e) { logger.error('moderasyon çağrısı başarısız', e); verdict = { flagged: false }; }
  }
  if (!verdict.flagged) return;
  await ref.update({
    modStatus: verdict.severe ? 'rejected' : 'pending_review',
    moderationReason: verdict.reason || 'Otomatik denetim',
    moderatedAt: FieldValue.serverTimestamp()
  });
  logger.info('ilan moderasyona takıldı', ref.id, verdict);
}

// Yeni ilan: metin + kapak fotoğrafı taranır, 24 saat sınırı sunucuda da doğrulanır
exports.moderateListingOnCreate = onDocumentCreated({ document: 'listings/{listingId}', secrets: [OPENAI_API_KEY] }, async (event) => {
  const snap = event.data; if (!snap) return;
  const l = snap.data();
  try {
    const since = Timestamp.fromMillis(Date.now() - 86400000);
    const recent = await db.collection('listings').where('ownerUid', '==', l.ownerUid).where('createdAt', '>=', since).count().get();
    if (recent.data().count > MAX_DAILY_LISTINGS) {
      await snap.ref.update({ modStatus: 'rejected', moderationReason: 'Günlük ilan sınırı aşıldı', moderatedAt: FieldValue.serverTimestamp() });
      return;
    }
  } catch (e) { logger.warn('günlük sınır sayılamadı', e); }
  await moderateListing(snap.ref, l);
});

// İlan metni ya da kapağı değişirse yeniden taranır (yalnızca bu alanlar değişince; sonsuz döngü olmaz)
exports.moderateListingOnUpdate = onDocumentUpdated({ document: 'listings/{listingId}', secrets: [OPENAI_API_KEY] }, async (event) => {
  const before = event.data.before.data(), after = event.data.after.data();
  if (!after || (before.title === after.title && before.desc === after.desc && before.cover === after.cover)) return;
  if (after.modStatus && after.modStatus !== 'active') return;
  await moderateListing(event.data.after.ref, after);
});

// Her fotoğraf ayrıca taranır; işaretlenirse ilan incelemeye alınır
exports.moderateListingPhoto = onDocumentCreated({ document: 'listings/{listingId}/photos/{n}', secrets: [OPENAI_API_KEY] }, async (event) => {
  const snap = event.data; if (!snap) return;
  const img = snap.data().data;
  let v = { flagged: false };
  try { v = await openaiModerate('', [img]); } catch (e) { logger.error('fotoğraf moderasyonu başarısız', e); }
  if (!v.flagged) return;
  const ref = db.doc(`listings/${event.params.listingId}`);
  await ref.update({ modStatus: v.severe ? 'rejected' : 'pending_review', moderationReason: v.reason || 'Fotoğraf denetimi', moderatedAt: FieldValue.serverTimestamp() }).catch(() => {});
});

// 3 farklı doğrulanmış üye şikâyet edince ilan otomatik gizlenir
exports.hideOnReports = onDocumentCreated('listings/{listingId}/reports/{reporterUid}', async (event) => {
  const ref = db.doc(`listings/${event.params.listingId}`);
  await db.runTransaction(async (tx) => {
    const l = await tx.get(ref);
    if (!l.exists) return;
    const agg = await tx.get(ref.collection('reports').count());
    const n = agg.data().count;
    const upd = { reportCount: n };
    if (n >= REPORT_HIDE_THRESHOLD && (l.get('modStatus') || 'active') === 'active') {
      Object.assign(upd, { modStatus: 'hidden_by_reports', hiddenAt: FieldValue.serverTimestamp(), moderationReason: `${n} üye tarafından bildirildi` });
    }
    tx.update(ref, upd);
  });
});

// Aynı anda en fazla 3 açık talep: sınırı aşan yeni talep silinir
exports.enforceOpenRequestLimit = onDocumentCreated('requests/{rid}', async (event) => {
  const r = event.data && event.data.data(); if (!r) return;
  const open = await db.collection('requests').where('requesterUid', '==', r.requesterUid).where('status', '==', 'bekliyor').count().get();
  if (open.data().count > MAX_OPEN_REQUESTS) {
    await event.data.ref.delete();
    logger.info('açık talep sınırı aşıldı, talep silindi', event.params.rid);
  }
});

// 5651 m. 5/3 trafik kaydı: IP, port, tarayıcı, uid, işlem. Yalnızca Admin SDK yazar (kurallar istemciye kapalı).
const ACTIONS = ['login', 'signup', 'listing_create', 'message_send', 'report_create'];
exports.logTrafficEvent = onCall({ cors: true }, async (request) => {
  if (!request.auth) throw new HttpsError('unauthenticated', 'Giriş gerekli');
  const { action, targetId } = request.data || {};
  if (!ACTIONS.includes(action)) throw new HttpsError('invalid-argument', 'Geçersiz işlem');
  const req = request.rawRequest;
  const fwd = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
  const ip = fwd || req.ip || (req.socket && req.socket.remoteAddress) || '';
  const port = String(req.headers['x-forwarded-port'] || (req.socket && req.socket.remotePort) || '');
  await db.collection('audit_logs').add({
    uid: request.auth.uid,
    action,
    targetId: typeof targetId === 'string' ? targetId.slice(0, 200) : null,
    ip,
    port,
    userAgent: String(req.headers['user-agent'] || '').slice(0, 400),
    createdAt: FieldValue.serverTimestamp(),
    expiresAt: Timestamp.fromMillis(Date.now() + AUDIT_RETENTION_DAYS * 86400000)
  });
  return { ok: true };
});
