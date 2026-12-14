"""Figure sanitiser for `::: figure` blocks (stdlib only).

The author's SVG is parsed as XML, checked against allow-lists and RE-SERIALISED from the parsed tree, so nothing the
author typed is passed through: "validates" implies "safe to inline in the note page". Colours are restricted to the
note palette (hex values that equal a light-theme token are rewritten to `var(--token)`), which is what makes a
figure follow the page's light/dark theme. Element/attribute ids are prefixed with the figure id so several figures
on one page never collide (inline SVG shares one id namespace).
"""

import html as _html
import re
import xml.etree.ElementTree as ET

MAX_FIG_BYTES = 40_000
MAX_FIG_NODES = 4000
MAX_FIGS = 8
VB_W = (200, 1200)                       # viewBox width range
VB_MAX_ASPECT = 3.0                      # height / width
SMALL_TEXT_PX = 9.0                      # rendered at a 390 px wide phone
PHONE_PX = 390.0
SVG_NS = "http://www.w3.org/2000/svg"

# light-theme token values in acumen_core/note_bundle/template/topic.css (:root)
HEX_TOKENS = {
    "#1b2430": "ink", "#5a6675": "muted", "#dfe4ea": "line", "#f6f8fa": "bg", "#ffffff": "card",
    "#0d6e6e": "teal", "#e3f3f2": "teal-l", "#1f5fbf": "blue", "#e8f0fc": "blue-l",
    "#6a3fb5": "purple", "#f1ebfb": "purple-l", "#c25e00": "orange", "#fff1e3": "orange-l",
    "#1d7a3a": "green", "#e6f5ea": "green-l", "#b42318": "red", "#fdecea": "red-l",
    "#8a6100": "amber", "#fff7d6": "amber-l", "#eef1f4": "grey-l",
}
TOKENS = tuple(sorted(set(HEX_TOKENS.values())))

_NUM = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?"
_LEN = r"%s(?:px|%%)?" % _NUM
_RX = {
    "len": re.compile(r"^%s$" % _LEN),
    "numlist": re.compile(r"^(?:%s)(?:[ ,]+%s)*$" % (_NUM, _NUM)),
    "num": re.compile(r"^%s$" % _NUM),
    "opacity": re.compile(r"^(?:0(?:\.\d+)?|1(?:\.0+)?|\.\d+)$"),
    "path": re.compile(r"^[MmLlHhVvCcSsQqTtAaZz0-9eE+\-., \t\r\n]+$"),
    "points": re.compile(r"^[0-9eE+\-., \t\r\n]+$"),
    "transform": re.compile(r"^(?:\s*(?:translate|rotate|scale)\(\s*%s(?:[ ,]+%s)*\s*\)\s*)+$" % (_NUM, _NUM)),
    "id": re.compile(r"^[A-Za-z][A-Za-z0-9_-]{0,30}$"),
    "par": re.compile(r"^[A-Za-z]+(?: [A-Za-z]+)?$"),
}
_ENUM = {
    "stroke-linecap": ("butt", "round", "square"),
    "stroke-linejoin": ("miter", "round", "bevel"),
    "text-anchor": ("start", "middle", "end"),
    "dominant-baseline": ("auto", "middle", "central", "hanging", "alphabetic"),
    "font-weight": ("normal", "bold", "400", "500", "600", "700", "800"),
    "font-style": ("normal", "italic"),
    "fill-rule": ("nonzero", "evenodd"),
    "markerUnits": ("strokeWidth", "userSpaceOnUse"),
}
_KIND = {
    "x": "len", "y": "len", "x1": "len", "y1": "len", "x2": "len", "y2": "len", "cx": "len", "cy": "len",
    "r": "len", "rx": "len", "ry": "len", "width": "len", "height": "len", "dx": "len", "dy": "len",
    "refX": "num", "refY": "num", "markerWidth": "num", "markerHeight": "num",
    "stroke-width": "len", "font-size": "len", "d": "path", "points": "points", "transform": "transform",
    "stroke-dasharray": "numlist", "opacity": "opacity", "fill-opacity": "opacity", "stroke-opacity": "opacity",
    "viewBox": "numlist", "preserveAspectRatio": "par",
}
_COLOUR = ("fill", "stroke")
_MARKER_REF = ("marker-start", "marker-mid", "marker-end")
_PAINT = ("fill", "stroke", "stroke-width", "stroke-dasharray", "stroke-linecap", "stroke-linejoin", "opacity",
          "fill-opacity", "stroke-opacity", "fill-rule")
