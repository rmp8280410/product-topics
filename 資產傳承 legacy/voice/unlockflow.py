#!/usr/bin/env python3
"""
把 v7「為什麼這筆錢不會被卡住」那張卡的上半部，換成「保單繞過資產凍結」流程動畫。
流程：資產箱被鎖 → 保單（指定受益人）直接申請 → 繼承人拿到現金 → 現金繞回去繳稅 → 箱子解鎖。
只需要跑一次：python3 voice/unlockflow.py
"""
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "v7.html"
html = PAGE.read_text(encoding="utf-8")


def sub(old, new):
    global html
    assert html.count(old) == 1, f"不唯一：{old[:60]}"
    html = html.replace(old, new)


DOC = '<rect width="38" height="48" rx="4" fill="#292521"/><path d="M9 14 h20 M9 22 h20 M9 30 h20 M9 38 h12" stroke="#FAF7F0" stroke-width="2.4" stroke-linecap="round"/>'


def lock(x, y):
    # 外層 g 負責位置，內層 g 給 CSS 做搖晃與淡出（兩者分開，CSS transform 才不會蓋掉位置）
    return (f'<g transform="translate({x},{y})"><g class="uf-lockg">'
            '<path class="uf-shackle" d="M-10 -2 v-8 a10 10 0 0 1 20 0 v8" fill="none" stroke="#85682F" stroke-width="5" stroke-linecap="round"/>'
            '<rect x="-17" y="-3" width="34" height="28" rx="5" fill="#85682F"/>'
            '<circle cx="0" cy="9" r="3.6" fill="#FAF7F0"/></g></g>')


DESK = f'''<svg class="uf-svg uf-desk" viewBox="0 0 820 430" aria-hidden="true">
<text x="20" y="24" class="uf-small">人離開時</text>
<rect class="uf-box" x="20" y="40" width="210" height="172" rx="14"/>
<text x="125" y="96" class="uf-asset">現金存款</text>
<text x="125" y="136" class="uf-asset">有價證券</text>
<text x="125" y="176" class="uf-asset">土地房產</text>
{lock(125, 212)}
<text x="125" y="266" class="uf-cap uf-cap-locked">繳完稅才拿得出來</text>
<text x="125" y="266" class="uf-cap uf-cap-open">稅繳完，資產解鎖</text>

<g class="uf-policy"><g transform="translate(30,326)">{DOC}</g>
<text x="84" y="346" class="uf-name">保單</text>
<text x="84" y="371" class="uf-small">指定受益人</text>
<text x="84" y="396" class="uf-good">不必等完稅，直接申請</text></g>

<path class="uf-line uf-pay" pathLength="1" d="M290 352 H634"/>
<polygon class="uf-head uf-pay-head" points="644,352 628,343 628,361"/>
<g class="uf-heir"><text x="730" y="350" class="uf-name" text-anchor="middle">繼承人</text>
<text x="730" y="377" class="uf-good" text-anchor="middle">一大筆現金</text></g>

<path class="uf-line uf-back" pathLength="1" d="M730 318 C700 150 560 110 262 112"/>
<polygon class="uf-head uf-back-head" points="246,112 262,103 262,121"/>
<g class="uf-label"><text x="800" y="92" class="uf-tag" text-anchor="end">支應生活開銷</text>
<text x="800" y="122" class="uf-tag" text-anchor="end">繳房貸</text>
<text x="800" y="152" class="uf-tag" text-anchor="end">繳稅</text></g>
</svg>'''

MOB = f'''<svg class="uf-svg uf-mob" viewBox="0 0 360 520" aria-hidden="true">
<text x="20" y="22" class="uf-small">人離開時</text>
<rect class="uf-box" x="20" y="34" width="180" height="150" rx="12"/>
<text x="110" y="80" class="uf-asset">現金存款</text>
<text x="110" y="115" class="uf-asset">有價證券</text>
<text x="110" y="150" class="uf-asset">土地房產</text>
{lock(110, 184)}
<text x="110" y="234" class="uf-cap uf-cap-locked">繳完稅才拿得出來</text>
<text x="110" y="234" class="uf-cap uf-cap-open">稅繳完，資產解鎖</text>

<g class="uf-policy"><g transform="translate(20,296) scale(.8)">{DOC}</g>
<text x="58" y="312" class="uf-name">保單</text>
<text x="58" y="334" class="uf-small">指定受益人</text>
<text x="58" y="356" class="uf-good">不必等完稅，直接申請</text></g>

<path class="uf-line uf-pay" pathLength="1" d="M60 380 C60 448 120 466 226 466"/>
<polygon class="uf-head uf-pay-head" points="238,466 222,457 222,475"/>
<g class="uf-heir"><text x="292" y="462" class="uf-name" text-anchor="middle">繼承人</text>
<text x="292" y="488" class="uf-good" text-anchor="middle">一大筆現金</text></g>

<path class="uf-line uf-back" pathLength="1" d="M300 436 C330 300 300 170 220 116"/>
<polygon class="uf-head uf-back-head" points="206,108 223,110 214,124"/>
<g class="uf-label"><text x="345" y="60" class="uf-tag" text-anchor="end">支應生活開銷</text>
<text x="345" y="86" class="uf-tag" text-anchor="end">繳房貸</text>
<text x="345" y="112" class="uf-tag" text-anchor="end">繳稅</text></g>
</svg>'''

# ── 換掉卡片上半部（標題、大字、三個打勾格）
start = html.index('<div data-seg="solve" class="solve-card">')
end = html.index('<div class="lawnote">', start)
html = (html[:start]
        + '<div data-seg="solve" class="solve-card">\n<h3>保單，是繞過資產凍結的那條路</h3>\n'
        + '<div class="unlockflow" id="unlockFlow">\n' + DESK + '\n' + MOB + '\n</div>\n\n'
        + html[end:])

