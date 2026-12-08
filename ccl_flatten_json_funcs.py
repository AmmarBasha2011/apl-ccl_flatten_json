"""مولّد تلقائياً — مكتبة ccl_flatten_json لـ APL.

مكتبة flatten_json للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flatten_json، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CCL_FLATTEN_JSON_FUNCS = {
    "سطّح_جسون_تشيك_يف_أرقام_ار_كونسيكوتيف": "flatten_json.check_if_numbers_are_consecutive",
    "سطّح_جسون_سطّح": "flatten_json.flatten",
    "سطّح_جسون_سطّح_بريسيرف_ليستس": "flatten_json.flatten_preserve_lists",
    "سطّح_جسون_سمارت_قسّم": "flatten_json.smart_split",
    "سطّح_جسون_كلي": "flatten_json.cli",
    "سطّح_جسون_ونفلاتين": "flatten_json.unflatten",
    "سطّح_جسون_ونفلاتين_قائمة": "flatten_json.unflatten_list",
}

CCL_FLATTEN_JSON_CONSTS = {
}

IMPORT_MODULES = ['flatten_json']
IMPORT_CHECK = r"(?<![\w.])(?:flatten_json)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CCL_FLATTEN_JSON_HELP = [
    "# ccl_flatten_json - مكتبة flatten_json للغة APL",
]

_CCL_FLATTEN_JSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ccl_flatten_json_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CCL_FLATTEN_JSON_CONSTS:
        return CCL_FLATTEN_JSON_CONSTS[word]
    if word in CCL_FLATTEN_JSON_FUNCS:
        return CCL_FLATTEN_JSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CCL_FLATTEN_JSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CCL_FLATTEN_JSON_TOKEN.sub(_ccl_flatten_json_replace, text)
