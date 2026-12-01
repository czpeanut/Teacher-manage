# -*- coding: utf-8 -*-
"""108 課綱國中數學（七上～九下）全章節核心觀念板書庫（28 頁）"""

JH_CURRICULUM = [
    # ==================== 七上 (G7-1) ====================
    {
        "stage": "國中", "grade": "七上", "unit_code": "JH-7A-1", "unit_title": "七上1 整數的運算",
        "sort_order": 1, "badge_text": "觀念 1", "page_ref": "七上 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 正負數、數線與絕對值</h1>
          <div class="board-sub">
            <div><span class="cy">三要素</span>：原點、正向（箭頭）、單位長</div>
            <div><span class="cy">相反數</span>：a 與 −a（和為 <span class="red-mark-box">0</span>）</div>
            <div><span class="cy">絕對值</span>：|a| ＝ a 到原點的距離（<span class="red-underline">必 ≥ 0</span>）</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 95" xmlns="http://www.w3.org/2000/svg">
            <line x1="20" y1="48" x2="295" y2="48" stroke="#111827" stroke-width="2.5"/>
            <polygon points="295,43 305,48 295,53" fill="#111827"/>
            <line x1="160" y1="40" x2="160" y2="56" stroke="#111827" stroke-width="2.5"/>
            <circle cx="80" cy="48" r="4.5" fill="#DC2626"/>
            <circle cx="240" cy="48" r="4.5" fill="#DC2626"/>
            <text x="160" y="72" text-anchor="middle" font-size="12" font-weight="800">0</text>
            <text x="80" y="72" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">−3</text>
            <text x="240" y="72" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">+3</text>
            <path d="M 80 34 Q 120 14 160 34" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="4,2"/>
            <text x="120" y="18" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">|−3| = 3</text>
          </svg>""",
        "footer_note_html": "* 速解：|a − b| 就是數線上「a 與 b 兩點的距離」",
        "guide_html": "用溫度計與海拔高度建立負數直覺，再強調絕對值代表「距離」，所以永遠不會是負數。",
        "points_list": ["提醒：0 的相反數還是 0；|x| = 5 時，x 有 ±5 兩個解。", "比較負數大小：越往左越小（−5 < −3）。"],
        "pacing_tip": "基礎班多練數線上兩點中點座標公式 (a+b)/2。",
    },
    {
        "stage": "國中", "grade": "七上", "unit_code": "JH-7A-1", "unit_title": "七上1 整數的運算",
        "sort_order": 2, "badge_text": "觀念 2", "page_ref": "七上 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 整數四則與去括號法則</h1>
          <div class="board-sub">
            <div><span class="cy">加減同號</span>：同號相加取同號；異號相減取大號</div>
            <div><span class="cy">乘除符號</span>：負負得<span class="red-mark-box">正</span>、奇數個負號為<span class="red-mark-box">負</span></div>
            <div><span class="cy">去括號</span>：括號前是「−」，裡面<span class="red-underline">全部變號</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例 1：−15 − (−8) = −15 <span class="cy">+ 8</span> = <span class="red-mark-box">−7</span></div>
            <div>例 2：(−2) × (−3) × (−5) = <span class="red-mark-box">−30</span></div>
            <div>例 3：12 − (5 − 8) = 12 − 5 <span class="cy">+ 8</span> = <span class="red-mark-box">15</span></div>
          </div>""",
        "footer_note_html": "* 速解：先定「正負號」，再算「數字大小」，最後檢查括號前負號",
        "guide_html": "學生最常在「連減負數」與「負號分配進括號」出錯，口訣化能大幅降低粗心。",
        "points_list": ["分辨 (−3)² = 9 與 −3² = −9 的括號差異。"],
        "pacing_tip": "可現場出 3 題快速搶答確認符號觀念。",
    },
    {
        "stage": "國中", "grade": "七上", "unit_code": "JH-7A-1", "unit_title": "七上1 整數的運算",
        "sort_order": 3, "badge_text": "觀念 3", "page_ref": "七上 Ch1", "min_d": 1.2, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 指數律與科學記號</h1>
          <div class="board-sub">
            <div>① <span class="cy">同底相乘</span>：a<sup>m</sup> × a<sup>n</sup> ＝ a<sup>m+n</sup></div>
            <div>② <span class="cy">同底相除</span>：a<sup>m</sup> ÷ a<sup>n</sup> ＝ a<sup>m−n</sup>（a<sup>0</sup>＝<span class="red-mark-box">1</span>）</div>
            <div>③ <span class="cy">次方再次方</span>：(a<sup>m</sup>)<sup>n</sup> ＝ a<sup>mxn</sup></div>
            <div>④ <span class="cy">科學記號</span>：a × 10<sup>n</sup>（<span class="red-underline">1 ≤ a &lt; 10</span>）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例 1：2<sup>5</sup> × 2<sup>3</sup> ÷ 2<sup>4</sup> = 2<sup>5+3−4</sup> = <span class="red-mark-box">2<sup>4</sup> = 16</span></div>
            <div>例 2：320000 = <span class="cy">3.2</span> × 10<sup>5</sup></div>
            <div>例 3：0.00045 = <span class="cy">4.5</span> × 10<sup>−4</sup></div>
          </div>""",
        "footer_note_html": "* 速解：科學記號「左移幾位 10 的次方就加幾；右移就減幾」",
        "guide_html": "強調科學記號的 a 一定要介於 1 到 10 之間（含 1 不含 10），並用十的負次方連結小數點右移。",
        "points_list": ["提醒：a⁻ⁿ = 1 / aⁿ，負次方不是負數，而是倒數！"],
        "pacing_tip": "資優班可補充「比較 2³⁰⁰ 與 3²⁰⁰ 大小」（同化為 100 次方）。",
    },
    {
        "stage": "國中", "grade": "七上", "unit_code": "JH-7A-2", "unit_title": "七上2 分數運算與因倍數",
        "sort_order": 4, "badge_text": "觀念 4", "page_ref": "七上 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 質因數分解、GCD 與 LCM</h1>
          <div class="board-sub">
            <div><span class="cy">標準分解式</span>：質因數由小到大排次方</div>
            <div><span class="cy">最大公因數 (a, b)</span>：取<span class="red-mark-box">共同質因數、最小次方</span></div>
            <div><span class="cy">最小公倍數 [a, b]</span>：取<span class="red-mark-box">全部質因數、最大次方</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 82" xmlns="http://www.w3.org/2000/svg">
            <circle cx="122" cy="40" r="32" fill="none" stroke="#111827" stroke-width="2"/>
            <circle cx="178" cy="40" r="32" fill="none" stroke="#111827" stroke-width="2"/>
            <text x="102" y="44" text-anchor="middle" font-size="11" font-weight="800">A(5)</text>
            <text x="150" y="38" text-anchor="middle" font-size="10.5" font-weight="800" fill="#DC2626">GCD</text>
            <text x="150" y="51" text-anchor="middle" font-size="10" font-weight="800" fill="#DC2626">2²·3²</text>
            <text x="198" y="44" text-anchor="middle" font-size="11" font-weight="800">B(7)</text>
            <text x="268" y="36" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">全部聯集</text>
            <text x="268" y="52" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">= LCM</text>
          </svg>
          <div class="eq-box">
            <div>性質：(A, B) × [A, B] = <span class="red-underline">A × B</span>（GCD=36）</div>
          </div>""",
        "footer_note_html": "* 速解：1 不是質數，2 是唯一的偶質數！",
        "guide_html": "用「交集找公因數（取小）、聯集找公倍數（取大）」幫助記憶，並提醒應用題何時求 GCD（分裝裁切）與 LCM（同時相遇）。",
        "points_list": ["互質定義：(a, b) = 1，兩數不一定都是質數（如 8 和 9）。"],
        "pacing_tip": "進階可帶短除法求三數 [a, b, c] 時「兩兩互質才停止」的陷阱。",
    },
    {
        "stage": "國中", "grade": "七上", "unit_code": "JH-7A-2", "unit_title": "七上2 分數運算與因倍數",
        "sort_order": 5, "badge_text": "觀念 5", "page_ref": "七上 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 負分數四則與分配律</h1>
          <div class="board-sub">
            <div><span class="cy">帶分數化假分數</span>：乘除前務必先換成假分數</div>
            <div><span class="cy">除以分數</span>：改為乘以<span class="red-mark-box">倒數</span></div>
            <div><span class="cy">先約分再乘</span>：減少大數計算錯誤</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例：(−<span class="frac"><span class="num">3</span><span class="den">4</span></span>) ÷ (−1<span class="frac"><span class="num">1</span><span class="den">2</span></span>) = <span class="frac"><span class="num">3</span><span class="den">4</span></span> × <span class="cy"><span class="frac"><span class="num">2</span><span class="den">3</span></span></span> = <span class="red-mark-box"><span class="frac"><span class="num">1</span><span class="den">2</span></span></span></div>
            <div style="margin-top:6px;">提醒：−2<span class="frac"><span class="num">1</span><span class="den">3</span></span> = −2 <span class="red-underline">− <span class="frac"><span class="num">1</span><span class="den">3</span></span></span>（非 −2 + <span class="frac"><span class="num">1</span><span class="den">3</span></span>）</div>
          </div>""",
        "footer_note_html": "* 速解：帶分數前有負號，拆開時整數與真分數「都是負的」！",
        "guide_html": "90% 國一新生會把 −2 又 1/3 誤拆成 −2 + 1/3，務必用括號 −(2 + 1/3) 講透。",
        "points_list": ["分數指數律同樣適用，先算乘方再算乘除。"],
        "pacing_tip": "可帶一題「拆項對消（分母相鄰乘積）」當資優延伸。",
    },
    {
        "stage": "國中", "grade": "七上", "unit_code": "JH-7A-3", "unit_title": "七上3 一元一次方程式",
        "sort_order": 6, "badge_text": "觀念 6", "page_ref": "七上 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 一元一次方程式與等量公理</h1>
          <div class="board-sub">
            <div><span class="cy">化簡原則</span>：先去括號 → 再同類項合併</div>
            <div><span class="cy">移項法則</span>：跨過「＝」要<span class="red-mark-box">變號</span>（＋變−、×變÷）</div>
            <div><span class="cy">去分母</span>：兩邊同乘分母的<span class="red-underline">最小公倍數</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 68" xmlns="http://www.w3.org/2000/svg">
            <line x1="65" y1="38" x2="255" y2="38" stroke="#111827" stroke-width="2.5"/>
            <polygon points="160,40 148,58 172,58" fill="#F1F5F9" stroke="#111827" stroke-width="2"/>
            <rect x="82" y="14" width="46" height="22" fill="#FFFFFF" stroke="#111827" stroke-width="2"/>
            <rect x="192" y="14" width="46" height="22" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
            <text x="105" y="29" text-anchor="middle" font-size="11" font-weight="800">左式</text>
            <text x="215" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">右式</text>
            <text x="160" y="25" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">同×6 保持平衡</text>
          </svg>
          <div class="eq-box">
            <div><span class="frac"><span class="num">x−1</span><span class="den">2</span></span> − <span class="frac"><span class="num">x+2</span><span class="den">3</span></span> = 1 → 3(x−1) − 2(x+2) = <span class="red-underline">6</span> → <span class="red-mark-box">x = 13</span></div>
          </div>""",
        "footer_note_html": "* 速解：去分母時「整數項 1 也要乘 6」，分子多項式要加括號！",
        "guide_html": "對比「化簡代數式（不能亂去分母）」與「解方程式（等號兩邊可同乘公倍數去分母）」的根本差異。",
        "points_list": ["應用題四步：設未知數 → 列式 → 解方程式 → 驗算合理性。"],
        "pacing_tip": "強調等號右邊的常數 1 很容易漏乘 6。",
    },
    # ==================== 七下 (G7-2) ====================
    {
        "stage": "國中", "grade": "七下", "unit_code": "JH-7B-1", "unit_title": "七下1 二元一次聯立方程式",
        "sort_order": 7, "badge_text": "觀念 7", "page_ref": "七下 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 代入消去法與加減消去法</h1>
          <div class="board-sub">
            <div><span class="cy">核心目標</span>：把「兩個未知數」消掉變成「一個」</div>
            <div><span class="cy">代入消去</span>：已有 x = … 或係數為 1 時好用</div>
            <div><span class="cy">加減消去</span>：把 x 或 y 係數湊成<span class="red-mark-box">相同或相反數</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div><span class="sys-eq"><span class="sys-brace">{</span><span class="sys-rows"><div>① 2x + y = 7</div><div>② 3x − 2y = 0</div></span></span></div>
            <div>①×<span class="cy">2</span>：4x + 2y = 14</div>
            <div>相加得 7x = 14 → <span class="red-mark-box">x = 2, y = 3</span></div>
          </div>""",
        "footer_note_html": "* 速解：係數對稱（如 19x+21y=59, 21x+19y=61）直接「兩式相加＆相減」！",
        "guide_html": "兩種消去法本質相同，教學生先觀察係數再選最省時的方法。",
        "points_list": ["提醒：兩式相減時，後面每個項都要變號；解完代回原式驗算。"],
        "pacing_tip": "進階班補充「無解（係數成比例但常數不成比例）」與「無限多組解」。",
    },
    {
        "stage": "國中", "grade": "七下", "unit_code": "JH-7B-2", "unit_title": "七下2 直角坐標與直線圖形",
        "sort_order": 8, "badge_text": "觀念 8", "page_ref": "七下 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 直角坐標與直線方程式</h1>
          <div class="board-sub">
            <div><span class="cy">象限符號</span>：一(+,+)、二(−,+)、三(−,−)、四(+,−)</div>
            <div><span class="cy">畫直線</span>：找兩點（通常找<span class="red-mark-box">與兩軸交點</span>）</div>
            <div><span class="cy">兩直線交點</span> ＝ 聯立方程式的<span class="red-underline">解</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 115" xmlns="http://www.w3.org/2000/svg">
            <line x1="60" y1="60" x2="260" y2="60" stroke="#111827" stroke-width="2"/>
            <line x1="160" y1="10" x2="160" y2="110" stroke="#111827" stroke-width="2"/>
            <line x1="105" y1="100" x2="235" y2="18" stroke="#DC2626" stroke-width="2.5"/>
            <circle cx="160" cy="65" r="3.5" fill="#111827"/>
            <circle cx="200" cy="40" r="4" fill="#B45309"/>
            <text x="242" y="22" font-size="11" font-weight="800" fill="#DC2626">y = ax + b</text>
            <text x="208" y="44" font-size="11" font-weight="800" fill="#B45309">(x₀, y₀)</text>
            <text x="264" y="64" font-size="11" font-weight="700">x</text>
            <text x="165" y="16" font-size="11" font-weight="700">y</text>
          </svg>""",
        "footer_note_html": "* 速解：x 軸上的點 y=0；y 軸上的點 x=0；點在線上就「代入成立」",
        "guide_html": "建立「代數解 ↔ 幾何交點」的橋樑，這是整個國中到高中解析幾何的起點。",
        "points_list": ["x = k 為鉛直線、y = k 為水平線；求面積時先算兩軸截距。"],
        "pacing_tip": "可練習「平移點坐標：右加左減、上加下減」。",
    },
    {
        "stage": "國中", "grade": "七下", "unit_code": "JH-7B-3", "unit_title": "七下3 比與比例式",
        "sort_order": 9, "badge_text": "觀念 9", "page_ref": "七下 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 比例式、連比與正反比</h1>
          <div class="board-sub">
            <div><span class="cy">比例性質</span>：a : b ＝ c : d → <span class="red-mark-box">內項積 ＝ 外項積</span></div>
            <div><span class="cy">設 r 法</span>：若 a : b = 3 : 5，可設 <span class="red-underline">a = 3r, b = 5r</span></div>
            <div><span class="cy">正反比</span>：正比 y = kx；反比 <span class="cy">xy = k</span>（k≠0）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>連比：x : y = 2 : 3，y : z = 4 : 5</div>
            <div>對齊重複項 y（[3, 4] = <span class="cy">12</span>）：</div>
            <div>x : y : z = <span class="red-mark-box">8 : 12 : 15</span></div>
          </div>""",
        "footer_note_html": "* 速解：反比關係看「乘積固定」；如工作總量固定，人數與天數成反比",
        "guide_html": "強制學生遇到「a : b = 3 : 5」不要直接說 a=3, b=5，一定要設「3r 與 5r」代入。",
        "points_list": ["提醒：2x = 3y 時，x : y = 3 : 2（係數互換，不是 2 : 3）。"],
        "pacing_tip": "可搭配齒輪轉動（齒數×圈數＝固定）生活例說明反比。",
    },
    {
        "stage": "國中", "grade": "七下", "unit_code": "JH-7B-4", "unit_title": "七下4 一元一次不等式",
        "sort_order": 10, "badge_text": "觀念 10", "page_ref": "七下 Ch4", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 一元一次不等式與數線圖解</h1>
          <div class="board-sub">
            <div><span class="cy">唯一大魔王</span>：兩邊同乘或同除「<span class="red-mark-box">負數</span>」，不等號要<span class="red-underline">轉向</span>！</div>
            <div><span class="cy">數線畫法</span>：含等號（≤, ≥）畫<span class="cy">實心點</span>；不含畫空心圈</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例：−2x + 5 ≤ 11 → −2x ≤ 6（同除 <span class="cy">−2</span> 轉向！）→ x <span class="red-mark-box">≥</span> −3</div>
          </div>
          <svg viewBox="0 0 320 62" xmlns="http://www.w3.org/2000/svg">
            <line x1="25" y1="38" x2="295" y2="38" stroke="#111827" stroke-width="2"/>
            <polygon points="295,34 303,38 295,42" fill="#111827"/>
            <line x1="110" y1="38" x2="292" y2="38" stroke="#DC2626" stroke-width="4"/>
            <line x1="110" y1="16" x2="275" y2="16" stroke="#DC2626" stroke-width="2.5"/>
            <line x1="110" y1="16" x2="110" y2="38" stroke="#DC2626" stroke-width="2"/>
            <polygon points="275,12 283,16 275,20" fill="#DC2626"/>
            <circle cx="110" cy="38" r="5" fill="#DC2626"/>
            <text x="110" y="56" text-anchor="middle" font-size="11.5" font-weight="800" fill="#DC2626">−3 (實心)</text>
            <text x="200" y="56" text-anchor="middle" font-size="11" font-weight="700">0</text>
          </svg>""",
        "footer_note_html": "* 速解：解不等式跟解方程式完全一樣，只差「乘除負數要變方向」",
        "guide_html": "用 −3 < 2 兩邊同乘 −1 變成 3 > −2 讓學生秒懂為何要轉向。",
        "points_list": ["應用題關鍵字翻譯：「超過 (>)」、「至少 (≥)」、「未滿 (<)」、「不超過 (≤)」。"],
        "pacing_tip": "注意「整數解個數」與「範圍合併」題型。",
    },
    {
        "stage": "國中", "grade": "七下", "unit_code": "JH-7B-5", "unit_title": "七下5 統計圖表與資料分析",
        "sort_order": 11, "badge_text": "觀念 11", "page_ref": "七下 Ch5", "min_d": 1.0, "max_d": 5.0, "mins": 8,
        "left_html": """<h1 class="board-title"># 平均數、中位數與眾數</h1>
          <div class="board-sub">
            <div><span class="cy">算術平均數</span>：總和 ÷ 總個數（易受極端值影響）</div>
            <div><span class="cy">中位數</span>：資料<span class="red-mark-box">由小到大排列</span>的正中間值</div>
            <div><span class="cy">眾數</span>：出現次數最多的數（可不只一個）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>資料：2, 5, 3, 8, 5, 100</div>
            <div>先排序：<span class="cy">2, 3, 5, 5, 8, 100</span>（偶數個 6 筆）</div>
            <div>中位數 = (5 + 5) ÷ 2 = <span class="red-mark-box">5</span>；眾數 = <span class="red-mark-box">5</span></div>
          </div>""",
        "footer_note_html": "* 速解：找中位數「一定要先由小到大排好」，n 筆資料看第 (n+1)/2 筆",
        "guide_html": "用「公司薪資（老闆超高薪拉高平均）」說明為何中位數比平均數更能代表多數人水準。",
        "points_list": ["全距＝最大值 − 最小值；組中點代表該組數值估算加權平均。"],
        "pacing_tip": "結合次數分配折線圖判讀中位數所在組別。",
    },
    # ==================== 八上 (G8-1) ====================
    {
        "stage": "國中", "grade": "八上", "unit_code": "JH-8A-1", "unit_title": "八上1 乘法公式與多項式",
        "sort_order": 12, "badge_text": "觀念 12", "page_ref": "八上 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 三大乘法公式與幾何意義</h1>
          <div class="board-sub">
            <div>① <span class="cy">和的平方</span>：(a + b)<sup>2</sup> ＝ a<sup>2</sup> + <span class="red-mark-box">2ab</span> + b<sup>2</sup></div>
            <div>② <span class="cy">差的平方</span>：(a − b)<sup>2</sup> ＝ a<sup>2</sup> − <span class="red-mark-box">2ab</span> + b<sup>2</sup></div>
            <div>③ <span class="cy">平方差</span>：(a + b)(a − b) ＝ <span class="red-underline">a<sup>2</sup> − b<sup>2</sup></span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 105" xmlns="http://www.w3.org/2000/svg">
            <rect x="35" y="10" width="85" height="85" fill="none" stroke="#111827" stroke-width="2"/>
            <line x1="90" y1="10" x2="90" y2="95" stroke="#111827" stroke-width="1.5" stroke-dasharray="4,2"/>
            <line x1="35" y1="65" x2="120" y2="65" stroke="#111827" stroke-width="1.5" stroke-dasharray="4,2"/>
            <text x="62" y="42" text-anchor="middle" font-size="12" font-weight="800">a²</text>
            <text x="105" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#B45309">ab</text>
            <text x="62" y="83" text-anchor="middle" font-size="11" font-weight="700" fill="#B45309">ab</text>
            <text x="105" y="83" text-anchor="middle" font-size="11" font-weight="700" fill="#DC2626">b²</text>
            <text x="225" y="45" text-anchor="middle" font-size="12" font-weight="800">例：199² = (200−1)²</text>
            <text x="225" y="68" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">= 40000 − 400 + 1 = 39601</text>
          </svg>""",
        "footer_note_html": "* 速解：(a+b)² 絕對不是 a²+b²！中間永遠多兩塊長方形 2ab",
        "guide_html": "用正方形面積切四塊的幾何圖，徹底根除學生「(a+b)<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup>」的千古迷思。",
        "points_list": ["多項式除法：被除式 = 除式 × 商式 + 餘式（缺項記得補 0）。"],
        "pacing_tip": "資優班補充已知 a+b 與 ab 求 a²+b² = (a+b)² − 2ab。",
    },
    {
        "stage": "國中", "grade": "八上", "unit_code": "JH-8A-2", "unit_title": "八上2 平方根與畢氏定理",
        "sort_order": 13, "badge_text": "觀念 13", "page_ref": "八上 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 平方根、根式化簡與有理化</h1>
          <div class="board-sub">
            <div><span class="cy">平方根</span>：a(&gt;0) 的平方根有<span class="red-mark-box">±<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a</span></span></span> 兩個</div>
            <div><span class="cy">根號值</span>：<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a<sup>2</sup></span></span> ＝ <span class="red-underline">|a|</span>（開出來必 ≥ 0）</div>
            <div><span class="cy">分母有理化</span>：同乘 <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">b</span></span> 或共軛根式 (<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a</span></span> ± <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">b</span></span>)</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例 1：16 的平方根 = <span class="red-mark-box">±4</span>；<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">16</span></span> = <span class="red-mark-box">4</span></div>
            <div>例 2：<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">50</span></span> = <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">25×2</span></span> = <span class="cy">5<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">2</span></span></span></div>
            <div>例 3：<span class="frac"><span class="num">1</span><span class="den"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">3</span></span> − <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">2</span></span></span></span> = <span class="red-mark-box"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">3</span></span> + <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">2</span></span></span></div>
          </div>""",
        "footer_note_html": "* 速解：問「平方根」有正負兩個；看到「√」符號只取正的那個",
        "guide_html": "區分中文「9 的平方根（±3）」與符號「√9（3）」是本單元必考核心。",
        "points_list": ["同類方根才能加減（如 2√3 + 5√3 = 7√3，√2 + √3 不能合併）。"],
        "pacing_tip": "背熟 11²~20² 與 √2≈1.414, √3≈1.732, √5≈2.236。",
    },
    {
        "stage": "國中", "grade": "八上", "unit_code": "JH-8A-2", "unit_title": "八上2 平方根與畢氏定理",
        "sort_order": 14, "badge_text": "觀念 14", "page_ref": "八上 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 畢氏定理與直角坐標距離</h1>
          <div class="board-sub">
            <div><span class="cy">直角三角形</span>：兩股平方和 ＝ 斜邊平方</div>
            <div>&nbsp;&nbsp;<span class="red-mark-box">a<sup>2</sup> + b<sup>2</sup> ＝ c<sup>2</sup></span>（c 為最長斜邊）</div>
            <div><span class="cy">必背畢氏數</span>：(3,4,5)、(5,12,13)、(7,24,25)、(8,15,17)</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 105" xmlns="http://www.w3.org/2000/svg">
            <polygon points="40,85 150,85 40,20" fill="#F1F5F9" stroke="#111827" stroke-width="2.5"/>
            <rect x="40" y="75" width="10" height="10" fill="none" stroke="#111827" stroke-width="1.5"/>
            <text x="28" y="55" font-size="12" font-weight="800">a</text>
            <text x="95" y="100" font-size="12" font-weight="800">b</text>
            <text x="105" y="48" font-size="12" font-weight="800" fill="#DC2626">c</text>
            <text x="235" y="45" text-anchor="middle" font-size="12" font-weight="800">兩點距離公式：</text>
            <text x="235" y="68" text-anchor="middle" font-size="12" font-weight="800" fill="#B45309">√[(x₁−x₂)² + (y₁−y₂)²]</text>
          </svg>""",
        "footer_note_html": "* 速解：斜邊上的高 h ＝ (兩股乘積) ÷ 斜邊，即 ab / c",
        "guide_html": "提醒「誰是斜邊（直角對面）」才能決定誰放 c，不要死背 x<sup>2</sup>+y<sup>2</sup>=z<sup>2</sup>。",
        "points_list": ["45°-45°-90° 邊長比 1:1:√2；30°-60°-90° 邊長比 1:√3:2。"],
        "pacing_tip": "帶一題「長方體表面展開找螞蟻爬行最短路徑」。",
    },
    {
        "stage": "國中", "grade": "八上", "unit_code": "JH-8A-3", "unit_title": "八上3 因式分解",
        "sort_order": 15, "badge_text": "觀念 15", "page_ref": "八上 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 因式分解三大步驟（提、公、十）</h1>
          <div class="board-sub">
            <div>① <span class="cy">提</span>：先提公因式（數字＋文字符號）</div>
            <div>② <span class="cy">公</span>：套乘法公式（a<sup>2</sup>−b<sup>2</sup> 或完全平方式）</div>
            <div>③ <span class="cy">十</span>：<span class="red-mark-box">十字交乘法</span>（拆頭、拆尾、交叉湊中間）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例：2x<sup>2</sup> − 10x + 12</div>
            <div>① 先提 2：2(<span class="cy">x<sup>2</sup> − 5x + 6</span>)</div>
            <div>② 十字交乘：(−2)+(−3) = −5，(−2)(−3)=6</div>
            <div>＝ <span class="red-mark-box">2(x − 2)(x − 3)</span></div>
          </div>""",
        "footer_note_html": "* 速解：看到四項先嘗試「兩兩分組」或「三一分組（湊平方差）」",
        "guide_html": "建立 SOP 順序：永遠先檢查能不能提公因式，再看公式與十字交乘，直到不能再分。",
        "points_list": ["常見變號技巧：(b − a) = −(a − b)，平方時 (b − a)² = (a − b)²。"],
        "pacing_tip": "可現場演練首項係數不為 1 的十字交乘（如 6x² + 7x − 3）。",
    },
    {
        "stage": "國中", "grade": "八上", "unit_code": "JH-8A-4", "unit_title": "八上4 一元二次方程式",
        "sort_order": 16, "badge_text": "觀念 16", "page_ref": "八上 Ch4", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 配方法、公式解與判別式</h1>
          <div class="board-sub">
            <div><span class="cy">標準式</span>：ax<sup>2</sup> + bx + c = 0（a ≠ 0）</div>
            <div><span class="cy">公式解</span>：x ＝ <span class="frac"><span class="num">−b ± <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">b<sup>2</sup> − 4ac</span></span></span><span class="den">2a</span></span></div>
            <div><span class="cy">判別式 D = b<sup>2</sup>−4ac</span>：&gt;0 兩相異實根、=0 重根、&lt;0 無實根</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>配方法：x<sup>2</sup> − 6x + 5 = 0</div>
            <div>x<sup>2</sup> − 6x + <span class="cy">3<sup>2</sup></span> = −5 + <span class="cy">3<sup>2</sup></span></div>
            <div>(x − 3)<sup>2</sup> = 4 → x − 3 = ±2 → <span class="red-mark-box">x = 5 或 1</span></div>
          </div>""",
        "footer_note_html": "* 速解：能十字交乘就秒殺；不能分就用配方法（偶數一次項）或公式解",
        "guide_html": "配方法口訣：「把 x<sup>2</sup> 係數化為 1，常數搬右邊，兩邊同加『一次項係數一半的平方』」。",
        "points_list": ["提醒：兩邊不可隨便同除以未知數 x，會漏掉 x = 0 的根！"],
        "pacing_tip": "資優班補充韋達定理（兩根和 −b/a、兩根積 c/a）。",
    },
    # ==================== 八下 (G8-2) ====================
    {
        "stage": "國中", "grade": "八下", "unit_code": "JH-8B-1", "unit_title": "八下1 等差數列與級數",
        "sort_order": 17, "badge_text": "觀念 17", "page_ref": "八下 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 等差數列與等差級數公式</h1>
          <div class="board-sub">
            <div>① <span class="cy">第 n 項</span>：a<sub>n</sub> ＝ a<sub>1</sub> + (n − 1)d</div>
            <div>② <span class="cy">等差中項</span>：b ＝ (a + c) / 2</div>
            <div>③ <span class="cy">前 n 項和</span>：S<sub>n</sub> ＝ <span class="red-mark-box"><span class="frac"><span class="num">n(a<sub>1</sub> + a<sub>n</sub>)</span><span class="den">2</span></span></span> ＝ <span class="frac"><span class="num">n[2a<sub>1</sub>+(n−1)d]</span><span class="den">2</span></span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 75" xmlns="http://www.w3.org/2000/svg">
            <polygon points="55,14 145,14 195,62 55,62" fill="#F1F5F9" stroke="#111827" stroke-width="2"/>
            <polygon points="155,14 255,14 255,62 205,62" fill="none" stroke="#DC2626" stroke-width="2" stroke-dasharray="4,2"/>
            <text x="100" y="28" text-anchor="middle" font-size="11" font-weight="800">上底 a₁</text>
            <text x="115" y="56" text-anchor="middle" font-size="11" font-weight="800">下底 aₙ</text>
            <text x="42" y="42" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">高 n</text>
            <text x="225" y="40" text-anchor="middle" font-size="10.5" font-weight="800" fill="#DC2626">倒扣拼長方形</text>
          </svg>
          <div class="eq-box">
            <div>例：3, 7, 11… → a<sub>10</sub>=3+9×4=<span class="red-mark-box">39</span>；S<sub>10</sub>=<span class="frac"><span class="num">10(3+39)</span><span class="den">2</span></span>=<span class="red-mark-box">210</span></div>
          </div>""",
        "footer_note_html": "* 速解：奇數項的級數和 Sₙ ＝ 「項數 × 正中間項」！",
        "guide_html": "用梯形面積「(上底+下底)×高÷2」類比級數和公式，學生一輩子忘不掉。",
        "points_list": ["等比數列補充：aₙ = a₁ · rⁿ⁻¹（相鄰兩項比值固定為公比 r）。"],
        "pacing_tip": "強調項數 n = (末項−首項)÷公差 + 1，最後要記得加 1。",
    },
    {
        "stage": "國中", "grade": "八下", "unit_code": "JH-8B-2", "unit_title": "八下2 函數與幾何基本性質",
        "sort_order": 18, "badge_text": "觀念 18", "page_ref": "八下 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 函數概念與線型函數</h1>
          <div class="board-sub">
            <div><span class="cy">函數定義</span>：一個 x 只能對應<span class="red-mark-box">唯一一個 y</span>（一對一或多對一）</div>
            <div><span class="cy">一次函數</span>：f(x) = ax + b（a≠0，圖形為斜直線）</div>
            <div><span class="cy">常數函數</span>：f(x) = b（水平線）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>判斷：y<sup>2</sup> = x 不是函數（1 個 x 對 2 個 y）</div>
            <div>鉛直線檢驗：畫鉛直線若交圖形<span class="cy">超過 1 點</span>，則非函數！</div>
            <div>求 f(x) = ax + b：代入兩點解聯立</div>
          </div>""",
        "footer_note_html": "* 速解：販賣機原理——按一個按鈕(x)只能掉出一種飲料(y)",
        "guide_html": "生活化比喻「日期對應星期幾（是函數）、身分證字號對人（是函數）、人對電話號碼（不一定）」秒懂對應。",
        "points_list": ["平行 x 軸的直線是常數函數；鉛直線 x = k 不是函數。"],
        "pacing_tip": "可連結七下直線方程式，說明 y = ax + b 即 f(x)。",
    },
    {
        "stage": "國中", "grade": "八下", "unit_code": "JH-8B-3", "unit_title": "八下3 三角形內外角與尺規作圖",
        "sort_order": 19, "badge_text": "觀念 19", "page_ref": "八下 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 內角和、外角定理與尺規作圖</h1>
          <div class="board-sub">
            <div><span class="cy">n 邊形內角和</span>：(n − 2) × 180°</div>
            <div><span class="cy">外角和</span>：任意凸多邊形外角和恆為 <span class="red-mark-box">360°</span></div>
            <div><span class="cy">外角定理</span>：任一外角 ＝ <span class="red-underline">兩內對角之和</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 100" xmlns="http://www.w3.org/2000/svg">
            <polygon points="45,80 165,80 105,20" fill="#F1F5F9" stroke="#111827" stroke-width="2.5"/>
            <line x1="165" y1="80" x2="235" y2="80" stroke="#111827" stroke-width="2.5"/>
            <text x="105" y="42" text-anchor="middle" font-size="11" font-weight="800">∠1</text>
            <text x="70" y="74" text-anchor="middle" font-size="11" font-weight="800">∠2</text>
            <text x="188" y="72" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">∠3 = ∠1 + ∠2</text>
            <text x="225" y="30" font-size="11" font-weight="800" fill="#B45309">正 n 邊形一外角 = 360°/n</text>
          </svg>""",
        "footer_note_html": "* 速解：算正多邊形內角，先用「360° ÷ n」求外角再用 180° 去減最快！",
        "guide_html": "外角定理（飛鏢形、星形角度和）是段考壓軸最愛，務必訓練學生一眼看出「延長線外角」。",
        "points_list": ["尺規作圖只能用無刻度直尺與圓規；中垂線作圖須大於 1/2 線段長為半徑。"],
        "pacing_tip": "補充角平分線性質：到角的兩邊等距離。",
    },
    {
        "stage": "國中", "grade": "八下", "unit_code": "JH-8B-3", "unit_title": "八下3 三角形全等與邊角關係",
        "sort_order": 20, "badge_text": "觀念 20", "page_ref": "八下 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 全等三角形五大判定與邊角關係</h1>
          <div class="board-sub">
            <div><span class="cy">五大性質</span>：SSS、SAS、ASA、AAS、<span class="red-mark-box">RHS</span>（直角限定）</div>
            <div><span class="cy">地雷區</span>：<span class="red-underline">SSA 與 AAA 不一定全等</span>！</div>
            <div><span class="cy">邊角關係</span>：兩邊和 &gt; 第三邊 &gt; 兩邊差；大角對大邊</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 75" xmlns="http://www.w3.org/2000/svg">
            <line x1="40" y1="58" x2="155" y2="58" stroke="#111827" stroke-width="2.5"/>
            <line x1="40" y1="58" x2="105" y2="18" stroke="#B45309" stroke-width="2.5"/>
            <line x1="105" y1="18" x2="155" y2="58" stroke="#DC2626" stroke-width="2" stroke-dasharray="4,2"/>
            <text x="95" y="71" text-anchor="middle" font-size="11" font-weight="800">8</text>
            <text x="65" y="34" font-size="11" font-weight="800" fill="#B45309">5</text>
            <text x="138" y="34" font-size="11" font-weight="800" fill="#DC2626">x</text>
            <text x="240" y="34" text-anchor="middle" font-size="11.5" font-weight="800">兩邊合攏 → 8−5</text>
            <text x="240" y="54" text-anchor="middle" font-size="11.5" font-weight="800" fill="#DC2626">兩邊拉平 → 8+5</text>
          </svg>
          <div class="eq-box">
            <div>範圍：<span class="cy">3 &lt; x &lt; 13</span>；全等頂點須照順序對應</div>
          </div>""",
        "footer_note_html": "* 速解：寫全等證明時「先圈出共用邊、對頂角、平行內錯角」",
        "guide_html": "畫出「同一邊與同一銳角卻有兩種畫法」的圖讓學生秒記為什麼 SSA 不能保證全等。",
        "points_list": ["中垂線性質：線上任一點到兩端點等距離。"],
        "pacing_tip": "強調直角三角形的 RHS 必須確認「直角、斜邊、一股」。",
    },
    {
        "stage": "國中", "grade": "八下", "unit_code": "JH-8B-4", "unit_title": "八下4 平行與四邊形",
        "sort_order": 21, "badge_text": "觀念 21", "page_ref": "八下 Ch4", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 平行線性質與特殊四邊形</h1>
          <div class="board-sub">
            <div><span class="cy">平行三線角</span>：同位角相等、內錯角相等、同側內角<span class="red-mark-box">互補</span></div>
            <div><span class="cy">平行四邊形</span>：對邊等長平行、對角相等、對角線互相平分</div>
            <div><span class="cy">梯形中線長</span> ＝ <span class="red-underline">(上底 + 下底) / 2</span></div>
          </div>""",
        "right_visual_html": """<table class="mini-table">
            <thead><tr><th>圖形</th><th>對角線相等</th><th>互相垂直</th><th>互相平分</th></tr></thead>
            <tbody>
              <tr><td>平行四邊形</td><td>✕</td><td>✕</td><td>○</td></tr>
              <tr><td>長方形</td><td>○</td><td>✕</td><td>○</td></tr>
              <tr><td>菱形</td><td>✕</td><td>○</td><td>○</td></tr>
              <tr><td>正方形</td><td>○</td><td>○</td><td>○</td></tr>
            </tbody>
          </table>""",
        "footer_note_html": "* 速解：對角線互相垂直的四邊形，面積都等於「兩對角線乘積 ÷ 2」",
        "guide_html": "用四宮格表格一次統整所有四邊形對角線性質，考前複習效率極高。",
        "points_list": ["等腰梯形對角線相等；兩平行線間同底等高三角形面積相等。"],
        "pacing_tip": "補充截線段比例與鳥頭／蝴蝶模型（高年級延伸）。",
    },
    # ==================== 九上 (G9-1) ====================
    {
        "stage": "國中", "grade": "九上", "unit_code": "JH-9A-1", "unit_title": "九上1 相似形與比例線段",
        "sort_order": 22, "badge_text": "觀念 22", "page_ref": "九上 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 相似三角形與面積比</h1>
          <div class="board-sub">
            <div><span class="cy">相似判定</span>：<span class="red-mark-box">AA</span>（最常用）、SAS、SSS</div>
            <div><span class="cy">平行截比例</span>：DE // BC → AD:DB = AE:EC、AD:AB = DE:BC</div>
            <div><span class="cy">面積比</span> ＝ <span class="red-underline">對應邊長的平方比</span>（k<sup>2</sup>）</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 105" xmlns="http://www.w3.org/2000/svg">
            <polygon points="105,12 40,92 170,92" fill="none" stroke="#111827" stroke-width="2.5"/>
            <line x1="72" y1="52" x2="138" y2="52" stroke="#DC2626" stroke-width="2.5"/>
            <text x="105" y="45" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">DE // BC</text>
            <text x="245" y="40" text-anchor="middle" font-size="12" font-weight="800">邊長比 1 : 2</text>
            <text x="245" y="62" text-anchor="middle" font-size="12" font-weight="800" fill="#B45309">面積比 = 1 : 4</text>
            <text x="245" y="82" text-anchor="middle" font-size="11" font-weight="700" fill="#DC2626">上 : 梯形 = 1 : 3</text>
          </svg>""",
        "footer_note_html": "* 速解：看到「直角＋斜邊高（子母相似）」立刻記：股² = 鄰段 × 斜邊、高² = 左段 × 右段",
        "guide_html": "務必強調「底邊 DE : BC 只能用『上段 : 全長 (AD : AB)』，不能用上段 : 下段」。",
        "points_list": ["同高三角形面積比＝底邊比；相似三角形周長比＝對應邊長比。"],
        "pacing_tip": "演練「A 字型」與「X 字型（沙漏）」兩種基本相似圖形。",
    },
    {
        "stage": "國中", "grade": "九上", "unit_code": "JH-9A-2", "unit_title": "九上2 圓的性質",
        "sort_order": 23, "badge_text": "觀念 23", "page_ref": "九上 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 圓心角、圓周角與切線性質</h1>
          <div class="board-sub">
            <div>① <span class="cy">圓心角</span> ＝ 所對弧度；<span class="cy">圓周角</span> ＝ <span class="red-mark-box">1/2 所對弧度</span></div>
            <div>② <span class="cy">半圓的圓周角</span>恆為 <span class="red-underline">90°</span></div>
            <div>③ <span class="cy">圓內接四邊形</span>：對角互補（∠A + ∠C = 180°）</div>
            <div>④ <span class="cy">切線性質</span>：切線 ⊥ 過切點半徑；圓外一點兩切線等長</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 110" xmlns="http://www.w3.org/2000/svg">
            <circle cx="95" cy="55" r="42" fill="none" stroke="#111827" stroke-width="2.5"/>
            <circle cx="95" cy="55" r="3" fill="#111827"/>
            <polyline points="68,87 95,13 132,74" fill="none" stroke="#B45309" stroke-width="2"/>
            <polyline points="68,87 95,55 132,74" fill="none" stroke="#DC2626" stroke-width="2"/>
            <text x="95" y="47" text-anchor="middle" font-size="10" font-weight="800" fill="#DC2626">2θ</text>
            <text x="95" y="28" text-anchor="middle" font-size="10" font-weight="800" fill="#B45309">θ</text>
            <text x="230" y="45" text-anchor="middle" font-size="12" font-weight="800">弦心距 ⊥ 弦且平分弦</text>
            <text x="230" y="68" text-anchor="middle" font-size="11.5" font-weight="700" fill="#B45309">(半弦)² + (弦心距)² = R²</text>
          </svg>""",
        "footer_note_html": "* 速解：見切點先連「圓心到切點（標直角）」；見弦先做「弦心距」湊畢氏定理",
        "guide_html": "畫圖標出「圓心角＝弧、圓周角＝半弧、弦切角＝半弧」，讓角度換算一目瞭然。",
        "points_list": ["圓外切四邊形：兩組對邊和相等（AB + CD = AD + BC）。"],
        "pacing_tip": "資優班可補充圓冪性質（內冪／外冪／切割線定理）。",
    },
    {
        "stage": "國中", "grade": "九上", "unit_code": "JH-9A-3", "unit_title": "九上3 三角形的三心",
        "sort_order": 24, "badge_text": "觀念 24", "page_ref": "九上 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 三角形的外心、內心與重心</h1>
          <div class="board-sub">
            <div>① <span class="cy">外心 (O)</span>：三邊<span class="red-underline">中垂線</span>交點 → 到三頂點等距（外接圓心）</div>
            <div>② <span class="cy">內心 (I)</span>：三內角<span class="red-underline">角平分線</span>交點 → 到三邊等距（內切圓心）</div>
            <div>③ <span class="cy">重心 (G)</span>：三<span class="red-underline">中線</span>交點 → 頂點到 G : G 到對邊 = <span class="red-mark-box">2 : 1</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 75" xmlns="http://www.w3.org/2000/svg">
            <circle cx="55" cy="36" r="24" fill="none" stroke="#111827" stroke-width="1.5" stroke-dasharray="3,2"/>
            <polygon points="55,12 34,48 76,48" fill="none" stroke="#111827" stroke-width="2"/>
            <circle cx="55" cy="36" r="2.5" fill="#DC2626"/>
            <text x="55" y="70" text-anchor="middle" font-size="10.5" font-weight="800">O 外接圓</text>
            <polygon points="160,12 135,52 185,52" fill="none" stroke="#111827" stroke-width="2"/>
            <circle cx="160" cy="39" r="12" fill="none" stroke="#B45309" stroke-width="1.8"/>
            <circle cx="160" cy="39" r="2.5" fill="#DC2626"/>
            <text x="160" y="70" text-anchor="middle" font-size="10.5" font-weight="800">I 內切圓</text>
            <polygon points="265,12 240,52 290,52" fill="none" stroke="#111827" stroke-width="2"/>
            <line x1="265" y1="12" x2="265" y2="52" stroke="#DC2626" stroke-width="1.5"/>
            <circle cx="265" cy="39" r="2.8" fill="#DC2626"/>
            <text x="265" y="70" text-anchor="middle" font-size="10.5" font-weight="800">G 重心 (2:1)</text>
          </svg>
          <div class="eq-box">
            <div>∠BOC=2∠A；∠BIC=90°+½∠A；面積=½rs；G=<span class="frac"><span class="num">A+B+C</span><span class="den">3</span></span></div>
          </div>""",
        "footer_note_html": "* 速解：直角三角形外接圓半徑 R = 斜邊/2；內切圓半徑 r = (兩股和−斜邊)/2",
        "guide_html": "三心最容易搞混「作圖線」與「等距對象」，用「外-頂、內-邊、重-面積」三字訣區分。",
        "points_list": ["正三角形的外心、內心、重心「三心合一」；等腰三角形三心在頂角平分線上。"],
        "pacing_tip": "直角三角形的 R 與 r 秒殺公式必考，務必現場推導一次。",
    },
    # ==================== 九下 (G9-2) ====================
    {
        "stage": "國中", "grade": "九下", "unit_code": "JH-9B-1", "unit_title": "九下1 二次函數",
        "sort_order": 25, "badge_text": "觀念 25", "page_ref": "九下 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 二次函數圖形、頂點與極值</h1>
          <div class="board-sub">
            <div><span class="cy">頂點式</span>：y ＝ a(x − h)<sup>2</sup> + k → 頂點 <span class="red-mark-box">(h, k)</span>、對稱軸 x = h</div>
            <div><span class="cy">a 的意義</span>：a &gt; 0 開口朝上（有<span class="red-underline">最小值 k</span>）；|a| 越大開口越小</div>
            <div><span class="cy">一般式配方法</span>：y = ax<sup>2</sup> + bx + c → 頂點 x 坐標為 −b/(2a)</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 110" xmlns="http://www.w3.org/2000/svg">
            <line x1="25" y1="88" x2="175" y2="88" stroke="#111827" stroke-width="1.5"/>
            <line x1="100" y1="10" x2="100" y2="102" stroke="#111827" stroke-width="1.5"/>
            <path d="M 45 20 Q 100 120 155 20" fill="none" stroke="#DC2626" stroke-width="2.5"/>
            <circle cx="100" cy="70" r="4" fill="#B45309"/>
            <text x="108" y="75" font-size="11" font-weight="800" fill="#B45309">頂點 (h, k)</text>
            <text x="245" y="42" text-anchor="middle" font-size="12" font-weight="800">與 x 軸交點數看</text>
            <text x="245" y="62" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">D = b² − 4ac</text>
            <text x="245" y="82" text-anchor="middle" font-size="11" font-weight="700">或直接看 a 與頂點 k 正負號</text>
          </svg>""",
        "footer_note_html": "* 速解：拋物線平移看頂點 (h, k)：右加左減（在括號內反號）、上加下減",
        "guide_html": "將八上的配方法與九下的拋物線結合，強調「對稱性」：若 f(2)=f(6)，對稱軸就是 x = 4。",
        "points_list": ["若限制 x 範圍求極值，需檢查頂點是否落在範圍內，否則比較兩端點。"],
        "pacing_tip": "會考高頻應用題：定價漲跌求最大利潤（列成兩括號相乘，頂點在兩根正中間）。",
    },
    {
        "stage": "國中", "grade": "九下", "unit_code": "JH-9B-2", "unit_title": "九下2 機率與統計",
        "sort_order": 26, "badge_text": "觀念 26", "page_ref": "九下 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 四分位數、盒狀圖與機率</h1>
          <div class="board-sub">
            <div><span class="cy">四分位數</span>：Q<sub>1</sub>(25%)、Q<sub>2</sub>(中位數 50%)、Q<sub>3</sub>(75%)</div>
            <div><span class="cy">四分位距 (IQR)</span> ＝ <span class="red-mark-box">Q<sub>3</sub> − Q<sub>1</sub></span>（中間 50% 集中度）</div>
            <div><span class="cy">機率公式</span>：P(A) ＝ 符合事件數 ÷ 所有可能結果數（<span class="red-underline">0 ≤ P ≤ 1</span>）</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 95" xmlns="http://www.w3.org/2000/svg">
            <line x1="35" y1="45" x2="285" y2="45" stroke="#111827" stroke-width="2"/>
            <line x1="35" y1="32" x2="35" y2="58" stroke="#111827" stroke-width="2"/>
            <line x1="285" y1="32" x2="285" y2="58" stroke="#111827" stroke-width="2"/>
            <rect x="95" y="25" width="120" height="40" fill="#F1F5F9" stroke="#111827" stroke-width="2.5"/>
            <line x1="165" y1="25" x2="165" y2="65" stroke="#DC2626" stroke-width="3"/>
            <text x="35" y="78" text-anchor="middle" font-size="11" font-weight="700">Min</text>
            <text x="95" y="80" text-anchor="middle" font-size="11" font-weight="800">Q₁</text>
            <text x="165" y="80" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">Q₂</text>
            <text x="215" y="80" text-anchor="middle" font-size="11" font-weight="800">Q₃</text>
            <text x="285" y="78" text-anchor="middle" font-size="11" font-weight="700">Max</text>
          </svg>""",
        "footer_note_html": "* 速解：盒狀圖每一區段都代表「25% 的人數」，與長短寬窄無關！",
        "guide_html": "提醒學生不要被盒狀圖「格子大小」騙了：較短的區間代表資料更集中，人數比例一樣是 25%。",
        "points_list": ["投擲兩顆骰子共 6×6 = 36 種結果（不要合併算成 21 種）。"],
        "pacing_tip": "可用樹狀圖或表格法列舉確保不重複不遺漏。",
    },
    {
        "stage": "國中", "grade": "九下", "unit_code": "JH-9B-3", "unit_title": "九下3 立體幾何",
        "sort_order": 27, "badge_text": "觀念 27", "page_ref": "九下 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 8,
        "left_html": """<h1 class="board-title"># 角柱、圓柱與角錐圓錐</h1>
          <div class="board-sub">
            <div><span class="cy">柱體體積</span> ＝ 底面積 × 高；表面積 ＝ 2×底面積 + 側面積</div>
            <div><span class="cy">錐體體積</span> ＝ <span class="red-mark-box">1/3 × 底面積 × 高</span></div>
            <div><span class="cy">圓錐側面扇形</span>：弧長 ＝ <span class="red-underline">底圓周長 2πr</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 78" xmlns="http://www.w3.org/2000/svg">
            <line x1="65" y1="12" x2="35" y2="62" stroke="#111827" stroke-width="2"/>
            <line x1="65" y1="12" x2="95" y2="62" stroke="#111827" stroke-width="2"/>
            <ellipse cx="65" cy="62" rx="30" ry="8" fill="#F1F5F9" stroke="#111827" stroke-width="2"/>
            <text x="86" y="36" font-size="10.5" font-weight="800" fill="#B45309">R</text>
            <text x="76" y="65" font-size="10.5" font-weight="800" fill="#DC2626">r</text>
            <text x="122" y="42" font-size="14" font-weight="800">→</text>
            <path d="M 160 15 L 225 48 A 55 55 0 0 1 160 70 Z" fill="#F1F5F9" stroke="#111827" stroke-width="2"/>
            <text x="192" y="28" font-size="10.5" font-weight="800" fill="#B45309">R</text>
            <text x="175" y="48" font-size="10.5" font-weight="800">θ</text>
            <text x="242" y="65" font-size="10.5" font-weight="800" fill="#DC2626">弧長=2πr</text>
          </svg>
          <div class="eq-box">
            <div><span class="frac"><span class="num">θ</span><span class="den">360°</span></span> = <span class="red-mark-box"><span class="frac"><span class="num">r</span><span class="den">R</span></span></span>；側面積 = <span class="cy">π R r</span></div>
          </div>""",
        "footer_note_html": "* 速解：圓錐展開扇形「圓心角比例 ＝ r / R」，側面積直接背 πRr 秒殺！",
        "guide_html": "用「扇形弧長＝底圓周長」推導出 θ/360 = r/R，會考幾何題直接省下兩分鐘。",
        "points_list": ["n 角柱有 2n 個頂點、3n 條邊、n+2 個面。"],
        "pacing_tip": "可帶正四面體表面積與高計算（進階）。",
    },
    {
        "stage": "國中", "grade": "九下", "unit_code": "JH-9B-3", "unit_title": "九下3 國中總複習策略",
        "sort_order": 28, "badge_text": "觀念 28", "page_ref": "會考統整", "min_d": 1.5, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 幾何輔助線五大思考切入點</h1>
          <div class="board-sub">
            <div>① <span class="cy">見中點</span> → 連中線、構造中位線或倍長中線</div>
            <div>② <span class="cy">見角平分線</span> → 向兩邊作垂線或構造等腰</div>
            <div>③ <span class="cy">見直角</span> → 找畢氏定理或母子相似</div>
            <div>④ <span class="cy">見圓</span> → 連圓心到切點、作弦心距、標半徑等長</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>會考非選題得分關鍵：</div>
            <div>1. <span class="cy">寫出關鍵定理名稱</span>（如 AA 相似、畢氏定理）</div>
            <div>2. 條件標示清楚（∵ … ∴ …）</div>
            <div>3. 最後寫出「<span class="red-mark-box">答：…</span>」與單位</div>
          </div>""",
        "footer_note_html": "* 速解：幾何卡關時，把題目給的「每一個數字與條件」都回頭檢查一次有沒有用到",
        "guide_html": "總結國中三年幾何思維，讓學生面對陌生大題時有系統性的嘗試方向。",
        "points_list": ["先求穩拿基礎 18 題，再攻選擇壓軸與非選第二題。"],
        "pacing_tip": "適合九下會考衝刺班作為總複習心法。",
    },
]