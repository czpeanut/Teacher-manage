# -*- coding: utf-8 -*-
"""108 課綱高中數學（高一上～高三選修）全章節核心觀念板書庫（27 頁）"""

SH_CURRICULUM = [
    # ==================== 高一上 (G10-1) ====================
    {
        "stage": "高中", "grade": "高一上", "unit_code": "SH-10A-1", "unit_title": "高一上1 數與式",
        "sort_order": 29, "badge_text": "觀念 29", "page_ref": "高一上 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 實數性質、算幾不等式與絕對值</h1>
          <div class="board-sub">
            <div><span class="cy">算幾不等式</span>：a, b &gt; 0 → <span class="red-mark-box"><span class="frac"><span class="num">a+b</span><span class="den">2</span></span> ≥ <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">ab</span></span></span>（等號成立於 a=b）</div>
            <div><span class="cy">絕對值不等式</span>：|x − a| &lt; r → <span class="red-underline">a − r &lt; x &lt; a + r</span></div>
            <div><span class="cy">雙重根號</span>：<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">(a+b) ± 2<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">ab</span></span></span></span> = <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a</span></span> ± <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">b</span></span>（a&gt;b）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例：x &gt; 0，求 x + <span class="frac"><span class="num">9</span><span class="den">x</span></span> 最小值？</div>
            <div><span class="frac"><span class="num">x + 9/x</span><span class="den">2</span></span> ≥ <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">x · <span class="frac"><span class="num">9</span><span class="den">x</span></span></span></span> = 3 → 最小值 = <span class="red-mark-box">6</span></div>
            <div>此時 x = 9/x → <span class="cy">x = 3</span></div>
          </div>""",
        "footer_note_html": "* 速解：絕對值分段討論找「折點」；算幾不等式必須檢查「正數」與「等號是否成立」",
        "guide_html": "提醒分點公式、算幾不等式與雙重根號（記得先湊出根號前的 2）是高一第一次段考必考三本柱。",
        "points_list": ["|x−1| + |x−5| 幾何意義為到 1 與 5 距離和，最小值 4（發生在 1 ≤ x ≤ 5）。"],
        "pacing_tip": "可補充三角不等式 |a| + |b| ≥ |a + b|。",
    },
    {
        "stage": "高中", "grade": "高一上", "unit_code": "SH-10A-2", "unit_title": "高一上2 指數與對數",
        "sort_order": 30, "badge_text": "觀念 30", "page_ref": "高一上 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 對數定義與常用對數律</h1>
          <div class="board-sub">
            <div><span class="cy">互逆關係</span>：a<sup>x</sup> ＝ b ⇔ <span class="red-mark-box">log<sub>a</sub> b ＝ x</span>（a&gt;0, a≠1, b&gt;0）</div>
            <div><span class="cy">對數加減</span>：log<sub>a</sub>(MN) = log<sub>a</sub>M + log<sub>a</sub>N；log<sub>a</sub>(M/N) = log<sub>a</sub>M − log<sub>a</sub>N</div>
            <div><span class="cy">換底公式</span>：log<sub>a</sub>b ＝ <span class="red-underline"><span class="frac"><span class="num">log b</span><span class="den">log a</span></span></span>；log<sub>a</sub><sup>n</sup> b<sup>m</sup> = <span class="frac"><span class="num">m</span><span class="den">n</span></span> log<sub>a</sub>b</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 76" xmlns="http://www.w3.org/2000/svg">
            <line x1="25" y1="58" x2="145" y2="58" stroke="#111827" stroke-width="1.5"/>
            <line x1="55" y1="68" x2="55" y2="8" stroke="#111827" stroke-width="1.5"/>
            <line x1="35" y1="68" x2="130" y2="10" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3,2"/>
            <path d="M 30 53 Q 65 50 92 12" fill="none" stroke="#DC2626" stroke-width="2"/>
            <path d="M 62 68 Q 68 38 132 24" fill="none" stroke="#B45309" stroke-width="2"/>
            <text x="102" y="16" font-size="10" font-weight="800" fill="#DC2626">y=aˣ</text>
            <text x="128" y="38" font-size="10" font-weight="800" fill="#B45309">y=logₐx</text>
            <text x="235" y="28" text-anchor="middle" font-size="11" font-weight="800">log 2≈0.3010, log 3≈0.4771</text>
            <text x="235" y="48" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">2¹⁰⁰ → log=30.10 → 31位數</text>
          </svg>""",
        "footer_note_html": "* 速解：對數就是「次方」；看到底數不同先用換底公式或連鎖律相消",
        "guide_html": "強調對數「真數必大於 0、底數大於 0 且不等於 1」是解對數方程式時最常忘記驗算的限制。",
        "points_list": ["對數連鎖律：logₐb · log_b c · log_c d = logₐd。"],
        "pacing_tip": "連結指數函數 y=aˣ 與對數函數 y=logₐx 對稱於直線 y=x。",
    },
    {
        "stage": "高中", "grade": "高一上", "unit_code": "SH-10A-3", "unit_title": "高一上3 直線與圓",
        "sort_order": 31, "badge_text": "觀念 31", "page_ref": "高一上 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 直線斜率、點斜式與點到直線距離</h1>
          <div class="board-sub">
            <div><span class="cy">斜率 m</span> ＝ <span class="frac"><span class="num">y<sub>2</sub> − y<sub>1</sub></span><span class="den">x<sub>2</sub> − x<sub>1</sub></span></span>；兩線平行 <span class="cy">m<sub>1</sub>=m<sub>2</sub></span>；垂直 <span class="red-mark-box">m<sub>1</sub>·m<sub>2</sub> = −1</span></div>
            <div><span class="cy">點斜式</span>：過 (x<sub>0</sub>, y<sub>0</sub>) 斜率 m → y − y<sub>0</sub> = m(x − x<sub>0</sub>)</div>
            <div><span class="cy">點線距離</span>：d(P, L) ＝ <span class="red-underline"><span class="frac"><span class="num">|ax<sub>0</sub> + by<sub>0</sub> + c|</span><span class="den"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a<sup>2</sup> + b<sup>2</sup></span></span></span></span></span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>設 L：3x + 4y − 5 = 0，與其平行直線設為 <span class="cy">3x + 4y + k = 0</span></div>
            <div>與其垂直直線設為 <span class="cy">4x − 3y + k = 0</span></div>
            <div>兩平行線距離公式：<span class="red-mark-box"><span class="frac"><span class="num">|c<sub>1</sub> − c<sub>2</sub>|</span><span class="den"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a<sup>2</sup> + b<sup>2</sup></span></span></span></span></span></div>
          </div>""",
        "footer_note_html": "* 速解：已知對稱軸求對稱點，用「中點在線上」＋「連線斜率垂直」兩式聯立",
        "guide_html": "高一直線最核心技巧是「平行換常數、垂直係數交換加負號」，不需反覆重算斜率。",
        "points_list": ["二元一次不等式半平面：先畫邊界線，再代測試點 (0,0) 決定同側或異側。"],
        "pacing_tip": "提醒鉛直線沒有斜率，設直線時需檢查是否漏掉鉛直線解。",
    },
    {
        "stage": "高中", "grade": "高一上", "unit_code": "SH-10A-3", "unit_title": "高一上3 直線與圓",
        "sort_order": 32, "badge_text": "觀念 32", "page_ref": "高一上 Ch3", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 圓的方程式與線圓相切</h1>
          <div class="board-sub">
            <div><span class="cy">標準式</span>：(x − h)<sup>2</sup> + (y − k)<sup>2</sup> ＝ r<sup>2</sup> → 圓心 (h, k)、半徑 r</div>
            <div><span class="cy">線圓關係</span>：比較 <span class="red-mark-box">圓心到直線距離 d</span> 與半徑 r</div>
            <div>&nbsp;&nbsp;d &lt; r 兩交點；d = r <span class="red-underline">相切</span>；d &gt; r 不相交</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 105" xmlns="http://www.w3.org/2000/svg">
            <circle cx="95" cy="52" r="36" fill="none" stroke="#111827" stroke-width="2.5"/>
            <line x1="25" y1="26" x2="175" y2="26" stroke="#DC2626" stroke-width="2"/>
            <line x1="95" y1="52" x2="95" y2="26" stroke="#B45309" stroke-width="2" stroke-dasharray="3,2"/>
            <line x1="95" y1="52" x2="128" y2="26" stroke="#111827" stroke-width="1.5"/>
            <text x="86" y="42" font-size="10" font-weight="800" fill="#B45309">d</text>
            <text x="116" y="46" font-size="10" font-weight="800">r</text>
            <text x="235" y="42" text-anchor="middle" font-size="12" font-weight="800">弦長公式：</text>
            <text x="235" y="64" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">2<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">r<sup>2</sup> − d<sup>2</sup></span></span></text>
          </svg>""",
        "footer_note_html": "* 速解：過圓上一點 (x₀, y₀) 求切線：直接「拆一半代入」→ (x₀−h)(x−h)+(y₀−k)(y−k)=r²",
        "guide_html": "圓外一點求切線必有兩條，若用點斜式只算出一個斜率 m，另一條一定是鉛直線 x = x<sub>0</sub>！",
        "points_list": ["圓的一般式 x²+y²+dx+ey+f=0 需檢查配方法後 r² = (d²+e²−4f)/4 > 0。"],
        "pacing_tip": "常考題：圓上點到直線最近距離 = d − r、最遠距離 = d + r。",
    },
    {
        "stage": "高中", "grade": "高一上", "unit_code": "SH-10A-4", "unit_title": "高一上4 多項式函數",
        "sort_order": 33, "badge_text": "觀念 33", "page_ref": "高一上 Ch4", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 餘式定理、因式定理與插值</h1>
          <div class="board-sub">
            <div><span class="cy">除法原理</span>：f(x) ＝ g(x)·q(x) + r(x)（deg r &lt; deg g）</div>
            <div><span class="cy">餘式定理</span>：f(x) 除以 (ax − b) 的餘式 ＝ <span class="red-mark-box">f(b/a)</span></div>
            <div><span class="cy">因式定理</span>：(x − α) 整除 f(x) ⇔ <span class="red-underline">f(α) = 0</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>經典題：f(x) 除以 (x−1) 餘 3，除以 (x−2) 餘 5</div>
            <div>求除以 (x−1)(x−2) 的餘式 <span class="cy">ax + b</span>？</div>
            <div>f(1) = a + b = 3；f(2) = 2a + b = 5 → <span class="red-mark-box">2x + 1</span></div>
          </div>""",
        "footer_note_html": "* 速解：除式是二次多項式，餘式一律先假設成一次式 ax + b！",
        "guide_html": "強調除法原理「把商式 q(x) 消掉」的精神：令除式等於 0 的 x 值代入，就能直接鎖定餘式。",
        "points_list": ["綜合除法可連續除以 (x−c) 轉成泰勒展開式 a(x−c)³+b(x−c)²+...。"],
        "pacing_tip": "三次多項式近似值：看最低次項（x−c）係數決定局部斜率。",
    },
    {
        "stage": "高中", "grade": "高一上", "unit_code": "SH-10A-4", "unit_title": "高一上4 多項式函數",
        "sort_order": 34, "badge_text": "觀念 34", "page_ref": "高一上 Ch4", "min_d": 1.5, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 三次函數對稱中心與高次不等式</h1>
          <div class="board-sub">
            <div><span class="cy">對稱中心配方</span>：f(x) = a(x−h)<sup>3</sup> + p(x−h) + k → 中心 <span class="red-mark-box">(h, k)</span></div>
            <div><span class="cy">高次不等式</span>：分解因式 → 畫數線「<span class="red-underline">右正起頭、奇穿偶不穿</span>」</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 75" xmlns="http://www.w3.org/2000/svg">
            <line x1="25" y1="42" x2="295" y2="42" stroke="#111827" stroke-width="2"/>
            <path d="M 45 14 Q 68 42 85 52 Q 115 65 145 42 Q 175 65 215 42 Q 245 18 275 12" fill="none" stroke="#DC2626" stroke-width="2.5"/>
            <circle cx="85" cy="42" r="3.5" fill="#111827"/>
            <circle cx="145" cy="42" r="3.5" fill="#B45309"/>
            <circle cx="215" cy="42" r="3.5" fill="#111827"/>
            <text x="85" y="68" text-anchor="middle" font-size="11" font-weight="800">1</text>
            <text x="145" y="68" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">2(偶彈)</text>
            <text x="215" y="68" text-anchor="middle" font-size="11" font-weight="800">4</text>
            <text x="265" y="28" text-anchor="middle" font-size="10.5" font-weight="800" fill="#DC2626">右正起頭</text>
          </svg>
          <div class="eq-box">
            <div>解 (x−1)(x−2)<sup>2</sup>(x−4)≤0 → <span class="red-mark-box">1 ≤ x ≤ 4</span>；分式用 A·B≥0 且 B≠0</div>
          </div>""",
        "footer_note_html": "* 速解：分式不等式絕對不可直接乘掉分母（正負未知），改為 A·B 與 B≠0！",
        "guide_html": "穿針引線法要注意「所有 (x − α) 的 x 係數要先調成正的」，以及「偶次方根點在 ≥0 / ≤0 時是否要納入」。",
        "points_list": ["恆正的二次因式（a>0 且 D<0）可直接約掉不影響不等號。"],
        "pacing_tip": "三次函數對稱中心橫坐標 h = −b/(3a)。",
    },
    # ==================== 高一下 (G10-2) ====================
    {
        "stage": "高中", "grade": "高一下", "unit_code": "SH-10B-1", "unit_title": "高一下1 數列與級數",
        "sort_order": 35, "badge_text": "觀念 35", "page_ref": "高一下 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># Σ 級數公式、遞迴與數學歸納法</h1>
          <div class="board-sub">
            <div>① <span class="cy">Σ k</span> = <span class="frac"><span class="num">n(n+1)</span><span class="den">2</span></span>；<span class="cy">Σ k<sup>2</sup></span> = <span class="red-mark-box"><span class="frac"><span class="num">n(n+1)(2n+1)</span><span class="den">6</span></span></span></div>
            <div>② <span class="cy">Σ k<sup>3</sup></span> = [<span class="frac"><span class="num">n(n+1)</span><span class="den">2</span></span>]<sup>2</sup></div>
            <div>③ <span class="cy">數學歸納法</span>：驗 n=1 成立 → 設 n=k 成立 → 證 <span class="red-underline">n=k+1 成立</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>遞迴求一般項（累加消去）：a<sub>n+1</sub> = a<sub>n</sub> + 2n</div>
            <div>a<sub>n</sub> − a<sub>1</sub> = <span class="op-stack"><span class="op-sup">n−1</span><span class="op-main">Σ</span><span class="op-sub">k=1</span></span> 2k = n(n−1)</div>
            <div>等比級數和 S<sub>n</sub> = <span class="red-mark-box"><span class="frac"><span class="num">a<sub>1</sub>(r<sup>n</sup> − 1)</span><span class="den">r − 1</span></span></span>（r ≠ 1）</div>
          </div>""",
        "footer_note_html": "* 速解：由 Sₙ 求 aₙ：當 n ≥ 2 時 aₙ = Sₙ − Sₙ₋₁；n=1 時單獨驗算 a₁ = S₁",
        "guide_html": "提醒學生背熟 Σk<sup>2</sup> 公式，並示範分項對消（1/[k(k+1)] = 1/k − 1/(k+1)）。",
        "points_list": ["複利公式：本利和 = 本金 × (1 + r)ⁿ。"],
        "pacing_tip": "可帶一題「aₙ₊₁ = 2aₙ + 3」特徵根平移成等比數列（進階）。",
    },
    {
        "stage": "高中", "grade": "高一下", "unit_code": "SH-10B-2", "unit_title": "高一下2 排列組合",
        "sort_order": 36, "badge_text": "觀念 36", "page_ref": "高一下 Ch2", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 排列 P、組合 C 與重複組合 H</h1>
          <div class="board-sub">
            <div><span class="cy">排列 P(n,k)</span>：選出且<span class="red-underline">有順序</span> ＝ n! / (n−k)!</div>
            <div><span class="cy">組合 C(n,k)</span>：選出<span class="red-underline">無順序</span> ＝ n! / [k!(n−k)!]</div>
            <div><span class="cy">重複組合 H(n,k)</span> ＝ <span class="red-mark-box">C(n + k − 1, k)</span>（非負整數解）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>相鄰問題 → 「<span class="cy">綁在一起</span>」先排再內部排列</div>
            <div>不相鄰問題 → 「<span class="cy">先排其他再插空位</span>」</div>
            <div>不定方程 x + y + z = 10 非負整數解：H(3, 10) = <span class="red-mark-box">C(12, 10) = 66</span></div>
          </div>""",
        "footer_note_html": "* 速解：看到「正整數解 (≥1)」先各發 1 個給每個人，剩下再做 H！",
        "guide_html": "用「先選人再排座位」區分 C 與 P，並用「隔板法」解釋為什麼 H(n,k) = C(n+k−1, k)。",
        "points_list": ["巴斯卡定理：C(n, k) + C(n, k+1) = C(n+1, k+1)；二項式定理通項 C(n,k) aⁿ⁻ᵏ bᵏ。"],
        "pacing_tip": "提醒排容原理（至少／都不）：全 − 至少一缺。",
    },
    {
        "stage": "高中", "grade": "高一下", "unit_code": "SH-10B-3", "unit_title": "高一下3 機率與貝氏定理",
        "sort_order": 37, "badge_text": "觀念 37", "page_ref": "高一下 Ch3", "min_d": 1.2, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 條件機率、獨立事件與貝氏定理</h1>
          <div class="board-sub">
            <div><span class="cy">條件機率</span>：P(A | B) ＝ <span class="red-mark-box"><span class="frac"><span class="num">P(A ∩ B)</span><span class="den">P(B)</span></span></span>（樣本空間縮小成 B）</div>
            <div><span class="cy">獨立事件</span>：P(A ∩ B) ＝ <span class="red-underline">P(A) · P(B)</span></div>
            <div><span class="cy">期望值</span>：E(X) ＝ Σ x<sub>i</sub> · P(X = x<sub>i</sub>)（具線性性質）</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 82" xmlns="http://www.w3.org/2000/svg">
            <circle cx="30" cy="41" r="4" fill="#111827"/>
            <line x1="30" y1="41" x2="120" y2="20" stroke="#111827" stroke-width="2"/>
            <line x1="30" y1="41" x2="120" y2="62" stroke="#111827" stroke-width="2"/>
            <line x1="120" y1="20" x2="225" y2="12" stroke="#DC2626" stroke-width="2"/>
            <line x1="120" y1="20" x2="225" y2="30" stroke="#94A3B8" stroke-width="1.5"/>
            <line x1="120" y1="62" x2="225" y2="52" stroke="#B45309" stroke-width="2"/>
            <line x1="120" y1="62" x2="225" y2="72" stroke="#94A3B8" stroke-width="1.5"/>
            <text x="120" y="13" text-anchor="middle" font-size="10.5" font-weight="800">因 B₁</text>
            <text x="120" y="76" text-anchor="middle" font-size="10.5" font-weight="800">因 B₂</text>
            <text x="262" y="15" font-size="10.5" font-weight="800" fill="#DC2626">→ 果 A (分子)</text>
            <text x="262" y="55" font-size="10.5" font-weight="800" fill="#B45309">→ 果 A (分母相加)</text>
          </svg>""",
        "footer_note_html": "* 速解：互斥（不能同時發生 P(A∩B)=0）與獨立（互不影響）是完全不同的概念！",
        "guide_html": "醫學快篩偽陽性（貝氏定理）是 108 課綱素養必考題，用 10000 人列聯表講解比背公式清楚十倍。",
        "points_list": ["條件機率問法：「已知…的條件下，求…的機率」。"],
        "pacing_tip": "強調獨立事件若 P(A)>0, P(B)>0，則 A 與 B 絕不互斥。",
    },
    {
        "stage": "高中", "grade": "高一下", "unit_code": "SH-10B-4", "unit_title": "高一下4 數據分析",
        "sort_order": 38, "badge_text": "觀念 38", "page_ref": "高一下 Ch4", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 標準差、相關係數與迴歸直線</h1>
          <div class="board-sub">
            <div><span class="cy">線性調整 y = ax + b</span>：μ_y = aμ_x + b；<span class="red-mark-box">σ_y = |a| σ_x</span></div>
            <div><span class="cy">相關係數 r</span>：−1 ≤ r ≤ 1（衡量線性相關強弱）</div>
            <div><span class="cy">最小平方法迴歸直線</span>：必過 <span class="red-underline">(μ_x, μ_y)</span>，斜率 m = r · (σ_y / σ_x)</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>標準差計算快捷式：σ = <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body"><span class="frac"><span class="num">Σx<sub>i</sub><sup>2</sup></span><span class="den">n</span></span> − μ<sup>2</sup></span></span></div>
            <div>標準化數據 z<sub>i</sub> = <span class="frac"><span class="num">x<sub>i</sub> − μ</span><span class="den">σ</span></span> → 新平均 0、新標準差 1</div>
            <div>r 不受正向伸縮平移影響（若 a, c 異號則 r 變號）</div>
          </div>""",
        "footer_note_html": "* 速解：迴歸直線點斜式 y − μ_y = r(σ_y/σ_x)(x − μ_x)，必過兩平均數交點！",
        "guide_html": "提醒學生：相關係數 r 是對稱的，但迴歸直線「y 對 x」與「x 對 y」斜率不是倒數（除非 |r|=1）。",
        "points_list": ["r = 0 只代表「無直線相關」，可能有拋物線等非線性關係。"],
        "pacing_tip": "用數據平移不改標準差說明 +b 對 σ 無影響。",
    },
    {
        "stage": "高中", "grade": "高一下", "unit_code": "SH-10B-5", "unit_title": "高一下5 三角比",
        "sort_order": 39, "badge_text": "觀念 39", "page_ref": "高一下 Ch5", "min_d": 1.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 廣義角三角比、正弦與餘弦定理</h1>
          <div class="board-sub">
            <div><span class="cy">象限正負</span>：一全正、二 sin、三 tan、四 cos（「才」）</div>
            <div><span class="cy">正弦定理</span>：<span class="frac"><span class="num">a</span><span class="den">sinA</span></span> = <span class="frac"><span class="num">b</span><span class="den">sinB</span></span> = <span class="frac"><span class="num">c</span><span class="den">sinC</span></span> = <span class="red-mark-box">2R</span></div>
            <div><span class="cy">餘弦定理</span>：<span class="red-underline">c<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup> − 2ab cosC</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 75" xmlns="http://www.w3.org/2000/svg">
            <line x1="30" y1="38" x2="150" y2="38" stroke="#111827" stroke-width="2"/>
            <line x1="90" y1="6" x2="90" y2="70" stroke="#111827" stroke-width="2"/>
            <text x="122" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">一: 全(+)</text>
            <text x="58" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">二: sin(+)</text>
            <text x="58" y="58" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">三: tan(+)</text>
            <text x="122" y="58" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">四: cos(+)</text>
            <text x="235" y="28" text-anchor="middle" font-size="11.5" font-weight="800">面積 = ½ ab sinC</text>
            <text x="235" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">cosC = (a²+b²−c²)/(2ab)</text>
          </svg>""",
        "footer_note_html": "* 速解：已知「兩角一邊」或「外接圓」用正弦；已知「三邊」或「兩邊一夾角」用餘弦",
        "guide_html": "把廣義角座標定義（sin=y/r, cos=x/r）講清楚，學生就不會忘記 90°, 180° 的三角比數值。",
        "points_list": ["海龍公式：△ = √[s(s−a)(s−b)(s−c)]，其中 s = (a+b+c)/2。"],
        "pacing_tip": "測量應用題務必先畫出「仰角／俯角／方位角」立體示意圖。",
    },
    # ==================== 高二上 (G11-1) ====================
    {
        "stage": "高中", "grade": "高二上", "unit_code": "SH-11A-1", "unit_title": "高二上1 三角函數",
        "sort_order": 40, "badge_text": "觀念 40", "page_ref": "高二上 Ch1", "min_d": 1.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 弧度制、扇形與三角函數圖形</h1>
          <div class="board-sub">
            <div><span class="cy">弧度換算</span>：π 弧度 ＝ <span class="red-mark-box">180°</span>（1 弧度 ≈ 57.3°）</div>
            <div><span class="cy">扇形公式</span>：弧長 s = rθ；面積 A = <span class="red-underline">1/2 r<sup>2</sup>θ = 1/2 rs</span></div>
            <div><span class="cy">週期伸縮</span>：y = A sin(Bx + C) + D → 週期 <span class="cy">2π / |B|</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 95" xmlns="http://www.w3.org/2000/svg">
            <line x1="20" y1="50" x2="300" y2="50" stroke="#111827" stroke-width="1.5"/>
            <path d="M 30 50 Q 65 10 100 50 T 170 50 T 240 50" fill="none" stroke="#DC2626" stroke-width="2.5"/>
            <text x="100" y="72" text-anchor="middle" font-size="11" font-weight="800">π</text>
            <text x="170" y="72" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">2π (週期)</text>
            <text x="270" y="32" font-size="11" font-weight="800">振幅 |A|</text>
          </svg>""",
        "footer_note_html": "* 速解：比大小（如 sin1, sin2, sin3）一律轉成「第一象限角」再比較！",
        "guide_html": "提醒學生計算機與題目若沒寫「°」，角度單位就是弧度（如 sin 2 是第二象限角 114.6°）。",
        "points_list": ["tan(Bx) 週期是 π / |B|；sin x 與 cos x 週期是 2π / |B|。"],
        "pacing_tip": "常用實根個數題型：畫 y = sin x 與直線 y = kx 數交點。",
    },
    {
        "stage": "高中", "grade": "高二上", "unit_code": "SH-11A-1", "unit_title": "高二上1 三角函數",
        "sort_order": 41, "badge_text": "觀念 41", "page_ref": "高二上 Ch1", "min_d": 1.5, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 和差角、倍角與正餘弦疊合</h1>
          <div class="board-sub">
            <div><span class="cy">和角公式</span>：sin(α±β) = sinαcosβ ± cosαsinβ</div>
            <div>&nbsp;&nbsp;cos(α±β) = cosαcosβ ∓ sinαsinβ</div>
            <div><span class="cy">二倍角</span>：cos2θ = 2cos<sup>2</sup>θ − 1 = 1 − 2sin<sup>2</sup>θ</div>
            <div><span class="cy">疊合極值</span>：a sinθ + b cosθ ＝ <span class="red-mark-box"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a<sup>2</sup>+b<sup>2</sup></span></span> sin(θ+φ)</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例：求 y = 3 sin x + 4 cos x + 2 的最大值？</div>
            <div>振幅 = <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">3<sup>2</sup> + 4<sup>2</sup></span></span> = <span class="cy">5</span></div>
            <div>最大値 = 5 + 2 = <span class="red-mark-box">7</span>；最小值 = −5 + 2 = <span class="red-mark-box">−3</span></div>
          </div>""",
        "footer_note_html": "* 速解：降次公式 sin²θ = (1−cos2θ)/2、cos²θ = (1+cos2θ)/2（微積分必用）",
        "guide_html": "口訣記憶：sin 和角「正餘餘正（同號）」、cos 和角「餘餘正正（反號）」。",
        "points_list": ["若 θ 有範圍限制求疊合極值，務必寫出輔助角 φ 的位置再畫單位圓。"],
        "pacing_tip": "可延伸 tan(α+β) 求兩直線夾角。",
    },
    {
        "stage": "高中", "grade": "高二上", "unit_code": "SH-11A-2", "unit_title": "高二上2 指對數函數與應用",
        "sort_order": 42, "badge_text": "觀念 42", "page_ref": "高二上 Ch2", "min_d": 1.2, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 指對數函數圖形與不等式</h1>
          <div class="board-sub">
            <div><span class="cy">底數 a &gt; 1</span>：嚴格遞增（a 越大越陡）</div>
            <div><span class="cy">0 &lt; a &lt; 1</span>：嚴格遞減（解不等式時<span class="red-mark-box">方向要反轉</span>！）</div>
            <div><span class="cy">凹向性</span>：y = a<sup>x</sup> 凹向上；y = log<sub>a</sub>x (a&gt;1) 凹向下</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>解 (0.5)<sup>x</sup> &gt; (0.5)<sup>3</sup>：因底數 0.5 &lt; 1 → <span class="red-mark-box">x &lt; 3</span></div>
            <div>解 log<sub>2</sub>(x−1) &lt; 3：先顧真數 <span class="cy">x − 1 &gt; 0</span> 且 x − 1 &lt; 8</div>
            <div>合併得 <span class="red-mark-box">1 &lt; x &lt; 9</span></div>
          </div>""",
        "footer_note_html": "* 速解：解對數不等式「第一步永遠先寫真數 > 0」，最後再交集！",
        "guide_html": "數A 與數B 共同必考：半衰期、分貝、芮氏地震規模、pH 值等生活化對數模型。",
        "points_list": ["圖形恆過定點：y = aˣ 過 (0, 1)；y = logₐx 過 (1, 0)。"],
        "pacing_tip": "可用 y = 2ˣ 與 y = 3ˣ 在 x=0 兩側的上下位置交叉點加深印象。",
    },
    {
        "stage": "高中", "grade": "高二上", "unit_code": "SH-11A-3", "unit_title": "高二上3 平面向量",
        "sort_order": 43, "badge_text": "觀念 43", "page_ref": "高二上 Ch3", "min_d": 1.2, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 平面向量線性組合、內積與柯西</h1>
          <div class="board-sub">
            <div><span class="cy">內積定義</span>：u·v = |u||v|cosθ ＝ <span class="red-mark-box">x<sub>1</sub>x<sub>2</sub> + y<sub>1</sub>y<sub>2</sub></span></div>
            <div><span class="cy">垂直判定</span>：u ⊥ v ⇔ <span class="red-underline">u·v = 0</span></div>
            <div><span class="cy">柯西不等式</span>：(a<sub>1</sub><sup>2</sup>+a<sub>2</sub><sup>2</sup>)(b<sub>1</sub><sup>2</sup>+b<sub>2</sub><sup>2</sup>) ≥ <span class="red-mark-box">(a<sub>1</sub>b<sub>1</sub>+a<sub>2</sub>b<sub>2</sub>)<sup>2</sup></span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 68" xmlns="http://www.w3.org/2000/svg">
            <line x1="35" y1="54" x2="180" y2="54" stroke="#111827" stroke-width="2.5"/>
            <line x1="35" y1="54" x2="125" y2="14" stroke="#B45309" stroke-width="2.5"/>
            <line x1="125" y1="14" x2="125" y2="54" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3,2"/>
            <line x1="35" y1="54" x2="125" y2="54" stroke="#DC2626" stroke-width="3.5"/>
            <text x="72" y="28" font-size="11" font-weight="800" fill="#B45309">u</text>
            <text x="165" y="48" font-size="11" font-weight="800">v</text>
            <text x="80" y="66" text-anchor="middle" font-size="10.5" font-weight="800" fill="#DC2626">正射影</text>
            <text x="250" y="30" text-anchor="middle" font-size="11" font-weight="800">共線：α + β = 1</text>
            <text x="250" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">面積 = ½|x₁y₂−x₂y₁|</text>
          </svg>
          <div class="eq-box">
            <div>正射影 = <span class="frac"><span class="num">u·v</span><span class="den">|v|<sup>2</sup></span></span> v；面積 = <span class="red-mark-box">½ <span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">|u|<sup>2</sup>|v|<sup>2</sup>−(u·v)<sup>2</sup></span></span></span></div>
          </div>""",
        "footer_note_html": "* 速解：向量拆解「頭尾相接（AB = OB − OA）」，看到平方求極值用柯西",
        "guide_html": "平面向量是連結幾何與線性代數的關鍵，特別強調正射影公式不要背錯分母（是 |v|<sup>2</sup>）。",
        "points_list": ["若 α ≥ 0, β ≥ 0 且 α + β ≤ 1，點 P 落在 △OAB 內部及邊界。"],
        "pacing_tip": "數A 必考：線性組合在平行四邊形／三角形內的區域面積計算。",
    },
    {
        "stage": "高中", "grade": "高二上", "unit_code": "SH-11A-3", "unit_title": "高二上3 平面向量",
        "sort_order": 44, "badge_text": "觀念 44", "page_ref": "高二上 Ch3", "min_d": 1.5, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 二階行列式與克拉瑪公式</h1>
          <div class="board-sub">
            <div><span class="cy">二階行列式</span>：<span class="det"><span>a</span><span>b</span><span>c</span><span>d</span></span> ＝ <span class="red-mark-box">ad − bc</span></div>
            <div><span class="cy">幾何意義</span>：兩向量張成的平行四邊形「有向面積」</div>
            <div><span class="cy">克拉瑪公式</span>：x = Δ<sub>x</sub> / Δ，y = Δ_y / Δ（當 <span class="red-underline">Δ ≠ 0</span> 唯一解）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>當 Δ = 0 時的兩線關係：</div>
            <div>① Δ<sub>x</sub> = Δ_y = 0 → 兩線<span class="cy">重合</span>（無限多解，須驗係數比）</div>
            <div>② Δ<sub>x</sub> 或 Δ_y ≠ 0 → 兩線<span class="red-mark-box">平行</span>（無解）</div>
          </div>""",
        "footer_note_html": "* 速解：Δ = 0 且 Δₓ = 0 不保證一定無限多解（三維時可能平行），二維直接比係數最穩",
        "guide_html": "將聯立方程式的解與平行四邊形面積結合，為下學期矩陣與三階行列式鋪路。",
        "points_list": ["行列式性質：兩列互換變號；某列乘 k 倍加到另一列值不變。"],
        "pacing_tip": "提醒齊次方程組（常數項全為 0）有非零解的條件是 Δ = 0。",
    },
    # ==================== 高二下 (G11-2) ====================
    {
        "stage": "高中", "grade": "高二下", "unit_code": "SH-11B-1", "unit_title": "高二下1 空間向量",
        "sort_order": 45, "badge_text": "觀念 45", "page_ref": "高二下 Ch1", "min_d": 1.5, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 空間概念與三垂線定理</h1>
          <div class="board-sub">
            <div><span class="cy">決定平面四條件</span>：不共線三點、線與線外一點、兩相交線、兩平行線</div>
            <div><span class="cy">三垂線定理</span>：PA ⊥ 平面 E，AB ⊥ 直線 L → <span class="red-mark-box">PB ⊥ L</span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 105" xmlns="http://www.w3.org/2000/svg">
            <polygon points="30,85 210,85 270,50 90,50" fill="#F1F5F9" stroke="#111827" stroke-width="2"/>
            <line x1="175" y1="60" x2="225" y2="80" stroke="#111827" stroke-width="2.5"/>
            <line x1="115" y1="15" x2="115" y2="70" stroke="#111827" stroke-width="2.5"/>
            <line x1="115" y1="70" x2="195" y2="68" stroke="#B45309" stroke-width="2" stroke-dasharray="4,2"/>
            <line x1="115" y1="15" x2="195" y2="68" stroke="#DC2626" stroke-width="2.5"/>
            <text x="103" y="20" font-size="11" font-weight="800">P</text>
            <text x="103" y="75" font-size="11" font-weight="800">A</text>
            <text x="200" y="64" font-size="11" font-weight="800" fill="#DC2626">B</text>
            <text x="232" y="82" font-size="11" font-weight="800">L</text>
          </svg>""",
        "footer_note_html": "* 速解：求空間兩面角，先找「交線 L」，從兩面各作一條垂直於 L 的線夾角即為所求",
        "guide_html": "建立空間三維坐標與立體幾何的垂直觀念，三垂線定理在正四面體與長方體題型極常用。",
        "points_list": ["歪斜線定義：空間中「既不平行也不相交」的兩直線。"],
        "pacing_tip": "正四面體邊長 a：高 = √6/3 a、兩面角 cosθ = 1/3。",
    },
    {
        "stage": "高中", "grade": "高二下", "unit_code": "SH-11B-1", "unit_title": "高二下1 空間向量",
        "sort_order": 46, "badge_text": "觀念 46", "page_ref": "高二下 Ch1", "min_d": 1.5, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 空間外積、平行六面體與四面體體積</h1>
          <div class="board-sub">
            <div><span class="cy">外積 u × v</span>：同時<span class="red-mark-box">垂直於 u 與 v</span> 的向量（長度 = 平行四邊形面積）</div>
            <div><span class="cy">平行六面體體積</span> ＝ <span class="red-underline">| (u × v) · w |</span>（即三階行列式絕對值）</div>
            <div><span class="cy">四面體體積</span> ＝ <span class="red-mark-box">1/6</span> × 平行六面體體積</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>外積算式（寫兩遍掐頭去尾交叉相減）：</div>
            <div>u = (a<sub>1</sub>, a<sub>2</sub>, a<sub>3</sub>), v = (b<sub>1</sub>, b<sub>2</sub>, b<sub>3</sub>)</div>
            <div>u × v = (a<sub>2</sub>b<sub>3</sub>−a<sub>3</sub>b<sub>2</sub>, a<sub>3</sub>b<sub>1</sub>−a<sub>1</sub>b<sub>3</sub>, a<sub>1</sub>b<sub>2</sub>−a<sub>2</sub>b<sub>1</sub>)</div>
            <div>三角形面積 = <span class="cy">1/2 |u × v|</span></div>
          </div>""",
        "footer_note_html": "* 速解：三向量共平面 ⇔ 三階行列式值 = 0（平行六面體體積為 0）",
        "guide_html": "外積的「寫兩遍掐頭去尾法」最不容易算錯正負號，務必現場帶算一次。",
        "points_list": ["外積不滿足交換律：u × v = −(v × u)。"],
        "pacing_tip": "提醒空間內積與柯西不等式與平面完全相同，只是多加 z 分量。",
    },
    {
        "stage": "高中", "grade": "高二下", "unit_code": "SH-11B-2", "unit_title": "高二下2 空間中的平面與直線",
        "sort_order": 47, "badge_text": "觀念 47", "page_ref": "高二下 Ch2", "min_d": 1.5, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 空間平面法向量與直線參數式</h1>
          <div class="board-sub">
            <div><span class="cy">平面方程式</span>：法向量 n=(a,b,c) → ax + by + cz = d</div>
            <div><span class="cy">直線參數式</span>：過 (x<sub>0</sub>,y<sub>0</sub>,z<sub>0</sub>) 方向向量 v=(l,m,n)</div>
            <div>&nbsp;&nbsp;x = x<sub>0</sub> + lt, y = y<sub>0</sub> + mt, z = z<sub>0</sub> + nt（<span class="red-mark-box">t ∈ ℝ</span>）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>點到平面距離：<span class="red-mark-box"><span class="frac"><span class="num">|ax<sub>0</sub> + by<sub>0</sub> + cz<sub>0</sub> − d|</span><span class="den"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">a<sup>2</sup> + b<sup>2</sup> + c<sup>2</sup></span></span></span></span></span></div>
            <div>求線與面交點：將直線<span class="cy">參數式代入平面</span>解 t</div>
            <div>求點在平面投影點：設過該點、以 n 為方向之參數式</div>
          </div>""",
        "footer_note_html": "* 速解：空間中直線沒有「ax+by+cz=d」的單一方程式，必須用參數式或兩面式！",
        "guide_html": "數A 核心重頭戲：所有「點到線距離、歪斜線公垂線與距離、投影點」都能靠參數式配方法解決。",
        "points_list": ["兩歪斜線距離公式：|(P₁P₂) · (v₁×v₂)| / |v₁×v₂|。"],
        "pacing_tip": "強調兩平面交線的方向向量 = n₁ × n₂。",
    },
    {
        "stage": "高中", "grade": "高二下", "unit_code": "SH-11B-3", "unit_title": "高二下3 矩陣",
        "sort_order": 48, "badge_text": "觀念 48", "page_ref": "高二下 Ch3", "min_d": 1.2, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 矩陣乘法、二階反方陣與轉移矩陣</h1>
          <div class="board-sub">
            <div><span class="cy">矩陣乘法</span>：(m×n) · (n×p) = (m×p)，<span class="red-underline">AB ≠ BA</span>（無交換律）</div>
            <div><span class="cy">二階反方陣</span>：A<sup>−1</sup> = <span class="red-mark-box"><span class="frac"><span class="num">1</span><span class="den">ad−bc</span></span> <span class="mat"><span>d</span><span>−b</span><span>−c</span><span>a</span></span></span>（主對調、副變號）</div>
            <div><span class="cy">轉移矩陣</span>：各行元素 ≥ 0 且<span class="cy">每行總和 = 1</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>轉移矩陣穩定態：<span class="red-mark-box">M · X = X</span>（且元素和 = 1）</div>
            <div>幾何意義：det(A) 為平面線性變換後的<span class="cy">面積伸縮倍率</span></div>
            <div>旋轉矩陣 R(θ) = <span class="mat"><span>cosθ</span><span>−sinθ</span><span>sinθ</span><span>cosθ</span></span></div>
          </div>""",
        "footer_note_html": "* 速解：鏡射矩陣與旋轉矩陣差別在行列式值：旋轉 det=+1；鏡射 det=−1",
        "guide_html": "數A/數B 共同必考「馬可夫轉移矩陣穩定態」，提醒題意表格轉矩陣時「從哪裡(行) 到 哪裡(列)」不要轉置錯。",
        "points_list": ["矩陣沒有消去律：AB = AC 且 A≠0，不能直接消掉 A（除非 A 可逆）。"],
        "pacing_tip": "可練習線性變換將單位正方形變換成平行四邊形面積。",
    },
    {
        "stage": "高中", "grade": "高二下", "unit_code": "SH-11B-4", "unit_title": "高二下4 圓錐曲線（數B/補充）",
        "sort_order": 49, "badge_text": "觀念 49", "page_ref": "高二下 Ch4", "min_d": 1.5, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 拋物線、橢圓與雙曲線定義</h1>
          <div class="board-sub">
            <div>① <span class="cy">拋物線</span>：到焦點 F 與準線 L <span class="red-mark-box">等距</span>（PF = d(P, L)）</div>
            <div>② <span class="cy">橢圓</span>：到兩焦點距離<span class="red-underline">和 = 2a</span>（a<sup>2</sup> = b<sup>2</sup> + c<sup>2</sup>）</div>
            <div>③ <span class="cy">雙曲線</span>：到兩焦點距離<span class="red-underline">差絕對值 = 2a</span>（c<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup>）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>橢圓正焦弦長 ＝ <span class="cy">2b<sup>2</sup> / a</span>（a 最大）</div>
            <div>雙曲線漸近線：將右邊 1 改成 <span class="red-mark-box">0</span> 因式分解！</div>
            <div>離心率 e = c / a：橢圓 &lt; 1、拋物 = 1、雙曲 &gt; 1</div>
          </div>""",
        "footer_note_html": "* 速解：橢圓「a 最大（a²=b²+c²）」；雙曲線「c 最大（c²=a²+b²）」，切勿搞混！",
        "guide_html": "從平面截圓錐與動點幾何定義切入，記住「a, b, c 三角形關係」就能解決 80% 圓錐曲線題目。",
        "points_list": ["雙曲線兩焦點距離差若等於 2c，圖形退化成兩射線；小於 2c 才對嗎？(應是 2a < 2c)。"],
        "pacing_tip": "高二數B 著重圓錐截痕與日常光學反射性質。",
    },
    # ==================== 高三選修 (G12) ====================
    {
        "stage": "高中", "grade": "高三選修", "unit_code": "SH-12-1", "unit_title": "高三選修1 極限與無窮級數",
        "sort_order": 50, "badge_text": "觀念 50", "page_ref": "選修上 Ch1", "min_d": 2.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 數列極限、夾擠定理與函數連續</h1>
          <div class="board-sub">
            <div><span class="cy">無窮等比級數收斂</span>：−1 &lt; r &lt; 1 → 和 S ＝ <span class="red-mark-box"><span class="frac"><span class="num">a<sub>1</sub></span><span class="den">1 − r</span></span></span></div>
            <div><span class="cy">夾擠定理</span>：a<sub>n</sub> ≤ b<sub>n</sub> ≤ c<sub>n</sub> 且 lim a<sub>n</sub> = lim c<sub>n</sub> = L → lim b<sub>n</sub> = L</div>
            <div><span class="cy">函數連續</span>：左極限 ＝ 右極限 ＝ <span class="red-underline">f(a) 函數值</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>分式極限（∞/∞ 型）看分子分母<span class="cy">最高次方</span>：</div>
            <div><span class="op-stack"><span class="op-main">lim</span><span class="op-sub">n→∞</span></span> <span class="frac"><span class="num">3n<sup>2</sup> + 5n</span><span class="den">2n<sup>2</sup> − 1</span></span> ＝ <span class="red-mark-box"><span class="frac"><span class="num">3</span><span class="den">2</span></span></span></div>
            <div>中間值定理：f(a)·f(b) &lt; 0 且連續 → (a,b) 內至少一實根</div>
          </div>""",
        "footer_note_html": "* 速解：0/0 型極限先「因式分解約掉 0 因子」或「分子有理化」",
        "guide_html": "提醒無窮等比「數列」收斂條件是 −1 < r ≤ 1（含 1），但無窮等比「級數」收斂必須 −1 < r < 1（不含 1）。",
        "points_list": ["常見 0.999… = 9/9 = 1 即為無窮等比級數和。"],
        "pacing_tip": "可預告分式 0/0 型極限就是導數定義的前身。",
    },
    {
        "stage": "高中", "grade": "高三選修", "unit_code": "SH-12-2", "unit_title": "高三選修2 微分與函數極值",
        "sort_order": 51, "badge_text": "觀念 51", "page_ref": "選修上 Ch2", "min_d": 2.0, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 導數定義、切線斜率與微分公式</h1>
          <div class="board-sub">
            <div><span class="cy">導數定義</span>：f'(a) = <span class="op-stack"><span class="op-main">lim</span><span class="op-sub">x→a</span></span> <span class="frac"><span class="num">f(x) − f(a)</span><span class="den">x − a</span></span>（即切線斜率）</div>
            <div><span class="cy">冪次微分</span>：(x<sup>n</sup>)' ＝ <span class="red-mark-box">n · x<sup>n−1</sup></span></div>
            <div><span class="cy">乘法／連鎖律</span>：(fg)' = f'g + fg'；[f(g(x))]' = <span class="red-underline">f'(g(x))·g'(x)</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>例：求 f(x) = (2x + 1)<sup>3</sup> 在 x = 1 的切線斜率？</div>
            <div>f'(x) = 3(2x + 1)<sup>2</sup> · <span class="cy">2</span> = 6(2x + 1)<sup>2</sup></div>
            <div>f'(1) = 6 × 9 = <span class="red-mark-box">54</span></div>
          </div>""",
        "footer_note_html": "* 速解：過「曲線外一點」求切線，先設「切點為 (t, f(t))」再用兩點斜率等於 f'(t)！",
        "guide_html": "數甲必考「可微必連續，但連續不一定可微（如尖點 |x| 在 x=0）」，並用極限定義練習變形題。",
        "points_list": ["連鎖律最常忘記乘以「內層函數的微分 g'(x)」。"],
        "pacing_tip": "順帶示範羅必達法則（限 0/0 或 ∞/∞ 驗算使用）。",
    },
    {
        "stage": "高中", "grade": "高三選修", "unit_code": "SH-12-2", "unit_title": "高三選修2 微分與函數極值",
        "sort_order": 52, "badge_text": "觀念 52", "page_ref": "選修上 Ch2", "min_d": 2.2, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 遞增減、極值、凹向與反曲點</h1>
          <div class="board-sub">
            <div><span class="cy">一階導數 f'(x)</span>：&gt;0 遞增、&lt;0 遞減、=0 找<span class="red-mark-box">臨界點</span></div>
            <div><span class="cy">二階導數 f''(x)</span>：&gt;0 凹向上（極小值）、&lt;0 凹向下（極大值）</div>
            <div><span class="cy">反曲點</span>：f''(x) 變號的點（凹向改變處）</div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>繪製多項式圖形四步 SOP：</div>
            <div>1. 求 f'(x) = 0 的根 → 定遞增減與極值</div>
            <div>2. 求 f''(x) = 0 的根 → 定凹向與反曲點</div>
            <div>3. 標出以上關鍵點並平滑連線</div>
          </div>""",
        "footer_note_html": "* 速解：f'(a) = 0 不一定是極值（如 f(x)=x³ 在 x=0）；必須檢查左右是否「異號」",
        "guide_html": "強調閉區間 [a, b] 求絕對極值時，除了臨界點之外，一定要比較「端點 f(a), f(b)」的值。",
        "points_list": ["三次函數反曲點即為它的對稱中心。"],
        "pacing_tip": "可結合極值應用題（如剪正方形摺無蓋長方體最大體積）。",
    },
    {
        "stage": "高中", "grade": "高三選修", "unit_code": "SH-12-3", "unit_title": "高三選修3 積分與面積體積",
        "sort_order": 53, "badge_text": "觀念 53", "page_ref": "選修上 Ch3", "min_d": 2.2, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 定積分、微積分基本定理與面積</h1>
          <div class="board-sub">
            <div><span class="cy">反導函數</span>：∫ x<sup>n</sup> dx ＝ <span class="red-mark-box"><span class="frac"><span class="num">x<sup>n+1</sup></span><span class="den">n+1</span></span> + C</span>（n ≠ −1）</div>
            <div><span class="cy">微積分基本定理</span>：<span class="op-stack"><span class="op-sup">b</span><span class="op-main">∫</span><span class="op-sub">a</span></span> f(x)dx ＝ <span class="red-underline">F(b) − F(a)</span></div>
            <div><span class="cy">兩曲線間面積</span>：<span class="op-stack"><span class="op-sup">b</span><span class="op-main">∫</span><span class="op-sub">a</span></span> |f(x) − g(x)| dx（上減下）</div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 68" xmlns="http://www.w3.org/2000/svg">
            <path d="M 55 54 L 55 28 Q 95 8 145 22 L 145 54 Z" fill="#F1F5F9" stroke="none"/>
            <line x1="25" y1="54" x2="175" y2="54" stroke="#111827" stroke-width="1.5"/>
            <path d="M 35 40 Q 95 2 165 28" fill="none" stroke="#DC2626" stroke-width="2.5"/>
            <line x1="55" y1="28" x2="55" y2="54" stroke="#111827" stroke-width="1.5" stroke-dasharray="3,2"/>
            <line x1="145" y1="22" x2="145" y2="54" stroke="#111827" stroke-width="1.5" stroke-dasharray="3,2"/>
            <text x="55" y="66" text-anchor="middle" font-size="10.5" font-weight="800">a</text>
            <text x="145" y="66" text-anchor="middle" font-size="10.5" font-weight="800">b</text>
            <text x="100" y="42" text-anchor="middle" font-size="10.5" font-weight="800" fill="#B45309">面積</text>
            <text x="248" y="30" text-anchor="middle" font-size="11" font-weight="800">V = π∫[f(x)]²dx</text>
            <text x="248" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">拋物線面積 = |a|/6·(β−α)³</text>
          </svg>
          <div class="eq-box">
            <div>黎曼和：<span class="op-stack"><span class="op-main">lim</span><span class="op-sub">n→∞</span></span> <span class="frac"><span class="num">1</span><span class="den">n</span></span> Σ f(<span class="frac"><span class="num">k</span><span class="den">n</span></span>) = <span class="red-mark-box"><span class="op-stack"><span class="op-sup">1</span><span class="op-main">∫</span><span class="op-sub">0</span></span> f(x)dx</span></div>
          </div>""",
        "footer_note_html": "* 速解：求「面積」遇到圖形跑到 x 軸下方時，必須分段加負號（積分可正可負，面積恆正）",
        "guide_html": "黎曼和極限與定積分轉換是分科測驗高頻大題，務必示範如何抓出 1/n (dx) 與 k/n (x)。",
        "points_list": ["變上限定積分微分：d/dx ∫ₐˣ f(t)dt = f(x)。"],
        "pacing_tip": "奇函數在對稱區間 [−a, a] 的定積分為 0；偶函數為 2∫₀ᵃ。",
    },
    {
        "stage": "高中", "grade": "高三選修", "unit_code": "SH-12-4", "unit_title": "高三選修4 複數平面與分布",
        "sort_order": 54, "badge_text": "觀念 54", "page_ref": "選修下 Ch1", "min_d": 2.4, "max_d": 5.0, "mins": 12,
        "left_html": """<h1 class="board-title"># 複數極式、棣美弗定理與 n 次方根</h1>
          <div class="board-sub">
            <div><span class="cy">複數極式</span>：z = r(cosθ + i sinθ)（r = |z|）</div>
            <div><span class="cy">乘除幾何意義</span>：長度相乘除、輻角<span class="red-mark-box">相加減</span></div>
            <div><span class="cy">棣美弗定理</span>：[r(cosθ + i sinθ)]<sup>n</sup> = <span class="red-underline">r<sup>n</sup>(cos nθ + i sin nθ)</span></div>
          </div>""",
        "right_visual_html": """<div class="eq-box">
            <div>1 的 n 次方根（單位圓上正 n 邊形頂點）：</div>
            <div>ω<sub>k</sub> = cos(<span class="frac"><span class="num">2kπ</span><span class="den">n</span></span>) + i sin(<span class="frac"><span class="num">2kπ</span><span class="den">n</span></span>)</div>
            <div>當 n=3：1 + ω + ω<sup>2</sup> = <span class="red-mark-box">0</span> 且 ω<sup>3</sup> = <span class="red-mark-box">1</span></div>
          </div>""",
        "footer_note_html": "* 速解：複數乘法 z₁·z₂ 就是「把 z₁ 逆時針旋轉 θ₂ 並伸縮 |z₂| 倍」",
        "guide_html": "用旋轉伸縮的幾何直覺教複數極式，並提醒實係數多項式方程式「虛根必成對共軛」。",
        "points_list": ["共軛複數性質：z + z̄ = 2Re(z)、z · z̄ = |z|²。"],
        "pacing_tip": "可帶一題「求正五邊形五個頂點坐標乘積」。",
    },
    {
        "stage": "高中", "grade": "高三選修", "unit_code": "SH-12-5", "unit_title": "高三選修5 機率分布與統計推論",
        "sort_order": 55, "badge_text": "觀念 55", "page_ref": "選修下 Ch2", "min_d": 2.0, "max_d": 5.0, "mins": 10,
        "left_html": """<h1 class="board-title"># 二項分布、常態分布與信賴區間</h1>
          <div class="board-sub">
            <div><span class="cy">二項分布 B(n, p)</span>：期望值 E(X) = <span class="red-mark-box">np</span>；標準差 σ = <span class="red-underline"><span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">np(1−p)</span></span></span></div>
            <div><span class="cy">常態分布 68-95-99.7</span>：±1σ(68%)、±2σ(95%)、±3σ(99.7%)</div>
            <div><span class="cy">95% 信賴區間</span>：p̂ ± <span class="red-mark-box">2<span class="sqrt"><svg class="sqrt-svg" viewBox="0 0 14 20" preserveAspectRatio="none" aria-hidden="true"><path d="M 1 12 L 4 12 L 7.5 18.5 L 14 1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="sqrt-body">p̂(1−p̂)/n</span></span></span></div>
          </div>""",
        "right_visual_html": """<svg viewBox="0 0 320 72" xmlns="http://www.w3.org/2000/svg">
            <line x1="25" y1="54" x2="295" y2="54" stroke="#111827" stroke-width="1.5"/>
            <path d="M 40 53 C 85 52, 115 12, 160 12 C 205 12, 235 52, 280 53" fill="#F1F5F9" stroke="#111827" stroke-width="2"/>
            <line x1="160" y1="12" x2="160" y2="54" stroke="#DC2626" stroke-width="2"/>
            <line x1="120" y1="26" x2="120" y2="54" stroke="#B45309" stroke-width="1.5" stroke-dasharray="3,2"/>
            <line x1="200" y1="26" x2="200" y2="54" stroke="#B45309" stroke-width="1.5" stroke-dasharray="3,2"/>
            <text x="160" y="67" text-anchor="middle" font-size="10.5" font-weight="800" fill="#DC2626">μ</text>
            <text x="120" y="67" text-anchor="middle" font-size="10" font-weight="700" fill="#B45309">−1σ</text>
            <text x="200" y="67" text-anchor="middle" font-size="10" font-weight="700" fill="#B45309">+1σ</text>
            <text x="160" y="42" text-anchor="middle" font-size="10.5" font-weight="800" fill="#B45309">68%</text>
          </svg>
          <div class="eq-box">
            <div>Var(aX+b)=<span class="cy">a<sup>2</sup>Var(X)</span>；誤差縮半 → 樣本數變 <span class="red-mark-box">4 倍</span></div>
          </div>""",
        "footer_note_html": "* 速解：「95% 信賴區間」不是母體比例有 95% 機率落在此區間，而是「抽樣 100 次約有 95 個區間包含 p」",
        "guide_html": "數A/數B 共同重要統計觀念：民調正負誤差與樣本數 n 的平方根成反比。",
        "points_list": ["幾何分布：首次成功所需次數，期望值 E(X) = 1 / p。"],
        "pacing_tip": "提醒信賴區間寬度 = 4 × 標準誤。",
    },
]