import sys
src, dst = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()


def sub(old, new):
    global html
    n = html.count(old)
    assert n == 1, f"不唯一（{n}）：{old[:60]}"
    html = html.replace(old, new)


def attr_on(open_tag, attr):
    """open_tag 唯一出現時，在 <tag 後面插入屬性"""
    sub(open_tag, open_tag.replace("<div", f"<div {attr}", 1).replace("<p ", f"<p {attr} ", 1).replace("<h1 ", f"<h1 {attr} ", 1).replace("<h2>", f"<h2 {attr}>", 1).replace("<p>", f"<p {attr}>", 1) if False else _ins(open_tag, attr))


def _ins(tag, attr):
    # 在第一個空白或 > 之前插入
    i = 1
    while tag[i] not in " >":
        i += 1
    return tag[:i] + f" {attr}" + tag[i:]


def attr_before(marker, open_prefix, attr):
    """找唯一的 marker，往前找最近的 open_prefix，在那個標籤上加屬性"""
    global html
    assert html.count(marker) == 1, f"marker 不唯一：{marker}"
    idx = html.index(marker)
    j = html.rfind(open_prefix, 0, idx)
    assert j != -1, f"找不到 {open_prefix} 在 {marker} 前"
    i = j + 1
    while html[i] not in " >":
        i += 1
    html = html[:i] + f" {attr}" + html[i:]


S = lambda s: f'data-seg="{s}"'
C = lambda c: f'data-cue="{c}"'

# ── 開場
attr_on('<h1 class="hero-h">', S("hero"))
attr_on('<p class="hero-sub">', S("hero"))
attr_on('<div class="hero-art">', S("hero"))

# ── 兩道關卡流程
attr_on('<p class="bridge-text">', S("bridge"))
attr_before('<div class="fi-cap">您的</div>', '<div class="flow">', S("bridge"))
attr_before('<div class="fi-cap">您的</div>', '<div class="flow-item', C("asset"))
attr_before('<div class="fi-cap">第一關</div>', '<div class="flow-item', C("g1"))
attr_before('<div class="fi-cap">第二關</div>', '<div class="flow-item', C("g2"))
attr_before('<div class="fi-cap">最後才到</div>', '<div class="flow-item', C("family"))

# ── 第一關
attr_before('<span class="gate-step">第 一 關</span>', '<div class="gate-head"', S("gate1"))
attr_before('<span class="block-tag">狀況一', '<div class="block"', S("s1"))
attr_on('<div class="assets" id="assetRow">', C("assets"))
attr_on('<div class="freeze-stamp" id="freezeStamp">', C("freeze"))
attr_before('<span>房貸</span>', '<div class="bill"', C("bill1"))
attr_before('<span>員工薪水</span>', '<div class="bill"', C("bill2"))
attr_before('<span>廠商貨款</span>', '<div class="bill"', C("bill3"))

attr_before('<span class="block-tag">狀況二', '<div class="block"', S("s2"))
attr_on('<p class="one-line">', C("rule"))
attr_before('<span class="vc-cap">房子的市場行情', '<div class="vc-item"', C("market"))
attr_before('<span class="vc-cap">拿去折抵時只被認列', '<div class="vc-item', C("cut"))
attr_on('<div class="bar-note big">', C("note"))

# ── 第二關
attr_before('<span class="gate-step">第 二 關</span>', '<div class="gate-head"', S("gate2"))
attr_on('<p class="gate-lead">沒安排', S("gate2"))
attr_before('<span class="block-tag">狀況三', '<div class="block"', S("s3"))
attr_on('<div class="house-split">', C("house"))
attr_before('過半數</em>同意', '<p class="big-line"', C("vote"))
attr_on('<div class="locks">', C("locks"))
attr_before('只要有人有不同想法', '<div class="friction"', C("f1"))
attr_before('最怕還有媳婦', '<div class="friction"', C("f2"))
attr_before('下一代的負擔</em></p>', '<p class="big-line"', C("end"))

attr_before('<span class="block-tag">狀況四', '<div class="block"', S("s4"))
attr_before('<span>實際賣價</span>', '<div>', C("sale"))
attr_before('<span>取得成本</span>', '<div>', C("cost"))
attr_on('<div class="tb-why">', C("cost"))
attr_on('<div class="tb-gain">', C("gain"))
attr_before('最高 <em>45%</em>', '<p class="big-line"', C("rate"))

