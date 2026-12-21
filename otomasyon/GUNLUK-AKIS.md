# Astrothica günlük burç akışı (otomatik)

Kuruluş: 15 Kasım 2026. **22 Aralık 2026'dan itibaren UZUN GENEL YORUM formatı** (Erkin 21 Aralık'ta onayladı; tek cümlelik Aşk/İş/Enerji kartları bırakıldı). Bu dosya, zamanlanmış görevlerin her gün uyguladığı adımları anlatır. Görevlerin metni kısa tutuldu; asıl talimat burasıdır. Akış değişecekse önce bu dosya güncellenir.

Bütün saatler TSİ (Europe/Istanbul). Instagram: @astrothica, IG kullanıcı kimliği `40813486448250208`, Composio bağlantısı "astrothica".

## Takvim (her gün, değişmez)

| Saat (TSİ) | Görev | Ne yapar |
|---|---|---|
| 20:47 | Gece hazırlığı | Ertesi günün 12 uzun genel yorumunu yazar, denetler, 16 post + 13 hikâye görselini üretir, bu depoya `<tarih>/` altına yükler, en son `<tarih>/paylasim.json` dosyasını yazar. |
| 09:00 | Koç–Başak postu | `paylasim.json` içindeki `koc-basak` postunu paylaşır. Hikâye paylaşmaz. |
| 09:15 | Terazi–Balık postu + 13 hikâye | `terazi-balik` postunu, ardından 13 hikâyeyi sırayla paylaşır. |

Onay: Erkin 15 Kasım 2026'da günlük burç postlarının ve hikâyelerin her gün onay beklenmeden otomatik paylaşılmasını istedi. Gece hazırlığı bittiğinde özet bildirimi gider; Erkin bir günü durdurmak isterse görevi duraklatır ya da Claude'a söyler. Reels paylaşımları bu akışın dışındadır ve her biri ayrıca onaylanır.

## Klasörler

