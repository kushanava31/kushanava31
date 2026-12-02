"""Animated terminal portrait banner; generated SVG needs no external resources."""
import json
import random
from collections import defaultdict
from html import escape
from pathlib import Path


def make_banner(mode):
    dark = mode == 'dark'
    bg = '#0a101d' if dark else '#f6f8fa'
    panel = '#0e1829' if dark else '#ffffff'
    surface = '#101c30' if dark else '#edf3f8'
    line = '#23344f' if dark else '#cbd7e1'
    fg = '#dde7f5' if dark else '#172033'
    muted = '#a8b8d0' if dark else '#52627a'
    cyan = '#22d3ee' if dark else '#087e96'
    purple = '#b4a1f5' if dark else '#65509c'
    green = '#20d9a3' if dark else '#07835e'
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1180" height="610" viewBox="0 0 1180 610" role="img" aria-labelledby="title desc">
<title id="title">Kushanava Ghosh — animated terminal portrait</title>
<desc id="desc">A purple point-cloud portrait assembles beside a system information panel showing AI, machine learning and full-stack projects.</desc>
<defs><clipPath id="portrait-clip"><rect x="42" y="132" width="398" height="420"/></clipPath>
<linearGradient id="scan"><stop stop-color="{cyan}" stop-opacity="0"/><stop offset=".5" stop-color="{cyan}" stop-opacity=".45"/><stop offset="1" stop-color="{cyan}" stop-opacity="0"/></linearGradient></defs>
<style>
@keyframes assembly {{0%,100%{{transform:translate(var(--dx),var(--dy));opacity:0}} 18%,83%{{transform:translate(0,0);opacity:1}} 94%{{opacity:0}}}}
@keyframes pulse {{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
@keyframes scan {{0%{{transform:translateY(0);opacity:0}}20%{{opacity:.6}}80%{{opacity:.6}}100%{{transform:translateY(410px);opacity:0}}}}
@keyframes row {{0%,5%{{opacity:0}}18%,100%{{opacity:1}}}}
.point{{animation:assembly 16s ease-in-out infinite;transform-box:view-box}}
.live{{animation:pulse 2s ease-in-out infinite}}
.scan{{animation:scan 6s linear infinite}}
.row{{animation:row 16s ease both infinite}}
@media(prefers-reduced-motion:reduce){{.point,.live,.scan,.row{{animation:none!important}}.scan{{opacity:0}}}}
</style>
<rect width="1180" height="610" rx="20" fill="{bg}"/>
<rect x="12" y="12" width="1156" height="586" rx="15" fill="{panel}" stroke="{line}"/>
<path d="M12 62H1168" stroke="{line}"/>
<g font-family="'JetBrains Mono',Consolas,monospace" fill="{fg}">''']

    def t(x,y,value,size=12,fill=None,extra=''):
        return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill or fg}" {extra}>{escape(value)}</text>'

    for x,c in [(36,'#ff5f57'),(57,'#febc2e'),(78,'#28c840')]:
        parts.append(f'<circle cx="{x}" cy="37" r="6" fill="{c}"/>')
    parts.append(t(590,41,'profile.sh --live',12,muted,'text-anchor="middle"'))
    parts.append(f'<rect x="34" y="88" width="420" height="484" rx="7" fill="{surface}" stroke="{line}"/>')
    parts.append(f'<rect x="474" y="88" width="672" height="484" rx="7" fill="{surface}" stroke="{line}"/>')
    parts.append(t(48,112,'VISUAL.MAP',12,cyan,'font-weight="700" letter-spacing="1.5"'))
    parts.append(t(438,112,'276×312 / VECTOR',10,muted,'text-anchor="end"'))
    parts.append(t(490,112,'SYSTEM.INFO',12,cyan,'font-weight="700" letter-spacing="1.5"'))
    parts.append(f'<circle class="live" cx="920" cy="107" r="4" fill="#fb7185"/>')
    parts.append(t(932,111,'LIVE',10,'#fb7185'))
    parts.append(f'<rect x="1000" y="94" width="127" height="25" rx="13" fill="{cyan}" opacity=".13"/>')
    parts.append(t(1063,111,'@kushanava31',11,cyan,'text-anchor="middle" font-weight="700"'))
    parts.append(f'<path d="M34 125H454 M474 125H1146" stroke="{line}"/>')
    parts.append(f'<path d="M48 151v-10h12 M428 151v-10h-12 M48 539v10h12 M428 539v10h-12" fill="none" stroke="{cyan}" opacity=".6"/>')
    points = json.loads(Path(__file__).with_name('portrait.json').read_text())
    rng = random.Random(31)
    parts.append(f'<g clip-path="url(#portrait-clip)" fill="{purple}"><g transform="translate(67 150) scale(1.28)">')
    # Batch dots into paths: dozens of animated elements instead of thousands.
    # Rounded sub-pixel strokes retain the stippled appearance with compact SVG.
    groups = defaultdict(list)
    for point in points:
        x,y,r = point[:3]
        opacity = point[3] if len(point)>3 else 1
        tone = max(1, min(8, round(opacity*8)))
        group = rng.randrange(8)
        groups[tone,group].append(f'M{x:.1f} {y:.1f}h.1')
    for (tone,group),commands in sorted(groups.items()):
        dx,dy = rng.randrange(-80,81),rng.randrange(-90,91)
        path = ''.join(commands)
        parts.append(f'<g opacity="{tone/8:g}"><path class="point" d="{path}" fill="none" stroke="{purple}" stroke-width="1.6" stroke-linecap="round" style="--dx:{dx}px;--dy:{dy}px"/></g>')
    parts.append('</g>')
    parts.append('<rect class="scan" x="48" y="140" width="380" height="2" fill="url(#scan)"/>')
    parts.append('</g>')
    parts.append(t(48,563,f'PTS {len(points):05d} · PORTRAIT / ASSEMBLY',9,muted))
    rows = [
        ('Subject','Kushanava Ghosh'),
        ('Focus','AI · ML · Full-Stack'),
        ('Status','Building + Learning + Shipping'),
        ('Languages','Python · TypeScript · JavaScript'),
        ('Frontend','React · Next.js · Tailwind'),
        ('Backend','Node.js · Express · FastAPI'),
        ('Database','MongoDB'),
        ('Health AI','Doctar AI'),
        ('Traffic AI','SignalIQ'),
        ('Learning AI','Difficulty Predictor'),
        ('GitHub','@kushanava31'),
    ]
    for i,(label,value) in enumerate(rows):
        y = 160+i*34
        parts.append(f'<g class="row" style="animation-delay:{i*.045:.3f}s">')
        parts.append(f'<path d="M490 {y-3}H1128" stroke="{line}" stroke-dasharray="1 6"/>')
        label_width = len(label)*9.1+10
        value_width = len(value)*10.9+12
        parts.append(f'<rect x="488" y="{y-18}" width="{label_width}" height="25" fill="{surface}"/>')
        parts.append(f'<rect x="{1128-value_width}" y="{y-18}" width="{value_width+2}" height="25" fill="{surface}"/>')
        parts.append(t(490,y,label,15,muted))
        parts.append(t(1128,y,value,18,fg,'text-anchor="end" font-weight="600"'))
        parts.append('</g>')
    parts.append(f'<path d="M490 542H1128" stroke="{line}"/>')
    parts.append(f'<circle class="live" cx="493" cy="558" r="2.5" fill="{green}"/>')
    parts.append(t(502,562,'ALL SYSTEMS OPTIMAL',9,green))
    parts.append(t(1128,562,'UTC+5:30 · BUILD MODE',9,muted,'text-anchor="end"'))
    parts.append('</g></svg>')
    return ''.join(parts)
