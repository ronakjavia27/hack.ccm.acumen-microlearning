"""Structural comparison of two HTML documents after normalisation."""
import re, difflib, sys
from bs4 import BeautifulSoup, NavigableString, Comment, Tag

BLOCKISH = {"div","section","ul","ol","table","tr","details","header","nav","main","body","html","head","footer","tbody","thead"}

def norm(node, out, depth=0):
    for ch in node.children:
        if isinstance(ch, Comment): continue
        if isinstance(ch, NavigableString):
            t = re.sub(r"\s+", " ", str(ch))
            if node.name in BLOCKISH and not t.strip():
                if "inner" in (node.get("class") or []): continue
                INL = ("sup","span","a","b","i","em","strong","code","sub")
                pv, nx = ch.find_previous_sibling(), ch.find_next_sibling()
                if not ((pv is not None and pv.name in INL) or (nx is not None and nx.name in INL)): continue
            if t.strip() == "" and not t: continue
            out.append("  "*depth + "#" + repr(t))
            continue
        if ch.name in ("script","style"): continue
        attrs = []
        for k,v in sorted(ch.attrs.items()):
            if isinstance(v, list): v = " ".join(sorted(v)) if k=="class" else " ".join(v)
            attrs.append(f'{k}="{v}"')
        out.append("  "*depth + "<" + ch.name + (" " + " ".join(attrs) if attrs else "") + ">")
        norm(ch, out, depth+1)

def lines_of(html):
    soup = BeautifulSoup(html, "html.parser")
    out = ["TITLE " + (soup.title.get_text() if soup.title else "")]
    norm(soup.body, out)
    # trim leading/trailing spaces of text lines (render-insensitive at block edges)
    res=[]
    for l in out:
        m = re.match(r"^(\s*)#'(.*)'$", l)
        if m:
            t=m.group(2).strip()
            if not t: 
                res.append(f"{m.group(1)}#' '"); continue
            l = f"{m.group(1)}#'{t}'"
        res.append(l)
    return res

def compare(a, b):
    la, lb = lines_of(a), lines_of(b)
    diff = [d for d in difflib.unified_diff(la, lb, "original", "rebuilt", lineterm="", n=1)]
    return len(la), len(lb), diff
