"""Build the static GitHub Pages edition from the workshop's offline release ZIP.

Usage: python tools/build_presentation_site.py Reading_the_Air_Over_Toledo.zip NEW_DIRECTORY
The ZIP is unchanged. Each hosted image, frame, CSV and 3-D viewer keeps its original bytes.
"""
import argparse
import base64
import json
import re
from pathlib import Path
from zipfile import ZipFile

MEDIA = {
    'image/webp': '.webp', 'image/png': '.png', 'image/jpeg': '.jpg',
    'text/csv;charset=utf-8': '.csv', 'text/html;charset=utf-8': '.html',
}
OFFLINE_PLAYER = """const payload=JSON.parse($('#payload').textContent),urls=new Map();
$('#payload').remove();
function source(key){
 if(!urls.has(key)){const [mime,b64]=payload[key],chunks=[];for(let i=0;i<b64.length;i+=65536){const raw=atob(b64.slice(i,i+65536));chunks.push(Uint8Array.from(raw,c=>c.charCodeAt(0)));}
 urls.set(key,URL.createObjectURL(new Blob(chunks,{type:mime})));}return urls.get(key);
}"""
WEB_PLAYER = """const mediaPaths=JSON.parse($('#payload').textContent);
$('#payload').remove();
function source(key){return mediaPaths[key];}"""


def build(archive, output):
    if output.exists():
        raise ValueError('Choose a new output directory.')
    with ZipFile(archive) as bundle:
        page = bundle.read('Reading_the_Air_Over_Toledo.html').decode('utf-8')
    marker = '<script type="application/json" id="payload">'
    if page.count(marker) != 1 or page.count(OFFLINE_PLAYER) != 1:
        raise ValueError('Unexpected presentation format; nothing was published.')
    before, _, tail = page.partition(marker)
    data, end, after = tail.partition('</script>')
    assets = json.loads(data)
    if not assets or not end:
        raise ValueError('Missing embedded presentation media.')
    paths = {}
    for key, (mime, _) in assets.items():
        if not re.fullmatch(r'[a-zA-Z0-9_-]+', key) or mime not in MEDIA:
            raise ValueError(f'Unexpected media key or type: {key}, {mime}')
        paths[key] = f'media/{key}{MEDIA[mime]}'
    (output / 'media').mkdir(parents=True)
    for key, (_, data64) in assets.items():
        (output / paths[key]).write_bytes(base64.b64decode(data64, validate=True))
    page = before + marker + json.dumps(paths, separators=(',', ':')) + end + after
    (output / 'index.html').write_text(page.replace(OFFLINE_PLAYER, WEB_PLAYER), encoding='utf-8')
    (output / '.nojekyll').touch()
    print(f'Built index.html and {len(paths)} media files.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    build(args.archive, args.output)
