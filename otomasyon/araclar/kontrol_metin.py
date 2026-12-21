"""Kullanım: python3 araclar/kontrol_metin.py YYYY-AA-GG
UZUN GENEL YORUM formatı (22 Aralık 2026'dan itibaren).
metinler/<tarih>/koc-basak.json, terazi-balik.json ve aciklama.json dosyalarını denetler.
Sorun yoksa 'TAMAM' yazar ve 0 ile çıkar; varsa her sorunu listeler ve 1 ile çıkar."""
import json, sys, csv, difflib, re, datetime, os
sys.path.insert(0, os.path.dirname(__file__))
from ortak import *
gun = sys.argv[1]; d = tarih(gun)
klas = f'{KOK}/metinler/{gun}'
sorun = []
EN_AZ, EN_COK = 320, 430          # karakter (kart en fazla ~9 satır)
YASAK = ['evren', 'enerjiler', 'kozmik', 'titreşim', 'hizalan', 'tuttu mu', 'etiketle', 'kesinlikle',
         'mutlaka', 'garanti', 'kader', 'mucize', 'şifa', 'tedavi', 'zengin', 'piyango']
def norm(t): return re.sub(r'[^\wçğıöşü ]', '', t.lower()).strip()
def ilk(t): return norm(t).split()[0] if norm(t) else ''
def cumleler(t): return [c.strip() for c in re.split(r'(?<=[.!?…])\s+', t.strip()) if len(c.strip()) > 12]
def oran(a, b): return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
oku = lambda f: [r for r in csv.DictReader(open(f'{KOK}/veri/{f}'), delimiter='\t') if r['tarih'] != gun]
yorumlar = oku('kullanilan-yorumlar.tsv')
eski_kart = oku('kullanilan-cumleler.tsv')
renkler = oku('sans-renk-sayi.tsv')
yakin = (d - datetime.timedelta(days=7)).isoformat()
gecmis_cumle = [(r['tarih'], c) for r in yorumlar for c in cumleler(r['yorum'])] + [(r['tarih'], r['cümle']) for r in eski_kart]
yeni = []
for dosya, grup in (('koc-basak', GRUP1), ('terazi-balik', GRUP2)):
    j = json.load(open(f'{klas}/{dosya}.json'))
    if j.get('dateLabel') != etiket_tarih(d): sorun.append(f'{dosya}: dateLabel "{etiket_tarih(d)}" olmalı')
    if j.get('coverDate') != f'{etiket_tarih(d)} · {gun_adi(d)}': sorun.append(f'{dosya}: coverDate "{etiket_tarih(d)} · {gun_adi(d)}" olmalı')
    if [s['sign'] for s in j['signs']] != grup: sorun.append(f'{dosya}: burç sırası {grup} olmalı')
    for s in j['signs']:
        t = s.get('text', '').strip()
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', s['luckyColor']['hex']): sorun.append(f"{s['sign']}: renk hex hatalı")
        if not (1 <= int(s['luckyNumber']) <= 12): sorun.append(f"{s['sign']}: şanslı sayı 1-12 arası olmalı")
        if len(s['luckyColor']['name']) > 16: sorun.append(f"{s['sign']}: renk adı en fazla 16 karakter")
        son = [r for r in renkler if r['burç'] == s['sign'] and r['tarih'] >= yakin]
        if any(norm(r['renk']) == norm(s['luckyColor']['name']) for r in son): sorun.append(f"{s['sign']}: '{s['luckyColor']['name']}' rengi son 7 günde bu burçta kullanıldı")
        if not (EN_AZ <= len(t) <= EN_COK): sorun.append(f"{s['sign']}: yorum {len(t)} karakter ({EN_AZ}–{EN_COK} olmalı)")
        for y in YASAK:
            if re.search(r'(?<!\w)' + re.escape(y), t.lower()): sorun.append(f"{s['sign']}: yasaklı/kalıp ifade '{y}'")
        for r in yorumlar:
            o = oran(t, r['yorum'])
            if o >= 0.45: sorun.append(f"{s['sign']}: yorum {r['tarih']} {r['burç']} yorumuna çok benziyor ({o:.2f})")
            elif r['burç'] == s['sign'] and r['tarih'] >= yakin and ilk(t) == ilk(r['yorum']):
                sorun.append(f"{s['sign']}: yorum son 7 gündeki {r['tarih']} yorumuyla aynı kelimeyle başlıyor")
        yeni.append((s['sign'], t))
for k, (b, t) in enumerate(yeni):
    for c in cumleler(t):
        for tr, eski in gecmis_cumle:
            o = oran(c, eski)
            if o >= 0.6: sorun.append(f'{b}: "{c}" ≈ {tr} "{eski}" ({o:.2f})'); break
    for b2, t2 in yeni[k+1:]:
        if ilk(t) == ilk(t2) and len(ilk(t)) > 2: sorun.append(f'gün içi aynı açılış kelimesi: {b} / {b2} ("{ilk(t)}")')
        if oran(t, t2) >= 0.45: sorun.append(f'gün içi benzer yorum: {b} / {b2}')
        for c in cumleler(t):
            for c2 in cumleler(t2):
                if oran(c, c2) >= 0.6: sorun.append(f'gün içi benzer cümle: {b} "{c}" / {b2} "{c2}"')
a = json.load(open(f'{klas}/aciklama.json'))
eski_a = oku('aciklama-cumleleri.tsv')
for g in ('koc-basak', 'terazi-balik'):
    t = a[g].strip()
    if len(re.findall(r'[\U0001F300-\U0001FAFF☀-➿]', t)) > 1: sorun.append(f'açıklama {g}: en fazla 1 emoji')
    if re.search(r'tuttu mu|etiketle', t.lower()): sorun.append(f'açıklama {g}: yasaklı kalıp')
    for r in eski_a:
        o = oran(t, r['cümle'])
        if o >= 0.55: sorun.append(f'açıklama {g}: "{t}" ≈ {r["tarih"]} "{r["cümle"]}" ({o:.2f})')
if oran(a['koc-basak'], a['terazi-balik']) >= 0.55: sorun.append('iki açıklama cümlesi birbirine çok benziyor')
if sorun:
    print(f'{len(sorun)} SORUN:'); print('\n'.join('- ' + s for s in sorun)); sys.exit(1)
print('TAMAM: 12 uzun yorum, renkler ve 2 açıklama cümlesi kontrolden geçti.')
