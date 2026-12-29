"""Draws the animated TCP conversation in the README. Run: python3 scripts/handshake.py

The sequence and acknowledgement numbers are real: they count the bytes of each line,
including the \\r\\n that ends it, as in the Redis protocol.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent

THEMES = {
    "dark": dict(bg="#0a1018", edge="#1d2a38", fg="#e6f1fa", dim="#8197ab", ice="#7dd3fc", you="#9fb0c0", glow=".16"),
    "light": dict(bg="#f5fafd", edge="#cfdfea", fg="#0d1b27", dim="#55697b", ice="#0369a1", you="#506475", glow=".12"),
}

# (sender, text). None is a bare handshake segment.
TALK = [
    ("you", None, "SYN"),
    ("me", None, "SYN, ACK"),
    ("you", None, "ACK"),
    ("you", "who's this?", ""),
    ("me", "vikas pritam. backend, mostly go", ""),
    ("you", "built anything?", ""),
    ("me", "unbotch, drift, purrl, touchy bandit", ""),
    ("you", "what now?", ""),
    ("me", "a redis server. it only knows PING", ""),
    ("you", "PING", ""),
    ("me", "+PONG", ""),
]

SIZES = {
    "wide": dict(w=840, left=170, right=670, font=16, small=12, bare=32, data=42, top=118, big=30, numbers=True),
    "narrow": dict(w=400, left=22, right=378, font=14.5, small=11.5, bare=32, data=44, top=118, big=26, numbers=False),
}
SLOPE, STEP = 14, 0.75


def draw(theme, size):
    c, s = THEMES[theme], SIZES[size]
    left, right = s["left"], s["right"]
    span = right - left
    mid = (left + right) / 2
    seq = {"you": 0, "me": 0}
    rows, y, t = [], s["top"], 0.4

    for i, (who, text, flags) in enumerate(TALK):
        other = "me" if who == "you" else "you"
        length = len(text) + 2 if text else 0  # + 2 for the \r\n that ends each line
        num = f"seq={seq[who]}"
        if i:
            num += f" ack={seq[other]}"
        if length:
            num += f" len={length}"
        seq[who] += length + (1 if "SYN" in flags else 0)

        y += s["data"] if text else s["bare"]
        x1, x2 = (left, right) if who == "you" else (right, left)
        sign = 1 if who == "you" else -1
        colour = c["you"] if who == "you" else c["ice"]
        loop = i >= len(TALK) - 2
        end = 0.4 + len(TALK) * STEP
        label = escape(text or flags)
        size_ = s["font"] if text else s["small"]
        fill = (c["fg"] if who == "me" else c["you"]) if text else c["dim"]

        parts = [
            f'<line class="wire" pathLength="1" style="animation-delay:{t:.2f}s" x1="{x1}" y1="{y}" x2="{x2 - sign * 8}" y2="{y + SLOPE - .3}" stroke="{colour}"/>',
            f'<path class="late" style="animation-delay:{t + .5:.2f}s" d="M{x2} {y + SLOPE}l{-sign * 10} -5.3l{sign * .3} 10z" fill="{colour}"/>',
            f'<text class="late" style="animation-delay:{t + .15:.2f}s" x="{mid}" y="{y - 6 if text else y - 2}" text-anchor="middle" font-size="{size_}" fill="{fill}">{label}</text>',
        ]
        if s["numbers"]:
            nx, anchor = (left - 14, "end") if who == "you" else (right + 14, "start")
            # Two short lines: the margin is narrow and fonts differ between systems.
            a, _, b = num.partition(" ")
            parts.append(
                f'<text class="late" style="animation-delay:{t:.2f}s" text-anchor="{anchor}" font-size="{s["small"]}" fill="{c["dim"]}">'
                f'<tspan x="{nx}" y="{y - 2}">{a}</tspan><tspan x="{nx}" dy="14">{b}</tspan></text>'
            )
        way = "go" if who == "you" else "back"
        body = f'<rect x="-13" y="-8" width="26" height="16" rx="3" fill="{colour}"/><path d="M-7 -2.5h14M-7 2.5h8" stroke="{c["bg"]}" stroke-width="2"/>'
        parts.append(f'<g transform="translate({x1} {y})"><g class="{way}" style="animation-delay:{t:.2f}s">{body}</g></g>')
        if loop:
            offset = 0 if who == "you" else 1.1
            parts.append(f'<g transform="translate({x1} {y})"><g class="{way}-loop" style="animation-delay:{end + 1.2 + offset:.2f}s">{body}</g></g>')
        rows.append("".join(parts))
        t += STEP

    h = y + SLOPE + 58
    done = 0.4 + len(TALK) * STEP
    css = f"""
