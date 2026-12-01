# -*- coding: utf-8 -*-
"""純 HTML/CSS 離線數學排版輔助函式（根號、直式分數、聯立方程式、矩陣、行列式、極限積分）"""


def frac(num: str, den: str) -> str:
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def sqrt(body: str) -> str:
    return f'<span class="sqrt"><span class="sqrt-sign">√</span><span class="sqrt-body">{body}</span></span>'


def sys_eq(*lines: str) -> str:
    rows = "".join(f"<div>{ln}</div>" for ln in lines)
    return f'<span class="sys-eq"><span class="sys-brace">{{</span><span class="sys-rows">{rows}</span></span>'


def mat2(a: str, b: str, c: str, d: str) -> str:
    return (
        '<span class="mat">'
        f"<span>{a}</span><span>{b}</span>"
        f"<span>{c}</span><span>{d}</span>"
        "</span>"
    )


def det2(a: str, b: str, c: str, d: str) -> str:
    return (
        '<span class="det">'
        f"<span>{a}</span><span>{b}</span>"
        f"<span>{c}</span><span>{d}</span>"
        "</span>"
    )


def op_stack(main: str, sub: str = "", sup: str = "") -> str:
    top = f'<span class="op-sup">{sup}</span>' if sup else ""
    bot = f'<span class="op-sub">{sub}</span>' if sub else ""
    return f'<span class="op-stack">{top}<span class="op-main">{main}</span>{bot}</span>'
