"""مولّد تلقائياً — مكتبة listcrunch لـ APL.

مكتبة listcrunch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية listcrunch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LISTCRUNCH_FUNCS = {
    "ليستكرونتش_ليستكرونتش_تيست_تيست_ادفانسيد": "listcrunch.listcrunch_test.test_advanced",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_ادفانسيد_ونكرونتش": "listcrunch.listcrunch_test.test_advanced_uncrunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_باسيك_بروكين_شغّل": "listcrunch.listcrunch_test.test_basic_broken_run",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_باسيك_بروكين_شغّل_ونكرونتش": "listcrunch.listcrunch_test.test_basic_broken_run_uncrunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_باسيك_شغّل": "listcrunch.listcrunch_test.test_basic_run",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_باسيك_شغّل_ونكرونتش": "listcrunch.listcrunch_test.test_basic_run_uncrunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_باسيك_كرونتش": "listcrunch.listcrunch_test.test_basic_crunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_باسيك_ونكرونتش": "listcrunch.listcrunch_test.test_basic_uncrunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_سينجل_عنصر_كرونتش": "listcrunch.listcrunch_test.test_single_item_crunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_سينجل_عنصر_ونكرونتش": "listcrunch.listcrunch_test.test_single_item_uncrunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_وردير": "listcrunch.listcrunch_test.test_order",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_وردير_ونكرونتش": "listcrunch.listcrunch_test.test_order_uncrunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_يمبتي_كرونتش": "listcrunch.listcrunch_test.test_empty_crunch",
    "ليستكرونتش_ليستكرونتش_تيست_تيست_يمبتي_ونكرونتش": "listcrunch.listcrunch_test.test_empty_uncrunch",
    "ليستكرونتش_ليستكرونتش_قائمة_كرونتش_خطأ": "listcrunch.listcrunch.ListCrunchError",
    "ليستكرونتش_ليستكرونتش_كرونتش": "listcrunch.listcrunch.crunch",
    "ليستكرونتش_ليستكرونتش_كرونتش_كوليكتيون": "listcrunch.listcrunch.crunch_collection",
    "ليستكرونتش_ليستكرونتش_ونكرونتش": "listcrunch.listcrunch.uncrunch",
}

LISTCRUNCH_CONSTS = {
}

IMPORT_MODULES = ['listcrunch', 'listcrunch.listcrunch', 'listcrunch.listcrunch_test']
IMPORT_CHECK = r"(?<![\w.])(?:listcrunch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LISTCRUNCH_HELP = [
    "# listcrunch - مكتبة listcrunch للغة APL",
]

_LISTCRUNCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _listcrunch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LISTCRUNCH_CONSTS:
        return LISTCRUNCH_CONSTS[word]
    if word in LISTCRUNCH_FUNCS:
        return LISTCRUNCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LISTCRUNCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LISTCRUNCH_TOKEN.sub(_listcrunch_replace, text)