_TEXTP = ("font-size", "font-weight", "font-style", "text-anchor", "dominant-baseline")
_SHAPE = _PAINT + _MARKER_REF + ("transform", "id")
_STYLE_OK = _PAINT + _TEXTP + _MARKER_REF
_DROP = ("font-family", "class", "xml:space", "version", "baseProfile", "focusable", "tabindex")   # silently dropped

ELEMS = {                                # tag -> allowed attributes (besides what the walker adds itself)
    "svg": ("viewBox", "preserveAspectRatio", "width", "height", "role", "aria-label") + _PAINT + _TEXTP,
    "g": _SHAPE + _TEXTP,
    "defs": (),
    "marker": ("id", "viewBox", "refX", "refY", "markerWidth", "markerHeight", "orient", "markerUnits") + _PAINT,
    "path": _SHAPE + ("d",),
    "rect": _SHAPE + ("x", "y", "width", "height", "rx", "ry"),
    "circle": _SHAPE + ("cx", "cy", "r"),
    "ellipse": _SHAPE + ("cx", "cy", "rx", "ry"),
    "line": _SHAPE + ("x1", "y1", "x2", "y2"),
    "polyline": _SHAPE + ("points",),
    "polygon": _SHAPE + ("points",),
    "text": _SHAPE + _TEXTP + ("x", "y", "dx", "dy"),
    "tspan": _SHAPE + _TEXTP + ("x", "y", "dx", "dy"),
    "title": (),
    "desc": (),
}
_TEXT_TAGS = ("text", "tspan", "title", "desc")
_SHAPE_TAGS = ("path", "rect", "circle", "ellipse", "line", "polyline", "polygon")


class FigError(Exception):
    def __init__(self, msg, code="E-FIG"):
        Exception.__init__(self, msg)
        self.code, self.msg = code, msg


def _ln(t):
    return t.rsplit("}", 1)[-1] if t.startswith("{") else t


def _colour(val, attr):
    v = val.strip()
    low = v.lower()
    if low in ("none", "transparent"):
        return "none"
    if low == "currentcolor":
        return "currentColor"
    m = re.fullmatch(r"var\(--([a-z-]+)\)", low)
    if m:
        if m.group(1) not in TOKENS:
            raise FigError("%s=%r: unknown palette token --%s (use one of: %s)" % (attr, val, m.group(1), ", ".join(TOKENS)), "E-FIG-COLOUR")
        return "var(--%s)" % m.group(1)
    m = re.fullmatch(r"#([0-9a-f]{3}|[0-9a-f]{6})", low)
    if m:
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        tok = HEX_TOKENS.get("#" + h)
        if tok:
            return "var(--%s)" % tok
    raise FigError("%s=%r is not a palette colour: use var(--token), none, or a hex that equals a light-theme token (%s)"
                   % (attr, val, ", ".join(TOKENS)), "E-FIG-COLOUR")


def _value(tag, attr, val):
    """Validate one attribute value; return the normalised string."""
    v = val.strip()
    if attr in _COLOUR:
        return _colour(v, attr)
    if attr == "role":
        if v not in ("img", "presentation"):
            raise FigError("role=%r: only img or presentation" % val)
        return v
    if attr == "aria-label":
        if len(v) > 300:
            raise FigError("aria-label is longer than 300 characters")
        return v
    if attr in _MARKER_REF:
        if v == "none":
            return v
        if not re.fullmatch(r"url\(#[A-Za-z][A-Za-z0-9_-]{0,30}\)", v):
            raise FigError("%s=%r: only url(#id) of a marker in the same figure is allowed" % (attr, val))
        return v
    if attr in _ENUM:
        if v not in _ENUM[attr]:
            raise FigError("%s=%r: allowed values are %s" % (attr, val, ", ".join(_ENUM[attr])))
        return v
    if attr == "orient":
        if v not in ("auto", "auto-start-reverse") and not _RX["num"].match(v):
            raise FigError("orient=%r: use auto, auto-start-reverse or a number" % val)
        return v
    if attr == "id":
        if not _RX["id"].match(v):
            raise FigError("id=%r: letters, digits, - and _ only (max 31 chars, must start with a letter)" % val)
        return v
    kind = _KIND.get(attr)
    if kind is None:
        raise FigError("attribute %s is not allowed on <%s>" % (attr, tag))
    if tag == "svg" and attr in ("width", "height"):
        return v
    if not _RX[kind].match(v):
        raise FigError("%s=%r is not a valid %s" % (attr, val[:40], kind))
    return v


