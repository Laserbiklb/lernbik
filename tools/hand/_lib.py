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