# ── 樣式
CSS = """
/* ══ 保單繞過資產凍結：流程動畫 ══ */
.solve-card h3{text-wrap:balance}
.unlockflow{margin:8px 0 4px}
.uf-svg{width:100%;height:auto;overflow:visible}
.uf-mob{display:none}
@media(max-width:600px){.uf-desk{display:none}.uf-mob{display:block}}
.uf-svg text{font-family:"Noto Sans TC",sans-serif}
.uf-small{font-size:15px;fill:var(--muted);font-weight:500}
.uf-asset{font-size:23px;font-weight:700;fill:var(--ink);text-anchor:middle}
.uf-mob .uf-asset{font-size:20px}
.uf-name{font-size:22px;font-weight:900;fill:var(--ink)}
.uf-mob .uf-name{font-size:19px}
.uf-good{font-size:15px;font-weight:700;fill:var(--jade)}
.uf-mob .uf-good{font-size:13px}
.uf-tag{font-size:19px;font-weight:700;fill:var(--ink)}
.uf-mob .uf-tag{font-size:16px}
.uf-cap{font-size:17px;font-weight:700;text-anchor:middle;transition:opacity .5s ease}
.uf-mob .uf-cap{font-size:15px}
.uf-cap-locked{fill:var(--seal)}
.uf-cap-open{fill:var(--jade);opacity:0}
.uf-box{fill:var(--card);stroke:var(--seal);stroke-width:2.6;transition:stroke .6s ease,fill .6s ease}
.uf-shackle{transform-box:fill-box;transform-origin:100% 100%;transition:transform .5s ease}
.uf-lockg{transform-box:fill-box;transform-origin:50% 50%;transition:opacity .5s ease .45s}
.uf-line{opacity:0;fill:none;stroke:var(--jade);stroke-width:4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.1s cubic-bezier(.45,0,.2,1)}
.uf-head{fill:var(--jade);opacity:0;transition:opacity .25s ease}
.uf-policy,.uf-heir,.uf-label{opacity:0;transition:opacity .6s ease}
.unlockflow.st-policy .uf-policy{opacity:1}
.unlockflow.st-pay .uf-pay{stroke-dashoffset:0;opacity:1}
.unlockflow.st-pay .uf-pay-head{opacity:1;transition-delay:1s}
.unlockflow.st-pay .uf-heir{opacity:1;transition-delay:.9s}
.unlockflow.st-back .uf-back{stroke-dashoffset:0;opacity:1;transition-duration:1.4s}
.unlockflow.st-back .uf-back-head{opacity:1;transition-delay:1.3s}
.unlockflow.st-back .uf-label{opacity:1;transition-delay:.4s}
.unlockflow.st-unlock .uf-shackle{transform:translateY(-8px) rotate(28deg)}
.unlockflow.st-unlock .uf-lockg{opacity:0}
.unlockflow.st-unlock .uf-box{stroke:var(--jade);fill:var(--jade-bg)}
.unlockflow.st-unlock .uf-cap-locked{opacity:0}
.unlockflow.st-unlock .uf-cap-open{opacity:1;transition-delay:.4s}
.unlockflow.hi-lock .uf-lockg{animation:ufShake .55s ease 2}
.unlockflow.hi-box .uf-box{animation:ufGlow 1.2s ease}
@keyframes ufShake{0%,100%{transform:rotate(0)}25%{transform:rotate(-9deg)}75%{transform:rotate(9deg)}}
@keyframes ufGlow{0%,100%{stroke-width:2.6}50%{stroke-width:6}}
"""
sub("\n@media(prefers-reduced-motion:reduce)", CSS + "\n@media(prefers-reduced-motion:reduce)")

# ── 動畫控制：語音對時，以及沒按語音時捲到就自動跑一次
JS = r"""
/* 保單繞過資產凍結：流程動畫 */
const unlockFlow = document.getElementById('unlockFlow');
let ufTimers = [];
const ufStates = ['st-policy', 'st-pay', 'st-back', 'st-unlock'];
function ufReset() {
  ufTimers.forEach(clearTimeout); ufTimers = [];
  unlockFlow.classList.remove(...ufStates, 'hi-lock', 'hi-box');
}
function ufPulse(cls) {
  unlockFlow.classList.remove(cls); void unlockFlow.getBoundingClientRect();
  unlockFlow.classList.add(cls);
  setTimeout(() => unlockFlow.classList.remove(cls), 1300);
}
if (unlockFlow) {
  const obs = new IntersectionObserver(es => {
    es.forEach(e => {
      if (!e.isIntersecting) return;
      obs.disconnect();
      if (typeof curSeg !== 'undefined' && curSeg === 'solve') return;
      [[600, 'st-policy'], [1700, 'st-pay'], [3300, 'st-back'], [5000, 'st-unlock']]
        .forEach(([ms, cls]) => ufTimers.push(setTimeout(() => unlockFlow.classList.add(cls), ms)));
    });
  }, { threshold: 0.4 });
  obs.observe(unlockFlow);
}

/* 長條圖填充 */"""
sub("\n/* 長條圖填充 */", JS)

sub("""  lever: {
    reset()""", """  solve: {
    reset() { ufReset(); },
    box() { ufPulse('hi-box'); },
    lock() { ufPulse('hi-lock'); },
    policy() { unlockFlow.classList.add('st-policy'); },
    pay() { unlockFlow.classList.add('st-pay'); },
    back() { unlockFlow.classList.add('st-back'); },
    unlock() { unlockFlow.classList.add('st-unlock'); },
  },
  lever: {
    reset()""")

PAGE.write_text(html, encoding="utf-8")
print("ok")
