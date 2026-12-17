"""مولّد تلقائياً — مكتبة pytils لـ APL.

مكتبة pytils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTILS_FUNCS = {
    "بيتيلس_ترانسليت_ترانسليفي": "pytils.translit.translify",
    "بيتيلس_ترانسليت_ديترانسليفي": "pytils.translit.detranslify",
    "بيتيلس_ترانسليت_ديريفي": "pytils.translit.dirify",
    "بيتيلس_ترانسليت_سلوجيفي": "pytils.translit.slugify",
    "بيتيلس_تيبو_تيبوجرافي": "pytils.typo.Typography",
    "بيتيلس_تيبو_تيبوجرافي_2": "pytils.typo.typography",
    "بيتيلس_تيبو_تيبوجرافي_ابلي": "pytils.typo.Typography.apply",
    "بيتيلس_تيبو_تيبوجرافي_ابلي_سينجل_رول": "pytils.typo.Typography.apply_single_rule",
    "بيتيلس_تيبو_رل_تيسترول": "pytils.typo.rl_testrule",
    "بيتيلس_تيبو_رل_داشيس": "pytils.typo.rl_dashes",
    "بيتيلس_تيبو_رل_كلينسباسيس": "pytils.typo.rl_cleanspaces",
    "بيتيلس_تيبو_رل_كوتيس": "pytils.typo.rl_quotes",
    "بيتيلس_تيبو_رل_ماركس": "pytils.typo.rl_marks",
    "بيتيلس_تيبو_رل_وردجلوي": "pytils.typo.rl_wordglue",
    "بيتيلس_تيبو_رل_يليبسيس": "pytils.typo.rl_ellipsis",
    "بيتيلس_تيبو_رل_ينيتيالس": "pytils.typo.rl_initials",
    "بيتيلس_تيمبلاتيتاجس_ينيت_ديفاولتس": "pytils.templatetags.init_defaults",
    "بيتيلس_دت_ديستانك_من_وقت_ين_كلمات": "pytils.dt.distance_of_time_in_words",
    "بيتيلس_دت_رو_سترفتيم": "pytils.dt.ru_strftime",
    "بيتيلس_نوميرال_تشوس_بلورال": "pytils.numeral.choose_plural",
    "بيتيلس_نوميرال_جلب_بلورال": "pytils.numeral.get_plural",
    "بيتيلس_نوميرال_روبليس": "pytils.numeral.rubles",
    "بيتيلس_نوميرال_مجموع_نص": "pytils.numeral.sum_string",
    "بيتيلس_نوميرال_ين_كلمات": "pytils.numeral.in_words",
    "بيتيلس_نوميرال_ين_كلمات_صحيح": "pytils.numeral.in_words_int",
    "بيتيلس_نوميرال_ين_كلمات_عشري": "pytils.numeral.in_words_float",
    "بيتيلس_وتيلس_تشيك_بوسيتيف": "pytils.utils.check_positive",
    "بيتيلس_وتيلس_تشيك_طول": "pytils.utils.check_length",
    "بيتيلس_وتيلس_قسّم_قيم": "pytils.utils.split_values",
}

PYTILS_CONSTS = {
    "بيتيلس_دت_بريفيكس_IN": "pytils.dt.PREFIX_IN",
    "بيتيلس_دت_سوفيكس_AGO": "pytils.dt.SUFFIX_AGO",
    "بيتيلس_فيرسيون": "pytils.VERSION",
    "بيتيلس_نوميرال_FORMS_COUNT": "pytils.numeral.FORMS_COUNT",
    "بيتيلس_نوميرال_MALE": "pytils.numeral.MALE",
    "بيتيلس_نوميرال_فيمال": "pytils.numeral.FEMALE",
    "بيتيلس_نوميرال_نيوتير": "pytils.numeral.NEUTER",
}

IMPORT_MODULES = ['pytils', 'pytils.dt', 'pytils.numeral', 'pytils.templatetags', 'pytils.translit', 'pytils.typo', 'pytils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pytils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTILS_HELP = [
    "# pytils - مكتبة pytils للغة APL",
]

_PYTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTILS_CONSTS:
        return PYTILS_CONSTS[word]
    if word in PYTILS_FUNCS:
        return PYTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTILS_TOKEN.sub(_pytils_replace, text)
