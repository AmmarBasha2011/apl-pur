"""مولّد تلقائياً — مكتبة pur لـ APL.

مكتبة pur للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pur، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUR_FUNCS = {
    "بور_باتشيد_ريكويريمينتس_ملف_بارسير": "pur.PatchedRequirementsFileParser",
    "بور_باكاجيس_بيب_مين": "pur.packages.pip.main",
    "بور_حدّث_ريكويريمينتس": "pur.update_requirements",
    "بور_وتيلس_اربط_أسطر": "pur.utils.join_lines",
    "بور_وتيلس_اسك_إلى_حدّث": "pur.utils.ask_to_update",
    "بور_وتيلس_بويلد_باكاج_فيندير": "pur.utils.build_package_finder",
    "بور_وتيلس_جلب_باكاج_ريليس_داتيس": "pur.utils.get_package_release_dates",
    "بور_وتيلس_حدّث_ريكويريمينت_سطر": "pur.utils.update_requirement_line",
    "بور_وتيلس_ريكويريمينتس_سطر": "pur.utils.requirements_line",
    "بور_وتيلس_شاولد_حدّث": "pur.utils.should_update",
    "بور_وتيلس_فورمات_قائمة_ارج": "pur.utils.format_list_arg",
    "بور_وتيلس_كان_تشيك_فيرسيون": "pur.utils.can_check_version",
    "بور_وتيلس_كورينت_فيرسيون": "pur.utils.current_version",
    "بور_وتيلس_لاتيست_فيرسيون": "pur.utils.latest_version",
    "بور_وتيلس_ليس_ثان": "pur.utils.less_than",
    "بور_وتيلس_ولد_فيرسيون": "pur.utils.old_version",
    "بور_وتيلس_يكسيت_كود_استثناء": "pur.utils.ExitCodeException",
    "بور_وتيلس_يكسيت_كود_استثناء_شو": "pur.utils.ExitCodeException.show",
    "بور_يكسيبتيونس_إيقاف_وبداتينج": "pur.exceptions.StopUpdating",
    "بور_يكسيبتيونس_ينفاليد_باكاج": "pur.exceptions.InvalidPackage",
}

PUR_CONSTS = {
    "بور_PUR_جلوبال_وبداتيد": "pur.PUR_GLOBAL_UPDATED",
}

IMPORT_MODULES = ['pur', 'pur.exceptions', 'pur.packages.pip', 'pur.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pur)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUR_HELP = [
    "# pur - مكتبة pur للغة APL",
]

_PUR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pur_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUR_CONSTS:
        return PUR_CONSTS[word]
    if word in PUR_FUNCS:
        return PUR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUR_TOKEN.sub(_pur_replace, text)
