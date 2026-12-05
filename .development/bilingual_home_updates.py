import html
import json
import re
from pathlib import Path


SECTIONS = {
    'music': ('Música', 'Music', '', '/assets/music/covers/sdlc-10-320.webp'),
    'panDeCadaDia': ('Pan de Cada Día', 'Daily Bread', 'lavender', '/assets/home-pan-480.webp'),
    'morpheus': ('Morpheus', 'Morpheus', 'teal', '/assets/morpheus/terrain-map.webp'),
    'poems': ('Poemas', 'Poems', 'rose', '/assets/home-fibonacci-gold.svg'),
}


def localized(item, key, lang):
    return item.get(key + 'En', item.get(key, '')) if lang == 'en' else item.get(key, '')


def update_bilingual(root, catalog=None, check=False):
    root = Path(root)
    updates = json.loads((root / '.development/site-updates.json').read_text())
    music = updates['music']
    if music['source'] == 'latestRelease':
        catalog = catalog or json.loads((root / '.development/music-catalog.json').read_text())
        release = catalog['latestRelease']
        album = next(a for a in catalog['albums'] if a['id'] == release['id'])
        covers = json.loads((root / '.development/music-cover-manifest.json').read_text())
        music = {
            'title': ' '.join(filter(None, (album['title'], album.get('subtitle')))),
            'badge': music.get('status', 'Último álbum'),
            'badgeEn': music.get('statusEn', 'Latest album'),
            'image': covers[album['cover']]['webp'][0]['src'],
            'url': '/music/' + album['slug'] + '/',
        }
    elif music['source'] != 'custom':
        raise ValueError('Unknown music update source')
    updates['music'] = music

    order = updates.get('editionOrder', list(SECTIONS))
    keys = [key for key in SECTIONS if updates.get(key)]
    if len(set(order)) != len(order) or set(order) - SECTIONS.keys() or set(keys) - set(order):
        raise ValueError('Edition order must list each active section once')

    for lang in ('es', 'en'):
        heading = 'Updates' if lang == 'en' else 'Novedades'
        links = []
        for key in order:
            item = updates.get(key)
            if not item:
                continue
            label_es, label_en, color, fallback_image = SECTIONS[key]
            label = label_en if lang == 'en' else label_es
            url = item['url'] if key == 'poems' else '/' + lang + item['url']
            route, _, anchor = url.partition('#')
            target = root / route.lstrip('/')
            if target.is_dir():
                target = target / 'index.html'
            if not target.is_file() or (anchor and f'id="{anchor}"' not in target.read_text()):
                raise ValueError('Missing update destination: ' + url)
            image = item.get('image', fallback_image)
            if not image.startswith('/assets/') or not (root / image.lstrip('/')).is_file():
                raise ValueError('Missing update thumbnail: ' + image)
            title = localized(item, 'title', lang)
            subtitle = localized(item, 'subtitle', lang)
            badge = localized(item, 'badge', lang)
            metadata = ' · '.join(filter(None, (subtitle, badge)))
            meta_class = 'meta new-section' if item.get('newSection') else 'meta'
            links.append(
                f'<a class="{color}" href="{html.escape(url)}">'
                f'<img class="thumb" alt="" src="{html.escape(image)}">'
                f'<span class="words"><span class="label">{label}</span>'
                f'<span class="title">{html.escape(title)}</span>'
                f'<span class="{meta_class}">{html.escape(metadata)}</span></span></a>'
            )

        block = (
            '<!-- HOME UPDATES START -->\n'
            f'<section id="updates" lang="{lang}" class="digest edition" aria-label="{heading}">'
            f'<div class="head"><h2>{heading}</h2></div><div class="items">'
            + ''.join(links) + '</div></section>\n<!-- HOME UPDATES END -->'
        )
        path = root / lang / 'index.html'
        current = path.read_text()
        page, count = re.subn(r'<!-- HOME UPDATES START -->.*?<!-- HOME UPDATES END -->', lambda _: block, current, flags=re.S)
        if count != 1:
            raise ValueError('Expected one update section on the ' + lang + ' homepage')
        if check:
            if page != current:
                raise SystemExit('Stale homepage updates: ' + lang)
        else:
            path.write_text(page)

    spanish = (root / 'es/index.html').read_text()
    if check:
        if (root / 'index.html').read_text() != spanish:
            raise SystemExit('Root homepage differs from Spanish equivalent')
        print('Both localized homepages and root fallback match their content sources.')
    else:
        (root / 'index.html').write_text(spanish)
