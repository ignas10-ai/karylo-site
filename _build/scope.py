"""Seno (pre-v15) puslapio CSS -> tik <main class="pg"> viduje galiojantis išdėstymo pagrindas.
Viršuje dedamas v15 apvalkalas (skin.py), kuris perrašo spalvas, šriftus, korteles ir mygtukus."""
import re

DROP_SEL = re.compile(r"^(\*|html|body|a|button|input|img|svg|ul|:focus-visible|\.skip-link\b.*|.*\.js-anim\b.*|.*\.fade\b.*|"
                      r"\.navbar\b.*|\.navcap\b.*|\.nav-.*|\.navlinks\b.*|\.lang-.*|\.on-dark \.lang.*|\.menu-backdrop.*|\.mobile-menu.*|"
                      r"\.mm-.*|body\..*|\.footer\b.*|\.f-.*|\.sticky-bar.*|\.wa-fab.*|\.kchat.*|\.kmsg.*|\.kchip.*|\.ktyping.*)$")


def _blocks(css):
    """Viršutinio lygio blokai: (prelude, body). @media/@supports body – rekursyviai."""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        prelude = css[i:j].strip()
        depth, k = 1, j + 1
        while depth and k < n:
            depth += {"{": 1, "}": -1}.get(css[k], 0)
            k += 1
        out.append((prelude, css[j + 1:k - 1]))
        i = k
    return out


def _sel(s):
    s = s.strip()
    if not s or DROP_SEL.match(s):
        return None
    if s == ":root":
        return "main.pg"
    return "main.pg " + s


def scope(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"text-transform:\s*lowercase;?", "", css)
    res = []
    for pre, body in _blocks(css):
        if pre.startswith("@keyframes") or pre.startswith("@font-face"):
            res.append(f"{pre}{{{body}}}")
        elif pre.startswith("@media") or pre.startswith("@supports"):
            inner = scope(body)
            if inner.strip():
                res.append(f"{pre}{{{inner}}}")
        else:
            sels = [x for x in (_sel(p) for p in pre.split(",")) if x]
            if sels:
                res.append(",".join(sels) + "{" + body.strip() + "}")
    return "\n".join(res)


if __name__ == "__main__":
    t = scope(":root{--a:1}\nbody{x:1}\n.btn,.navbar{c:2}\n@media(max-width:9px){.pcard{d:3}.wa-fab{e:4}}\nh1,h2{text-transform:lowercase;f:5}\n.js-anim .fade{o:0}")
    assert "main.pg{--a:1}" in t and "main.pg .btn{c:2}" in t and "navbar" not in t and "wa-fab" not in t, t
    assert "@media(max-width:9px){main.pg .pcard{d:3}}" in t and "lowercase" not in t and "fade" not in t, t
    print("ok")