- `otomasyon/sablon/` — Remotion şablonu (`render_uzun.py` → `SignLong` / `StoryLong` bileşenleri, `src/carousel/Slides.tsx`; eski `render_post.py`, `render_story.py` artık kullanılmıyor). `node_modules` depoda yok; `render_gun.sh` ilk çalıştırmada `npm ci` yapar.
- `otomasyon/metinler/<tarih>/` — `koc-basak.json`, `terazi-balik.json`, `aciklama.json`, üretilen `*-aciklama.txt`.
- `otomasyon/veri/kullanilan-yorumlar.tsv` — 22 Aralık 2026'dan itibaren yayımlanan bütün uzun yorumlar (tarih, burç, yorum).
- `otomasyon/veri/kullanilan-cumleler.tsv` — eski formatın kart cümleleri (8 Kasım–9 Aralık); yeni yorumlar bunlarla da karşılaştırılır.
- `otomasyon/veri/sans-renk-sayi.tsv` — şanslı renk/sayı geçmişi.
- `otomasyon/veri/aciklama-cumleleri.tsv` — açıklamalardaki samimi cümlelerin geçmişi.
- `otomasyon/araclar/` — `kontrol_metin.py`, `render_gun.sh`, `hazirla.py`, `ortak.py`.
- `<tarih>/koc-basak/`, `<tarih>/terazi-balik/`, `<tarih>/hikaye/` — paylaşılacak görseller (raw.githubusercontent adresleriyle Instagram'a verilir).
- `<tarih>/paylasim.json` — sabah görevlerinin okuduğu tek dosya: iki postun tam açıklaması ve görsel adresleri, 13 hikâye adresi. **Bu dosya yoksa sabah görevleri hiçbir şey paylaşmaz.**

## GECE HAZIRLIĞI (20:47)

1. Hedef tarih = yarın (Europe/Istanbul). `<tarih>/paylasim.json` zaten varsa dur ve "zaten hazır" diye bildir.
2. Depoyu al: `add_repo` (erkinyazici/astrothica-media, push) → `git clone --depth 1 … /home/claude/astrothica-media` (uzun zaman aşımı ver). `git config user.name "Astrothica Bot"`, `user.email "bot@astrothica.com"`.
3. `otomasyon/MARKA-KURALLARI.md` dosyasını oku. Son 3 günün `metinler/*/` JSON'larına ve `veri/*.tsv` dosyalarına bak (ton ve çeşitlilik için).
4. `otomasyon/metinler/<tarih>/` altına yaz:
   - `koc-basak.json` ve `terazi-balik.json`: yapı `otomasyon/metinler/2026-12-22/` örnekleriyle birebir aynı: `{"dateLabel": "22 Aralık 2026", "coverDate": "22 Aralık 2026 · Salı", "signs": [{"sign", "text", "luckyColor": {"name", "hex"}, "luckyNumber"}]}`. Burç sırası: koc, boga, ikizler, yengec, aslan, basak / terazi, akrep, yay, oglak, kova, balik.
   - `text`: burcun GÜNÜN GENEL YORUMU, tek paragraf, **320–430 karakter**, 4–6 cümle. Aşk, iş, ruh hali ve günün bir anını (sabah/öğle/akşam) doğal bir akışla birleştirir; ayrı başlık yok.
   - Yorumu o günün gerçek gökyüzüne dayandır: Güneş'in bulunduğu burç o burç için hangi hayat alanına denk geliyorsa (Güneş burcundan sayılan ev) temayı oradan seç; yakındaki yeniay/dolunay, burç geçişleri gibi olayları sadece eminsen an. Emin olmadığın gezegen konumu/saat yazma.
   - Ton: Türkçe, samimi, sohbet havasında, somut ve gündelik. Kesin kehanet, sağlık/para vaadi, korkutma yok. Yapay zekâ kokan kalıplar yok ("evren sana…", "enerjiler hizalanıyor", "kozmik" vb.). Paragraflar aynı kalıpla bitmesin (her birinin son cümlesi "Akşam…" olmasın; çeşitlendir).
   - Hiçbir yorum, hiçbir cümle daha önceki günlerdekine benzemez. Aynı gün içinde iki yorum aynı kelimeyle başlamaz.
   - Şanslı renk: aynı burçta son 7 günde kullanılmamış, ad en fazla 16 karakter, hex gerçek renge uygun. Sayı 1–12.
   - `aciklama.json`: `{"koc-basak": "…", "terazi-balik": "…"}` — her post için tek samimi cümle (emoji en fazla 1); günü hesaba kat (haftanın günü, gökyüzü olayı, mevsim). Sondaki "Diğer altı burç 15 dakika sonra burada." / "Koç'tan Başak'a yorumlar bir önceki postta." cümlelerini YAZMA; `hazirla.py` ekliyor.
5. `python3 otomasyon/araclar/kontrol_metin.py <tarih>` → TAMAM çıkana kadar sorunlu yorumları/cümleleri yeniden yaz (benzer cümleyi kelime değiştirerek kurtarmaya çalışma, yeni bir fikir yaz).
6. `bash otomasyon/araclar/render_gun.sh <tarih>` (2–3 dk). Sonra `/tmp/pafta-*.jpg` üç paftayı Read ile aç ve kontrol et: taşma, 3. satıra düşen metin, kayan hizalama, yanlış tarih. Şüpheli bir görsel varsa tam boyutunu aç. Sorun varsa metni kısalt, 5–6'yı tekrarla. (Yorum kartı en fazla ~9 satır; 430 karakterin üstü taşabilir.)
7. `python3 otomasyon/araclar/hazirla.py <tarih>` → açıklamaları ve `paylasim.json`'ı yazar, `veri/*.tsv`'ye ekler.
8. `git add -A && git commit -m "<tarih> günlük burç içerikleri" && git -c push.negotiate=true push origin main`. Push reddedilirse `git pull --rebase` sonra tekrar push. Push sonrası `curl -sf https://raw.githubusercontent.com/erkinyazici/astrothica-media/main/<tarih>/paylasim.json` ile dosyanın yayında olduğunu doğrula (önbellek yüzünden birkaç dakika gecikebilir).
9. Erkin'e Türkçe kısa özet: tarih, iki samimi cümle, 2 burcun yorumundan birer kısa alıntı, görsel klasörünün GitHub adresi (`https://github.com/erkinyazici/astrothica-media/tree/main/<tarih>`), sabah 09:00 ve 09:15'te otomatik paylaşılacağı. Hata olduysa neyin eksik kaldığını yaz; yarım iş varsa `paylasim.json`'ı YAZMA ki sabah görevleri yanlış bir şey paylaşmasın.

## SABAH PAYLAŞIMI (09:00 ve 09:15)

1. Bugünün tarihi (Europe/Istanbul) → `curl -sf https://raw.githubusercontent.com/erkinyazici/astrothica-media/main/<tarih>/paylasim.json`. Yoksa (404) HİÇBİR ŞEY paylaşma; Erkin'e "gece hazırlığı eksik, <tarih> postu paylaşılmadı" diye bildir. Görseli ya da metni kendin üretme, başka güne ait dosya kullanma.
2. Çift paylaşım koruması: Composio `INSTAGRAM_GET_IG_USER_MEDIA` (ig_user_id "me", limit 10, fields "id,caption,timestamp,permalink"). Açıklaması bu postun açıklamasının ilk üç satırıyla (tarih başlığı + burç listesi) başlayan bir gönderi bugün zaten varsa paylaşma, permalink'i bildir (09:15 görevinde bu durumda hikâyeleri de paylaşma).
3. Görsel adreslerinin hepsine `curl -sfI` at; biri 200 değilse paylaşma, bildir.
4. `INSTAGRAM_CREATE_CAROUSEL_CONTAINER`: ig_user_id `40813486448250208`, `child_image_urls` = manifestteki sıra, `caption` = manifestteki metin BİREBİR (satır sonları korunur; `#` olduğu gibi gönderilir, `%23` olarak KODLANMAZ). Sonra `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH` (max_wait_seconds 120), `INSTAGRAM_GET_IG_MEDIA` ile permalink.
5. Yalnız 09:15 görevi: post yayınlandıktan SONRA 13 hikâye, manifestteki sırayla. Kapsayıcılar önceden oluşturulabilir (`INSTAGRAM_POST_IG_USER_MEDIA`, media_type "STORIES", image_url), ama yayınlama tek tek ve sırayla yapılır, paralel değil.
6. Geçici hatada (500, "işleniyor") bir kez tekrar dene. Hiçbir şeyi iki kez paylaşma.
7. Türkçe kısa özet: permalink, kaç hikâye yayınlandı, varsa hata.
