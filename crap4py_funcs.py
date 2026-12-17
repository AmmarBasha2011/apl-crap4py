"""مولّد تلقائياً — مكتبة crap4py لـ APL.

مكتبة crap4py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crap4py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRAP4PY_FUNCS = {
    "كراب_4_بي_ديسكوفيري_ديسكوفير_فونكتيونس": "crap4py.discovery.discover_functions",
    "كراب_4_بي_ديسكوفيري_فونكتيون_ينتري": "crap4py.discovery.FunctionEntry",
    "كراب_4_بي_كوفيراج_بارس_لكوف": "crap4py.coverage.parse_lcov",
    "كراب_4_بي_كوفيراج_ريسولف_كوفيراج": "crap4py.coverage.resolve_coverage",
    "كراب_4_بي_كومبليكسيتي_سيكلوماتيك_كومبليكسيتي": "crap4py.complexity.cyclomatic_complexity",
    "كراب_4_بي_كومبليكسيتي_فونكتيون_CC": "crap4py.complexity.FunctionCC",
}

CRAP4PY_CONSTS = {
}

IMPORT_MODULES = ['crap4py', 'crap4py.complexity', 'crap4py.coverage', 'crap4py.discovery']
IMPORT_CHECK = r"(?<![\w.])(?:crap4py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRAP4PY_HELP = [
    "# crap4py - مكتبة crap4py للغة APL",
]

_CRAP4PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crap4py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRAP4PY_CONSTS:
        return CRAP4PY_CONSTS[word]
    if word in CRAP4PY_FUNCS:
        return CRAP4PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRAP4PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRAP4PY_TOKEN.sub(_crap4py_replace, text)
