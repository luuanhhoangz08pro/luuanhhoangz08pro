"""Generate a self-contained typing SVG and a matching GIF preview.

Dependencies: Pillow and Pygments. Run from any directory:
    python scripts/generate_code_animation.py

The animation is a visual demonstration; it does not execute C++ or connect
to a network. Change examples/async_client.cpp to edit the displayed code.
"""

from __future__ import annotations

import html
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pygments import lex
from pygments.lexers import CppLexer
from pygments.token import Comment, Keyword, Literal, Name, Operator

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SOURCE = ROOT / "examples" / "async_client.cpp"
CODE = SOURCE.read_text(encoding="utf-8").split(
    "// BEGIN ANIMATED EXCERPT\n", 1
)[1].split("// END ANIMATED EXCERPT", 1)[0].rstrip("\n")
LINES = CODE.splitlines()

WIDTH, HEIGHT = 960, 700
CODE_X, FIRST_Y, LINE_HEIGHT = 88, 116, 22
FONT_SIZE, CELL = 18, 10.85
FRAME_MS = 80
BG = "#0D1117"
BAR = "#161B22"
EDGE = "#30394B"
TEXT = "#CDD6E4"
MUTED = "#7D8CA4"
PURPLE = "#C792EA"
CYAN = "#89DDFF"
BLUE = "#82AAFF"
GREEN = "#C3E88D"
ORANGE = "#F78C6C"
MONO = "'DejaVu Sans Mono',Consolas,'Liberation Mono',monospace"


def font_path(bold: bool = False) -> str:
    configured = os.environ.get("ANIMATION_MONO_FONT")
    if configured:
        return configured
    candidates = (
        ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
         "C:/Windows/Fonts/consolab.ttf"]
        if bold else
        ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
         "C:/Windows/Fonts/consola.ttf",
         "/System/Library/Fonts/Menlo.ttc"]
    )
    for candidate in candidates:
        if Path(candidate).is_file():
            return candidate
    if bold:
        return font_path(False)
    raise FileNotFoundError("Set ANIMATION_MONO_FONT to a monospace .ttf file.")


FONT = ImageFont.truetype(font_path(), FONT_SIZE)
SMALL = ImageFont.truetype(font_path(), 12)
TITLE = ImageFont.truetype(font_path(True), 14)


def token_color(token, value: str) -> str:
    if token in Comment:
        return MUTED
    if token in Literal.String:
        return GREEN
    if token in Literal.Number:
        return ORANGE
    if token in Keyword:
        return PURPLE
    if token in Operator:
        return CYAN
    if token in Name:
        if value in {"tcp", "io_context", "endpoint", "socket", "error_code",
                     "jthread", "vector", "thread"}:
            return CYAN
        if value in {"main", "async_connect", "make_work_guard", "make_address",
                     "close", "reset", "clamp", "hardware_concurrency",
                     "reserve", "emplace_back", "run", "message"}:
            return BLUE
    return TEXT


def highlight(line: str) -> list[tuple[str, str]]:
    result = []
    for token, value in lex(line, CppLexer(stripnl=False, ensurenl=False)):
        if value:
            result.append((value, token_color(token, value)))
    return result


TOKENS = [highlight(line) for line in LINES]
TIMING = []
clock = 0.8
for line in LINES:
    if line:
        duration = max(0.2, len(line) * 0.027)
        TIMING.append((clock, clock + duration))
        clock += duration + 0.14
    else:
        TIMING.append((clock, clock))
        clock += 0.22
TYPING_END = clock
PERIOD = math.ceil((TYPING_END + 4.5) * 2) / 2


def percent(seconds: float) -> str:
    return f"{seconds / PERIOD * 100:.5f}%"


def svg_text(x, y, value, color=TEXT, size=12, extra="") -> str:
    return (f'<text x="{x}" y="{y}" fill="{color}" '
            f'font-size="{size}" {extra}>{html.escape(value)}</text>')


