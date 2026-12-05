"""مولّد تلقائياً — مكتبة htpy لـ APL.

مكتبة htpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية htpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTPY_FUNCS = {
    "هتبي_دجانجو_هتبي_تيمبلات_باكيند": "htpy.django.HtpyTemplateBackend",
    "هتبي_دجانجو_هتبي_تيمبلات_باكيند_تشيك": "htpy.django.HtpyTemplateBackend.check",
    "هتبي_دجانجو_هتبي_تيمبلات_باكيند_جلب_تيمبلات": "htpy.django.HtpyTemplateBackend.get_template",
    "هتبي_ستارليت_هتبي_ريسبونس": "htpy.starlette.HtpyResponse",
    "هتبي_هتمل_2_هتبي_HTPY_بارسير": "htpy.html2htpy.HTPYParser",
    "هتبي_هتمل_2_هتبي_HTPY_بارسير_سيرياليز_بيثون": "htpy.html2htpy.HTPYParser.serialize_python",
    "هتبي_هتمل_2_هتبي_HTPY_بارسير_هاندل_بيانات": "htpy.html2htpy.HTPYParser.handle_data",
    "هتبي_هتمل_2_هتبي_HTPY_بارسير_هاندل_ستارتاج": "htpy.html2htpy.HTPYParser.handle_starttag",
    "هتبي_هتمل_2_هتبي_HTPY_بارسير_هاندل_ستارتيندتاج": "htpy.html2htpy.HTPYParser.handle_startendtag",
    "هتبي_هتمل_2_هتبي_HTPY_بارسير_هاندل_يندتاج": "htpy.html2htpy.HTPYParser.handle_endtag",
    "هتبي_هتمل_2_هتبي_بلاك_فورماتير": "htpy.html2htpy.BlackFormatter",
    "هتبي_هتمل_2_هتبي_بلاك_فورماتير_فورمات": "htpy.html2htpy.BlackFormatter.format",
    "هتبي_هتمل_2_هتبي_تاج": "htpy.html2htpy.Tag",
    "هتبي_هتمل_2_هتبي_تاج_سيرياليز": "htpy.html2htpy.Tag.serialize",
    "هتبي_هتمل_2_هتبي_روف_فورماتير": "htpy.html2htpy.RuffFormatter",
    "هتبي_هتمل_2_هتبي_روف_فورماتير_فورمات": "htpy.html2htpy.RuffFormatter.format",
    "هتبي_هتمل_2_هتبي_فورماتير": "htpy.html2htpy.Formatter",
    "هتبي_هتمل_2_هتبي_فورماتير_فورمات": "htpy.html2htpy.Formatter.format",
    "هتبي_هتمل_2_هتبي_مين": "htpy.html2htpy.main",
    "هتبي_هتمل_2_هتبي_هتمل_2_هتبي": "htpy.html2htpy.html2htpy",
}

HTPY_CONSTS = {
}

IMPORT_MODULES = ['htpy', 'htpy.django', 'htpy.html2htpy', 'htpy.starlette']
IMPORT_CHECK = r"(?<![\w.])(?:htpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTPY_HELP = [
    "# htpy - مكتبة htpy للغة APL",
]

_HTPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _htpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTPY_CONSTS:
        return HTPY_CONSTS[word]
    if word in HTPY_FUNCS:
        return HTPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTPY_TOKEN.sub(_htpy_replace, text)