attr_before('<span class="block-tag">狀況五', '<div class="block"', S("s5"))
attr_before('官司才開始</em>', '<p class="big-line"', C("head"))
attr_before('<h4>爭遺囑真假', '<div class="suit">', C("s1"))
attr_before('<h4>請求特留分', '<div class="suit">', C("s2"))
attr_before('照您的意思走</p>', '<p class="big-line"', C("end"))

# ── 樞紐、解法
attr_on('<p class="pivot-text">', S("pivot"))
attr_before('<span class="gate-step">解 法</span>', '<div class="gate-head"', S("bypass"))
attr_on('<p class="gate-lead">要同時解開', S("bypass"))
attr_on('<div class="bypass">', S("bypass"))
attr_on('<div class="bypass-row blocked">', C("r1"))
attr_on('<div class="bypass-row direct">', C("r2"))

attr_on('<div class="solve-card">', S("solve"))
attr_before('走契約，不走繼承', '<p class="big-line', C("big"))
attr_before('不用等遺產分割</div>', '<div class="check"', C("c1"))
attr_before('不用全員同意</div>', '<div class="check"', C("c2"))
attr_before('直接給指定的人</div>', '<div class="check"', C("c3"))

attr_on('<div class="lawnote">', S("law"))
attr_on('<p class="law-key">', C("key"))
attr_on('<div class="law-col yes">', C("yes"))
attr_on('<div class="law-col no">', C("no"))

attr_on('<div class="uses">', S("uses"))
attr_before('<h4>撐住生活', '<div class="use">', C("u1"))
attr_before('<h4>拿去繳稅', '<div class="use">', C("u2"))
attr_before('<h4>解開共同持有', '<div class="use">', C("u3"))
attr_on('<div class="caveat">', S("caveat"))

# ── 時間槓桿
attr_before('<span class="gate-step">時 間</span>', '<div class="gate-head"', S("lever"))
attr_on('<p class="gate-lead">假設您希望', S("lever"))
attr_on('<div class="lever-bars" id="leverBars">', S("lever"))
attr_on('<div class="lever-row goal">', C("goal"))
attr_on('<div class="lever-row cost">', C("cost"))
attr_before('槓桿越大</em></p>', '<p class="big-line"', S("lever") + " " + C("end"))

# ── 先用再傳
attr_before('<span class="gate-step">換 個 地 方 放</span>', '<div class="gate-head"', S("reuse"))
attr_before('<div class="fi-cap">原本</div>', '<div class="flow">', S("reuse"))
attr_before('<div class="fi-cap">原本</div>', '<div class="flow-item', C("f1"))
attr_before('<div class="fi-cap">換個地方放</div>', '<div class="flow-item', C("f2"))
attr_before('<div class="fi-cap">您先</div>', '<div class="flow-item', C("f3"))
attr_before('<div class="fi-cap">花剩的</div>', '<div class="flow-item', C("f4"))
attr_on('<div class="reuse-cards">', S("reuse"))
attr_before('<b>一倍 → 數倍</b>', '<div class="reuse-card"', C("f2"))
attr_before('<b>原定金額', '<div class="reuse-card"', C("card"))

# ── 結尾
sub('<h2>您的資產怎麼安排', f'<h2 {S("closing")}>您的資產怎麼安排')
sub('<p>如果今天資產全部', f'<p {S("closing")}>如果今天資產全部')

# ── CSS
CSS = """
/* ══ 小C 語音 ══ */
[data-seg]{cursor:pointer;outline:2px solid transparent;outline-offset:10px;border-radius:14px;transition:outline-color .3s ease}
@media(hover:hover){[data-seg]:hover{outline-color:rgba(198,168,109,.45)}}
[data-seg].speaking{outline-color:var(--brass-light)}
[data-cue].cue-pending{opacity:.25!important}
.freeze-stamp.cue-pending:not(.in){opacity:0!important}
[data-cue].cue-now{box-shadow:0 0 0 3px rgba(198,168,109,.8);border-radius:12px}
.taxbars.v-sale .tb-sale{width:100%}
.taxbars.v-cost .tb-cost{width:28%;transition-delay:0s}
.taxbars.v-gain .tb-gain{opacity:1;transition-delay:0s}
.voice-bar{position:fixed;left:0;bottom:0;height:4px;width:0;z-index:998;
  background:linear-gradient(90deg,var(--brass),var(--brass-light));opacity:0;transition:opacity .3s ease}
.voice-bar.on{opacity:1}
"""
sub("@media(prefers-reduced-motion:reduce)", CSS + "\n@media(prefers-reduced-motion:reduce)")
sub('<div class="progress" id="progress"></div>',
    '<div class="progress" id="progress"></div>\n<div class="voice-bar" id="voiceBar"></div>')