def create_svg() -> str:
    styles = [
        f"text {{ font-family:{MONO}; }}",
        ".cursor { opacity:0; }",
        "@keyframes blink { 0%,49.9% {opacity:1} 50%,100% {opacity:0} }",
        ".blink { animation:blink 1s step-end infinite; }",
        "@keyframes progress { from {width:0px} to {width:912px} }",
        f".progress {{animation:progress {PERIOD}s linear infinite;}}",
    ]
    clips = []
    rows = []
    cursors = []
    last_nonempty = max(i for i, line in enumerate(LINES) if line)

    for i, (line, spans, (start, end)) in enumerate(zip(LINES, TOKENS, TIMING)):
        baseline = FIRST_Y + i * LINE_HEIGHT
        rows.append(svg_text(48, baseline, str(i + 1).zfill(2), "#56647C", 13,
                             'text-anchor="end"'))
        if not line:
            continue
        length = len(line)
        full_width = length * CELL
        s, e = percent(start), percent(end)
        visible_until = PERIOD - 0.08 if i == last_nonempty else end
        hide = percent(visible_until + 0.001)
        styles.extend([
            f"@keyframes type{i} {{0%,{s} {{width:0px}} "
            f"{e},100% {{width:{full_width:.3f}px}}}}",
            f".reveal{i} {{animation:type{i} {PERIOD}s steps({length},end) infinite;}}",
            f"@keyframes move{i} {{0%,{s} {{x:{CODE_X}px}} "
            f"{e},100% {{x:{CODE_X + full_width:.3f}px}}}}",
            f"@keyframes show{i} {{0%,{percent(start - 0.001)} {{opacity:0}} "
            f"{s},{percent(visible_until)} {{opacity:1}} {hide},100% {{opacity:0}}}}",
            f".cursor{i} {{animation:move{i} {PERIOD}s steps({length},end) infinite,"
            f"show{i} {PERIOD}s linear infinite;}}",
            f".active{i} {{opacity:0;animation:show{i} {PERIOD}s linear infinite;}}",
        ])
        clips.append(
            f'<clipPath id="line-{i}" clipPathUnits="userSpaceOnUse">'
            f'<rect class="reveal reveal{i}" x="{CODE_X}" y="{baseline-18}" '
            f'width="{full_width:.3f}" height="23" /></clipPath>'
        )
        rows.append(
            f'<rect class="motion-only active{i}" x="74" y="{baseline-18}" '
            f'width="860" height="22" rx="3" fill="#131D30" />'
        )
        text = [f'<g class="typed-row" clip-path="url(#line-{i})">',
                f'<text y="{baseline}" font-size="{FONT_SIZE}" xml:space="preserve">']
        column = 0
        for value, color in spans:
            text.append(
                f'<tspan x="{CODE_X + column * CELL:.3f}" fill="{color}" '
                f'textLength="{len(value) * CELL:.3f}" '
                f'lengthAdjust="spacingAndGlyphs">{html.escape(value)}</tspan>'
            )
            column += len(value)
        text.extend(["</text>", "</g>"])
        rows.extend(text)
        cursors.append(
            f'<g class="motion-only blink"><rect class="cursor cursor{i}" '
            f'x="{CODE_X + full_width:.3f}" y="{baseline-17}" width="2.5" '
            f'height="20" rx="1" fill="#22D3EE" /></g>'
        )

    styles.append(
        "@media (prefers-reduced-motion:reduce) {"
        ".reveal,.progress {animation:none!important;}"
        ".typed-row {clip-path:none!important;}"
        ".motion-only {display:none!important;} }"
    )

    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="700" '
        'viewBox="0 0 960 700" role="img" aria-labelledby="title description">',
        '<title id="title">Async TCP and bounded worker pool — C++ typing animation</title>',
        '<desc id="description">An animated C++20 Boost.Asio code demonstration. '
        'Text is typed line by line, pauses, and repeats. The image does not '
        'execute code or establish network connections.</desc>',
        '<defs>',
        '<linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0%" stop-color="#7C3AED" />'
        '<stop offset="55%" stop-color="#C026D3" />'
        '<stop offset="100%" stop-color="#22D3EE" /></linearGradient>',
        '<clipPath id="window"><rect x="0.5" y="0.5" width="959" '
        'height="699" rx="16" /></clipPath>',
        *clips,
        '</defs>',
        '<style>', *styles, '</style>',
        f'<rect x="0.5" y="0.5" width="959" height="699" rx="16" '
        f'fill="{BG}" stroke="{EDGE}" />',
        '<g clip-path="url(#window)">',
        f'<rect x="1" y="1" width="958" height="52" fill="{BAR}" />',
        '<rect x="0" y="0" width="960" height="3" fill="url(#accent)" />',
        '<circle cx="26" cy="28" r="6" fill="#FF5F57" />',
        '<circle cx="47" cy="28" r="6" fill="#FEBC2E" />',
        '<circle cx="68" cy="28" r="6" fill="#28C840" />',
        svg_text(104, 33, "async_client.cpp", TEXT, 14),
        svg_text(930, 33, "LƯU ANH HOÀNG", MUTED, 12, 'text-anchor="end"'),
        '<path d="M1 53H959" stroke="#273044" />',
        svg_text(26, 79, "NETWORK / CONCURRENCY", CYAN, 11),
        svg_text(930, 79, "C++20  /  BOOST.ASIO", MUTED, 11, 'text-anchor="end"'),
        '<path d="M66 97V621" stroke="#202A3A" />',
        *rows, *cursors,
        '<path d="M24 639H936" stroke="#273044" />',
        '<rect x="25" y="653" width="91" height="20" rx="5" fill="#30204B" />',
        svg_text(70.5, 667, "CODE DEMO", "#D8B4FE", 10, 'text-anchor="middle"'),
        svg_text(132, 667, "ASYNC TCP  /  1–4 WORKERS  /  CLEAN SHUTDOWN", MUTED, 11),
        svg_text(930, 667, f"LOOP  {PERIOD:g}s", "#7DD3FC", 11, 'text-anchor="end"'),
        '<rect x="24" y="684" width="912" height="3" rx="1.5" fill="#202A3A" />',
        '<rect class="progress" x="24" y="684" width="912" height="3" '
        'rx="1.5" fill="url(#accent)" />',
        '</g>', '</svg>', '',
    ])


