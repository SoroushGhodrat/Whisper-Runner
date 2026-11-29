"""Label helpers: create, translate, wrap."""

import tkinter as tk
import tkinter.font as tkfont

from ..i18n import LRE, PDF, RLE, is_rtl, tr
from ..theme import FONT, TEXT, px


def label(parent, text="", font="body", fg=TEXT, **kw):
    lbl = tk.Label(parent, text=text, font=FONT[font], fg=fg, bg=parent["bg"], **kw)
    if kw.get("wraplength") and is_rtl():
        _wrap_rtl(lbl)
    return lbl


def rtl_lines(text, font, width):
    """Right-to-left text (from tr) broken into lines no wider than `width` pixels, each one marked right to
    left. A left-to-right run (LRE...PDF) split over two lines is closed and opened again."""
    measure = tkfont.Font(font=font).measure
    lines = []
    for para in text.split("\n"):
        para = para.replace(RLE, "")
        if para.endswith(PDF) and para.count(PDF) > para.count(LRE):
            para = para[:-1]  # the end of tr's RLE
        line = ""
        for word in para.split(" "):
            longer = f"{line} {word}" if line else word
            if line and measure(longer) > width:
                lines.append(line)
                line = word
            else:
                line = longer
        lines.append(line)
    out, open_run = [], False
    for line in lines:
        if open_run:
            line = LRE + line
        open_run = line.count(LRE) > line.count(PDF)
        out.append(RLE + line + (PDF if open_run else "") + PDF)
    return "\n".join(out)


def _wrap_rtl(lbl):
    """Tk can wrap text, but it lays out every wrapped line after the first left to right, which mixes up
    right-to-left lines that contain Latin words. So this label wraps right-to-left text (marked with RLE by
    tr) itself, and aligns it to the right. Other text is left to Tk, with the same wraplength."""
    if hasattr(lbl, "logical_text"):
        return
    tk_config = lbl.configure
    lbl.logical_text, lbl.wrap_width = lbl.cget("text"), int(str(lbl.cget("wraplength")) or 0)

    def configure(cnf=None, **kw):
        if cnf or not kw.keys() & {"text", "wraplength"}:
            return tk_config(cnf, **kw)
        lbl.logical_text = kw.pop("text", lbl.logical_text)
        lbl.wrap_width = kw.pop("wraplength", lbl.wrap_width)
        text = lbl.logical_text
        if RLE in text and lbl.wrap_width:
            kw.update(text=rtl_lines(text, lbl.cget("font"), lbl.wrap_width), wraplength=0, justify="right",
                      anchor="e")
        else:
            kw.update(text=text, wraplength=lbl.wrap_width)
        return tk_config(**kw)

    lbl.configure = lbl.config = configure
    configure(text=lbl.logical_text)


def say(lbl, text, fg=None, **kw):
    """Show translated text in a label and remember its source, so it can be shown again in
    another language. Fields work as in tr."""
    lbl.src = (text, kw)
    lbl.config(text=tr(text, **kw))
    if fg:
        lbl.config(fg=fg)


def label_state(lbl):
    return getattr(lbl, "src", None), getattr(lbl, "logical_text", lbl["text"]), lbl["fg"]


def set_label_state(lbl, state):
    src, text, fg = state
    if src:
        say(lbl, src[0], fg, **src[1])
    else:
        lbl.config(text=text, fg=fg)


def autowrap(lbl, inset=0):
    """Wrap a label's text to whatever width the layout gives it."""
    if is_rtl():
        _wrap_rtl(lbl)
    lbl.config(wraplength=px(160))

    def resized(e):
        width = max(px(80), e.width - inset)
        if width != getattr(lbl, "wrap_width", None):
            lbl.config(wraplength=width)
    lbl.bind("<Configure>", resized, add="+")
    return lbl


def clear(frame):
    for w in frame.winfo_children():
        w.destroy()