# ── JS
sub("<script>\n/* 進度條 */", '<script src="voice/cues.js"></script>\n<script>\n/* 進度條 */')
PLAYER = r"""
/* ══ 小C 語音：點段落播放，講到哪、亮到哪 ══ */
const VOICE = window.VOICE || {};
const voiceBar = document.getElementById('voiceBar');
const audio = new Audio();
audio.preload = 'auto';
let curSeg = null, raf = 0, fired = 0;

const segEls = id => [...document.querySelectorAll(`[data-seg="${id}"]`)];
// 只拿屬於這一段的標記元素（巢狀段落各管各的）
const segCues = id => [...document.querySelectorAll('[data-cue]')]
  .filter(el => el.closest('[data-seg]')?.dataset.seg === id);
const leverFills = () => [...document.querySelectorAll('#leverBars .lever-fill')];

// 各段專屬動畫：reset 讓畫面回到起點，其他鍵名對應講稿裡的 [[標記]]
const fx = {
  s1: {
    reset() { assetRow.classList.remove('frozen'); freezeStamp.classList.remove('in'); },
    freeze() { assetRow.classList.add('frozen'); setTimeout(() => freezeStamp.classList.add('in'), 350); },
  },
  s2: {
    reset() { valueCut.classList.remove('cut'); },
    cut() { valueCut.classList.add('cut'); },
  },
  s4: {
    reset() { taxBars.classList.remove('go', 'v-sale', 'v-cost', 'v-gain'); },
    sale() { taxBars.classList.add('v-sale'); },
    cost() { taxBars.classList.add('v-cost'); },
    gain() { taxBars.classList.add('v-gain'); },
  },
  lever: {
    reset() { leverFills().forEach(f => { f.style.width = '0'; }); },
    goal() { leverFills()[0].style.width = '100%'; },
    cost() { leverFills()[1].style.width = '50%'; },
  },
};

function stopVoice() {
  if (!curSeg) return;
  const id = curSeg, v = VOICE[id];
  curSeg = null;
  audio.pause();
  cancelAnimationFrame(raf);
  segEls(id).forEach(el => el.classList.remove('speaking'));
  segCues(id).forEach(el => el.classList.remove('cue-pending', 'cue-now'));
  // 中途停下時，把還沒跑到的動畫補完，畫面停在完整狀態
  if (v && fx[id]) v.cues.slice(fired).forEach(c => fx[id][c.cue]?.());
  voiceBar.classList.remove('on');
  voiceBar.style.width = '0';
}

function playVoice(id) {
  const v = VOICE[id];
  if (!v) return;
  const same = curSeg === id;
  stopVoice();
  if (same) return;            // 同一段再按一次 = 停止

  curSeg = id;
  fired = 0;
  fx[id]?.reset?.();
  segEls(id).forEach(el => el.classList.add('speaking'));
  const cueEls = segCues(id);
  const names = new Set(v.cues.map(c => c.cue));
  cueEls.forEach(el => { if (names.has(el.dataset.cue)) el.classList.add('cue-pending'); });

  audio.src = v.src;
  audio.currentTime = 0;
  audio.play().catch(stopVoice);
  voiceBar.classList.add('on');

  const tick = () => {
    if (curSeg !== id) return;
    const t = audio.currentTime;
    while (fired < v.cues.length && t >= v.cues[fired].t) {
      const c = v.cues[fired++];
      cueEls.forEach(el => el.classList.remove('cue-now'));
      cueEls.filter(el => el.dataset.cue === c.cue)
        .forEach(el => { el.classList.remove('cue-pending'); el.classList.add('cue-now'); });
      fx[id]?.[c.cue]?.();
    }
    voiceBar.style.width = (t / (audio.duration || v.dur) * 100) + '%';
    raf = requestAnimationFrame(tick);
  };
  raf = requestAnimationFrame(tick);
}

audio.addEventListener('ended', stopVoice);
document.addEventListener('click', e => {
  if (e.target.closest('summary, a, button, .modal-overlay')) return;
  const seg = e.target.closest('[data-seg]');
  if (seg) playVoice(seg.dataset.seg);
});
document.addEventListener('keydown', e => { if (e.key === 'Escape') stopVoice(); });

/* CTA */"""
sub("\n/* CTA */", PLAYER)

open(dst, "w", encoding="utf-8").write(html)
print("ok")
