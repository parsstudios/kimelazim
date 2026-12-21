// Firebase web yapılandırması. Bu değerler gizli değildir; erişimi firestore.rules korur.
export const firebaseConfig = {
  apiKey: 'AIzaSyAqSpmjurth_MtcWpumJ1pVEl5odX4cb3w',
  authDomain: 'kimelazim1.firebaseapp.com',
  projectId: 'kimelazim1',
  storageBucket: 'kimelazim1.firebasestorage.app',
  messagingSenderId: '215239965063',
  appId: '1:215239965063:web:4c53df3249ffc239d37b22'
};
// Cloud Functions bölgesi (Firestore eur3 için europe-west1). Fonksiyonlar Blaze planında yayınlanır.
export const FUNCTIONS_REGION = 'europe-west1';
// Fonksiyonlar yayınlanana kadar false yapılabilir; true iken trafik kaydı isteği gönderilir (hata sessizce yutulur).
export const USE_FUNCTIONS = true;
