"""مولّد تلقائياً — مكتبة psmpy لـ APL.

مكتبة psmpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية psmpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PSMPY_FUNCS = {
    "بسمبي_بسمبي_بسم_بي": "psmpy.psmpy.PsmPy",
    "بسمبي_بسمبي_بسم_بي_بلوت_طابق": "psmpy.psmpy.PsmPy.plot_match",
    "بسمبي_بسمبي_بسم_بي_كدتري_ماتشيد": "psmpy.psmpy.PsmPy.kdtree_matched",
    "بسمبي_بسمبي_بسم_بي_كدتري_ماتشيد_12_ن": "psmpy.psmpy.PsmPy.kdtree_matched_12n",
    "بسمبي_بسمبي_بسم_بي_لوجيستيك_بس": "psmpy.psmpy.PsmPy.logistic_ps",
    "بسمبي_بسمبي_بسم_بي_يفيكت_حجم_بلوت": "psmpy.psmpy.PsmPy.effect_size_plot",
    "بسمبي_بلوتينج_بلوت_طابق": "psmpy.plotting.plot_match",
    "بسمبي_بلوتينج_يفيكت_حجم_بلوت": "psmpy.plotting.effect_size_plot",
    "بسمبي_فونكتيونس_كوهين_D": "psmpy.functions.cohenD",
}

PSMPY_CONSTS = {
}

IMPORT_MODULES = ['psmpy', 'psmpy.functions', 'psmpy.plotting', 'psmpy.psmpy']
IMPORT_CHECK = r"(?<![\w.])(?:psmpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PSMPY_HELP = [
    "# psmpy - مكتبة psmpy للغة APL",
]

_PSMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _psmpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PSMPY_CONSTS:
        return PSMPY_CONSTS[word]
    if word in PSMPY_FUNCS:
        return PSMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PSMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PSMPY_TOKEN.sub(_psmpy_replace, text)
