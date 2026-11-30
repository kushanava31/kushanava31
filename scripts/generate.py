"""Generate self-hosted profile graphics from public GitHub data. No dependencies."""
import json
import os
import subprocess
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from html import escape
from pathlib import Path

USER = os.environ.get('PROFILE_USER', 'kushanava31')
OUT = Path(__file__).resolve().parents[1] / 'assets'
OUT.mkdir(exist_ok=True)
TOKEN = os.environ.get('GH_TOKEN')


def api(path):
    # Local use delegates authentication to gh; tokens never appear in arguments.
    if not TOKEN:
        return json.loads(subprocess.check_output(['gh', 'api', path], text=True))
    req = urllib.request.Request('https://api.github.com/' + path, headers={
        'Authorization': 'Bearer ' + TOKEN,
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'profile-assets',
    })
    with urllib.request.urlopen(req, timeout=30) as response:
        return json.load(response)


def text(x, y, value, size=14, color=None, extra=''):
    fill = f' fill="{color}"' if color else ''
    return f'<text x="{x}" y="{y}" font-size="{size}"{fill} {extra}>{escape(str(value))}</text>'


def svg(width, height, content, theme, title):
    bg, fg, muted, border, accent = theme
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">
<title>{escape(title)}</title>
<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="16" fill="{bg}" stroke="{border}"/>
<g fill="{fg}" font-family="'JetBrains Mono',Consolas,monospace">{content}</g></svg>'''


def main():
    user = api(f'users/{USER}')
    repos = []
    page = 1
    while True:
        batch = api(f'users/{USER}/repos?per_page=100&page={page}')
        repos.extend(r for r in batch if not r['fork'])
        if len(batch) < 100:
            break
        page += 1
    languages = Counter()
    for repo in repos:
        languages.update(api(f"repos/{USER}/{repo['name']}/languages"))
    total = sum(languages.values())
    updated = datetime.now(timezone.utc).strftime('%d %b %Y')
    themes = {
        'dark': ('#0d1117', '#e6edf3', '#8b949e', '#30363d', '#aa9bef'),
        'light': ('#ffffff', '#24292f', '#57606a', '#d0d7de', '#7957c4'),
    }
    for mode, theme in themes.items():
        bg, fg, muted, border, accent = theme
        banner = ''.join(f'<circle cx="{x}" cy="25" r="5" fill="{c}"/>' for x, c in [(25, '#ff5f57'), (44, '#febc2e'), (63, '#28c840')])
        banner += text(91, 30, '~/kushanava31 / profile.sh --live', 12, muted)
        banner += f'<path d="M1 48H899" stroke="{border}"/>'
        banner += text(36, 88, '$ whoami', 14, accent)
        banner += text(36, 131, 'Kushanava Ghosh', 34, fg, 'font-weight="700"')
        banner += text(36, 164, 'AI / MACHINE LEARNING / FULL-STACK', 14, accent)
        banner += text(36, 205, '> turning ideas into working applications', 13, muted)
        banner += text(36, 238, '$ build --learn --iterate', 13, accent)
        banner += f'<rect x="250" y="226" width="8" height="15" fill="{accent}"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></rect>'
        banner += f'<g transform="translate(753 157)" fill="none" stroke="{accent}"><circle r="72" opacity=".6"/><ellipse rx="35" ry="72" opacity=".5"/><ellipse rx="72" ry="24" opacity=".5"/><path d="M-72 0H72 M0-72V72" opacity=".4"/></g>'
        banner += text(704, 164, '</>', 29, accent, 'font-weight="700"')
        banner += text(36, 285, 'PYTHON  ·  TYPESCRIPT  ·  REACT  ·  NODE.JS', 11, muted)
        (OUT / f'banner-{mode}.svg').write_text(svg(900, 310, banner, theme, 'Kushanava Ghosh — terminal profile'), encoding='utf-8')

        stats = text(24, 34, 'GitHub / by the numbers', 18, accent, 'font-weight="700"')
        values = [(len(repos), 'Public original repos'), (sum(r['stargazers_count'] for r in repos), 'Stars received'), (user['followers'], 'Followers'), (len(languages), 'Languages used')]
        for i, (value, label) in enumerate(values):
            x, y = 24 + (i % 2) * 236, 86 + (i // 2) * 72
            stats += text(x, y, value, 30, fg, 'font-weight="700"')
            stats += text(x, y + 21, label, 11, muted)
        stats += text(24, 218, f'PUBLIC ACTIVITY · {updated}', 10, muted)
        (OUT / f'stats-{mode}.svg').write_text(svg(480, 240, stats, theme, 'Public GitHub statistics'), encoding='utf-8')

        content = text(24, 34, 'Language mix', 18, accent, 'font-weight="700"')
        colors = ['#aa9bef', '#58a6ff', '#56d4a0', '#e3b341', '#f778ba']
        for i, (language, count) in enumerate(languages.most_common(5)):
            y = 65 + i * 30
            percent = count / total * 100 if total else 0
            content += text(24, y, language, 11)
            content += text(334, y, f'{percent:.1f}%', 11, muted, 'text-anchor="end"')
            content += f'<rect x="24" y="{y+7}" width="310" height="5" rx="2.5" fill="{border}"/><rect x="24" y="{y+7}" width="{310*percent/100:.2f}" height="5" rx="2.5" fill="{colors[i]}"/>'
        content += text(24, 230, 'CODE BYTES · PUBLIC NON-FORK REPOS', 9, muted)
        (OUT / f'languages-{mode}.svg').write_text(svg(360, 240, content, theme, 'Language distribution by public code bytes'), encoding='utf-8')
    print(f'Generated six SVGs from {len(repos)} public repositories.')


if __name__ == '__main__':
    main()
