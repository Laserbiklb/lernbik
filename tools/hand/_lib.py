"""Helpers for the handwritten rule files: each file builds RULE = {b, ex, els, tasks}."""

class Bank:
    def __init__(self):
        self.tasks = []

    def _add(self, kind, el, verb, ru, en, **kw):
        t = {"id": str(len(self.tasks) + 1), "k": kind, "e": el, "v": verb, "tr": {"ru": ru, "en": en}}
        t.update({k: v for k, v in kw.items() if v not in (None, [], "")})
        self.tasks.append(t)

    def pick(self, el, verb, text, a, o, ru, en):
        self._add("pick", el, verb, ru, en, t=text, a=a, o=list(o))

    def typ(self, el, verb, text, a, ru, en, alt=()):
        self._add("type", el, verb, ru, en, t=text, a=a, alt=list(alt))

    def order(self, el, verb, ctx, a, ru, en, alt=()):
        self._add("order", el, verb, ru, en, c=ctx, a=a, alt=list(alt))

    def err(self, el, verb, text, wrong, right, ru, en):
        self._add("error", el, verb, ru, en, t=text, o=[wrong], a=right)


def table(head, rows):
    """head: list of 3-4 header cells, rows: list of lists; cells may contain html."""
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<div class="tw"><table><tr>{h}</tr>{r}</table></div>'


def sections(lang, rule, simple, examples, mistakes):
    """The four parts of an explanation. examples: list of (de, translation or '')."""
    names = {
        "ru": ("Правило", "Проще говоря", "Примеры", "Частая ошибка"),
        "de": ("Regel", "Einfach gesagt", "Beispiele", "Typischer Fehler"),
        "en": ("Rule", "Put simply", "Examples", "Common mistake"),
    }[lang]
    ex = "".join(f"<li>{d}" + (f"<br><i>{t}</i>" if t else "") + "</li>" for d, t in examples)
    return (
        f"<p><b>{names[0]}</b></p>{rule}"
        f"<p><b>{names[1]}</b></p><ul>{''.join(f'<li>{x}</li>' for x in simple)}</ul>"
        f"<p><b>{names[2]}</b></p><ul>{ex}</ul>"
        f"<p><b>{names[3]}</b></p><ul>{''.join(f'<li>{x}</li>' for x in mistakes)}</ul>"
    )


def parse(bank, text, els=None):
    """Compact task lines, fields separated by |:
    P|part|verb|sentence with ___|answer|wrong;wrong;wrong|ru|en
    T|part|verb|sentence with ___|answer|alt;alt|ru|en
    O|part|verb|context|sentence to build|alt;alt|ru|en
    E|part|verb|sentence|wrong word|right word|ru|en
    A line starting with # is a comment."""
    for line in text.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        # T/O without alternatives may have 7 fields; a T without answer takes the part's name.
        if len(f) == 7 and f[0] in "TO":
            f.insert(5, "")
        if f[0] == "T" and len(f) == 8 and f[4] == "":
            import re
            f[4] = f[1][0].upper() + f[1][1:] if re.search(r"(^|[.!?—–]\s*)___", f[3]) else f[1]
        if len(f) != 8:
            raise ValueError(f"needs 8 fields: {line}")
        k, el, verb, a, b, c, ru, en = f
        if els is not None and el not in els:
            raise ValueError(f"unknown part {el}: {line}")
        lst = [x.strip() for x in c.split(";") if x.strip()]
        if k == "P":
            bank.pick(el, verb, a, b, lst, ru, en)
        elif k == "T":
            bank.typ(el, verb, a, b, ru, en, alt=lst)
        elif k == "O":
            bank.order(el, verb, a, b, ru, en, alt=lst)
        elif k == "E":
            bank.err(el, verb, a, b, c, ru, en)
        else:
            raise ValueError(f"unknown kind {k}: {line}")


def note(ru, de, en):
    return {"ru": ru, "de": de, "en": en}


def rule(els, tasks_text, ex, bodies):
    """bodies: {lang: (rule_html, [simple], [(example, translation)], [mistakes])}."""
    b = Bank()
    parse(b, tasks_text, els)
    return {"b": {l: sections(l, *bodies[l]) for l in ("ru", "de", "en")}, "ex": ex, "els": els, "tasks": b.tasks}