def _style(tag, text):
    out = {}
    for part in text.split(";"):
        if not part.strip():
            continue
        if ":" not in part:
            raise FigError("style %r: expected property:value" % part.strip()[:30])
        k, v = (x.strip() for x in part.split(":", 1))
        if k in _DROP:
            continue
        if k not in _STYLE_OK:
            raise FigError("style property %r is not allowed (use fill, stroke, font-size, ...)" % k[:30])
        out[k] = v
    return out


def _fontpx(v):
    return float(re.sub(r"px$", "", v))


def sanitize(text, fig_id, alt):
    """-> dict(svg=<clean svg string>, min_font=<min rendered px at 390 wide or None>, vb=(w, h), nodes, bytes).
    Raises FigError."""
    raw = text.strip()
    nbytes = len(raw.encode("utf-8"))
    if nbytes > MAX_FIG_BYTES:
        raise FigError("figure %r is %d bytes; the limit is %d (simplify: fewer nodes, shorter path data)" % (fig_id, nbytes, MAX_FIG_BYTES), "E-FIG-SIZE")
    if re.search(r"<!(?!--)|<\?|<!\[CDATA\[", raw):
        raise FigError("DOCTYPE, entity, CDATA and processing-instruction markup is not allowed in a figure")
    if "&" in raw and re.search(r"&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)", raw):
        raise FigError("only the XML entities &amp; &lt; &gt; &quot; &apos; and numeric references are allowed")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as ex:
        raise FigError("figure %r is not well-formed XML: %s" % (fig_id, ex))
    if root.tag not in ("svg", "{%s}svg" % SVG_NS):
        raise FigError("a figure body must be one <svg> element, got <%s>" % _ln(root.tag))

    state = {"nodes": 0, "ids": {}, "refs": [], "fonts": []}
    prefix = fig_id + "-"

    def attrs_of(el, tag, inherit_font):
        allowed = ELEMS[tag]
        got = {}
        for k, v in el.attrib.items():
            if k.startswith("{"):
                if k == "{http://www.w3.org/XML/1998/namespace}space":
                    continue
                raise FigError("namespaced attribute %s is not allowed on <%s> (no xlink/href)" % (_ln(k), tag))
            if k in _DROP:
                continue
            if k.lower().startswith("on"):
                raise FigError("event handler attribute %s is not allowed" % k)
            if k == "style":
                for sk, sv in _style(tag, v).items():
                    got[sk] = sv
                continue
            got[k] = v
        out = {}
        for k, v in got.items():
            if k not in allowed:
                raise FigError("attribute %s is not allowed on <%s>" % (k, tag))
            out[k] = _value(tag, k, v)
        if "id" in out:
            if out["id"] in state["ids"]:
                raise FigError("duplicate id %r in figure %r" % (out["id"], fig_id))
            state["ids"][out["id"]] = tag
            out["id"] = prefix + out["id"]
        for k in _MARKER_REF:
            if k in out and out[k] != "none":
                rid = re.fullmatch(r"url\(#(.*)\)", out[k]).group(1)
                state["refs"].append(rid)
                out[k] = "url(#%s%s)" % (prefix, rid)
        return out

    def walk(el, parent_tag, font):
        tag = _ln(el.tag)
        if el.tag.startswith("{") and el.tag.split("}")[0][1:] != SVG_NS:
            raise FigError("element <%s> is in a foreign namespace" % tag)
        if tag not in ELEMS:
            raise FigError("element <%s> is not allowed (allowed: %s)" % (tag, ", ".join(sorted(ELEMS))))
        state["nodes"] += 1
        if state["nodes"] > MAX_FIG_NODES:
            raise FigError("figure %r has more than %d elements" % (fig_id, MAX_FIG_NODES), "E-FIG-SIZE")
        if tag == "svg" and parent_tag is not None:
            raise FigError("nested <svg> is not allowed")
        if parent_tag == "defs" and tag != "marker":
            raise FigError("only <marker> may appear inside <defs>")
        if tag == "marker" and parent_tag != "defs":
            raise FigError("<marker> must be inside <defs>")
        if parent_tag in ("text", "tspan") and tag not in ("tspan", "title"):
            raise FigError("<%s> is not allowed inside <text>" % tag)
        if parent_tag in _SHAPE_TAGS or parent_tag in ("title", "desc"):
            if tag not in ("title", "desc") or parent_tag in ("title", "desc"):
                raise FigError("<%s> cannot contain <%s>" % (parent_tag, tag))
        at = attrs_of(el, tag, font)
        if "font-size" in at:
            font = _fontpx(at["font-size"]) if not at["font-size"].endswith("%") else font
        kids, body = [], ""
        txt = el.text or ""
        if tag in _TEXT_TAGS:
            body = re.sub(r"\s+", " ", txt)
            if tag in ("text", "tspan"):
                state["fonts"].append(font if font is not None else 16.0)
        elif txt.strip():
            raise FigError("text content is only allowed inside <text>, <tspan>, <title>, <desc>: <%s> contains %r" % (tag, txt.strip()[:30]))
        parts = []
        for ch in el:
            parts.append(walk(ch, tag, font))
            tail = ch.tail or ""
            if tag in ("text", "tspan"):
                parts.append(_html.escape(re.sub(r"\s+", " ", tail), quote=False))
            elif tail.strip():
                raise FigError("stray text %r inside <%s>" % (tail.strip()[:30], tag))
        inner = _html.escape(body, quote=False) + "".join(parts)
        if tag in ("text", "title", "desc"):
            inner = inner.strip()
        if tag == "svg":
            state["root_at"] = at
        at_s = "".join(' %s="%s"' % (k, _html.escape(v, quote=True)) for k, v in at.items())
        nl = "\n" if tag in ("svg", "g", "defs", "marker") else ""
        return "<%s%s>%s%s%s</%s>" % (tag, at_s, nl, inner, nl, tag) if (inner or tag in ("g", "defs", "marker", "svg")) else "<%s%s/>" % (tag, at_s)

    rootfont = None
    # root: viewBox required
    vb = root.attrib.get("viewBox")
    if not vb:
        raise FigError("the <svg> needs a viewBox, e.g. viewBox=\"0 0 420 300\"")
    nums = [float(x) for x in re.split(r"[ ,]+", vb.strip())] if _RX["numlist"].match(vb.strip()) else []
    if len(nums) != 4 or nums[2] <= 0 or nums[3] <= 0:
        raise FigError("viewBox=%r must be four numbers: min-x min-y width height" % vb)
    w, h = nums[2], nums[3]
    if not (VB_W[0] <= w <= VB_W[1]):
        raise FigError("viewBox width %g is outside %d-%d (design for about 420 so text stays readable on a phone)" % (w, VB_W[0], VB_W[1]), "E-FIG-SIZE")
    if h / w > VB_MAX_ASPECT:
        raise FigError("viewBox is too tall (height/width %.1f > %.1f): split it into two figures" % (h / w, VB_MAX_ASPECT), "E-FIG-SIZE")

    body_svg = walk(root, None, rootfont)
    # the generated root tag is rebuilt with fixed attributes (+ any palette paint / text props the author set on it)
    inner = body_svg[body_svg.index(">") + 1: body_svg.rindex("</svg>")]
    for rid in state["refs"]:
        if state["ids"].get(rid) != "marker":
            raise FigError("marker reference url(#%s) does not point to a <marker> in this figure" % rid)
    extra = "".join(' %s="%s"' % (k, _html.escape(v, quote=True)) for k, v in state["root_at"].items()
                    if k not in ("viewBox", "width", "height", "role", "aria-label", "preserveAspectRatio"))
    svg = ('<svg viewBox="%s" role="img" aria-label="%s" preserveAspectRatio="xMidYMid meet"%s>%s</svg>'
           % (" ".join(("%g" % n) for n in nums), _html.escape(alt, quote=True), extra, inner.rstrip()))
    fonts = state["fonts"]
    min_font = min(fonts) * PHONE_PX / w if fonts else None
    return {"svg": svg, "min_font": min_font, "vb": (w, h), "nodes": state["nodes"], "bytes": nbytes, "texts": len(fonts)}
