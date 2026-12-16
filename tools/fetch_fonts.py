import json, os, re, urllib.request

OUT = r'C:\Users\hp\Desktop\AlmasPharma\site\assets\fonts'
os.makedirs(OUT, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36'
CSS = 'https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap'

req = urllib.request.Request(CSS, headers={'User-Agent': UA})
css = urllib.request.urlopen(req, timeout=40).read().decode('utf-8')
print('css bytes', len(css))

blocks = re.findall(r'/\*\s*([a-z\-0-9\[\] ]+)\s*\*/\s*@font-face\s*\{(.*?)\}', css, re.S)
print('blocks', len(blocks))
kept = []
for subset, body in blocks:
    subset = subset.strip()
    fam = re.search(r"font-family:\s*'([^']+)'", body).group(1)
    wt = re.search(r'font-weight:\s*(\d+)', body).group(1)
    url = re.search(r'url\((https://[^)]+\.woff2)\)', body).group(1)
    if subset not in ('arabic', 'latin'):
        continue
    slug = fam.lower().replace(' ', '-')
    name = f'{slug}-{wt}-{subset}.woff2'
    path = os.path.join(OUT, name)
    if not os.path.exists(path):
        data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60).read()
        open(path, 'wb').write(data)
    kept.append((fam, wt, subset, name, os.path.getsize(path)))

for k in kept:
    print(k)
print('total KB', round(sum(k[4] for k in kept) / 1024))
json.dump(kept, open(os.path.join(OUT, 'manifest.json'), 'w', encoding='utf-8'), indent=1)