def text_at(draw, xy, value, font, fill, anchor="ls"):
    draw.text(xy, value, font=font, fill=fill, anchor=anchor)


def base_image() -> Image.Image:
    im = Image.new("RGB", (WIDTH, HEIGHT), BG)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, WIDTH-1, HEIGHT-1), radius=16, fill=BG, outline=EDGE)
    d.rounded_rectangle((1, 1, WIDTH-2, 53), radius=15, fill=BAR)
    d.rectangle((1, 26, WIDTH-2, 52), fill=BAR)
    for i in range(WIDTH):
        t = i / (WIDTH - 1)
        stops = ((124,58,237),(192,38,211),(34,211,238))
        a,b,k = (stops[0],stops[1],t/.55) if t<.55 else (stops[1],stops[2],(t-.55)/.45)
        color=tuple(round(x+(y-x)*k) for x,y in zip(a,b))
        d.line((i,1,i,2), fill=color)
    for x,color in [(26,"#FF5F57"),(47,"#FEBC2E"),(68,"#28C840")]:
        d.ellipse((x-6,22,x+6,34), fill=color)
    text_at(d,(104,33),"async_client.cpp",TITLE,TEXT)
    text_at(d,(930,33),"LƯU ANH HOÀNG",SMALL,MUTED,"rs")
    d.line((1,53,959,53),fill="#273044")
    text_at(d,(26,79),"NETWORK / CONCURRENCY",SMALL,CYAN)
    text_at(d,(930,79),"C++20  /  BOOST.ASIO",SMALL,MUTED,"rs")
    d.line((66,97,66,621),fill="#202A3A")
    for i in range(len(LINES)):
        text_at(d,(48,FIRST_Y+i*LINE_HEIGHT),str(i+1).zfill(2),SMALL,"#56647C","rs")
    d.line((24,639,936,639),fill="#273044")
    d.rounded_rectangle((25,653,116,673),radius=5,fill="#30204B")
    text_at(d,(70.5,667),"CODE DEMO",SMALL,"#D8B4FE","ms")
    text_at(d,(132,667),"ASYNC TCP  /  1–4 WORKERS  /  CLEAN SHUTDOWN",SMALL,MUTED)
    text_at(d,(930,667),f"LOOP  {PERIOD:g}s",SMALL,"#7DD3FC","rs")
    d.rounded_rectangle((24,684,936,687),radius=1,fill="#202A3A")
    return im


BASE = base_image()


def frame_at(t: float, full: bool = False) -> Image.Image:
    im=BASE.copy()
    d=ImageDraw.Draw(im)
    last_nonempty=max(i for i,line in enumerate(LINES) if line)
    for i,(line,spans,(start,end)) in enumerate(zip(LINES,TOKENS,TIMING)):
        if not line:
            continue
        if full or t>=end:
            count=len(line)
        elif t<start:
            count=0
        else:
            count=min(len(line),int((t-start)/(end-start)*len(line)))
        active=(start<=t<end) or (i==last_nonempty and end<=t<PERIOD-.08)
        y=FIRST_Y+i*LINE_HEIGHT
        if active and not full:
            d.rounded_rectangle((74,y-18,934,y+4),radius=3,fill="#131D30")
        position=0
        for value,color in spans:
            for ch in value:
                if position<count:
                    text_at(d,(CODE_X+position*CELL,y),ch,FONT,color)
                position+=1
        if active and not full and (t%1)<.5:
            x=CODE_X+count*CELL
            d.rounded_rectangle((round(x),y-17,round(x)+2,y+3),radius=1,fill="#22D3EE")
    width=912 if full else int(912*t/PERIOD)
    if width:
        d.rectangle((24,684,24+width,686),fill="#A78BFA")
    return im


def main():
    ASSETS.mkdir(parents=True,exist_ok=True)
    (ASSETS/"code-terminal.svg").write_text(create_svg(),encoding="utf-8")
    poster=frame_at(PERIOD-.5,full=True)
    poster.save(ASSETS/"code-terminal.png",optimize=True)
    palette=poster.quantize(colors=128)
    frames=[]
    count=math.ceil(PERIOD*1000/FRAME_MS)
    for index in range(count):
        frame=frame_at(index*FRAME_MS/1000)
        frames.append(frame.quantize(palette=palette,dither=Image.Dither.NONE))
    durations=[FRAME_MS]*count
    durations[-1]=round(PERIOD*1000)-(count-1)*FRAME_MS
    frames[0].save(ASSETS/"code-terminal.gif",save_all=True,
                   append_images=frames[1:],duration=durations,loop=0,
                   optimize=True,disposal=1)
    print(f"Generated SVG, GIF and PNG: {len(LINES)} lines, {PERIOD:g}s loop.")
    for path in sorted(ASSETS.glob("code-terminal.*")):
        print(path.name,path.stat().st_size,"bytes")


if __name__ == "__main__":
    main()