text{{font-family:ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace}}
.wire{{stroke-width:1.6;stroke-dasharray:1;stroke-dashoffset:1;animation:draw .55s ease-out forwards}}
.late{{opacity:0;animation:show .3s ease-out forwards}}
.go,.back,.go-loop,.back-loop{{opacity:0}}
.go{{animation:go .6s ease-in-out both}}
.back{{animation:back .6s ease-in-out both}}
.go-loop{{animation:go-loop 4s linear infinite}}
.back-loop{{animation:back-loop 4s linear infinite}}
.live{{animation:pulse 4s ease-in-out {done + 1.2:.2f}s infinite}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes show{{to{{opacity:1}}}}
@keyframes go{{0%{{opacity:0;transform:translate(0,0)}}10%,90%{{opacity:1}}100%{{opacity:0;transform:translate({span}px,{SLOPE}px)}}}}
@keyframes back{{0%{{opacity:0;transform:translate(0,0)}}10%,90%{{opacity:1}}100%{{opacity:0;transform:translate(-{span}px,{SLOPE}px)}}}}
@keyframes go-loop{{0%{{opacity:0;transform:translate(0,0)}}3%,22%{{opacity:1}}25%,100%{{opacity:0;transform:translate({span}px,{SLOPE}px)}}}}
@keyframes back-loop{{0%{{opacity:0;transform:translate(0,0)}}3%,22%{{opacity:1}}25%,100%{{opacity:0;transform:translate(-{span}px,{SLOPE}px)}}}}
@keyframes pulse{{50%{{opacity:.35}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.wire{{stroke-dashoffset:0}}.late{{opacity:1}}}}
"""
    title = "A visitor opens a TCP connection to coldpacket and asks who's there"
    you_a, me_a = ("middle", "middle") if s["numbers"] else ("start", "end")
    pad = 34 if s["numbers"] else left
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s['w']} {h}" width="{s['w']}" height="{h}" role="img" aria-labelledby="t"><title id="t">{title}</title><style>{css}</style>
<rect x=".5" y=".5" width="{s['w'] - 1}" height="{h - 1}" rx="12" fill="{c['bg']}" stroke="{c['edge']}"/>
<text x="{pad}" y="50" font-size="{s['big']}" font-weight="700" fill="{c['ice']}">coldpacket</text>
<text x="{pad}" y="73" font-size="{s['small'] + 1}" fill="{c['dim']}">packets, protocols, and poor decisions</text>
<g font-size="{s['small'] + 1}" font-weight="600"><text x="{left}" y="{s['top'] - 8}" text-anchor="{you_a}" fill="{c['you']}">you</text><text x="{right}" y="{s['top'] - 8}" text-anchor="{me_a}" fill="{c['ice']}">coldpacket:6379</text></g>
<path d="M{left} {s['top']}V{h - 44}" stroke="{c['you']}" stroke-opacity=".45" stroke-width="2"/><path d="M{right} {s['top']}V{h - 44}" stroke="{c['ice']}" stroke-opacity=".6" stroke-width="2"/>
{chr(10).join(rows)}
<g class="late" style="animation-delay:{done:.2f}s" font-size="{s['small']}"><circle class="live" cx="{mid - 74}" cy="{h - 24}" r="4" fill="{c['ice']}"/><text x="{mid - 62}" y="{h - 20}" fill="{c['dim']}">connection still open</text></g>
</svg>
"""
    (OUT / f"handshake-{size}-{theme}.svg").write_text(svg, encoding="utf-8")


for theme in THEMES:
    for size in SIZES:
        draw(theme, size)
