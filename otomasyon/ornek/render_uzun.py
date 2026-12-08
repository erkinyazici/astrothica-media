# Kullanım: python3 render_uzun.py <klasör: koc-basak.json + terazi-balik.json> <çıktı klasörü>
import json, subprocess, sys, os, glob
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sablon')
B = os.environ.get('CHROME_BIN') or (sorted(glob.glob('/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell'))+[''])[-1]
def still(comp, props, path):
    png = path + '.png'
    subprocess.run(['npx','remotion','still','src/index.ts',comp,os.path.abspath(png),f'--props={json.dumps(props,ensure_ascii=False)}',f'--browser-executable={B}','--log=error'],check=True,cwd=S)
    Image.open(png).convert('RGB').save(path + '.jpg', quality=92); os.remove(png)
story = []
for g, name in ((0,'koc-basak'),(1,'terazi-balik')):
    d = json.load(open(f'{src}/{name}.json')); o = os.path.abspath(f'{out}/{name}'); os.makedirs(o, exist_ok=True)
    still('Cover', {'variant':'A','dateLabel':d['coverDate'],'group':g}, f'{o}/01-kapak')
    for i, s in enumerate(d['signs']):
        still('SignLong', {**s,'dateLabel':d['dateLabel']}, f'{o}/{i+2:02d}-{s["sign"]}')
        story.append({**s,'dateLabel':d['dateLabel'].rsplit(' ',1)[0]})
    still('Closing', {'variant':'B'}, f'{o}/08-kapanis')
o = os.path.abspath(f'{out}/hikaye'); os.makedirs(o, exist_ok=True)
for i, s in enumerate(story): still('StoryLong', s, f'{o}/{i+1:02d}-{s["sign"]}')
still('StoryClosing', {}, f'{o}/13-kapanis')
print('ok')
