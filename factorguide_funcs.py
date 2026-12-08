"""مولّد تلقائياً — مكتبة factorguide لـ APL.

مكتبة factorguide للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية factorguide، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACTORGUIDE_FUNCS = {
    "فاكتورجويد_كلينت_بيمينت_ريكويريد": "factorguide.client.PaymentRequired",
    "فاكتورجويد_كلينت_عامل_جويد_كلينت": "factorguide.client.FactorGuideClient",
    "فاكتورجويد_كلينت_عامل_جويد_كلينت_دياجنوس": "factorguide.client.FactorGuideClient.diagnose",
    "فاكتورجويد_كلينت_عامل_جويد_كلينت_ريبورت_اوتكوم": "factorguide.client.FactorGuideClient.report_outcome",
    "فاكتورجويد_كلينت_عامل_جويد_كلينت_نافيجات": "factorguide.client.FactorGuideClient.navigate",
    "فاكتورجويد_كلينت_عامل_جويد_كلينت_هيلث": "factorguide.client.FactorGuideClient.health",
    "فاكتورجويد_كلينت_عامل_جويد_كلينت_يكسبلين": "factorguide.client.FactorGuideClient.explain",
}

FACTORGUIDE_CONSTS = {
}

IMPORT_MODULES = ['factorguide', 'factorguide.client']
IMPORT_CHECK = r"(?<![\w.])(?:factorguide)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACTORGUIDE_HELP = [
    "# factorguide - مكتبة factorguide للغة APL",
]

_FACTORGUIDE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _factorguide_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACTORGUIDE_CONSTS:
        return FACTORGUIDE_CONSTS[word]
    if word in FACTORGUIDE_FUNCS:
        return FACTORGUIDE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACTORGUIDE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACTORGUIDE_TOKEN.sub(_factorguide_replace, text)
